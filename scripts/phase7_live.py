"""Phase 7 on Phase 6 graphs (live nodes only): every kept deletion graph against rebuild_live of the same setting.

  python -m scripts.phase7_live [--dataset sift1m]

The graph is restricted to its LIVE nodes and live-to-live edges (dead nodes and every edge to or from them
removed; for tomb graphs this is the graph a query sees once dead nodes stop routing). If the entry point is dead,
the live node on the highest layer is used. Metrics: N1 (level-0 reachability from the entry, largest
SCC share), N6 (out-degree max and mean, in-degree skew, zero in-degree share), H1 (live layer sizes), H2 (reach on
each upper layer). Criteria (working margins, not standards from a paper):
reach >= 0.995 and within 0.5 pt of rebuild_live; SCC within 1 pt; max out-degree <= 32; mean out-degree within
15 percent of rebuild_live; in-degree skew within 20 percent + 0.2.
Writes results/nsw_checklist_live.csv and results/nsw_checklist/live_<dataset>.md.
"""
import argparse
import glob
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.sparse.csgraph import breadth_first_order, connected_components

from scripts.phase7_checklist import load_graph
from src.io_utils import read_graph_csr, read_i64bin
from src.runner import upsert_rows

ROOT = Path(__file__).resolve().parents[1]


def live_metrics(A0, levels, upper, entry, live):
    """live: boolean mask over node ids (True = live node present in the graph)."""
    idx = np.flatnonzero(live)
    pos = -np.ones(len(live), np.int64); pos[idx] = np.arange(len(idx))
    L = A0[idx][:, idx].tocsr()
    lv = levels[idx]
    e = entry if live[entry] else int(idx[np.argmax(lv)])  # dead entry: live node on the highest layer
    res = {"live_n": int(len(idx)), "entry_was_dead": bool(not live[entry])}
    order = breadth_first_order(L, int(pos[e]), directed=True, return_predecessors=False)
    res["N1_reach_level0"] = len(order) / len(idx)
    _, lab = connected_components(L, directed=True, connection="strong")
    res["N1_largest_scc_share"] = float(np.bincount(lab).max() / len(idx))
    outd = np.diff(L.indptr); ind = np.bincount(L.indices, minlength=len(idx))
    res.update({"N6_max_out_degree": int(outd.max()), "N6_mean_out_degree": float(outd.mean()),
                "N6_in_degree_skew": float(pd.Series(ind).skew()), "N6_zero_in_share": float((ind == 0).mean())})
    res["H1_layer_sizes"] = [int(len(idx))] + [int((lv >= l).sum()) for l in range(1, int(lv.max()) + 1)]
    for l, A in upper.items():
        mem = np.flatnonzero(lv >= l)
        if len(mem) < 100:
            continue
        U = A[idx][:, idx].tocsr()
        el = int(pos[e]) if lv[pos[e]] >= l else int(mem[0])
        o = breadth_first_order(U, el, directed=True, return_predecessors=False)
        res[f"H2_L{l}_reach"] = float(np.isin(mem, o).mean())
    return res


CRIT = [("N1", "N1_reach_level0", lambda m, r: m >= 0.995 and m >= r - 0.005, "reach >= 99.5% and within 0.5 pt"),
        ("N1", "N1_largest_scc_share", lambda m, r: m >= r - 0.01, "SCC within 1 pt"),
        ("N6", "N6_max_out_degree", lambda m, r: m <= 32, "out-degree <= 2M"),
        ("N6", "N6_mean_out_degree", lambda m, r: m >= 0.85 * r, "mean out-degree within 15% of rebuild_live"),
        ("N6", "N6_in_degree_skew", lambda m, r: abs(m - r) <= 0.2 * abs(r) + 0.2, "in-degree skew close")]


def analyse(rd, deleted):
    G = load_graph(rd)
    present = np.zeros(G["n"], bool)
    present[read_graph_csr(Path(rd) / "graph_level0.csr")["node_ids"]] = True
    dead = np.zeros(G["n"], bool); d = deleted[deleted < G["n"]]; dead[d] = True
    return live_metrics(G["A0"], G["levels"], G["upper"], G["entry"], present & ~dead)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dataset", default="sift1m")
    a = ap.parse_args()
    ds = a.dataset
    rows, md = [], [f"# Phase 7 on Phase 6 graphs, live nodes only: {ds}\n",
                    "Working margins, not standards from a paper. MEASURED.\n"]
    done = set()
    f = ROOT / "results/nsw_checklist_live.csv"
    if f.exists():
        done = set(pd.read_csv(f).run)
    for rb in sorted(glob.glob(str(ROOT / f"results/raw/{ds}/*/rebuild_live/*/graph_level0.csr"))):
        rbd = Path(rb).parent; pid = rbd.parts[-3]; setting = rbd.name.split("_")[-1]
        dele = read_i64bin(ROOT / f"datasets/deletions/{ds}/{pid}/{setting}/deleted.i64bin")
        runs = [Path(p).parent for p in glob.glob(str(ROOT / f"results/raw/{ds}/{pid}/*/*_{setting}/graph_level0.csr"))
                if "/rebuild_live/" not in p]
        runs = [r for r in runs if str(r.relative_to(ROOT)) not in done]
        if not runs:
            continue
        ref = analyse(rbd, dele)
        md.append(f"\n## {pid} {setting} (reference rebuild_live: live n {ref['live_n']}, reach {ref['N1_reach_level0']:.5f}, "
                  f"mean out-degree {ref['N6_mean_out_degree']:.2f})\n\n| method | live n | entry was dead | reach | SCC | max out | mean out | in skew | holds |\n|---|---|---|---|---|---|---|---|---|")
        for rd in sorted(runs):
            m = analyse(rd, dele)
            hold = []
            for crit, key, rule, desc in CRIT:
                h = bool(rule(m[key], ref[key])); hold.append(h)
                rows.append({"dataset": ds, "pid": pid, "setting": setting, "run": str(rd.relative_to(ROOT)), "method": rd.parts[-2],
                             "criterion": crit, "metric": key, "merged": m[key], "rebuild_live": ref[key], "holds": h, "rule": desc})
            md.append(f"| {rd.parts[-2]} | {m['live_n']} | {m['entry_was_dead']} | {m['N1_reach_level0']:.5f} | {m['N1_largest_scc_share']:.5f} | "
                      f"{m['N6_max_out_degree']} | {m['N6_mean_out_degree']:.2f} | {m['N6_in_degree_skew']:.2f} | {sum(hold)}/{len(hold)} |")
            print(pid, setting, rd.parts[-2], sum(hold), "/", len(hold), flush=True)
        if rows:
            upsert_rows(f, rows, ["dataset", "pid", "setting", "run", "metric"], list(rows[0].keys()))
            rows = []
    out = ROOT / "results/nsw_checklist"; out.mkdir(exist_ok=True)
    with open(out / f"live_{ds}.md", "a") as fh:
        fh.write("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
