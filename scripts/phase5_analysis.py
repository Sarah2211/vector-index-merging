"""Phase 5: main comparison across partitions.

  python -m scripts.phase5_analysis [--datasets sift1m,gist1m,deep1m,glove100]

Picks one row per (dataset, partition, method) from results/processed/measurements.csv (no deletion, seed 100,
repeat 0) with the Phase 5 parameters:
  cm efN = selected efN; rnsm = Phase 2 selected params; rnsm_pa = selected + frozen Phase 4 switches;
  hnsw_merger lambda=4,alpha=1.05; fgim sample_rate=0.3.
Own-library rebuild reference (built once per dataset, stored under scenario R50): hnswlib_rebuild for the
hnswlib methods (cm, rnsm, rnsm_pa, hnsw_merger), fgim_rebuild for fgim.

Writes
  results/phase5_summary.csv     one row per dataset, partition, method (cost, quality, graph metrics, DERIVED ratios)
  results/phase5_flags.csv       partitions where a method is > 1 recall point below its own-library rebuild at a
                                 matched ef in {40, 80, 120}, or where the speed ranking differs from R50
  results/phase5_costmodel.csv   predicted vs measured search NDC (pivot searches + follower slides) for rnsm, rnsm_pa
  results/figures/phase5_*.png   heatmaps (speedup vs rebuild, recall gap), merge time bars, recall-QPS curves
Cost model check: Phase 5 runs are not instrumented (no per-follower distances), so only the per-partition
variant can be applied: predicted = pivots x (Phase 3 mean pivot NDC of that partition) + followers x (Phase 3 mean
slide NDC). For rnsm this repeats the Phase 3 configuration (a run-to-run check); for rnsm_pa (auto efN, per-follower
efL) it is out of sample. The paper model needs sum d(p, y) and is not evaluated here (MODEL vs MEASURED).
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ORDER = ["R50", "R70", "R90", "R99", "S50", "S70", "S90", "S99", "X50", "X70", "X90", "X99"]
HNSWLIB = ["cm", "rnsm", "rnsm_pa", "hnsw_merger"]
METHODS = HNSWLIB + ["fgim"]


def efn_of(p):
    return [x for x in p.split(",") if x.startswith("efN=")][0]


def wanted_params(sel, frozen):
    return {"cm": efn_of(sel), "rnsm": sel, "rnsm_pa": sel + "," + frozen,
            "hnsw_merger": "lambda=4,alpha=1.05", "fgim": "sample_rate=0.3"}


def pick(m, did, pid, method, params):
    d = m[(m.data_id == did) & (m.scenario == pid) & (m.method == method) & (m.params == params)]
    d = d[(d.seed.fillna(100) == 100) & (d["repeat"].fillna(0) == 0)]
    return None if d.empty else d.iloc[-1]


def rebuild(m, did, method):
    d = m[(m.data_id == did) & (m.method == method) & (m.seed == 100)]
    d = d[d.scenario == "R50"] if (d.scenario == "R50").any() else d
    return None if d.empty else d.iloc[-1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datasets", default="sift1m,gist1m,deep1m,glove100")
    a = ap.parse_args()
    sel_all = json.load(open(ROOT / "results/phase2_selected_params.json"))
    frozen = (ROOT / "results/phase4_frozen_pa.txt").read_text().strip()
    m = pd.read_csv(ROOT / "results/processed/measurements.csv", low_memory=False)
    c = pd.read_csv(ROOT / "results/processed/search_curves.csv", low_memory=False)
    m = m[m.delete_pattern.isna()]
    c = c[c.delete_pattern.isna()]
    l1 = pd.read_csv(ROOT / "results/layer1/mechanism_rnsm.csv")
    rows, curves = [], []
    for did in a.datasets.split(","):
        want = wanted_params(sel_all[did], frozen)
        ref = {"hnswlib": rebuild(m, did, "hnswlib_rebuild"), "fgim": rebuild(m, did, "fgim_rebuild")}
        refcurve = {}
        for lib, r in ref.items():
            if r is not None:
                rc = c[(c.data_id == did) & (c.scenario == r.scenario) & (c.method == r.method)]
                refcurve[lib] = rc.groupby("ef").recall_at_10.last()
        for pid in ORDER:
            for meth in METHODS:
                r = pick(m, did, pid, meth, want[meth])
                if r is None:
                    continue
                lib = "fgim" if meth == "fgim" else "hnswlib"
                rr = ref[lib]
                o = {"dataset": did, "pid": pid, "method": meth, "params": want[meth], "library": lib}
                for k in ("merge_seconds", "merge_cpu_seconds", "distance_calls_merge", "qps_at_r90", "qps_at_r95",
                          "qps_at_r99", "ndc_at_r90", "ndc_at_r95", "recall_at_ef80", "recall_at_ef80_q_small",
                          "recall_at_ef80_q_big", "recall_at_ef80_q_mixed", "max_recall", "g_big_cross_edge_share",
                          "g_small_cross_edge_share", "g_big_zero_cross_share", "g_small_zero_cross_share",
                          "g_reach_level0", "g_reach_all_layers", "g_largest_scc_share", "g_entry_is_small",
                          "g_L1_cross_edge_share", "efN_used", "lambda_l_used", "num_pivots", "num_followers",
                          "ndc_pivot_searches", "ndc_follower_slides", "shard0_size", "shard1_size"):
                    o[k] = r.get(k)
                if rr is not None:
                    o["rebuild_seconds"] = rr.full_build_seconds
                    o["speedup_vs_rebuild"] = rr.full_build_seconds / r.merge_seconds  # DERIVED
                    o["ndc_ratio_rebuild_over_merge"] = (rr.get("distance_calls_build") or np.nan) / r.distance_calls_merge \
                        if pd.notna(rr.get("distance_calls_build")) else np.nan
                    o["rebuild_recall_ef80"] = rr.recall_at_ef80
                    o["rebuild_qps_at_r95"] = rr.qps_at_r95
                mc = c[(c.data_id == did) & (c.scenario == pid) & (c.method == meth) & (c.params == want[meth])
                       & (c.seed.fillna(100) == 100) & (c["repeat"].fillna(0) == 0)].groupby("ef").last()
                gaps = []
                for ef in (40, 80, 120):
                    if ef in mc.index and lib in refcurve and ef in refcurve[lib].index:
                        g = 100 * (refcurve[lib][ef] - mc.loc[ef, "recall_at_10"])
                        o[f"gap_ef{ef}_points"] = g
                        gaps.append(g)
                o["max_gap_points"] = max(gaps) if gaps else np.nan
                rows.append(o)
                for ef, x in mc.iterrows():
                    curves.append({"dataset": did, "pid": pid, "method": meth, "ef": ef,
                                   "recall_at_10": x.recall_at_10, "qps": x.qps, "ndc_per_query": x.ndc_per_query})
    s = pd.DataFrame(rows)
    if s.empty:
        print("no rows")
        return
    # CM-relative numbers (DERIVED): CM time / method time; recall difference vs CM
    cm = s[s.method == "cm"].set_index(["dataset", "pid"])
    s["speedup_vs_cm"] = [cm.merge_seconds.get((x.dataset, x.pid), np.nan) / x.merge_seconds for x in s.itertuples()]
    s["recall_vs_cm_points"] = [100 * (x.recall_at_ef80 - cm.recall_at_ef80.get((x.dataset, x.pid), np.nan))
                                for x in s.itertuples()]
    s["qps_r95_vs_cm"] = [x.qps_at_r95 / cm.qps_at_r95.get((x.dataset, x.pid), np.nan) for x in s.itertuples()]
    s.to_csv(ROOT / "results/phase5_summary.csv", index=False)

    flags = []
    for did, g in s.groupby("dataset"):
        r50 = g[g.pid == "R50"].sort_values("merge_seconds").method.tolist()
        for pid, gp in g.groupby("pid"):
            for x in gp.itertuples():
                if pd.notna(x.max_gap_points) and x.max_gap_points > 1:
                    flags.append({"dataset": did, "pid": pid, "method": x.method, "kind": "recall gap > 1 point",
                                  "detail": f"max gap {x.max_gap_points:.2f} points vs {x.library} rebuild"})
            order = [mm for mm in gp.sort_values("merge_seconds").method if mm in r50]
            ref_order = [mm for mm in r50 if mm in order]
            if pid != "R50" and order != ref_order:
                flags.append({"dataset": did, "pid": pid, "method": "all", "kind": "speed ranking differs from R50",
                              "detail": " < ".join(order) + "  (R50: " + " < ".join(ref_order) + ")"})
    pd.DataFrame(flags).to_csv(ROOT / "results/phase5_flags.csv", index=False)

    cmod = []
    for x in s[s.method.isin(["rnsm", "rnsm_pa"])].itertuples():
        p3 = l1[(l1.dataset == x.dataset) & (l1.pid == x.pid)]
        if p3.empty or pd.isna(x.ndc_pivot_searches):
            continue
        p3 = p3.iloc[0]
        pred = x.num_pivots * p3.pivot_ndc_mean + x.num_followers * p3.slide_ndc_mean  # MODEL
        meas = x.ndc_pivot_searches + x.ndc_follower_slides
        cmod.append({"dataset": x.dataset, "pid": x.pid, "method": x.method, "num_pivots": x.num_pivots,
                     "num_followers": x.num_followers, "efN_used": x.efN_used, "predicted_search_ndc": pred,
                     "measured_search_ndc": meas, "relative_error": (pred - meas) / meas,
                     "measured_merge_ndc": x.distance_calls_merge})
    cm_df = pd.DataFrame(cmod)
    cm_df.to_csv(ROOT / "results/phase5_costmodel.csv", index=False)
    pd.DataFrame(curves).to_csv(ROOT / "results/phase5_curves.csv", index=False)

    pd.set_option("display.width", 250)
    print(s[["dataset", "pid", "method", "merge_seconds", "speedup_vs_rebuild", "speedup_vs_cm", "recall_at_ef80",
             "recall_vs_cm_points", "qps_r95_vs_cm", "max_gap_points"]].round(3).to_string())
    print(pd.DataFrame(flags).to_string())
    if not cm_df.empty:
        print(cm_df.round(3).to_string())
        for meth, g in cm_df.groupby("method"):
            print(f"cost model {meth}: mean |rel err| {g.relative_error.abs().mean():.3f}, max {g.relative_error.abs().max():.3f}")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        out = ROOT / "results/figures"
        out.mkdir(parents=True, exist_ok=True)
        for did, g in s.groupby("dataset"):
            pids = [p for p in ORDER if p in set(g.pid)]
            for metric, lab, cmap in (("speedup_vs_rebuild", "speedup vs own-library rebuild (DERIVED)", "viridis"),
                                      ("max_gap_points", "recall gap vs own-library rebuild, points (max over ef 40/80/120)", "Reds")):
                pv = g.pivot_table(index="method", columns="pid", values=metric).reindex(index=METHODS, columns=pids)
                fig, ax = plt.subplots(figsize=(1.0 + 0.8 * len(pids), 3.2))
                im = ax.imshow(pv.values.astype(float), cmap=cmap, aspect="auto")
                ax.set_xticks(range(len(pids)), pids)
                ax.set_yticks(range(len(METHODS)), METHODS)
                for i in range(pv.shape[0]):
                    for j in range(pv.shape[1]):
                        v = pv.values[i, j]
                        if pd.notna(v):
                            ax.text(j, i, f"{v:.1f}", ha="center", va="center", fontsize=7, color="w" if cmap == "viridis" else "k")
                fig.colorbar(im, ax=ax)
                ax.set_title(f"{did}: {lab}", fontsize=9)
                fig.tight_layout()
                fig.savefig(out / f"phase5_{did}_{metric}_heatmap.png", dpi=130)
                plt.close(fig)
            fig, ax = plt.subplots(figsize=(1.0 + 0.9 * len(pids), 3.2))
            w = 0.16
            for k, meth in enumerate(METHODS):
                gm = g[g.method == meth].set_index("pid").reindex(pids)
                ax.bar(np.arange(len(pids)) + (k - 2) * w, gm.merge_seconds, w, label=meth)
            for lib, ls in (("hnswlib", "--"), ("fgim", ":")):
                rb = g[g.library == lib].rebuild_seconds.dropna()
                if len(rb):
                    ax.axhline(rb.iloc[0], ls=ls, color="k", lw=0.8, label=f"{lib} rebuild")
            ax.set_xticks(range(len(pids)), pids)
            ax.set_ylabel("merge seconds (MEASURED)")
            ax.set_yscale("log")
            ax.legend(fontsize=6, ncol=3)
            ax.set_title(f"{did}: merge time per partition", fontsize=9)
            fig.tight_layout()
            fig.savefig(out / f"phase5_{did}_merge_seconds.png", dpi=130)
            plt.close(fig)
            cv = pd.DataFrame(curves)
            cv = cv[cv.dataset == did]
            n = len(pids)
            cols = 4
            fig, axs = plt.subplots((n + cols - 1) // cols, cols, figsize=(14, 3 * ((n + cols - 1) // cols)), squeeze=False)
            for i, pid in enumerate(pids):
                ax = axs[i // cols][i % cols]
                for meth in METHODS:
                    q = cv[(cv.pid == pid) & (cv.method == meth)].sort_values("ef")
                    if len(q):
                        ax.plot(q.recall_at_10, q.qps, marker=".", label=meth)
                ax.set_yscale("log")
                ax.set_title(pid, fontsize=9)
                ax.set_xlabel("recall@10")
                ax.set_xlim(left=0.8)
            axs[0][0].legend(fontsize=6)
            fig.suptitle(f"{did}: recall vs QPS (1 search thread, MEASURED)")
            fig.tight_layout()
            fig.savefig(out / f"phase5_{did}_recall_qps.png", dpi=110)
            plt.close(fig)
    except Exception as e:
        print("figure error", e)


if __name__ == "__main__":
    main()
