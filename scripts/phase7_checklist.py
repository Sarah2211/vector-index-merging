"""Phase 7: NSW/HNSW checklist from saved graphs.

  python -m scripts.phase7_checklist --dataset sift1m --runs <run_dir>[,<run_dir>...] --rebuild <run_dir> --pid S50 [--full 1]

Every merged graph is compared with its own-library rebuild (hnswlib methods with hnswlib_rebuild, FGIM with
fgim_rebuild) under the same shard labels. Metrics on FULL graphs only (never induced subgraphs of samples).
Sample sizes (stated in the output): N2/H4/H5 2,000 queries and 2,000 random starts; N3 5,000 nodes; N4 200
BFS sources x 5,000 targets (reduced for time); N5 20,000 nodes;
H3 5,000 nodes per layer. Thresholds are the working margins, not standards from a paper.
Writes results/nsw_checklist.csv (one row per graph x criterion) and results/nsw_checklist/<dataset>_<pid>.md.
"""
import argparse
import json
import time
from collections import deque
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order, connected_components, shortest_path

from src import plan2
from src.graphmetrics import read_layers
from src.io_utils import read_graph_csr
from src.runner import upsert_rows

ROOT = Path(__file__).resolve().parents[1]


def load_graph(rd):
    g = read_graph_csr(Path(rd) / "graph_level0.csr")
    lay = read_layers(Path(rd) / "graph_level0.csr")
    n = int(g["node_ids"].max()) + 1  # full graphs: node_ids is a permutation of 0..n-1 (original ids)
    src = np.repeat(g["node_ids"], np.diff(g["offsets"]))
    A0 = csr_matrix((np.ones(len(src), dtype=np.int8), (src, g["neighbors"])), shape=(n, n))
    A0.sum_duplicates(); A0.data[:] = 1
    levels = np.zeros(n, dtype=np.int32)
    upper = {}
    if lay is not None:
        levels[lay["node_ids"]] = lay["levels"]
        us, ud, ul = g["upper_src"].astype(np.int64), g["upper_dst"].astype(np.int64), lay["layer"]
        for l in range(1, int(levels.max()) + 1):
            m = ul == l
            upper[l] = csr_matrix((np.ones(m.sum(), dtype=np.int8), (us[m], ud[m])), shape=(n, n))
    return {"A0": A0, "levels": levels, "upper": upper, "entry": int(g["entry_id"]), "n": n}


def nbrs(A, u):
    return A.indices[A.indptr[u]:A.indptr[u + 1]]


def greedy(A, X, cur, q, max_steps=10000):
    d = float(np.linalg.norm(X[cur] - q))
    hops = 0
    while hops < max_steps:
        nb = nbrs(A, cur)
        if len(nb) == 0:
            break
        dn = np.linalg.norm(X[nb] - q, axis=1)
        j = int(dn.argmin())
        if dn[j] >= d:
            break
        cur, d, hops = int(nb[j]), float(dn[j]), hops + 1
    return cur, d, hops


def routing(G, X, Q, gt1, shard, starts=None):
    """Greedy ef=1: full descent (upper layers then level 0) from entry; level-0-only from entry; level-0 from
    random starts. Returns per-query arrays."""
    out = {k: [] for k in ("succ_full", "hops_full", "ratio_full", "wrong_full", "land_ratio", "land_same",
                           "succ_l0", "hops_l0", "ratio_l0", "wrong_l0", "succ_rand", "hops_rand", "ratio_rand", "wrong_rand")}
    L = max(G["upper"]) if G["upper"] else 0
    for i, q in enumerate(Q):
        t = gt1[i]
        nn = float(np.linalg.norm(X[t] - q))
        cur, d, hu = G["entry"], float(np.linalg.norm(X[G["entry"]] - q)), 0
        for l in range(L, 0, -1):
            cur, d, h = greedy(G["upper"][l], X, cur, q)
            hu += h
        out["land_ratio"].append(d / max(nn, 1e-9))
        out["land_same"].append(shard[cur] == shard[t])
        c, d2, h0 = greedy(G["A0"], X, cur, q)
        out["succ_full"].append(c == t); out["hops_full"].append(hu + h0); out["ratio_full"].append(d2 / max(nn, 1e-9))
        out["wrong_full"].append(shard[c] != shard[t])
        c, d2, h0 = greedy(G["A0"], X, G["entry"], q)
        out["succ_l0"].append(c == t); out["hops_l0"].append(h0); out["ratio_l0"].append(d2 / max(nn, 1e-9))
        out["wrong_l0"].append(shard[c] != shard[t])
        if starts is not None:
            c, d2, h0 = greedy(G["A0"], X, int(starts[i]), q)
            out["succ_rand"].append(c == t); out["hops_rand"].append(h0); out["ratio_rand"].append(d2 / max(nn, 1e-9))
            out["wrong_rand"].append(shard[c] != shard[t])
    return {k: np.asarray(v, dtype=float) for k, v in out.items()}


def clustering(A0, nodes):
    A = A0.maximum(A0.T).tocsr()
    A.setdiag(0); A.eliminate_zeros()
    cs = []
    for u in nodes:
        nb = nbrs(A, u)
        k = len(nb)
        if k < 2:
            cs.append(0.0); continue
        links = A[nb][:, nb].nnz / 2
        cs.append(2 * links / (k * (k - 1)))
    kmean = A.nnz / A.shape[0]
    return float(np.mean(cs)), kmean


N_SRC, N_TGT = 200, 5000


def avg_path(A0, rng):
    n_src, n_tgt = N_SRC, N_TGT
    n = A0.shape[0]
    n_tgt = min(n_tgt, n)
    src = rng.choice(n, n_src, replace=False)
    tgt = rng.choice(n, n_tgt, replace=False)
    tot, cnt, unreach = 0.0, 0, 0
    for c in range(0, n_src, 25):
        D = shortest_path(A0, method="D", unweighted=True, directed=True, indices=src[c:c + 25])[:, tgt]
        f = np.isfinite(D)
        tot += D[f].sum(); cnt += f.sum(); unreach += (~f).sum()
    return tot / max(cnt, 1), unreach / (n_src * n_tgt)


def edge_lengths(A0, X, nodes, knn10, shard):
    r_in, r_cross, raw_in, raw_cross = [], [], [], []
    for u, k10 in zip(nodes, knn10):
        nb = nbrs(A0, u)
        if not len(nb) or k10 <= 0:  # exact duplicates have a zero 10-NN distance: skip
            continue
        dd = np.linalg.norm(X[nb] - X[u], axis=1)
        m = shard[nb] != shard[u]
        r_in.extend(dd[~m] / k10); r_cross.extend(dd[m] / k10); raw_in.extend(dd[~m]); raw_cross.extend(dd[m])
    f = lambda a: {"p50": float(np.median(a)) if len(a) else None, "p95": float(np.quantile(a, .95)) if len(a) else None,
                   "long_share": float(np.mean(np.asarray(a) > 2)) if len(a) else None, "n": len(a)}
    allr = r_in + r_cross
    return {"all": f(allr), "within": f(r_in), "cross": f(r_cross),
            "raw_p50_within": float(np.median(raw_in)) if raw_in else None,
            "raw_p50_cross": float(np.median(raw_cross)) if raw_cross else None}


def dominated_share(A, X, nodes, alpha=1.0):
    dom = tot = 0
    for u in nodes:
        nb = nbrs(A, u)
        if len(nb) < 2:
            tot += len(nb); continue
        du = np.linalg.norm(X[nb] - X[u], axis=1)
        o = np.argsort(du); nb, du = nb[o], du[o]
        P = np.linalg.norm(X[nb][:, None, :] - X[nb][None, :, :], axis=2)
        kept = []
        for i in range(len(nb)):
            if all(alpha * P[i, j] > du[i] for j in kept):
                kept.append(i)
            else:
                dom += 1
        tot += len(nb)
    return dom / max(1, tot)


def layer_reach(A, entry_candidates, members):
    if not len(members):
        return None
    e = entry_candidates
    order = breadth_first_order(A, int(e), directed=True, return_predecessors=False)
    m = np.zeros(A.shape[0], bool); m[order] = True
    return float(m[members].mean())


def analyse(rd, X, Q, gt, shard, rng_seed, full, knn_nodes, knn10):
    G = load_graph(rd)
    rng = np.random.default_rng(rng_seed)
    n = G["n"]
    res = {"run": str(rd)}
    A0 = G["A0"]
    # N1
    order = breadth_first_order(A0, G["entry"], directed=True, return_predecessors=False)
    res["N1_reach_level0"] = len(order) / n
    k, lab = connected_components(A0, directed=True, connection="strong")
    res["N1_largest_scc_share"] = float(np.bincount(lab).max() / n)
    # N6
    outdeg = np.diff(A0.indptr); indeg = np.bincount(A0.indices, minlength=n)
    res.update({"N6_max_out_degree": int(outdeg.max()), "N6_in_degree_max": int(indeg.max()),
                "N6_in_degree_skew": float(pd.Series(indeg).skew()), "N6_zero_in_share": float((indeg == 0).mean())})
    # H1
    sizes = [n] + [int((G["levels"] >= l).sum()) for l in range(1, int(G["levels"].max()) + 1)]
    res["H1_layer_sizes"] = sizes
    ratios = [sizes[l + 1] / sizes[l] for l in range(len(sizes) - 1) if sizes[l] >= 100]
    res["H1_ratios"] = ratios
    res["entry_level"] = int(G["levels"][G["entry"]]); res["entry_shard"] = int(shard[G["entry"]])
    # routing (N2, H4, H5)
    qi = rng.choice(len(Q), min(2000, len(Q)), replace=False)
    starts = rng.choice(n, len(qi))
    rt = routing(G, X, Q[qi], gt[qi, 0], shard, starts)
    for k2, v in rt.items():
        if len(v):
            res[f"R_{k2}_mean"] = float(v.mean())
    res["R_ratio_full_p50"] = float(np.median(rt["ratio_full"])); res["R_ratio_rand_p50"] = float(np.median(rt["ratio_rand"]))
    res["R_ratio_l0_p50"] = float(np.median(rt["ratio_l0"]))
    # per query group landing (H4)
    small_cnt = shard[gt[qi, :10]].sum(axis=1)
    grp = np.where(small_cnt == 10, "small", np.where(small_cnt == 0, "big", "mixed"))
    for g in ("small", "big", "mixed"):
        m = grp == g
        if m.sum() >= 10:
            res[f"H4_land_same_{g}"] = float(rt["land_same"][m].mean())
            res[f"H4_land_ratio_p50_{g}"] = float(np.median(rt["land_ratio"][m]))
            res[f"H4_n_{g}"] = int(m.sum())
    # H2b: upper-layer bridges
    for l, A in G["upper"].items():
        mem = np.flatnonzero(G["levels"] >= l)
        if len(mem) < 2:
            continue
        s, d = A.nonzero()
        cross = shard[s] != shard[d]
        both = len(np.unique(shard[mem])) == 2
        res[f"H2b_L{l}_nodes"] = int(len(mem)); res[f"H2b_L{l}_small_nodes"] = int(shard[mem].sum())
        res[f"H2b_L{l}_cross_share"] = float(cross.mean()) if len(s) else 0.0
        e = G["entry"] if G["levels"][G["entry"]] >= l else mem[0]
        order = breadth_first_order(A, int(e), directed=True, return_predecessors=False)
        res[f"H2b_L{l}_connects_shards"] = bool(both and len(np.unique(shard[order])) == 2) if both else None
        if len(mem) >= 100:  # H2: N1 on the layer
            res[f"H2_L{l}_reach"] = float(np.isin(mem, order).mean())
    if full:
        t = time.time()
        C, kmean = clustering(A0, rng.choice(n, min(5000, n), replace=False))
        res.update({"N3_C": C, "N3_C_rand": kmean / n, "N3_C_over_rand": C / (kmean / n)})
        L, unr = avg_path(A0, rng)
        Lr = np.log(n) / np.log(kmean)
        res.update({"N4_L": L, "N4_L_rand": Lr, "N4_L_over_rand": L / Lr, "N4_unreachable_share": unr,
                    "N4_sigma": (C / (kmean / n)) / (L / Lr)})
        el = edge_lengths(A0, X, knn_nodes, knn10, shard)
        for k2, v in el.items():
            if isinstance(v, dict):
                for kk, vv in v.items():
                    res[f"N5_{k2}_{kk}"] = vv
            else:
                res[f"N5_{k2}"] = v
        res["H3_dominated_level0"] = dominated_share(A0, X, rng.choice(n, min(5000, n), replace=False))
        if 1 in G["upper"]:
            mem = np.flatnonzero(G["levels"] >= 1)
            res["H3_dominated_level1"] = dominated_share(G["upper"][1], X, rng.choice(mem, min(5000, len(mem)), replace=False))
        res["full_seconds"] = time.time() - t
    return res


CRITERIA = [  # (criterion, metric key, rule(m, r) -> bool, description)
    ("N1", "N1_reach_level0", lambda m, r: m >= 0.995 and m >= r - 0.005, "reach >= 99.5% and within 0.5 pt of rebuild"),
    ("N1", "N1_largest_scc_share", lambda m, r: m >= r - 0.01, "SCC share within 1 pt"),
    ("N2", "R_succ_rand_mean", lambda m, r: m >= r - 0.02, "random-start success within 2 pt"),
    ("N2", "R_hops_rand_mean", lambda m, r: m <= 1.2 * r, "hops within 20%"),
    ("N2", "R_ratio_rand_p50", lambda m, r: m <= 1.05 * r, "median final dist ratio within 5%"),
    ("N2", "R_wrong_rand_mean", lambda m, r: m <= r + 0.01, "wrong-shard share within 1 pt"),
    ("N3", "N3_C_over_rand", lambda m, r: m > 10, "C / C_rand > 10"),
    ("N3", "N3_C", lambda m, r: abs(m - r) <= 0.2 * r, "C within 20%"),
    ("N4", "N4_L_over_rand", lambda m, r: m < 2, "L / L_rand < 2"),
    ("N4", "N4_L", lambda m, r: abs(m - r) <= 0.2 * r, "L within 20%"),
    ("N5", "N5_all_p50", lambda m, r: abs(m - r) <= 0.2 * r, "p50 within 20%"),
    ("N5", "N5_all_p95", lambda m, r: abs(m - r) <= 0.2 * r, "p95 within 20%"),
    ("N5", "N5_cross_long_share", lambda m, r: r == 0 or abs(m - r) <= 0.2 * r, "cross long-link share within 20%"),
    ("N6", "N6_max_out_degree", lambda m, r: m <= 32, "out-degree <= 2M"),
    ("N6", "N6_in_degree_skew", lambda m, r: abs(m - r) <= 0.2 * abs(r) + 0.2, "in-degree skew close (20% + 0.2)"),
    ("H3", "H3_dominated_level0", lambda m, r: m <= r + 0.02, "dominated share within 2 pt"),
    ("H4", "H4_land_same_small", lambda m, r: m >= r - 0.02, "small-group landing same-shard within 2 pt"),
    ("H4", "H4_land_same_big", lambda m, r: m >= r - 0.02, "big-group landing same-shard within 2 pt"),
    ("H4", "H4_land_ratio_p50_small", lambda m, r: m <= 1.1 * r, "small-group landing ratio within 10%"),
    ("H5", "R_hops_full_mean", lambda m, r: True, "full-descent hops (compare with level-0-only)"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--pid", required=True)
    ap.add_argument("--runs", required=True)
    ap.add_argument("--rebuild", required=True)
    ap.add_argument("--fgim-rebuild", default="")
    ap.add_argument("--full", type=int, default=1)
    a = ap.parse_args()
    base, Q, gt, meta = plan2.load(a.dataset)
    X = np.asarray(base)
    big, small, _ = plan2.load_partition(a.dataset, a.pid)
    shard = np.zeros(len(X), dtype=np.int8); shard[small] = 1
    rng = np.random.default_rng(5)
    knn_nodes = np.sort(rng.choice(len(X), 20000, replace=False))
    nnf = plan2.pdir(a.dataset) / "knn10_n20000.npy"
    if nnf.exists():
        knn10 = np.load(nnf)
    else:
        I = plan2._faiss_topk(base, plan2._gather(base, knn_nodes), 10, exclude_self_ids=knn_nodes)
        knn10 = np.linalg.norm(X[I[:, -1]] - X[knn_nodes], axis=1); np.save(nnf, knn10)
    results = {}
    refs = {"hnswlib": a.rebuild, "fgim": a.fgim_rebuild}
    for rd in [r for r in [a.rebuild, a.fgim_rebuild] + a.runs.split(",") if r]:
        t0 = time.time()
        results[rd] = analyse(ROOT / rd, X, Q, gt, shard, 11, a.full, knn_nodes, knn10)
        plan2.log(f"[phase7] {rd} done in {time.time() - t0:.0f}s")
    rows, md = [], [f"# NSW/HNSW checklist: {a.dataset} {a.pid}\n",
                    "Margins are working thresholds, not standards from a paper. MEASURED on this node.\n"]
    for rd in a.runs.split(","):
        lib = "fgim" if "/fgim/" in rd else "hnswlib"
        ref = results.get(refs[lib])
        if ref is None:
            continue
        m = results[rd]
        md.append(f"\n## {rd} (reference: {refs[lib]})\n\n| criterion | metric | merged | rebuild | holds | rule |\n|---|---|---|---|---|---|")
        for crit, key, rule, desc in CRITERIA:
            mv, rv = m.get(key), ref.get(key)
            if mv is None or rv is None:
                continue
            holds = bool(rule(mv, rv))
            rows.append({"dataset": a.dataset, "pid": a.pid, "run": rd, "reference": refs[lib], "criterion": crit,
                         "metric": key, "merged": mv, "rebuild": rv, "holds": holds, "rule": desc})
            md.append(f"| {crit} | {key} | {mv:.4g} | {rv:.4g} | {'yes' if holds else 'NO'} | {desc} |")
        # H1, H2b as text
        md.append(f"\nH1 layer sizes merged {m['H1_layer_sizes']} vs rebuild {ref['H1_layer_sizes']}; ratios merged "
                  f"{[round(x, 4) for x in m['H1_ratios']]} (1/M = {1/16:.4f})")
        hb = {k: v for k, v in m.items() if k.startswith("H2b_")}
        hr = {k: v for k, v in ref.items() if k.startswith("H2b_")}
        md.append(f"\nH2b merged: {hb}\n\nH2b rebuild: {hr}")
        md.append(f"\nH5: full-descent hops {m.get('R_hops_full_mean'):.2f} vs level-0-only {m.get('R_hops_l0_mean'):.2f} "
                  f"(rebuild {ref.get('R_hops_full_mean'):.2f} vs {ref.get('R_hops_l0_mean'):.2f})")
    out = ROOT / "results/nsw_checklist"; out.mkdir(parents=True, exist_ok=True)
    (out / f"{a.dataset}_{a.pid}.md").write_text("\n".join(md))
    (out / f"{a.dataset}_{a.pid}_raw.json").write_text(json.dumps(results, indent=1, default=float))
    if rows:
        with plan2.file_lock("nsw_csv"):
            upsert_rows(ROOT / "results/nsw_checklist.csv", rows, ["dataset", "pid", "run", "metric"], list(rows[0].keys()))
    print("\n".join(md))


if __name__ == "__main__":
    main()
