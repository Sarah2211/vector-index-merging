// vim_rnsm: every hnswlib-based method on ONE hnswlib timing copy
// (build/patched/hnswlib = HNSW-Merger's hnswlib + patches/hnswlib/*.patch).
//
// Modes
//   build-shard  build an HNSW index on one shard (labels = original row ids), save it
//   rebuild      build an HNSW index on all vectors (reference), search
//   hnsw-merger  load two saved shards, merge with upstream hnswlib::HNSWMerger, search
//   cm           cross-query merge: every source node does a naive search in the target
//   rnsm         RNSM (Jing et al., arXiv 2602.17099 v2, Algorithm 2), reimplemented
//   rnsm-pa      RNSM with the partition-aware switches (--efl-rule, --target-repair,
//                --skip-expansion, --auto-params); with all switches off it equals rnsm
//
// Deletions (Phase 6): --deleted <i64bin of original ids>. Deleted ids are marked
// in the loaded shards (tombstones). --del-mode tomb | drnsm, --pre none | lucene |
// consolidate (per-shard preprocessing before the merge).
//
// Implementation choices (also in docs/RNSM_IMPLEMENTATION.md):
//   * The merged index stores the target shard at internal ids [0, nT) and the
//     source shard at [nT, nT + nS). Source = smaller shard (ties: shard0).
//   * All merge searches run on the ORIGINAL target index (read only); all writes go
//     to the merged index. So searches never race with edge updates.
//   * Followers slide from the ef_L best results of their pivot (--entry-k, default
//     ef_L) instead of the whole pivot result set.
//   * Upper layers: every source node with level l >= 1 does one descent in the
//     target from its entry point; on each layer min(l, Lt) .. 1 a beam search with
//     --ef-upper gives cross candidates, pruned with the node's own layer list (maxM),
//     plus reverse edges. Global entry = entry of the shard with the higher top level
//     (ties: target).
//   * Distances logged and used by ef_L rules are L2 (sqrt of hnswlib's squared L2).

#include <omp.h>

#include <algorithm>
#include <atomic>
#include <cmath>
#include <numeric>
#include <random>
#include <unordered_set>

#include "common/vim_common.h"
#include "common/vim_hnsw_utils.h"
#include "extension.h"

float global_counter = 0.0f;  // declared extern in extension.h

namespace {

using Index = hnswlib::HierarchicalNSW<float>;
using tableint = hnswlib::tableint;
using linklistsizeint = hnswlib::linklistsizeint;
using Pair = std::pair<float, tableint>;
using MaxHeap = std::priority_queue<Pair, std::vector<Pair>, Index::CompareByFirst>;
constexpr tableint NONE = static_cast<tableint>(-1);

// ------------------------------------------------------------------ utilities
inline float raw_dist(const Index* idx, const void* a, const void* b) {
    // Uncounted distance (instrumentation only).
    return idx->real_fstdistfunc_(a, b, idx->real_param_);
}

struct PhaseClock {
    double w0, c0;
    uint64_t n0;
    PhaseClock() { reset(); }
    void reset() {
        w0 = now();
        c0 = vim::cpu_seconds();
        Index::reset_dist_call_counter();
    }
    static double now() {
        return std::chrono::duration<double>(std::chrono::steady_clock::now().time_since_epoch()).count();
    }
    void record(vim::Json& j, const std::string& name) const {
        j.num(name + "_seconds", now() - w0);
        j.num(name + "_cpu_seconds", vim::cpu_seconds() - c0);
        j.integer(name + "_ndc", static_cast<long long>(Index::get_dist_call_counter()));
    }
};

std::string quantiles_json(std::vector<double> v) {
    std::ostringstream ss;
    if (v.empty()) return "null";
    std::sort(v.begin(), v.end());
    auto q = [&](double p) { return v[std::min(v.size() - 1, static_cast<size_t>(p * (v.size() - 1) + 0.5))]; };
    double mean = std::accumulate(v.begin(), v.end(), 0.0) / v.size();
    double m2 = 0, m3 = 0;
    for (double x : v) {
        m2 += (x - mean) * (x - mean);
        m3 += (x - mean) * (x - mean) * (x - mean);
    }
    m2 /= v.size();
    m3 /= v.size();
    double skew = m2 > 0 ? m3 / std::pow(m2, 1.5) : 0.0;
    ss << std::setprecision(8) << "{\"n\": " << v.size() << ", \"mean\": " << mean << ", \"min\": " << v.front()
       << ", \"p10\": " << q(0.1) << ", \"p25\": " << q(0.25) << ", \"p50\": " << q(0.5) << ", \"p75\": " << q(0.75)
       << ", \"p90\": " << q(0.9) << ", \"p95\": " << q(0.95) << ", \"p99\": " << q(0.99) << ", \"max\": " << v.back()
       << ", \"skew\": " << skew << "}";
    return ss.str();
}

// Beam search on one layer of `idx` from several entry points. Results sorted by
// distance (ascending, squared L2). `ndc` counts distance computations of this search.
// Deleted nodes are routed through; with skip_deleted they are not returned. With route_deleted = false
// deleted neighbours are not even visited (no distance computed); deleted entry points are still used as starts.
// With dead_in_beam (bounded routing) deleted nodes also fill the beam, so the search stops exactly like a
// tombstone search, and are removed from `out` only at the end (fewer than ef results are possible).
// With dead_budget > 0 (budgeted routing) the search stops after expanding dead_budget deleted nodes.
void beam_search(const Index* idx, const void* q, const std::vector<tableint>& eps, size_t ef, int layer,
                 std::vector<Pair>& out, uint64_t& ndc, tableint exclude = NONE, bool skip_deleted = false,
                 bool route_deleted = true, bool dead_in_beam = false, size_t dead_budget = 0) {
    hnswlib::VisitedList* vl = idx->visited_list_pool_->getFreeVisitedList();
    hnswlib::vl_type* vis = vl->mass;
    hnswlib::vl_type tag = vl->curV;
    MaxHeap top;
    std::priority_queue<Pair> cand;  // (-dist, id): closest on top
    auto accept = [&](tableint id) {
        return id != exclude && (dead_in_beam || !(skip_deleted && idx->isMarkedDeleted(id)));
    };
    for (tableint ep : eps) {
        if (vis[ep] == tag) continue;
        vis[ep] = tag;
        float d = idx->fstdistfunc_(q, idx->getDataByInternalId(ep), idx->dist_func_param_);
        ++ndc;
        cand.emplace(-d, ep);
        if (accept(ep)) {
            top.emplace(d, ep);
            if (top.size() > ef) top.pop();
        }
    }
    float lower = top.empty() ? std::numeric_limits<float>::max() : top.top().first;
    size_t dead_expanded = 0;
    while (!cand.empty()) {
        Pair c = cand.top();
        if (-c.first > lower && top.size() >= ef) break;
        cand.pop();
        if (dead_budget && idx->isMarkedDeleted(c.second) && ++dead_expanded > dead_budget) break;
        linklistsizeint* ll = layer == 0 ? idx->get_linklist0(c.second) : idx->get_linklist(c.second, layer);
        size_t sz = idx->getListCount(ll);
        tableint* data = reinterpret_cast<tableint*>(ll + 1);
        for (size_t j = 0; j < sz; ++j) {
            tableint n = data[j];
            if (vis[n] == tag) continue;
            vis[n] = tag;
            if (!route_deleted && idx->isMarkedDeleted(n)) continue;
            float d = idx->fstdistfunc_(q, idx->getDataByInternalId(n), idx->dist_func_param_);
            ++ndc;
            if (top.size() < ef || d < lower) {
                cand.emplace(-d, n);
                if (accept(n)) {
                    top.emplace(d, n);
                    if (top.size() > ef) top.pop();
                }
                if (!top.empty()) lower = top.top().first;
            }
        }
    }
    idx->visited_list_pool_->releaseVisitedList(vl);
    out.resize(top.size());
    for (size_t i = top.size(); i-- > 0;) {
        out[i] = top.top();
        top.pop();
    }
    if (dead_in_beam && skip_deleted)
        out.erase(std::remove_if(out.begin(), out.end(), [&](const Pair& p) { return idx->isMarkedDeleted(p.second); }),
                  out.end());
}

// Greedy (ef = 1) descent from `from_level` down to `to_level` (exclusive): returns
// the node reached on `to_level`.
tableint greedy_descent(const Index* idx, const void* q, int from_level, int to_level, tableint ep, uint64_t& ndc,
                        bool route_deleted = true) {
    tableint cur = ep;
    float curd = idx->fstdistfunc_(q, idx->getDataByInternalId(cur), idx->dist_func_param_);
    ++ndc;
    for (int l = from_level; l > to_level; --l) {
        bool changed = true;
        while (changed) {
            changed = false;
            linklistsizeint* ll = idx->get_linklist(cur, l);
            size_t sz = idx->getListCount(ll);
            tableint* data = reinterpret_cast<tableint*>(ll + 1);
            for (size_t j = 0; j < sz; ++j) {
                if (!route_deleted && idx->isMarkedDeleted(data[j])) continue;
                float d = idx->fstdistfunc_(q, idx->getDataByInternalId(data[j]), idx->dist_func_param_);
                ++ndc;
                if (d < curd) {
                    curd = d;
                    cur = data[j];
                    changed = true;
                }
            }
        }
    }
    return cur;
}

Index* build_index(hnswlib::L2Space* space, const vim::FloatMatrix& x, const std::vector<int64_t>& labels, int M,
                   int efc, size_t seed) {
    auto* idx = new Index(space, static_cast<size_t>(x.n), static_cast<size_t>(M), static_cast<size_t>(efc), seed);
#pragma omp parallel for schedule(dynamic, 128)
    for (int64_t i = 0; i < x.n; ++i) {
        idx->addPoint(static_cast<const void*>(x.row(i)), static_cast<hnswlib::labeltype>(labels[i]));
    }
    return idx;
}

std::vector<int64_t> load_ids_or_identity(const vim::Args& a, const std::string& key, int64_t n) {
    if (!a.has(key)) {
        std::vector<int64_t> ids(static_cast<size_t>(n));
        std::iota(ids.begin(), ids.end(), 0);
        return ids;
    }
    auto ids = vim::read_i64bin(a.str(key));
    if (static_cast<int64_t>(ids.size()) != n) throw std::runtime_error("--" + key + " size does not match base rows");
    return ids;
}

// ------------------------------------------------------------- merged index
// Copies target (ids [0,nT)) and source (ids [nT, nT+nS)) into a new index.
Index* assemble(hnswlib::L2Space* space, Index* T, Index* S) {
    if (T->M_ != S->M_ || T->maxM0_ != S->maxM0_ || T->size_data_per_element_ != S->size_data_per_element_)
        throw std::runtime_error("Shard indexes use different M or data layouts");
    const size_t nT = T->cur_element_count, nS = S->cur_element_count, n = nT + nS;
    auto* G = new Index(space, n, T->M_, T->ef_construction_, 100);
    const size_t sde = G->size_data_per_element_, sdd = G->size_dist_per_element_;
    memcpy(G->data_level0_memory_, T->data_level0_memory_, nT * sde);
    memcpy(G->data_level0_memory_ + nT * sde, S->data_level0_memory_, nS * sde);
    memcpy(G->dist_level0_memory_, T->dist_level0_memory_, nT * sdd);
    memcpy(G->dist_level0_memory_ + nT * sdd, S->dist_level0_memory_, nS * sdd);
    G->cur_element_count = n;
    for (size_t i = 0; i < n; ++i) {
        const bool src = i >= nT;
        Index* X = src ? S : T;
        const tableint xi = static_cast<tableint>(src ? i - nT : i);
        const tableint off = static_cast<tableint>(src ? nT : 0);
        if (src) {  // shift level-0 neighbour ids of source nodes
            linklistsizeint* ll = G->get_linklist0(static_cast<tableint>(i));
            size_t sz = G->getListCount(ll);
            tableint* data = reinterpret_cast<tableint*>(ll + 1);
            for (size_t j = 0; j < sz; ++j) data[j] += off;
        }
        const int lv = X->element_levels_[xi];
        G->element_levels_[i] = lv;
        if (lv > 0) {
            G->linkLists_[i] = static_cast<char*>(malloc(G->size_links_per_element_ * lv + 1));
            G->dist_linkLists_[i] = static_cast<char*>(malloc(G->size_dist_links_per_element_ * lv + 1));
            if (!G->linkLists_[i] || !G->dist_linkLists_[i]) throw std::runtime_error("Not enough memory");
            memcpy(G->linkLists_[i], X->linkLists_[xi], G->size_links_per_element_ * lv);
            memcpy(G->dist_linkLists_[i], X->dist_linkLists_[xi], G->size_dist_links_per_element_ * lv);
            if (src) {
                for (int l = 1; l <= lv; ++l) {
                    linklistsizeint* ll = G->get_linklist(static_cast<tableint>(i), l);
                    size_t sz = G->getListCount(ll);
                    tableint* data = reinterpret_cast<tableint*>(ll + 1);
                    for (size_t j = 0; j < sz; ++j) data[j] += off;
                }
            }
        } else {
            G->linkLists_[i] = nullptr;
            G->dist_linkLists_[i] = nullptr;
        }
        G->label_lookup_[G->getExternalLabel(static_cast<tableint>(i))] = static_cast<tableint>(i);
    }
    G->num_deleted_ = T->num_deleted_.load() + S->num_deleted_.load();
    if (S->maxlevel_ > T->maxlevel_) {
        G->maxlevel_ = S->maxlevel_;
        G->enterpoint_node_ = S->enterpoint_node_ + static_cast<tableint>(nT);
    } else {
        G->maxlevel_ = T->maxlevel_;
        G->enterpoint_node_ = T->enterpoint_node_;
    }
    return G;
}

// ------------------------------------------------------------- merge context
struct Ctx {
    Index* T = nullptr;  // original target (read only during the merge)
    Index* S = nullptr;  // original source (read only during the merge)
    Index* G = nullptr;  // merged index (written)
    size_t nT = 0, nS = 0;
    bool del_aware = false;           // DRNSM: never link to deleted nodes, repair dead neighbours
    std::vector<uint32_t> rev_recv;   // level-0 reverse edges received per target node
    std::atomic<uint64_t> overflow{0};
    std::atomic<uint64_t> rev_total{0};
    std::vector<tableint> seen_by;    // target node -> a source node (merged id) that found it
};

bool dead(const Ctx& c, tableint g) { return c.G->isMarkedDeleted(g); }

// Adds the edge t -> s on `level` of the merged graph (t is a target node).
void add_reverse(Ctx& c, tableint t, tableint s, float d, int level) {
    Index* G = c.G;
    const size_t Mmax = level ? G->maxM_ : G->maxM0_;
    std::lock_guard<std::mutex> lk(G->link_list_locks_[t]);
    linklistsizeint* ll = G->get_linklist_at_level(t, level);
    size_t sz = G->getListCount(ll);
    tableint* data = reinterpret_cast<tableint*>(ll + 1);
    float* dd = G->get_dist_at_level(t, level);
    for (size_t j = 0; j < sz; ++j)
        if (data[j] == s) return;
    c.rev_total.fetch_add(1, std::memory_order_relaxed);
    if (sz < Mmax) {
        data[sz] = s;
        dd[sz] = d;
        G->setListCount(ll, static_cast<unsigned short>(sz + 1));
        if (level == 0 && t < c.nT) c.rev_recv[t]++;  // rev_recv covers target nodes only (target repair adds into source nodes)
        return;
    }
    c.overflow.fetch_add(1, std::memory_order_relaxed);
    MaxHeap cand;
    cand.emplace(d, s);
    for (size_t j = 0; j < sz; ++j) cand.emplace(dd[j], data[j]);
    G->getNeighborsByHeuristic2(cand, Mmax, false, NONE, 1.0f);
    size_t k = 0;
    bool kept = false;
    while (!cand.empty()) {
        data[k] = cand.top().second;
        dd[k] = cand.top().first;
        kept |= cand.top().second == s;
        cand.pop();
        ++k;
    }
    G->setListCount(ll, static_cast<unsigned short>(k));
    if (kept && level == 0 && t < c.nT) c.rev_recv[t]++;
}

// UpdateGraph(s): candidates = cross results (+ extra) + s's current list on `level`,
// heuristic pruning to the level maximum, then reverse edges into target nodes.
// Returns the number of cross candidates kept.
int update_graph(Ctx& c, tableint s, int level, const std::vector<Pair>& cross, const std::vector<Pair>* extra = nullptr) {
    Index* G = c.G;
    const size_t Mmax = level ? G->maxM_ : G->maxM0_;
    linklistsizeint* ll = G->get_linklist_at_level(s, level);
    tableint* data = reinterpret_cast<tableint*>(ll + 1);
    float* dd = G->get_dist_at_level(s, level);
    std::vector<Pair> all;
    {
        std::lock_guard<std::mutex> lk(G->link_list_locks_[s]);
        size_t sz = G->getListCount(ll);
        all.reserve(sz + cross.size() + (extra ? extra->size() : 0));
        for (size_t j = 0; j < sz; ++j)
            if (!(c.del_aware && dead(c, data[j]))) all.emplace_back(dd[j], data[j]);
    }
    for (const Pair& p : cross) all.push_back(p);
    if (extra)
        for (const Pair& p : *extra) all.push_back(p);
    std::sort(all.begin(), all.end(), [](const Pair& a, const Pair& b) {
        return a.second < b.second || (a.second == b.second && a.first < b.first);
    });
    MaxHeap cand;
    for (size_t i = 0; i < all.size(); ++i)
        if ((i == 0 || all[i].second != all[i - 1].second) && all[i].second != s) cand.push(all[i]);
    G->getNeighborsByHeuristic2(cand, Mmax, false, NONE, 1.0f);
    std::vector<Pair> sel;
    sel.reserve(cand.size());
    while (!cand.empty()) {
        sel.push_back(cand.top());
        cand.pop();
    }
    {
        std::lock_guard<std::mutex> lk(G->link_list_locks_[s]);
        for (size_t i = 0; i < sel.size(); ++i) {
            data[i] = sel[i].second;
            dd[i] = sel[i].first;
        }
        G->setListCount(ll, static_cast<unsigned short>(sel.size()));
    }
    int kept = 0;
    const bool s_is_source = s >= c.nT;
    for (const Pair& p : sel) {
        const bool p_is_target = p.second < c.nT;
        if (s_is_source == p_is_target) {  // cross edge
            ++kept;
            add_reverse(c, p.second, s, p.first, level);
        }
    }
    return kept;
}

// Two-hop replacement candidates for a node's dead neighbours (DRNSM / CONSOLIDATE).
// `X` is the index whose lists are read; ids are in X's id space; `off` maps to G ids.
void two_hop_candidates(const Index* X, tableint u, int level, tableint off, std::vector<Pair>& out, uint64_t& ndc) {
    linklistsizeint* ll = X->get_linklist_at_level(u, level);
    size_t sz = X->getListCount(ll);
    tableint* data = reinterpret_cast<tableint*>(ll + 1);
    const void* xu = X->getDataByInternalId(u);
    for (size_t j = 0; j < sz; ++j) {
        tableint x = data[j];
        if (!X->isMarkedDeleted(x)) continue;
        linklistsizeint* l2 = X->get_linklist_at_level(x, level);
        size_t s2 = X->getListCount(l2);
        tableint* d2 = reinterpret_cast<tableint*>(l2 + 1);
        for (size_t t = 0; t < s2; ++t) {
            tableint z = d2[t];
            if (z == u || X->isMarkedDeleted(z)) continue;
            float d = X->fstdistfunc_(xu, X->getDataByInternalId(z), X->dist_func_param_);
            ++ndc;
            out.emplace_back(d, z + off);
        }
    }
}

// ------------------------------------------------------------- search records
struct Rec {
    uint8_t kind;      // 0 pivot, 1 follower, 2 upper-layer
    uint32_t node;     // source internal id
    uint32_t pivot;    // pivot internal id (followers)
    float d_py;        // L2 distance pivot-follower (followers)
    uint16_t ef;       // ef used
    uint32_t ndc;      // distance computations of the search
    float best;        // L2 distance to the best result
    float g;           // followers: L2 dist(y, pivot's best result); pivots: dist to target centroid / mean
    uint16_t cross_cand, cross_kept;
};

struct Params {
    std::string mode;
    int k_plus = 20, k_rev = 5, efN = 128, efL = 16, ef_upper = 32, entry_k = 0;
    std::string efl_rule = "fixed";  // fixed | global | perfollower
    double efl_q = 0.99, lambda_l = 0.0;
    int ef_min = 4, ef_max = 400;
    bool target_repair = false, skip_expansion = false, auto_params = false;
    int ef_repair = 32;
    double repair_min_small_share = 0.0;  // switch: repair only if nS/(nS+nT) >= this
    int gt_sample = 2000;
    std::string log_searches;
    uint64_t seed = 100;
    // deletions
    bool drnsm = false;
    bool route_deleted = true;  // DRNSM ablation: merge searches may route through deleted nodes
    bool dead_in_beam = false;  // DRNSM bounded routing (--route-deleted 2): dead nodes route and fill the beam
    double dead_budget_factor = 0;  // DRNSM budgeted routing (--route-deleted 3): at most factor x ef dead expansions
};

// Exact top-k neighbours in the target (brute force, uncounted) for sampled queries.
void exact_target_topk(const Index* T, const std::vector<const void*>& qs, int k, std::vector<tableint>& ids,
                       std::vector<float>& dists, bool live_only) {
    const size_t nT = T->cur_element_count;
    ids.assign(qs.size() * k, NONE);
    dists.assign(qs.size() * k, std::numeric_limits<float>::max());
#pragma omp parallel for schedule(dynamic, 4)
    for (int64_t i = 0; i < static_cast<int64_t>(qs.size()); ++i) {
        MaxHeap h;
        for (size_t t = 0; t < nT; ++t) {
            if (live_only && T->isMarkedDeleted(static_cast<tableint>(t))) continue;
            float d = raw_dist(T, qs[i], T->getDataByInternalId(static_cast<tableint>(t)));
            if (static_cast<int>(h.size()) < k) h.emplace(d, static_cast<tableint>(t));
            else if (d < h.top().first) {
                h.pop();
                h.emplace(d, static_cast<tableint>(t));
            }
        }
        for (int j = static_cast<int>(h.size()) - 1; j >= 0; --j) {
            ids[i * k + j] = h.top().second;
            dists[i * k + j] = h.top().first;
            h.pop();
        }
    }
}

// ------------------------------------------------------- per-shard deletion prep
// LUCENE: copy lists minus deleted; nodes left with < 0.85 of their links are
// repaired by a search in their own graph (ef = efc), reselecting diverse neighbours.
// CONSOLIDATE (FreshDiskANN): live nodes with dead neighbours get candidates =
// live neighbours + live neighbours of each dead neighbour, then pruning.
// Both operate in place on shard X (level 0 and upper layers).
void preprocess_shard(Index* X, const std::string& kind, int efc, uint64_t& ndc_total) {
    const int64_t n = static_cast<int64_t>(X->cur_element_count);
    std::atomic<uint64_t> ndc_sum{0};
    for (int level = 0; level <= X->maxlevel_; ++level) {
        const size_t Mmax = level ? X->maxM_ : X->maxM0_;
        std::vector<std::vector<Pair>> newlists(static_cast<size_t>(n));
        std::vector<char> touched(static_cast<size_t>(n), 0);
#pragma omp parallel for schedule(dynamic, 256)
        for (int64_t u = 0; u < n; ++u) {
            const tableint uu = static_cast<tableint>(u);
            if (X->element_levels_[u] < level || X->isMarkedDeleted(uu)) continue;
            linklistsizeint* ll = X->get_linklist_at_level(uu, level);
            size_t sz = X->getListCount(ll);
            tableint* data = reinterpret_cast<tableint*>(ll + 1);
            float* dd = X->get_dist_at_level(uu, level);
            size_t live = 0;
            for (size_t j = 0; j < sz; ++j) live += !X->isMarkedDeleted(data[j]);
            if (live == sz) continue;
            touched[u] = 1;
            std::vector<Pair> cand;
            for (size_t j = 0; j < sz; ++j)
                if (!X->isMarkedDeleted(data[j])) cand.emplace_back(dd[j], data[j]);
            uint64_t ndc = 0;
            if (kind == "consolidate") {
                two_hop_candidates(X, uu, level, 0, cand, ndc);
            } else if (kind == "lucene") {
                if (static_cast<double>(live) < 0.85 * static_cast<double>(sz)) {
                    std::vector<Pair> res;
                    std::vector<tableint> eps;
                    for (const Pair& p : cand) eps.push_back(p.second);
                    if (eps.empty()) eps.push_back(X->enterpoint_node_);
                    beam_search(X, X->getDataByInternalId(uu), eps, static_cast<size_t>(efc), level, res, ndc, uu, true);
                    for (const Pair& p : res) cand.push_back(p);
                } else {
                    newlists[u] = cand;  // only drop dead neighbours
                    ndc_sum.fetch_add(ndc, std::memory_order_relaxed);
                    continue;
                }
            }
            std::sort(cand.begin(), cand.end(), [](const Pair& a, const Pair& b) {
                return a.second < b.second || (a.second == b.second && a.first < b.first);
            });
            MaxHeap h;
            for (size_t i = 0; i < cand.size(); ++i)
                if (i == 0 || cand[i].second != cand[i - 1].second) h.push(cand[i]);
            X->getNeighborsByHeuristic2(h, Mmax, false, NONE, 1.0f);
            std::vector<Pair> sel;
            while (!h.empty()) {
                sel.push_back(h.top());
                h.pop();
            }
            newlists[u] = sel;
            ndc_sum.fetch_add(ndc, std::memory_order_relaxed);
        }
        for (int64_t u = 0; u < n; ++u) {
            if (!touched[u]) continue;
            const tableint uu = static_cast<tableint>(u);
            linklistsizeint* ll = X->get_linklist_at_level(uu, level);
            tableint* data = reinterpret_cast<tableint*>(ll + 1);
            float* dd = X->get_dist_at_level(uu, level);
            for (size_t i = 0; i < newlists[u].size(); ++i) {
                data[i] = newlists[u][i].second;
                dd[i] = newlists[u][i].first;
            }
            X->setListCount(ll, static_cast<unsigned short>(newlists[u].size()));
        }
    }
    ndc_total += ndc_sum.load();
}

// If the entry point is deleted, move it to a live node on the highest layer that has one.
void fix_entry_point(Index* X) {
    if (!X->isMarkedDeleted(X->enterpoint_node_)) return;
    const int64_t n = static_cast<int64_t>(X->cur_element_count);
    for (int l = X->maxlevel_; l >= 0; --l) {
        for (int64_t u = 0; u < n; ++u) {
            if (X->element_levels_[u] >= l && !X->isMarkedDeleted(static_cast<tableint>(u))) {
                X->enterpoint_node_ = static_cast<tableint>(u);
                X->maxlevel_ = l;
                return;
            }
        }
    }
}

// --------------------------------------------------------------- RNSM / CM
Index* merge_rnsm(hnswlib::L2Space* space, Index* T, Index* S, const Params& P, vim::Json& res) {
    const bool cm = P.mode == "cm";
    const size_t nT = T->cur_element_count, nS = S->cur_element_count;
    const int k = P.k_rev;
    std::mt19937_64 rng(P.seed);

    PhaseClock total;
    double total_cpu0 = vim::cpu_seconds();
    uint64_t ndc_all = 0;

    // ---- assemble the merged index (copy of both shards)
    PhaseClock ph;
    Ctx c;
    c.T = T;
    c.S = S;
    c.nT = nT;
    c.nS = nS;
    c.del_aware = P.drnsm;
    c.G = assemble(space, T, S);
    c.rev_recv.assign(nT, 0);
    c.seen_by.assign(nT, NONE);
    ph.record(res, "phase_assemble");
    ndc_all += Index::get_dist_call_counter();

    // ---- DRNSM: dead source nodes are never pivots / followers
    std::vector<char> s_dead(nS, 0);
    size_t s_dead_n = 0;
    if (P.drnsm)
        for (size_t i = 0; i < nS; ++i) s_dead_n += (s_dead[i] = S->isMarkedDeleted(static_cast<tableint>(i)) ? 1 : 0);

    // ---- automatic parameters (rnsm-pa, no ground truth), cost inside the merge
    int efN = P.efN, efL = P.efL, ef_min = P.ef_min;
    double lambda = P.lambda_l;
    ph.reset();
    if (P.auto_params && !cm) {
        // 1 percent sample of source nodes (at least 200). Reference answer: naive search ef = 400.
        size_t ns = std::max<size_t>(200, nS / 100);
        ns = std::min(ns, nS);
        std::vector<tableint> samp(nS);
        std::iota(samp.begin(), samp.end(), 0);
        std::shuffle(samp.begin(), samp.end(), rng);
        samp.resize(ns);
        const int kk = 10;
        std::vector<std::vector<tableint>> ref(ns);
        std::vector<int> cand_efN = {32, 48, 64, 96, 128, 200};
        std::vector<std::vector<std::vector<Pair>>> naive(cand_efN.size(), std::vector<std::vector<Pair>>(ns));
#pragma omp parallel for schedule(dynamic, 4)
        for (int64_t i = 0; i < static_cast<int64_t>(ns); ++i) {
            const void* q = S->getDataByInternalId(samp[i]);
            uint64_t ndc = 0;
            tableint land = greedy_descent(T, q, T->maxlevel_, 0, T->enterpoint_node_, ndc);
            std::vector<Pair> r;
            beam_search(T, q, {land}, 400, 0, r, ndc, NONE, P.drnsm);
            for (int j = 0; j < kk && j < static_cast<int>(r.size()); ++j) ref[i].push_back(r[j].second);
            for (size_t e = 0; e < cand_efN.size(); ++e)
                beam_search(T, q, {land}, static_cast<size_t>(cand_efN[e]), 0, naive[e][i], ndc, NONE, P.drnsm);
        }
        auto overlap = [&](const std::vector<Pair>& r, const std::vector<tableint>& rf) {
            std::unordered_set<tableint> s(rf.begin(), rf.end());
            int hit = 0;
            for (int j = 0; j < kk && j < static_cast<int>(r.size()); ++j) hit += s.count(r[j].second);
            return rf.empty() ? 1.0 : static_cast<double>(hit) / rf.size();
        };
        efN = cand_efN.back();
        for (size_t e = 0; e < cand_efN.size(); ++e) {
            double ov = 0;
            for (size_t i = 0; i < ns; ++i) ov += overlap(naive[e][i], ref[i]);
            ov /= ns;
            if (ov >= 0.98) {
                efN = cand_efN[e];
                break;
            }
        }
        // Follower-like slides: each sample node slides from the efN results of its
        // nearest source neighbour (stand-in pivot), at several ef; pick the smallest
        // lambda (ef per unit L2 distance) whose mean overlap with the reference >= 0.98.
        std::vector<float> dpy(ns, 0.f);
        std::vector<std::vector<Pair>> piv_res(ns);
#pragma omp parallel for schedule(dynamic, 4)
        for (int64_t i = 0; i < static_cast<int64_t>(ns); ++i) {
            tableint y = samp[i];
            linklistsizeint* ll = S->get_linklist0(y);
            tableint* data = reinterpret_cast<tableint*>(ll + 1);
            float* dd = S->get_dist0(y);
            size_t sz = S->getListCount(ll);
            if (sz == 0) continue;
            size_t b = 0;
            for (size_t j = 1; j < sz; ++j)
                if (dd[j] < dd[b]) b = j;
            dpy[i] = std::sqrt(dd[b]);
            const void* q = S->getDataByInternalId(data[b]);
            uint64_t ndc = 0;
            tableint land = greedy_descent(T, q, T->maxlevel_, 0, T->enterpoint_node_, ndc);
            beam_search(T, q, {land}, static_cast<size_t>(efN), 0, piv_res[i], ndc, NONE, P.drnsm);
        }
        std::vector<double> dsorted(dpy.begin(), dpy.end());
        std::sort(dsorted.begin(), dsorted.end());
        double dmed = std::max(1e-9, dsorted[dsorted.size() / 2]);
        std::vector<double> lam_cand;
        for (int e : {4, 6, 8, 12, 16, 24, 32, 48, 64}) lam_cand.push_back(e / dmed);
        lambda = lam_cand.back();
        ef_min = P.ef_min;
        for (double lam : lam_cand) {
            double ov = 0;
#pragma omp parallel for reduction(+ : ov) schedule(dynamic, 8)
            for (int64_t i = 0; i < static_cast<int64_t>(ns); ++i) {
                if (piv_res[i].empty()) {
                    ov += 1.0;
                    continue;
                }
                int ef = static_cast<int>(std::ceil(lam * dpy[i]));
                ef = std::max(P.ef_min, std::min(P.ef_max, ef));
                std::vector<tableint> eps;
                for (int j = 0; j < ef && j < static_cast<int>(piv_res[i].size()); ++j) eps.push_back(piv_res[i][j].second);
                std::vector<Pair> r;
                uint64_t ndc = 0;
                beam_search(T, S->getDataByInternalId(samp[i]), eps, static_cast<size_t>(ef), 0, r, ndc, NONE, P.drnsm);
                ov += overlap(r, ref[i]);
            }
            ov /= ns;
            if (ov >= 0.98) {
                lambda = lam;
                break;
            }
        }
        res.integer("auto_sample_size", static_cast<long long>(ns));
    }
    ph.record(res, "phase_auto");
    ndc_all += Index::get_dist_call_counter();
    res.integer("efN_used", efN);
    res.num("lambda_l_used", lambda);

    // ---- phase 1: neighbour expansion (N_k of every source node)
    ph.reset();
    std::vector<tableint> nk(cm ? 0 : nS * k, NONE);
    std::vector<float> nkd(cm ? 0 : nS * k, 0.f);
    std::vector<uint8_t> nkc(cm ? 0 : nS, 0);
    if (!cm) {
#pragma omp parallel
        {
            std::vector<Pair> r;
#pragma omp for schedule(dynamic, 256)
            for (int64_t v = 0; v < static_cast<int64_t>(nS); ++v) {
                if (s_dead[v]) continue;
                const tableint vv = static_cast<tableint>(v);
                if (P.skip_expansion) {
                    linklistsizeint* ll = S->get_linklist0(vv);
                    size_t sz = S->getListCount(ll);
                    tableint* data = reinterpret_cast<tableint*>(ll + 1);
                    float* dd = S->get_dist0(vv);
                    r.clear();
                    for (size_t j = 0; j < sz; ++j)
                        if (!s_dead[data[j]]) r.emplace_back(dd[j], data[j]);
                    std::sort(r.begin(), r.end());
                } else {
                    uint64_t ndc = 0;
                    beam_search(S, S->getDataByInternalId(vv), {vv}, static_cast<size_t>(P.k_plus), 0, r, ndc, vv, P.drnsm);
                }
                int cnt = 0;
                for (size_t j = 0; j < r.size() && cnt < k; ++j) {
                    nk[v * k + cnt] = r[j].second;
                    nkd[v * k + cnt] = std::sqrt(r[j].first);
                    ++cnt;
                }
                nkc[v] = static_cast<uint8_t>(cnt);
            }
        }
    }
    ph.record(res, "phase_expansion");
    ndc_all += Index::get_dist_call_counter();

    // ---- phase 2: reverse lists and lazy greedy pivot selection
    ph.reset();
    std::vector<tableint> pivots;
    std::vector<int64_t> foff;     // follower offsets per pivot
    std::vector<tableint> fol;     // followers
    std::vector<float> fold;       // L2 distance pivot-follower
    std::vector<double> rcount;    // |R_k(x)|
    if (cm) {
        for (size_t i = 0; i < nS; ++i)
            if (!s_dead[i]) pivots.push_back(static_cast<tableint>(i));
        foff.assign(pivots.size() + 1, 0);
    } else {
        std::vector<int64_t> roff(nS + 1, 0);
        for (size_t y = 0; y < nS; ++y)
            for (int j = 0; j < nkc[y]; ++j) roff[nk[y * k + j] + 1]++;
        for (size_t x = 0; x < nS; ++x) roff[x + 1] += roff[x];
        std::vector<tableint> rl(roff[nS]);
        std::vector<int64_t> fill(roff.begin(), roff.end() - 1);
        for (size_t y = 0; y < nS; ++y)
            for (int j = 0; j < nkc[y]; ++j) rl[fill[nk[y * k + j]]++] = static_cast<tableint>(y);
        rcount.resize(nS);
        std::vector<char> covered(nS, 0);
        std::priority_queue<std::pair<int64_t, tableint>> heap;
        for (size_t x = 0; x < nS; ++x) {
            if (s_dead[x]) {
                covered[x] = 1;
                continue;
            }
            rcount[x] = static_cast<double>(roff[x + 1] - roff[x]);
            heap.emplace(roff[x + 1] - roff[x], static_cast<tableint>(x));
        }
        foff.push_back(0);
        while (!heap.empty()) {
            auto [g, x] = heap.top();
            heap.pop();
            if (covered[x]) continue;
            int64_t cur = 0;
            for (int64_t t = roff[x]; t < roff[x + 1]; ++t) cur += !covered[rl[t]];
            if (cur < g) {
                heap.emplace(cur, x);
                continue;
            }
            pivots.push_back(x);
            covered[x] = 1;
            for (int64_t t = roff[x]; t < roff[x + 1]; ++t) {
                tableint y = rl[t];
                if (covered[y]) continue;
                covered[y] = 1;
                fol.push_back(y);
                float d = 0.f;
                for (int j = 0; j < nkc[y]; ++j)
                    if (nk[y * k + j] == x) d = nkd[y * k + j];
                fold.push_back(d);
            }
            foff.push_back(static_cast<int64_t>(fol.size()));
        }
    }
    ph.record(res, "phase_pivot_selection");
    ndc_all += Index::get_dist_call_counter();
    const size_t live_src = nS - s_dead_n;
    res.integer("num_pivots", static_cast<long long>(pivots.size()));
    res.integer("num_followers", static_cast<long long>(fol.size()));
    res.num("pivot_ratio", live_src ? static_cast<double>(pivots.size()) / live_src : 0.0);
    {
        std::vector<double> fpp(pivots.size());
        for (size_t i = 0; i < pivots.size(); ++i) fpp[i] = static_cast<double>(foff[i + 1] - foff[i]);
        res.raw("followers_per_pivot", quantiles_json(fpp));
        res.raw("reverse_count", quantiles_json(rcount));
        std::vector<double> fd(fold.begin(), fold.end());
        res.raw("follower_distance", quantiles_json(fd));
    }

    // ---- ef_L rule
    double dq = 0.0, dmax = 0.0;
    if (!fold.empty()) {
        std::vector<float> fs(fold);
        size_t qi = std::min(fs.size() - 1, static_cast<size_t>(P.efl_q * (fs.size() - 1)));
        std::nth_element(fs.begin(), fs.begin() + qi, fs.end());
        dq = fs[qi];
        dmax = *std::max_element(fold.begin(), fold.end());
    }
    // Default anchor: the grid-tuned efL is read as the paper's rule ef_L = lambda * max d(p, y), so
    // lambda = efL / max d. Then "global" gives efL * Q_q / max and "perfollower" efL * d / max.
    if (lambda <= 0.0) lambda = dmax > 0 ? efL / dmax : 0.0;
    res.num("follower_distance_max", dmax);
    int efl_global = efL;
    if (P.efl_rule == "global") efl_global = std::max(P.ef_min, std::min(P.ef_max, static_cast<int>(std::ceil(lambda * dq))));
    auto efl_for = [&](float d) {
        if (P.efl_rule == "perfollower") {
            int e = static_cast<int>(std::ceil(lambda * d));
            return std::max(ef_min, std::min(P.ef_max, e));
        }
        return P.efl_rule == "global" ? efl_global : efL;
    };
    res.num("follower_distance_q", dq);
    res.num("lambda_l_final", lambda);
    res.integer("efl_global", efl_global);

    // ---- sampled nodes for exact checks (after timing)
    std::vector<char> in_sample(nS, 0);
    std::vector<tableint> samp_f, samp_p;
    if (P.gt_sample > 0) {
        std::vector<tableint> a(fol), b(pivots);
        std::shuffle(a.begin(), a.end(), rng);
        std::shuffle(b.begin(), b.end(), rng);
        a.resize(std::min<size_t>(a.size(), P.gt_sample));
        b.resize(std::min<size_t>(b.size(), P.gt_sample));
        samp_f = a;
        samp_p = b;
        for (tableint y : a) in_sample[y] = 1;
        for (tableint p : b) in_sample[p] = 1;
    }
    std::vector<std::vector<tableint>> sample_res(nS);  // only for sampled nodes (top 10)

    // target centroid (instrumentation, uncounted)
    const size_t dim = *static_cast<size_t*>(T->real_param_);
    std::vector<float> centroid(dim, 0.f);
    double mean_cd = 1.0;
    {
        std::vector<double> acc(dim, 0.0);
        for (size_t t = 0; t < nT; ++t) {
            const float* x = reinterpret_cast<const float*>(T->getDataByInternalId(static_cast<tableint>(t)));
            for (size_t j = 0; j < dim; ++j) acc[j] += x[j];
        }
        for (size_t j = 0; j < dim; ++j) centroid[j] = static_cast<float>(acc[j] / std::max<size_t>(1, nT));
        double s = 0;
        size_t step = std::max<size_t>(1, nT / 20000), cnt = 0;
        for (size_t t = 0; t < nT; t += step, ++cnt) s += std::sqrt(raw_dist(T, centroid.data(), T->getDataByInternalId(static_cast<tableint>(t))));
        mean_cd = std::max(1e-9, s / std::max<size_t>(1, cnt));
    }

    // ---- phase 3: merge over pivots (parallel)
    ph.reset();
    const int nthreads = omp_get_max_threads();
    std::vector<std::vector<Rec>> recs(nthreads);
    const bool want_log = !P.log_searches.empty();
    std::vector<float> s_best(nS, -1.f);
    std::vector<uint16_t> s_cand(nS, 0), s_kept(nS, 0);
    std::atomic<uint64_t> ndc_pivot{0}, ndc_follow{0}, ndc_rep_src{0};
    const bool skip_dead_results = P.drnsm;  // DRNSM: deleted nodes never become edge targets
    const bool route = !P.drnsm || P.route_deleted;  // DRNSM with --route-deleted 0: searches skip deleted nodes
    const bool dib = P.drnsm && P.dead_in_beam;       // DRNSM with --route-deleted 2: bounded routing
    auto budget = [&](int ef) -> size_t {             // DRNSM with --route-deleted 3: dead-expansion budget
        return P.drnsm && P.dead_budget_factor > 0 ? static_cast<size_t>(P.dead_budget_factor * ef) + 1 : 0;
    };
#pragma omp parallel
    {
        const int tid = omp_get_thread_num();
        std::vector<Pair> Wp, Wy, extra;
        std::vector<tableint> eps;
#pragma omp for schedule(dynamic, 4)
        for (int64_t pi = 0; pi < static_cast<int64_t>(pivots.size()); ++pi) {
            const tableint p = pivots[pi];
            const void* xp = S->getDataByInternalId(p);
            uint64_t ndc = 0;
            tableint land = greedy_descent(T, xp, T->maxlevel_, 0, T->enterpoint_node_, ndc, route);
            beam_search(T, xp, {land}, static_cast<size_t>(efN), 0, Wp, ndc, NONE, skip_dead_results, route, dib, budget(efN));
            ndc_pivot.fetch_add(ndc, std::memory_order_relaxed);
            extra.clear();
            if (P.drnsm) {
                uint64_t n2 = 0;
                two_hop_candidates(S, p, 0, static_cast<tableint>(nT), extra, n2);
                ndc_rep_src.fetch_add(n2, std::memory_order_relaxed);
            }
            int kept = update_graph(c, p + static_cast<tableint>(nT), 0, Wp, P.drnsm ? &extra : nullptr);
            s_best[p] = Wp.empty() ? -1.f : std::sqrt(Wp[0].first);
            s_cand[p] = static_cast<uint16_t>(Wp.size());
            s_kept[p] = static_cast<uint16_t>(kept);
            for (const Pair& w : Wp) __atomic_store_n(&c.seen_by[w.second], p + static_cast<tableint>(nT), __ATOMIC_RELAXED);
            if (in_sample[p])
                for (size_t j = 0; j < Wp.size() && j < 10; ++j) sample_res[p].push_back(Wp[j].second);
            if (want_log) {
                float g = std::sqrt(raw_dist(T, xp, centroid.data())) / static_cast<float>(mean_cd);
                recs[tid].push_back({0, p, p, 0.f, static_cast<uint16_t>(efN), static_cast<uint32_t>(ndc), s_best[p], g,
                                     static_cast<uint16_t>(Wp.size()), static_cast<uint16_t>(kept)});
            }
            for (int64_t t = foff[pi]; t < foff[pi + 1]; ++t) {
                const tableint y = fol[t];
                const void* xy = S->getDataByInternalId(y);
                const int ef = efl_for(fold[t]);
                const int ek = P.entry_k > 0 ? P.entry_k : ef;
                eps.clear();
                for (int j = 0; j < ek && j < static_cast<int>(Wp.size()); ++j) eps.push_back(Wp[j].second);
                if (eps.empty()) eps.push_back(land);
                uint64_t n2 = 0;
                beam_search(T, xy, eps, static_cast<size_t>(ef), 0, Wy, n2, NONE, skip_dead_results, route, dib, budget(ef));
                ndc_follow.fetch_add(n2, std::memory_order_relaxed);
                extra.clear();
                if (P.drnsm) {
                    uint64_t n3 = 0;
                    two_hop_candidates(S, y, 0, static_cast<tableint>(nT), extra, n3);
                    ndc_rep_src.fetch_add(n3, std::memory_order_relaxed);
                }
                int k2 = update_graph(c, y + static_cast<tableint>(nT), 0, Wy, P.drnsm ? &extra : nullptr);
                s_best[y] = Wy.empty() ? -1.f : std::sqrt(Wy[0].first);
                s_cand[y] = static_cast<uint16_t>(Wy.size());
                s_kept[y] = static_cast<uint16_t>(k2);
                for (const Pair& w : Wy) __atomic_store_n(&c.seen_by[w.second], y + static_cast<tableint>(nT), __ATOMIC_RELAXED);
                if (in_sample[y])
                    for (size_t j = 0; j < Wy.size() && j < 10; ++j) sample_res[y].push_back(Wy[j].second);
                if (want_log) {
                    float g = Wp.empty() ? -1.f : std::sqrt(raw_dist(T, xy, T->getDataByInternalId(Wp[0].second)));
                    recs[tid].push_back({1, y, p, fold[t], static_cast<uint16_t>(ef), static_cast<uint32_t>(n2), s_best[y], g,
                                         static_cast<uint16_t>(Wy.size()), static_cast<uint16_t>(k2)});
                }
            }
        }
    }
    ph.record(res, "phase_merge");
    ndc_all += Index::get_dist_call_counter();
    res.integer("ndc_pivot_searches", static_cast<long long>(ndc_pivot.load()));
    res.integer("ndc_follower_slides", static_cast<long long>(ndc_follow.load()));
    res.integer("ndc_source_two_hop", static_cast<long long>(ndc_rep_src.load()));

    // ---- upper layers
    ph.reset();
    std::atomic<uint64_t> ndc_up{0};
    {
        std::vector<tableint> up;
        for (size_t i = 0; i < nS; ++i)
            if (S->element_levels_[i] >= 1 && !s_dead[i]) up.push_back(static_cast<tableint>(i));
#pragma omp parallel
        {
            std::vector<Pair> W, extra;
#pragma omp for schedule(dynamic, 16)
            for (int64_t i = 0; i < static_cast<int64_t>(up.size()); ++i) {
                const tableint s = up[i];
                const void* xs = S->getDataByInternalId(s);
                const int L = std::min(S->element_levels_[s], T->maxlevel_);
                if (L < 1) continue;
                uint64_t ndc = 0;
                tableint cur = greedy_descent(T, xs, T->maxlevel_, L, T->enterpoint_node_, ndc, route);
                for (int l = L; l >= 1; --l) {
                    beam_search(T, xs, {cur}, static_cast<size_t>(P.ef_upper), l, W, ndc, NONE, skip_dead_results, route, dib, budget(P.ef_upper));
                    extra.clear();
                    if (P.drnsm) two_hop_candidates(S, s, l, static_cast<tableint>(nT), extra, ndc);
                    update_graph(c, s + static_cast<tableint>(nT), l, W, P.drnsm ? &extra : nullptr);
                    if (!W.empty()) cur = W[0].second;
                }
                ndc_up.fetch_add(ndc, std::memory_order_relaxed);
            }
        }
    }
    ph.record(res, "phase_upper");
    ndc_all += Index::get_dist_call_counter();

    // ---- DRNSM: target nodes with dead neighbours get two-hop repair; dead source
    //      nodes are cut out of the merged graph lists (not reachable through new edges).
    ph.reset();
    uint64_t repaired_dead = 0;
    if (P.drnsm) {
        std::atomic<uint64_t> rep{0};
        for (int level = 0; level <= T->maxlevel_; ++level) {
#pragma omp parallel
            {
                std::vector<Pair> extra, none;
#pragma omp for schedule(dynamic, 256)
                for (int64_t t = 0; t < static_cast<int64_t>(nT); ++t) {
                    const tableint tt = static_cast<tableint>(t);
                    if (T->element_levels_[t] < level || T->isMarkedDeleted(tt)) continue;
                    // does t have a dead neighbour in the merged graph?
                    linklistsizeint* ll = c.G->get_linklist_at_level(tt, level);
                    size_t sz = c.G->getListCount(ll);
                    tableint* data = reinterpret_cast<tableint*>(ll + 1);
                    bool has_dead = false;
                    for (size_t j = 0; j < sz && !has_dead; ++j) has_dead = c.G->isMarkedDeleted(data[j]);
                    if (!has_dead) continue;
                    extra.clear();
                    uint64_t ndc = 0;
                    two_hop_candidates(c.G, tt, level, 0, extra, ndc);  // read from merged lists
                    update_graph(c, tt, level, none, &extra);
                    rep.fetch_add(1, std::memory_order_relaxed);
                }
            }
        }
        repaired_dead = rep.load();
        fix_entry_point(c.G);
    }
    ph.record(res, "phase_dead_repair");
    ndc_all += Index::get_dist_call_counter();
    res.integer("target_nodes_dead_repaired", static_cast<long long>(repaired_dead));

    // ---- target-side repair (rnsm-pa switch)
    ph.reset();
    uint64_t repaired = 0;
    const double small_share = static_cast<double>(nS) / static_cast<double>(nS + nT);
    if (P.target_repair && small_share >= P.repair_min_small_share) {
        std::vector<tableint> todo;
        for (size_t t = 0; t < nT; ++t) {
            if (c.seen_by[t] == NONE || (P.drnsm && T->isMarkedDeleted(static_cast<tableint>(t)))) continue;
            linklistsizeint* ll = c.G->get_linklist0(static_cast<tableint>(t));
            size_t sz = c.G->getListCount(ll);
            tableint* data = reinterpret_cast<tableint*>(ll + 1);
            bool cross = false;
            for (size_t j = 0; j < sz && !cross; ++j) cross = data[j] >= nT;
            if (!cross) todo.push_back(static_cast<tableint>(t));
        }
#pragma omp parallel
        {
            std::vector<Pair> W, cross;
#pragma omp for schedule(dynamic, 16)
            for (int64_t i = 0; i < static_cast<int64_t>(todo.size()); ++i) {
                const tableint t = todo[i];
                const tableint ep = c.seen_by[t] - static_cast<tableint>(nT);
                uint64_t ndc = 0;
                beam_search(S, T->getDataByInternalId(t), {ep}, static_cast<size_t>(P.ef_repair), 0, W, ndc, NONE, skip_dead_results, route, dib, budget(P.ef_repair));
                cross.clear();
                for (const Pair& w : W) cross.emplace_back(w.first, w.second + static_cast<tableint>(nT));
                update_graph(c, t, 0, cross);  // reverse edges go into the source nodes
            }
        }
        repaired = todo.size();
    }
    ph.record(res, "phase_target_repair");
    ndc_all += Index::get_dist_call_counter();
    res.integer("target_nodes_repaired", static_cast<long long>(repaired));

    // ---- totals (merge cost = everything above)
    res.num("merge_seconds", PhaseClock::now() - total.w0);
    res.num("merge_cpu_seconds", vim::cpu_seconds() - total_cpu0);
    res.integer("distance_calls_merge", static_cast<long long>(ndc_all));

    // ---- instrumentation (not timed)
    {
        // reverse edges received per target node, zero-cross target nodes
        std::vector<double> rr(c.rev_recv.begin(), c.rev_recv.end());
        res.raw("reverse_edges_received", quantiles_json(rr));
        size_t zero_t = 0, zero_s = 0;
        for (size_t t = 0; t < nT; ++t) {
            linklistsizeint* ll = c.G->get_linklist0(static_cast<tableint>(t));
            size_t sz = c.G->getListCount(ll);
            tableint* data = reinterpret_cast<tableint*>(ll + 1);
            bool cross = false;
            for (size_t j = 0; j < sz && !cross; ++j) cross = data[j] >= nT;
            zero_t += !cross;
        }
        for (size_t s = 0; s < nS; ++s) {
            linklistsizeint* ll = c.G->get_linklist0(static_cast<tableint>(s + nT));
            size_t sz = c.G->getListCount(ll);
            tableint* data = reinterpret_cast<tableint*>(ll + 1);
            bool cross = false;
            for (size_t j = 0; j < sz && !cross; ++j) cross = data[j] < nT;
            zero_s += !cross;
        }
        res.num("target_zero_cross_share", static_cast<double>(zero_t) / std::max<size_t>(1, nT));
        res.num("source_zero_cross_share", static_cast<double>(zero_s) / std::max<size_t>(1, nS));
        res.integer("target_list_overflows", static_cast<long long>(c.overflow.load()));
        res.integer("reverse_edges_attempted", static_cast<long long>(c.rev_total.load()));
        // pruning survival, overall and per decile of distance to the target (best result)
        std::vector<std::pair<float, int>> byd;
        uint64_t sc = 0, sk = 0;
        for (size_t s = 0; s < nS; ++s) {
            if (s_best[s] < 0) continue;
            sc += s_cand[s];
            sk += s_kept[s];
            byd.emplace_back(s_best[s], static_cast<int>(s));
        }
        res.num("cross_candidates_mean", byd.empty() ? 0.0 : static_cast<double>(sc) / byd.size());
        res.num("cross_kept_mean", byd.empty() ? 0.0 : static_cast<double>(sk) / byd.size());
        res.num("cross_survival_share", sc ? static_cast<double>(sk) / sc : 0.0);
        std::sort(byd.begin(), byd.end());
        std::ostringstream dec;
        dec << "[";
        for (int d = 0; d < 10 && !byd.empty(); ++d) {
            size_t a = byd.size() * d / 10, b = byd.size() * (d + 1) / 10;
            uint64_t c1 = 0, k1 = 0;
            for (size_t i = a; i < b; ++i) {
                c1 += s_cand[byd[i].second];
                k1 += s_kept[byd[i].second];
            }
            dec << (d ? ", " : "") << "{\"decile\": " << d << ", \"dist_hi\": " << byd[std::max(a, b - 1)].first
                << ", \"survival\": " << (c1 ? static_cast<double>(k1) / c1 : 0.0)
                << ", \"kept_mean\": " << (b > a ? static_cast<double>(k1) / (b - a) : 0.0) << "}";
        }
        dec << "]";
        res.raw("cross_survival_by_distance_decile", dec.str());
        // median k-NN distance inside the source (from expansion), sparse vs compact shards
        if (!cm) {
            std::vector<double> kd;
            for (size_t s = 0; s < nS; s += std::max<size_t>(1, nS / 50000))
                if (nkc[s]) kd.push_back(nkd[s * k + nkc[s] - 1]);
            res.raw("source_knn_distance", quantiles_json(kd));
        }
    }
    // exact checks on samples
    if (P.gt_sample > 0 && (!samp_f.empty() || !samp_p.empty())) {
        PhaseClock gtc;
        std::vector<const void*> qs;
        std::vector<tableint> who;
        for (tableint y : samp_f) {
            qs.push_back(S->getDataByInternalId(y));
            who.push_back(y);
        }
        for (tableint p : samp_p) {
            qs.push_back(S->getDataByInternalId(p));
            who.push_back(p);
        }
        std::vector<tableint> eid;
        std::vector<float> ed;
        exact_target_topk(T, qs, 10, eid, ed, P.drnsm);
        std::ofstream out(P.log_searches.empty() ? std::string("/dev/null") : P.log_searches + ".samples.csv");
        out << "kind,node,recall10,nn_dist,best_dist,best_over_nn\n";
        std::vector<double> rec_f, rec_p, ratio_p, ratio_f;
        for (size_t i = 0; i < qs.size(); ++i) {
            const bool isf = i < samp_f.size();
            std::unordered_set<tableint> ex(eid.begin() + i * 10, eid.begin() + i * 10 + 10);
            int hit = 0;
            for (tableint r : sample_res[who[i]]) hit += ex.count(r);
            double rc = hit / 10.0;
            double nn = std::sqrt(ed[i * 10]);
            double best = s_best[who[i]];
            double ratio = nn > 0 ? best / nn : 1.0;
            (isf ? rec_f : rec_p).push_back(rc);
            (isf ? ratio_f : ratio_p).push_back(ratio);
            out << (isf ? "follower" : "pivot") << "," << who[i] << "," << rc << "," << nn << "," << best << "," << ratio << "\n";
        }
        res.raw("sample_follower_recall10", quantiles_json(rec_f));
        res.raw("sample_pivot_recall10", quantiles_json(rec_p));
        res.raw("sample_follower_best_over_nn", quantiles_json(ratio_f));
        res.raw("sample_pivot_best_over_nn", quantiles_json(ratio_p));
        res.num("sample_check_seconds", PhaseClock::now() - gtc.w0);
    }
    if (want_log) {
        std::ofstream out(P.log_searches);
        out << "kind,node,pivot,d_py,ef,ndc,best,g,cross_cand,cross_kept\n";
        for (auto& v : recs)
            for (const Rec& r : v)
                out << int(r.kind) << "," << r.node << "," << r.pivot << "," << r.d_py << "," << r.ef << "," << r.ndc << ","
                    << r.best << "," << r.g << "," << r.cross_cand << "," << r.cross_kept << "\n";
    }
    return c.G;
}

void apply_deletions(Index* idx, const std::unordered_set<int64_t>& del) {
    if (del.empty()) return;
    const size_t n = idx->cur_element_count;
    for (size_t i = 0; i < n; ++i) {
        int64_t lab = static_cast<int64_t>(idx->getExternalLabel(static_cast<tableint>(i)));
        // already-deleted nodes (loaded from a saved index, repeated merges) keep their mark
        if (del.count(lab) && !idx->isMarkedDeleted(static_cast<tableint>(i))) idx->markDeletedInternal(static_cast<tableint>(i));
    }
}

}  // namespace

int main(int argc, char** argv) {
    try {
        vim::Args a(argc, argv);
        Params P;
        P.mode = a.str("mode");
        const std::string out_dir = a.str("out");
        const int M = static_cast<int>(a.integer("M", 16));
        const int efc = static_cast<int>(a.integer("efc", 200));
        const int k = static_cast<int>(a.integer("k", 10));
        P.seed = static_cast<uint64_t>(a.integer("seed", 100));
        const int threads = static_cast<int>(a.integer("threads", omp_get_max_threads()));
        const int repeats = static_cast<int>(a.integer("search-repeats", 3));
        const int warmup = static_cast<int>(a.integer("search-warmup", 1000));
        const bool export_graph = a.integer("export-graph", 0) != 0;
        P.k_plus = static_cast<int>(a.integer("kplus", 20));
        P.k_rev = static_cast<int>(a.integer("krev", 5));
        P.efN = static_cast<int>(a.integer("efN", 128));
        P.efL = static_cast<int>(a.integer("efL", 16));
        P.ef_upper = static_cast<int>(a.integer("ef-upper", 32));
        P.entry_k = static_cast<int>(a.integer("entry-k", 0));
        P.efl_rule = a.str("efl-rule", "fixed");
        P.efl_q = a.real("efl-q", 0.99);
        P.lambda_l = a.real("lambda-l", 0.0);
        P.ef_min = static_cast<int>(a.integer("ef-min", 4));
        P.ef_max = static_cast<int>(a.integer("ef-max", 400));
        P.target_repair = a.integer("target-repair", 0) != 0;
        P.repair_min_small_share = a.real("repair-min-small-share", 0.0);
        P.ef_repair = static_cast<int>(a.integer("ef-repair", 32));
        P.skip_expansion = a.integer("skip-expansion", 0) != 0;
        P.auto_params = a.integer("auto-params", 0) != 0;
        P.gt_sample = static_cast<int>(a.integer("gt-sample", 0));
        P.log_searches = a.str("log-searches", "");
        const std::string pre = a.str("pre", "none");
        const std::string del_mode = a.str("del-mode", "tomb");
        P.drnsm = del_mode == "drnsm";
        const long long route_mode = a.integer("route-deleted", 1);  // 0 none, 1 full, 2 beam-fill, 3 budget
        P.route_deleted = route_mode != 0;
        P.dead_in_beam = route_mode == 2;
        P.dead_budget_factor = route_mode == 3 ? a.real("dead-budget", 8.0) : 0.0;
        omp_set_num_threads(threads);

        vim::Json res;
        res.str("driver", "vim_rnsm");
        res.str("mode", P.mode);
        res.str("metric", "l2");
        res.integer("M", M);
        res.integer("ef_construction", efc);
        res.integer("k", k);
        res.integer("build_threads", threads);
        res.integer("search_threads", 1);
        res.integer("search_repeats", repeats);
        res.integer("seed", static_cast<long long>(P.seed));

        Index* index = nullptr;
        std::unique_ptr<hnswlib::L2Space> space;

        if (P.mode == "build-shard" || P.mode == "rebuild") {
            auto x = vim::read_fbin(a.str("base"));
            auto ids = load_ids_or_identity(a, "ids", x.n);
            space = std::make_unique<hnswlib::L2Space>(static_cast<size_t>(x.d));
            res.integer("num_vectors", x.n);
            PhaseClock pc;
            index = build_index(space.get(), x, ids, M, efc, P.seed);
            pc.record(res, "build");
            res.num("full_build_seconds", PhaseClock::now() - pc.w0);
            res.integer("distance_calls_build", static_cast<long long>(Index::get_dist_call_counter()));
            if (a.has("save")) index->saveIndex(a.str("save"));
            if (P.mode == "build-shard") {
                res.raw("nodes_per_level", vim::level_sizes_json(index));
                res.save(vim::join_path(out_dir, "result.json"));
                std::cout << "vim_rnsm build-shard OK" << std::endl;
                delete index;
                return 0;
            }
        } else if (P.mode == "hnsw-merger" || P.mode == "cm" || P.mode == "rnsm" || P.mode == "rnsm-pa") {
            const int dim = static_cast<int>(a.integer("dim"));
            space = std::make_unique<hnswlib::L2Space>(static_cast<size_t>(dim));
            Index* i0 = new Index(space.get(), a.str("shard0"));
            Index* i1 = new Index(space.get(), a.str("shard1"));
            res.integer("shard0_size", static_cast<long long>(i0->cur_element_count));
            res.integer("shard1_size", static_cast<long long>(i1->cur_element_count));
            // deletions (tombstones) and per-shard preprocessing
            if (a.has("deleted")) {
                auto dv = vim::read_i64bin(a.str("deleted"));
                std::unordered_set<int64_t> del(dv.begin(), dv.end());
                apply_deletions(i0, del);
                apply_deletions(i1, del);
                res.integer("num_deleted", static_cast<long long>(i0->num_deleted_ + i1->num_deleted_));
                res.str("del_mode", del_mode);
                res.integer("route_deleted", route_mode);
                res.num("dead_budget", P.dead_budget_factor);
                res.str("pre", pre);
                PhaseClock pc;
                uint64_t ndc_pre = 0;
                if (pre == "lucene" || pre == "consolidate") {
                    preprocess_shard(i0, pre, efc, ndc_pre);
                    preprocess_shard(i1, pre, efc, ndc_pre);
                    fix_entry_point(i0);
                    fix_entry_point(i1);
                } else if (P.drnsm && !P.route_deleted) {
                    // no routing through dead nodes: merge searches must start at a live entry.
                    // Without this a dead target entry whose neighbours are dead yields empty searches.
                    fix_entry_point(i0);
                    fix_entry_point(i1);
                }
                pc.record(res, "phase_pre");
                res.num("pre_seconds", PhaseClock::now() - pc.w0);
            }
            // source = smaller shard (ties: shard0); target = larger
            Index* S = i0;
            Index* T = i1;
            if (i0->cur_element_count > i1->cur_element_count) std::swap(S, T);
            res.str("source_shard", S == i0 ? "shard0" : "shard1");
            if (P.mode == "hnsw-merger") {
                const int lambda = static_cast<int>(a.integer("lambda", 4));
                const float alpha = static_cast<float>(a.real("alpha", 1.05));
                res.integer("lambda", lambda);
                res.num("alpha", alpha);
                double c0 = vim::cpu_seconds();
                Index::reset_dist_call_counter();
                vim::Stopwatch sw;
                index = hnswlib::HNSWMerger<float>(S, T, space.get(), lambda, alpha);
                res.num("merge_seconds", sw.seconds());
                res.num("merge_cpu_seconds", vim::cpu_seconds() - c0);
                res.integer("distance_calls_merge", static_cast<long long>(Index::get_dist_call_counter()));
                // HNSWMerger copies the delete flags but leaves num_deleted_ = 0: recount so
                // that searchKnn filters tombstones.
                size_t nd = 0;
                for (size_t i = 0; i < index->cur_element_count; ++i) nd += index->isMarkedDeleted(static_cast<tableint>(i));
                index->num_deleted_ = nd;
            } else {
                res.integer("kplus", P.k_plus);
                res.integer("krev", P.k_rev);
                res.integer("efN", P.efN);
                res.integer("efL", P.efL);
                res.integer("ef_upper", P.ef_upper);
                res.integer("entry_k", P.entry_k);
                res.str("efl_rule", P.efl_rule);
                res.num("efl_q", P.efl_q);
                res.integer("ef_min", P.ef_min);
                res.integer("ef_max", P.ef_max);
                res.integer("target_repair", P.target_repair);
                res.num("repair_min_small_share", P.repair_min_small_share);
                res.integer("skip_expansion", P.skip_expansion);
                res.integer("auto_params", P.auto_params);
                index = merge_rnsm(space.get(), T, S, P, res);
            }
            res.num("peak_rss_mib_after_merge", vim::peak_rss_mib());
            delete i0;
            delete i1;
        } else {
            throw std::invalid_argument("unknown --mode " + P.mode);
        }

        if (a.has("save-merged")) index->saveIndex(a.str("save-merged"));

        // ---------------------------------------------------------- search
        if (a.has("queries")) {
            auto queries = vim::read_fbin(a.str("queries"));
            const std::vector<int> efs = a.int_list("efs");
            res.integer("num_queries", queries.n);
            std::ostringstream sj_all;
            sj_all << "[";
            std::vector<int64_t> scratch(static_cast<size_t>(k));
            for (size_t e = 0; e < efs.size(); ++e) {
                const int ef = efs[e];
                index->setEf(static_cast<size_t>(ef));
                auto search_fn = [&](int64_t qi, int64_t* dst) {
                    auto r = index->searchKnn(static_cast<const void*>(queries.row(qi)), static_cast<size_t>(k));
                    int j = static_cast<int>(r.size()) - 1;
                    for (int t = static_cast<int>(r.size()); t < k; ++t) dst[t] = -1;
                    while (!r.empty()) {
                        dst[j--] = static_cast<int64_t>(r.top().second);
                        r.pop();
                    }
                };
                const int64_t nw = std::min<int64_t>(warmup, queries.n);
                for (int64_t i = 0; i < nw; ++i) search_fn(i, scratch.data());
                std::vector<int64_t> ids(static_cast<size_t>(queries.n * k), -1);
                std::vector<double> elapsed;
                uint64_t ndc_pass = 0;
                for (int r = 0; r < repeats; ++r) {
                    const uint64_t c0 = Index::get_thread_dist_call_counter();
                    vim::Stopwatch sw;
                    for (int64_t i = 0; i < queries.n; ++i) search_fn(i, r == 0 ? ids.data() + i * k : scratch.data());
                    elapsed.push_back(sw.seconds());
                    if (r == 0) ndc_pass = Index::get_thread_dist_call_counter() - c0;
                }
                vim::write_i64mat(vim::join_path(out_dir, "search_ef" + std::to_string(ef) + ".i64mat"), ids, queries.n, k);
                vim::Json sj;
                sj.integer("ef", ef);
                sj.nums("elapsed_seconds", elapsed);
                sj.num("ndc_per_query", static_cast<double>(ndc_pass) / static_cast<double>(queries.n));
                sj_all << (e ? ", " : "") << sj.dump(6);
            }
            sj_all << "]";
            res.raw("search", sj_all.str());
        }

        res.raw("nodes_per_level", vim::level_sizes_json(index));
        res.integer("entry_point_original_id", static_cast<long long>(index->getExternalLabel(index->enterpoint_node_)));
        res.integer("max_level", index->maxlevel_);
        if (export_graph) {
            vim::export_graph_csr(index, vim::join_path(out_dir, "graph_level0.csr"));
            res.str("graph_file", "graph_level0.csr");
        }
        res.num("peak_rss_mib", vim::peak_rss_mib());
        res.save(vim::join_path(out_dir, "result.json"));
        delete index;
        std::cout << "vim_rnsm " << P.mode << " OK -> " << out_dir << std::endl;
        return 0;
    } catch (const std::exception& ex) {
        std::cerr << "vim_rnsm error: " << ex.what() << std::endl;
        return 2;
    }
}
