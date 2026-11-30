// vim_fgim: experiment driver built on the upstream FGIM library
// (third_party/pg-fast-merging, compiled from a patched copy; see patches/).
//
// Modes (all use the same FGIM-library HNSW implementation and parameters):
//   merge   build HNSW on shard0 and shard1 independently, then merge them with
//           FGIM's MGraph::Combine (the upstream HNSW-adaptive merge path used by
//           tests/test_merge_from_raw.cpp). Shard builds and merge are timed
//           separately.
//   insert  incremental-insertion baseline: build HNSW over shard0, then insert
//           the shard1 vectors into that same index with the native HNSW
//           insertion routine (addPoint via HNSW::partial_build).
//   rebuild full-rebuild baseline: build one HNSW over the complete dataset.
//
// All outputs are written in original dataset row-ID space (see vim_common.h).

#include <omp.h>

#include "annslib.h"
#include "common/vim_common.h"

using namespace graph;

namespace {

DISTANCE parse_metric(const std::string& m) {
    if (m == "l2") return DISTANCE::L2;
    if (m == "angular" || m == "cosine") return DISTANCE::COSINE;
    throw std::invalid_argument("Unsupported metric for FGIM driver: " + m);
}

std::vector<int64_t> load_ids_or_identity(const vim::Args& a, const std::string& key, int64_t n) {
    if (!a.has(key)) {
        std::vector<int64_t> ids(static_cast<size_t>(n));
        for (int64_t i = 0; i < n; ++i) ids[i] = i;
        return ids;
    }
    auto ids = vim::read_i64bin(a.str(key));
    if (static_cast<int64_t>(ids.size()) != n) {
        throw std::runtime_error("--" + key + " has " + std::to_string(ids.size()) +
                                 " IDs but the matching base file has " + std::to_string(n) + " rows");
    }
    return ids;
}

std::string level_sizes_json(const HGraph& g) {
    std::ostringstream ss;
    ss << "[";
    for (size_t l = 0; l < g.size(); ++l) {
        size_t cnt = 0;
        for (const auto& nb : g[l]) cnt += nb.candidates_.empty() ? 0 : 1;
        if (l) ss << ", ";
        ss << cnt;
    }
    ss << "]";
    return ss.str();
}

void export_level0(const HGraph& g,
                   const std::vector<int64_t>& local2orig,
                   uint32_t entry_local,
                   const std::string& path) {
    const auto& base = g.at(0);
    const int64_t n = static_cast<int64_t>(base.size());
    if (n != static_cast<int64_t>(local2orig.size())) {
        throw std::runtime_error("Graph size does not match ID map size");
    }
    std::vector<int32_t> node_ids(n);
    std::vector<int64_t> offsets(n + 1, 0);
    for (int64_t u = 0; u < n; ++u) {
        node_ids[u] = static_cast<int32_t>(local2orig[u]);
        offsets[u + 1] = offsets[u] + static_cast<int64_t>(base[u].candidates_.size());
    }
    std::vector<int32_t> nbrs(static_cast<size_t>(offsets[n]));
    for (int64_t u = 0; u < n; ++u) {
        int64_t o = offsets[u];
        for (const auto& nb : base[u].candidates_) {
            if (nb.id < 0 || nb.id >= n) throw std::runtime_error("Neighbor ID out of range in export");
            nbrs[o++] = static_cast<int32_t>(local2orig[nb.id]);
        }
    }
    // Upper layers (>= 1): exported as an edge list so the harness can measure
    // reachability through the whole hierarchy, the way search descends.
    std::vector<int32_t> usrc, udst;
    for (size_t l = 1; l < g.size(); ++l) {
        for (int64_t u = 0; u < static_cast<int64_t>(g[l].size()); ++u) {
            for (const auto& nb : g[l][u].candidates_) {
                if (nb.id < 0 || nb.id >= n) continue;
                usrc.push_back(static_cast<int32_t>(local2orig[u]));
                udst.push_back(static_cast<int32_t>(local2orig[nb.id]));
            }
        }
    }
    vim::write_graph_csr(path, node_ids, offsets, nbrs, local2orig.at(entry_local), usrc, udst);
}

}  // namespace

int main(int argc, char** argv) {
    try {
        vim::Args a(argc, argv);
        const std::string mode = a.str("mode");
        const std::string out_dir = a.str("out");
        const std::string metric_name = a.str("metric", "l2");
        const DISTANCE metric = parse_metric(metric_name);
        const int M = static_cast<int>(a.integer("M", 32));
        const int efc = static_cast<int>(a.integer("efc", 200));
        const int k = static_cast<int>(a.integer("k", 10));
        const int threads = static_cast<int>(a.integer("threads", omp_get_max_threads()));
        const int repeats = static_cast<int>(a.integer("search-repeats", 3));
        const int warmup = static_cast<int>(a.integer("search-warmup", 1000));
        const bool export_graph = a.integer("export-graph", 1) != 0;
        const float sample_rate = static_cast<float>(a.real("fgim-sample-rate", 0.3));
        const std::vector<int> efs = a.int_list("efs");
        // Diagnostic: "hierarchical" (normal HNSW-style search, the default),
        // "random" (level-0 search started from L random nodes, bypassing the
        // upper layers) or "both". Used to test whether recall losses come from
        // routing through the upper layers rather than from the base graph.
        const std::string search_entry = a.str("search-entry", "hierarchical");
        if (search_entry != "hierarchical" && search_entry != "random" && search_entry != "both") {
            throw std::invalid_argument("--search-entry must be hierarchical, random or both");
        }
        Log::setVerbose(a.integer("verbose", 0) != 0);
        omp_set_num_threads(threads);

        vim::Json res;
        res.str("driver", "vim_fgim");
        res.str("mode", mode);
        res.str("metric", metric_name);
        res.integer("M", M);
        res.integer("ef_construction", efc);
        res.integer("k", k);
        res.integer("build_threads", threads);
        res.integer("search_threads", 1);
        res.integer("search_repeats", repeats);

        IndexPtr index;
        std::shared_ptr<hnsw::HNSW> hnsw_index;
        std::shared_ptr<MGraph> mgraph;
        std::vector<int64_t> local2orig;

        if (mode == "merge" || mode == "insert") {
            auto d0 = Dataset::getInstance(a.str("base0"), metric);
            auto d1 = Dataset::getInstance(a.str("base1"), metric);
            const int64_t n0 = d0->getOracle()->size();
            const int64_t n1 = d1->getOracle()->size();
            if (d0->getOracle()->dim() != d1->getOracle()->dim()) {
                throw std::runtime_error("Shard dimensions differ");
            }
            auto ids0 = load_ids_or_identity(a, "ids0", n0);
            auto ids1 = load_ids_or_identity(a, "ids1", n1);
            local2orig = ids0;
            local2orig.insert(local2orig.end(), ids1.begin(), ids1.end());
            res.integer("shard0_size", n0);
            res.integer("shard1_size", n1);

            if (mode == "merge") {
                res.num("fgim_sample_rate", sample_rate);
                auto h0 = std::make_shared<hnsw::HNSW>(d0, M, efc);
                vim::Stopwatch sw;
                h0->build();
                res.num("shard0_build_seconds", sw.seconds());
                auto h1 = std::make_shared<hnsw::HNSW>(d1, M, efc);
                sw.reset();
                h1->build();
                res.num("shard1_build_seconds", sw.seconds());
                res.num("peak_rss_mib_after_shard_builds", vim::peak_rss_mib());

                std::vector<IndexPtr> indexes = {h0, h1};
                // Same construction as upstream tests/test_merge_from_raw.cpp:
                // an MGraph without a dataset, initialised by Combine().
                mgraph = std::make_shared<MGraph>(M, efc, sample_rate);
                sw.reset();
                mgraph->Combine(indexes);
                res.num("merge_seconds", sw.seconds());
                res.null("full_build_seconds");
                res.null("insertion_seconds");
                res.num("peak_rss_mib_after_merge", vim::peak_rss_mib());
                index = mgraph;
            } else {
                std::vector<DatasetPtr> parts = {d0, d1};
                auto all = Dataset::aggregate(parts);  // [shard0 ; shard1]
                hnsw_index = std::make_shared<hnsw::HNSW>(all, M, efc);
                const int64_t n = n0 + n1;
                if (n0 < 2) throw std::runtime_error("insert mode needs at least 2 vectors in shard0");
                vim::Stopwatch sw;
                // Point 0 is the initial entry point (as in HNSW::build_internal).
                hnsw_index->partial_build(1, static_cast<uint64_t>(n0));
                res.num("shard0_build_seconds", sw.seconds());
                res.null("shard1_build_seconds");
                sw.reset();
                hnsw_index->partial_build(static_cast<uint64_t>(n0), static_cast<uint64_t>(n));
                res.num("insertion_seconds", sw.seconds());
                res.null("merge_seconds");
                res.null("full_build_seconds");
                res.num("peak_rss_mib_after_insertion", vim::peak_rss_mib());
                index = hnsw_index;
            }
        } else if (mode == "rebuild") {
            auto d = Dataset::getInstance(a.str("base"), metric);
            const int64_t n = d->getOracle()->size();
            local2orig = load_ids_or_identity(a, "ids", n);
            res.integer("num_vectors", n);
            hnsw_index = std::make_shared<hnsw::HNSW>(d, M, efc);
            vim::Stopwatch sw;
            hnsw_index->build();
            res.num("full_build_seconds", sw.seconds());
            res.null("shard0_build_seconds");
            res.null("shard1_build_seconds");
            res.null("merge_seconds");
            res.null("insertion_seconds");
            res.num("peak_rss_mib_after_build", vim::peak_rss_mib());
            index = hnsw_index;
        } else {
            throw std::invalid_argument("--mode must be merge, insert or rebuild");
        }

        // ------------------------------------------------------------ search
        const HGraph& hg = mgraph ? mgraph->extractHGraph() : hnsw_index->extractHGraph();
        auto queries = vim::read_fbin(a.str("queries"));
        res.integer("num_queries", queries.n);
        res.str("search_entry", search_entry);

        // Level-0-only search from random entry points (diagnostic mode).
        FlattenGraph level0_flat;
        DatasetPtr search_ds = index->extractDataset();
        if (search_entry != "hierarchical") level0_flat = FlattenGraph(hg[0]);

        auto run_mode = [&](const std::string& mode, const std::string& prefix) {
            std::ostringstream js;
            js << "[";
            for (size_t e = 0; e < efs.size(); ++e) {
                const int ef = efs[e];
                auto search_fn = [&](int64_t qi, int L, int64_t* dst) {
                    Neighbors r;
                    if (mode == "hierarchical") {
                        r = index->search(queries.row(qi), static_cast<unsigned>(k), static_cast<unsigned>(L));
                    } else {
                        r = graph::search(search_ds->getOracle().get(), search_ds->getVisitedListPool().get(),
                                          level0_flat, queries.row(qi), k, L, -1);
                    }
                    for (int j = 0; j < k; ++j) {
                        dst[j] = (j < static_cast<int>(r.size()) && r[j].id >= 0) ? local2orig[r[j].id] : -1;
                    }
                };
                std::vector<int64_t> ids;
                std::vector<double> elapsed;
                vim::benchmark_search(queries, k, ef, repeats, warmup, search_fn, ids, elapsed);
                vim::write_i64mat(vim::join_path(out_dir, prefix + std::to_string(ef) + ".i64mat"),
                                  ids, queries.n, k);
                vim::Json sj;
                sj.integer("ef", ef);
                sj.nums("elapsed_seconds", elapsed);
                js << (e ? ", " : "") << sj.dump(6);
            }
            js << "]";
            return js.str();
        };
        if (search_entry != "random") res.raw("search", run_mode("hierarchical", "search_ef"));
        if (search_entry != "hierarchical") res.raw("search_random_entry", run_mode("random", "search_random_ef"));

        // ------------------------------------------------------------- graph
        const uint32_t entry = mgraph ? mgraph->enter_point_ : hnsw_index->enter_point_;
        res.raw("nodes_with_edges_per_level", level_sizes_json(hg));
        res.integer("entry_point_original_id", local2orig.at(entry));
        if (export_graph) {
            export_level0(hg, local2orig, entry, vim::join_path(out_dir, "graph_level0.csr"));
            res.str("graph_file", "graph_level0.csr");
        }
        res.num("peak_rss_mib", vim::peak_rss_mib());
        res.save(vim::join_path(out_dir, "result.json"));
        std::cout << "vim_fgim " << mode << " OK -> " << out_dir << std::endl;
        return 0;
    } catch (const std::exception& ex) {
        std::cerr << "vim_fgim error: " << ex.what() << std::endl;
        return 2;
    }
}
