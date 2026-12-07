// Helpers shared by drivers that use the hnswlib timing copy (vim_rnsm).
// Graph export and layer sizes are the same as in hnswmerger_driver.cpp.
#pragma once

#include <sys/resource.h>

#include "common/vim_common.h"

namespace vim {

inline double cpu_seconds() {
    struct rusage ru {};
    getrusage(RUSAGE_SELF, &ru);
    return ru.ru_utime.tv_sec + ru.ru_utime.tv_usec * 1e-6 + ru.ru_stime.tv_sec + ru.ru_stime.tv_usec * 1e-6;
}

template <typename Index>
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

// Level-0 CSR plus all upper-layer edges, in original (label) id space.
// Deleted nodes are exported like live ones; the harness knows the deleted ids.
template <typename Index>
void export_graph_csr(const Index* idx, const std::string& path) {
    using tableint = unsigned int;
    const int64_t n = static_cast<int64_t>(idx->cur_element_count);
    std::vector<int32_t> node_ids(n);
    std::vector<int64_t> offsets(n + 1, 0);
    for (int64_t u = 0; u < n; ++u) {
        node_ids[u] = static_cast<int32_t>(idx->getExternalLabel(static_cast<tableint>(u)));
        auto* ll = idx->get_linklist0(static_cast<tableint>(u));
        offsets[u + 1] = offsets[u] + idx->getListCount(ll);
    }
    std::vector<int32_t> nbrs(static_cast<size_t>(offsets[n]));
    for (int64_t u = 0; u < n; ++u) {
        auto* ll = idx->get_linklist0(static_cast<tableint>(u));
        const size_t cnt = idx->getListCount(ll);
        const auto* data = reinterpret_cast<const tableint*>(ll + 1);
        for (size_t j = 0; j < cnt; ++j) {
            if (static_cast<int64_t>(data[j]) >= n) throw std::runtime_error("Neighbor ID out of range in export");
            nbrs[offsets[u] + j] = static_cast<int32_t>(idx->getExternalLabel(data[j]));
        }
    }
    std::vector<int32_t> usrc, udst, ulayer, levels(n);
    for (int64_t u = 0; u < n; ++u) {
        const int lv = idx->element_levels_[u];
        levels[u] = lv;
        for (int l = 1; l <= lv; ++l) {
            auto* ll = idx->get_linklist(static_cast<tableint>(u), l);
            const size_t cnt = idx->getListCount(ll);
            const auto* data = reinterpret_cast<const tableint*>(ll + 1);
            for (size_t j = 0; j < cnt; ++j) {
                if (static_cast<int64_t>(data[j]) >= n) continue;
                usrc.push_back(node_ids[u]);
                udst.push_back(static_cast<int32_t>(idx->getExternalLabel(data[j])));
                ulayer.push_back(l);
            }
        }
    }
    const int64_t entry = static_cast<int64_t>(idx->getExternalLabel(idx->enterpoint_node_));
    write_graph_csr(path, node_ids, offsets, nbrs, entry, usrc, udst);
    // Companion file <path>.layers: int64 n, int32 node_original_ids[n], int32 level[n],
    // int64 u, int32 layer[u] (same edge order as the upper edges in the CSR file),
    // int32 deleted_flag[n].
    std::ofstream out(path + ".layers", std::ios::binary);
    if (!out) throw std::runtime_error("Cannot write " + path + ".layers");
    int64_t un = static_cast<int64_t>(ulayer.size());
    out.write(reinterpret_cast<const char*>(&n), 8);
    out.write(reinterpret_cast<const char*>(node_ids.data()), n * 4);
    out.write(reinterpret_cast<const char*>(levels.data()), n * 4);
    out.write(reinterpret_cast<const char*>(&un), 8);
    out.write(reinterpret_cast<const char*>(ulayer.data()), un * 4);
    std::vector<int32_t> del(n);
    for (int64_t u = 0; u < n; ++u) del[u] = idx->isMarkedDeleted(static_cast<tableint>(u)) ? 1 : 0;
    out.write(reinterpret_cast<const char*>(del.data()), n * 4);
}

}  // namespace vim
