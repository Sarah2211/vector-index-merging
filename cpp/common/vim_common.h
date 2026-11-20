// Shared helpers for the experiment drivers (vim_fgim, vim_hnswmerger).
//
// Everything a driver writes is in ORIGINAL dataset row-ID space, so the
// Python harness never has to translate graph-local IDs.
//
// File formats (all little-endian):
//   *.fbin    int32 n, int32 d, float32[n*d]            (FGIM/DiskANN format)
//   *.i64bin  int64 n, int64[n]                         (ID arrays)
//   search_ef<ef>.i64mat  int64 nq, int64 k, int64[nq*k] (original IDs, -1 = no result)
//   graph_level0.csr      int64 n, int64 e, int64 entry_original_id,
//                         int32 node_original_ids[n], int64 offsets[n+1],
//                         int32 neighbor_original_ids[e],
//                         int64 u (number of upper-layer edges, all layers >= 1),
//                         int32 upper_src_original_ids[u], int32 upper_dst_original_ids[u]
//   result.json           timings, search timings, parameters, peak RSS
#pragma once

#include <sys/resource.h>

#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

namespace vim {

// ---------------------------------------------------------------- arguments
class Args {
public:
    Args(int argc, char** argv) {
        for (int i = 1; i < argc; ++i) {
            std::string key = argv[i];
            if (key.rfind("--", 0) != 0) {
                throw std::invalid_argument("Unexpected positional argument: " + key);
            }
            key = key.substr(2);
            if (i + 1 >= argc) {
                throw std::invalid_argument("Missing value for --" + key);
            }
            kv_[key] = argv[++i];
        }
    }

    bool has(const std::string& k) const { return kv_.count(k) > 0; }

    std::string str(const std::string& k) const {
        auto it = kv_.find(k);
        if (it == kv_.end()) throw std::invalid_argument("Missing required argument --" + k);
        return it->second;
    }
    std::string str(const std::string& k, const std::string& def) const {
        return has(k) ? kv_.at(k) : def;
    }
    long long integer(const std::string& k) const { return std::stoll(str(k)); }
    long long integer(const std::string& k, long long def) const {
        return has(k) ? std::stoll(kv_.at(k)) : def;
    }
    double real(const std::string& k, double def) const {
        return has(k) ? std::stod(kv_.at(k)) : def;
    }
    std::vector<int> int_list(const std::string& k) const {
        std::vector<int> out;
        std::stringstream ss(str(k));
        std::string item;
        while (std::getline(ss, item, ',')) {
            if (!item.empty()) out.push_back(std::stoi(item));
        }
        if (out.empty()) throw std::invalid_argument("Empty list for --" + k);
        return out;
    }

private:
    std::map<std::string, std::string> kv_;
};

// --------------------------------------------------------------------- I/O
struct FloatMatrix {
    int64_t n = 0;
    int64_t d = 0;
    std::vector<float> data;
    const float* row(int64_t i) const { return data.data() + i * d; }
};

inline FloatMatrix read_fbin(const std::string& path) {
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("Cannot open " + path);
    int32_t n = 0, d = 0;
    in.read(reinterpret_cast<char*>(&n), 4);
    in.read(reinterpret_cast<char*>(&d), 4);
    if (!in || n <= 0 || d <= 0) throw std::runtime_error("Invalid fbin header: " + path);
    FloatMatrix m;
    m.n = n;
    m.d = d;
    m.data.resize(static_cast<size_t>(n) * d);
    in.read(reinterpret_cast<char*>(m.data.data()), static_cast<std::streamsize>(m.data.size() * 4));
    if (!in) throw std::runtime_error("Truncated fbin file: " + path);
    return m;
}

inline std::vector<int64_t> read_i64bin(const std::string& path) {
    std::ifstream in(path, std::ios::binary);
    if (!in) throw std::runtime_error("Cannot open " + path);
    int64_t n = 0;
    in.read(reinterpret_cast<char*>(&n), 8);
    if (!in || n < 0) throw std::runtime_error("Invalid i64bin header: " + path);
    std::vector<int64_t> v(static_cast<size_t>(n));
    in.read(reinterpret_cast<char*>(v.data()), static_cast<std::streamsize>(n * 8));
    if (!in) throw std::runtime_error("Truncated i64bin file: " + path);
    return v;
}

inline void write_i64mat(const std::string& path, const std::vector<int64_t>& v, int64_t rows, int64_t cols) {
    std::ofstream out(path, std::ios::binary);
    if (!out) throw std::runtime_error("Cannot write " + path);
    out.write(reinterpret_cast<const char*>(&rows), 8);
    out.write(reinterpret_cast<const char*>(&cols), 8);
    out.write(reinterpret_cast<const char*>(v.data()), static_cast<std::streamsize>(v.size() * 8));
}

// CSR export of the level-0 graph, already translated to original IDs.
inline void write_graph_csr(const std::string& path,
                            const std::vector<int32_t>& node_ids,
                            const std::vector<int64_t>& offsets,
                            const std::vector<int32_t>& neighbors,
                            int64_t entry_original_id,
                            const std::vector<int32_t>& upper_src,
                            const std::vector<int32_t>& upper_dst) {
    std::ofstream out(path, std::ios::binary);
    if (!out) throw std::runtime_error("Cannot write " + path);
    int64_t n = static_cast<int64_t>(node_ids.size());
    int64_t e = static_cast<int64_t>(neighbors.size());
    out.write(reinterpret_cast<const char*>(&n), 8);
    out.write(reinterpret_cast<const char*>(&e), 8);
    out.write(reinterpret_cast<const char*>(&entry_original_id), 8);
    out.write(reinterpret_cast<const char*>(node_ids.data()), n * 4);
    out.write(reinterpret_cast<const char*>(offsets.data()), (n + 1) * 8);
    out.write(reinterpret_cast<const char*>(neighbors.data()), e * 4);
    int64_t u = static_cast<int64_t>(upper_src.size());
    out.write(reinterpret_cast<const char*>(&u), 8);
    out.write(reinterpret_cast<const char*>(upper_src.data()), u * 4);
    out.write(reinterpret_cast<const char*>(upper_dst.data()), u * 4);
}

// ------------------------------------------------------------------- timing
class Stopwatch {
public:
    Stopwatch() : t0_(std::chrono::steady_clock::now()) {}
    void reset() { t0_ = std::chrono::steady_clock::now(); }
    double seconds() const {
        return std::chrono::duration<double>(std::chrono::steady_clock::now() - t0_).count();
    }

private:
    std::chrono::steady_clock::time_point t0_;
};

inline double peak_rss_mib() {
    struct rusage ru {};
    getrusage(RUSAGE_SELF, &ru);
    return static_cast<double>(ru.ru_maxrss) / 1024.0;  // Linux: KiB
}

// -------------------------------------------------------------- tiny JSON
// Flat-ish JSON writer. Values are inserted pre-serialised.
class Json {
public:
    void num(const std::string& k, double v) {
        std::ostringstream ss;
        ss << std::setprecision(10) << v;
        items_.emplace_back(k, ss.str());
    }
    void integer(const std::string& k, long long v) { items_.emplace_back(k, std::to_string(v)); }
    void str(const std::string& k, const std::string& v) { items_.emplace_back(k, quote(v)); }
    void null(const std::string& k) { items_.emplace_back(k, "null"); }
    void raw(const std::string& k, const std::string& json) { items_.emplace_back(k, json); }
    void nums(const std::string& k, const std::vector<double>& v) {
        std::ostringstream ss;
        ss << "[";
        for (size_t i = 0; i < v.size(); ++i) {
            if (i) ss << ", ";
            ss << std::setprecision(10) << v[i];
        }
        ss << "]";
        items_.emplace_back(k, ss.str());
    }
    std::string dump(int indent = 2) const {
        std::ostringstream ss;
        std::string pad(indent, ' ');
        ss << "{\n";
        for (size_t i = 0; i < items_.size(); ++i) {
            ss << pad << quote(items_[i].first) << ": " << items_[i].second;
            ss << (i + 1 < items_.size() ? ",\n" : "\n");
        }
        ss << std::string(indent >= 2 ? indent - 2 : 0, ' ') << "}";
        return ss.str();
    }
    void save(const std::string& path) const {
        std::ofstream out(path);
        if (!out) throw std::runtime_error("Cannot write " + path);
        out << dump() << "\n";
    }

    static std::string quote(const std::string& s) {
        std::string o = "\"";
        for (char c : s) {
            if (c == '"' || c == '\\') o += '\\';
            o += c;
        }
        return o + "\"";
    }

private:
    std::vector<std::pair<std::string, std::string>> items_;
};

// ------------------------------------------------------ search benchmark
// Runs `search_fn(query_index, out_ids)` for every query, single-threaded.
// One untimed warm-up pass over up to `warmup` queries, then `repeats`
// timed passes over all queries. Results of the first timed pass are kept.
template <typename SearchFn>
inline void benchmark_search(const FloatMatrix& queries,
                             int k,
                             int ef,
                             int repeats,
                             int warmup,
                             SearchFn search_fn,
                             std::vector<int64_t>& ids_out,
                             std::vector<double>& elapsed_out) {
    std::vector<int64_t> scratch(static_cast<size_t>(k));
    int64_t nw = std::min<int64_t>(warmup, queries.n);
    for (int64_t i = 0; i < nw; ++i) search_fn(i, ef, scratch.data());

    ids_out.assign(static_cast<size_t>(queries.n * k), -1);
    elapsed_out.clear();
    for (int r = 0; r < repeats; ++r) {
        Stopwatch sw;
        for (int64_t i = 0; i < queries.n; ++i) {
            int64_t* dst = (r == 0) ? ids_out.data() + i * k : scratch.data();
            search_fn(i, ef, dst);
        }
        elapsed_out.push_back(sw.seconds());
    }
}

inline std::string join_path(const std::string& dir, const std::string& name) {
    if (dir.empty()) return name;
    return dir.back() == '/' ? dir + name : dir + "/" + name;
}

}  // namespace vim
