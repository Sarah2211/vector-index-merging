// vim_hnswmerger: experiment driver for the upstream HNSW-Merger
// (third_party/HNSWMerger/HNSW-Merger, header-only, used unmodified).
//
// Modes:
//   merge   build an hnswlib HNSW index on each shard (external label = original
//           row ID, so labels are globally unique), then merge with the upstream
//           hnswlib::HNSWMerger() (forward search + lazy backward direct-connect).
//           Shard builds and the merge are timed separately.
//   rebuild reference control: hnswlib full rebuild with the same M/efC, so
//           HNSW-Merger quality can be compared within one HNSW implementation.
//
// HNSWMerger() is hard-wired to hnswlib::L2Space. Cosine datasets (GloVe) are
// therefore L2-normalised by the Python harness before they reach any driver;
// for unit vectors, L2 ranking equals cosine ranking.

#include <omp.h>

#include "common/vim_common.h"
#include "extension.h"

// extension.h declares `extern float global_counter;` (defined in upstream
// experiment.cpp). We do not compile experiment.cpp, so define it here.
float global_counter = 0.0f;

namespace {

using Index = hnswlib::HierarchicalNSW<float>;

std::vector<int64_t> load_ids_or_identity(const vim::Args& a, const std::string& key, int64_t n) {
    if (!a.has(key)) {
        std::vector<int64_t> ids(static_cast<size_t>(n));
        for (int64_t i = 0; i < n; ++i) ids[i] = i;
        return ids;
    }
    auto ids = vim::read_i64bin(a.str(key));
    if (static_cast<int64_t>(ids.size()) != n) {
        throw std::runtime_error("--" + key + " size does not match base rows");
    }
    return ids;
}

Index* build_index(hnswlib::L2Space* space,
                   const vim::FloatMatrix& x,
                   const std::vector<int64_t>& labels,
                   int M,
                   int efc,
                   size_t seed) {
    auto* idx = new Index(space, static_cast<size_t>(x.n), static_cast<size_t>(M), static_cast<size_t>(efc), seed);
    // hnswlib::addPoint is thread-safe; same as upstream ParallelFor in build_index.cpp.
#pragma omp parallel for schedule(dynamic, 128)
    for (int64_t i = 0; i < x.n; ++i) {
        idx->addPoint(static_cast<const void*>(x.row(i)), static_cast<hnswlib::labeltype>(labels[i]));
    }
    return idx;
}

std::string level_sizes_json(const Index* idx) {
    std::vector<size_t> cnt(static_cast<size_t>(std::max(idx->maxlevel_, 0) + 1), 0);
    const size_t n = idx->cur_element_count;
    for (size_t i = 0; i < n; ++i) {
        int lv = idx->element_levels_[i];
        for (int l = 0; l <= lv && l < static_cast<int>(cnt.size()); ++l) cnt[l]++;
    }
    std::ostringstream ss;
    ss << "[";
    for (size_t l = 0; l < cnt.size(); ++l) ss << (l ? ", " : "") << cnt[l];
    ss << "]";
    return ss.str();
}

void export_level0(const Index* idx, const std::string& path) {
    const int64_t n = static_cast<int64_t>(idx->cur_element_count);
    std::vector<int32_t> node_ids(n);
    std::vector<int64_t> offsets(n + 1, 0);
    for (int64_t u = 0; u < n; ++u) {
        node_ids[u] = static_cast<int32_t>(idx->getExternalLabel(static_cast<hnswlib::tableint>(u)));
        auto* ll = idx->get_linklist0(static_cast<hnswlib::tableint>(u));
        offsets[u + 1] = offsets[u] + idx->getListCount(ll);
    }
    std::vector<int32_t> nbrs(static_cast<size_t>(offsets[n]));
    for (int64_t u = 0; u < n; ++u) {
        auto* ll = idx->get_linklist0(static_cast<hnswlib::tableint>(u));
        const size_t cnt = idx->getListCount(ll);
        const auto* data = reinterpret_cast<const hnswlib::tableint*>(ll + 1);
        for (size_t j = 0; j < cnt; ++j) {
            if (static_cast<int64_t>(data[j]) >= n) throw std::runtime_error("Neighbor ID out of range in export");
            nbrs[offsets[u] + j] = static_cast<int32_t>(idx->getExternalLabel(data[j]));
        }
    }
    std::vector<int32_t> usrc, udst;
    for (int64_t u = 0; u < n; ++u) {
        const int lv = idx->element_levels_[u];
        for (int l = 1; l <= lv; ++l) {
            auto* ll = idx->get_linklist(static_cast<hnswlib::tableint>(u), l);
            const size_t cnt = idx->getListCount(ll);
            const auto* data = reinterpret_cast<const hnswlib::tableint*>(ll + 1);
            for (size_t j = 0; j < cnt; ++j) {
                if (static_cast<int64_t>(data[j]) >= n) continue;
                usrc.push_back(node_ids[u]);
                udst.push_back(static_cast<int32_t>(idx->getExternalLabel(data[j])));
            }
        }
    }
    const int64_t entry = static_cast<int64_t>(idx->getExternalLabel(idx->enterpoint_node_));
    vim::write_graph_csr(path, node_ids, offsets, nbrs, entry, usrc, udst);
}

}  // namespace

int main(int argc, char** argv) {
    try {
        vim::Args a(argc, argv);
        const std::string mode = a.str("mode");
        const std::string out_dir = a.str("out");
        const std::string metric = a.str("metric", "l2");
        if (metric != "l2") {
            throw std::invalid_argument(
                "HNSW-Merger uses hnswlib::L2Space only. Pass L2-normalised vectors "
                "with --metric l2 for cosine datasets.");
        }
        const int M = static_cast<int>(a.integer("M", 32));
        const int efc = static_cast<int>(a.integer("efc", 200));
        const int k = static_cast<int>(a.integer("k", 10));
        const int lambda = static_cast<int>(a.integer("lambda", 4));
        const float alpha = static_cast<float>(a.real("alpha", 1.05));
        const size_t seed = static_cast<size_t>(a.integer("seed", 100));
        const int threads = static_cast<int>(a.integer("threads", omp_get_max_threads()));
        const int repeats = static_cast<int>(a.integer("search-repeats", 3));
        const int warmup = static_cast<int>(a.integer("search-warmup", 1000));
        const bool export_graph = a.integer("export-graph", 1) != 0;
        const std::vector<int> efs = a.int_list("efs");
        omp_set_num_threads(threads);

        vim::Json res;
        res.str("driver", "vim_hnswmerger");
        res.str("mode", mode);
        res.str("metric", metric);
        res.integer("M", M);
        res.integer("ef_construction", efc);
        res.integer("k", k);
        res.integer("build_threads", threads);
        res.integer("search_threads", 1);
        res.integer("search_repeats", repeats);

        Index* index = nullptr;
        std::unique_ptr<hnswlib::L2Space> space;

        if (mode == "merge") {
            auto x0 = vim::read_fbin(a.str("base0"));
            auto x1 = vim::read_fbin(a.str("base1"));
            if (x0.d != x1.d) throw std::runtime_error("Shard dimensions differ");
            auto ids0 = load_ids_or_identity(a, "ids0", x0.n);
            auto ids1 = load_ids_or_identity(a, "ids1", x1.n);
            if (!a.has("ids0") || !a.has("ids1")) {
                // Without explicit IDs both shards would reuse labels 0..n-1.
                throw std::invalid_argument("merge mode requires --ids0 and --ids1 (globally unique labels)");
            }
            space = std::make_unique<hnswlib::L2Space>(static_cast<size_t>(x0.d));
            res.integer("shard0_size", x0.n);
            res.integer("shard1_size", x1.n);
            res.integer("lambda", lambda);
            res.num("alpha", alpha);

            Index::reset_dist_call_counter();
            vim::Stopwatch sw;
            Index* i0 = build_index(space.get(), x0, ids0, M, efc, seed);
            res.num("shard0_build_seconds", sw.seconds());
            sw.reset();
            Index* i1 = build_index(space.get(), x1, ids1, M, efc, seed);
            res.num("shard1_build_seconds", sw.seconds());
            res.integer("distance_calls_shard_builds", static_cast<long long>(Index::get_dist_call_counter()));
            res.num("peak_rss_mib_after_shard_builds", vim::peak_rss_mib());

            Index::reset_dist_call_counter();
            sw.reset();
            index = hnswlib::HNSWMerger<float>(i0, i1, space.get(), lambda, alpha);
            res.num("merge_seconds", sw.seconds());
            res.integer("distance_calls_merge", static_cast<long long>(Index::get_dist_call_counter()));
            res.null("full_build_seconds");
            res.null("insertion_seconds");
            res.num("peak_rss_mib_after_merge", vim::peak_rss_mib());
            // The merged index owns copies of everything it needs.
            delete i0;
            delete i1;
        } else if (mode == "rebuild") {
            auto x = vim::read_fbin(a.str("base"));
            auto ids = load_ids_or_identity(a, "ids", x.n);
            space = std::make_unique<hnswlib::L2Space>(static_cast<size_t>(x.d));
            res.integer("num_vectors", x.n);
            Index::reset_dist_call_counter();
            vim::Stopwatch sw;
            index = build_index(space.get(), x, ids, M, efc, seed);
            res.num("full_build_seconds", sw.seconds());
            res.integer("distance_calls_build", static_cast<long long>(Index::get_dist_call_counter()));
            res.null("shard0_build_seconds");
            res.null("shard1_build_seconds");
            res.null("merge_seconds");
            res.null("insertion_seconds");
            res.num("peak_rss_mib_after_build", vim::peak_rss_mib());
        } else {
            throw std::invalid_argument("--mode must be merge or rebuild");
        }

        auto queries = vim::read_fbin(a.str("queries"));
        res.integer("num_queries", queries.n);
        std::ostringstream search_json;
        search_json << "[";
        for (size_t e = 0; e < efs.size(); ++e) {
            const int ef = efs[e];
            auto search_fn = [&](int64_t qi, int L, int64_t* dst) {
                index->setEf(static_cast<size_t>(L));
                auto r = index->searchKnn(static_cast<const void*>(queries.row(qi)), static_cast<size_t>(k));
                // searchKnn returns a max-heap (farthest first).
                int j = static_cast<int>(r.size()) - 1;
                for (int t = static_cast<int>(r.size()); t < k; ++t) dst[t] = -1;
                while (!r.empty()) {
                    dst[j--] = static_cast<int64_t>(r.top().second);
                    r.pop();
                }
            };
            std::vector<int64_t> ids;
            std::vector<double> elapsed;
            vim::benchmark_search(queries, k, ef, repeats, warmup, search_fn, ids, elapsed);
            vim::write_i64mat(vim::join_path(out_dir, "search_ef" + std::to_string(ef) + ".i64mat"),
                              ids, queries.n, k);
            vim::Json sj;
            sj.integer("ef", ef);
            sj.nums("elapsed_seconds", elapsed);
            search_json << (e ? ", " : "") << sj.dump(6);
        }
        search_json << "]";
        res.raw("search", search_json.str());

        res.raw("nodes_per_level", level_sizes_json(index));
        res.integer("entry_point_original_id", static_cast<long long>(index->getExternalLabel(index->enterpoint_node_)));
        if (export_graph) {
            export_level0(index, vim::join_path(out_dir, "graph_level0.csr"));
            res.str("graph_file", "graph_level0.csr");
        }
        res.num("peak_rss_mib", vim::peak_rss_mib());
        res.save(vim::join_path(out_dir, "result.json"));
        delete index;
        std::cout << "vim_hnswmerger " << mode << " OK -> " << out_dir << std::endl;
        return 0;
    } catch (const std::exception& ex) {
        std::cerr << "vim_hnswmerger error: " << ex.what() << std::endl;
        return 2;
    }
}
