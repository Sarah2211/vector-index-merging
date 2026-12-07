"""Phase 4: ablation table (results/ablation.csv) and figure.

For every (dataset, partition): original RNSM (selected Phase 2 params) and the cumulative rnsm-pa steps.
Columns: merge wall/CPU seconds, merge NDC, speedup vs original and vs previous step (DERIVED: ratio of merge
seconds), QPS at recall 0.90/0.95/0.99, recall@10 at ef=80 overall and per query group, and run-to-run spread
when repeats exist (max - min of merge seconds over repeats).
MODEL numbers from a preliminary per-follower model (k=5) are attached for comparison.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

from scripts.make_jobs import ABLATION

ROOT = Path(__file__).resolve().parents[1]
# MODEL speedup of per-follower ef_L vs max rule and vs p99 rule (preliminary model, k=5, 50:50 random / separated)
HEADROOM = {("sift1m", "R50"): (1.27, 1.15), ("sift1m", "S50"): (1.29, 1.17),
            ("gist1m", "R50"): (1.55, 1.25), ("gist1m", "S50"): (1.45, 1.20),
            ("glove100", "R50"): (1.14, 1.08), ("glove100", "S50"): (1.11, 1.08),
            ("deep1m", "R50"): (1.20, 1.13), ("deep1m", "S50"): (1.24, 1.13)}


def freeze(df, write=False):
    """Freeze rule (fixed before the runs): largest median speedup among steps whose quality holds in
    every cell (QPS at the Phase 2 target >= 0.98 x original, recall@ef80 >= original - 0.003)."""
    val = pd.read_csv(ROOT / "results/phase2_validation.csv").set_index("dataset")
    rows = []
    for step, g in df[df.step != "A0_original"].groupby("step"):
        held, sp, fails = 0, [], []
        for _, r in g.iterrows():
            t = "90" if val.loc[r.dataset, "selection_target"] == "qps_at_r90" else "95"
            rel = r.get(f"qps_r{t}_rel_original")
            ok = rel is not None and not pd.isna(rel) and rel >= 0.98 and r.d_recall_ef80_vs_original >= -0.003
            held += int(ok); sp.append(r.speedup_vs_original)
            if not ok:
                fails.append(f"{r.dataset}/{r.pid}(qps x{rel:.3f}, recall {100 * r.d_recall_ef80_vs_original:+.2f}pt)"
                             if rel is not None and not pd.isna(rel) else f"{r.dataset}/{r.pid}(qps n/a)")
        rows.append({"step": step, "cells": len(g), "cells_quality_held": held, "cells_failed": ";".join(fails), "median_speedup": float(np.median(sp)),
                     "params_suffix": g.params.iloc[0].split("kplus=")[1].split(",", 1)[1] if "," in g.params.iloc[0].split("kplus=")[1] else ""})
    f = pd.DataFrame(rows)
    full = f[f.cells_quality_held == f.cells]
    if len(full):
        pick = full.sort_values("median_speedup", ascending=False).iloc[0]
    else:  # most cells held, ties broken by median speedup
        pick = f.sort_values(["cells_quality_held", "median_speedup"], ascending=[False, False]).iloc[0]
    f.to_csv(ROOT / "results/phase4_freeze_candidates.csv", index=False)
    print(f.to_string()); print("FREEZE ->", pick.step, pick.params_suffix, "(holds everywhere)" if len(full) else "(fallback)")
    if write:
        (ROOT / "results/phase4_frozen_pa.txt").write_text(pick.params_suffix)
    return pick


def main():
    import sys
    sel = json.loads((ROOT / "results/phase2_selected_params.json").read_text())
    m = pd.read_csv(ROOT / "results/processed/measurements.csv", low_memory=False)
    m = m[(m.delete_pattern.isna()) | (m.delete_pattern == "")]
    rows = []
    for ds, p in sel.items():
        steps = [("A0_original", "rnsm", p)] + [(n, "rnsm_pa", p + "," + sw) for n, sw in ABLATION]
        for pid in sorted(m[(m.data_id == ds)].scenario.dropna().unique()):
            prev = base = None
            for name, meth, params in steps:
                d = m[(m.data_id == ds) & (m.scenario == pid) & (m.method == meth) & (m.params == params)]
                d = d[~d.run_dir.astype(str).str.contains("_log")]
                if d.empty:
                    continue
                ms = d.merge_seconds.astype(float)
                r = {"dataset": ds, "pid": pid, "step": name, "params": params, "n_repeats": len(d),
                     "merge_seconds": ms.median(), "merge_seconds_spread": ms.max() - ms.min() if len(d) > 1 else None,
                     "merge_cpu_seconds": d.merge_cpu_seconds.astype(float).median(),
                     "merge_ndc": d.distance_calls_merge.astype(float).median(),
                     "efN_used": d.get("efN_used", pd.Series([None])).iloc[0],
                     "lambda_l_used": d.get("lambda_l_final", pd.Series([None])).iloc[0],
                     "target_nodes_repaired": d.get("target_nodes_repaired", pd.Series([None])).iloc[0],
                     "auto_seconds": d.get("phase_auto_seconds", pd.Series([None])).iloc[0]}
                for c in ("qps_at_r90", "qps_at_r95", "qps_at_r99", "ndc_at_r95", "recall_at_ef80",
                          "recall_at_ef80_q_small", "recall_at_ef80_q_big", "recall_at_ef80_q_mixed", "max_recall"):
                    r[c] = d[c].astype(float).median() if c in d else None
                if base is not None:
                    r["speedup_vs_original"] = base["merge_seconds"] / r["merge_seconds"]
                    r["ndc_ratio_vs_original"] = base["merge_ndc"] / r["merge_ndc"]
                    r["d_recall_ef80_vs_original"] = r["recall_at_ef80"] - base["recall_at_ef80"]
                    for t in ("90", "95", "99"):
                        a, b = r.get(f"qps_at_r{t}"), base.get(f"qps_at_r{t}")
                        r[f"qps_r{t}_rel_original"] = a / b if a and b and not np.isnan(a) and not np.isnan(b) else None
                if prev is not None:
                    r["speedup_vs_previous"] = prev["merge_seconds"] / r["merge_seconds"]
                    r["d_recall_ef80_vs_previous"] = r["recall_at_ef80"] - prev["recall_at_ef80"]
                hm = HEADROOM.get((ds, pid))
                if hm:
                    r["MODEL_speedup_perfollower_vs_max"], r["MODEL_speedup_perfollower_vs_p99"] = hm
                rows.append(r)
                if name != "A1b_global_q95":  # the q95 variant is a side branch, not part of the chain
                    prev = r
                if base is None:
                    base = r
    df = pd.DataFrame(rows)
    # matched quality vs CM (DERIVED): CM merge seconds interpolated at this run's QPS at the Phase 2 target recall,
    # over the CM efN points measured on the same partition (needs >= 2 CM efN runs; else empty)
    val = pd.read_csv(ROOT / "results/phase2_validation.csv").set_index("dataset")
    cmall = m[m.method == "cm"]
    cm_s = []
    for _, r in df.iterrows():
        t = val.loc[r.dataset, "selection_target"]
        cc = cmall[(cmall.data_id == r.dataset) & (cmall.scenario == r.pid)].sort_values(t)
        q, sec = cc[t].astype(float).to_numpy(), cc.merge_seconds.astype(float).to_numpy()
        x = r.get(t.replace("qps_at_r", "qps_at_r"))
        ok = len(cc) >= 2 and x is not None and not pd.isna(x) and q.min() <= x <= q.max()
        cm_s.append(float(np.interp(x, q, sec)) if ok else None)
    df["cm_merge_s_at_same_qps"] = cm_s
    df["speedup_vs_cm_at_same_qps"] = df.cm_merge_s_at_same_qps / df.merge_seconds
    dom = []
    for _, r in df.iterrows():  # some CM run (any efN) merges no slower AND has QPS at target no lower
        t = val.loc[r.dataset, "selection_target"]
        cc = cmall[(cmall.data_id == r.dataset) & (cmall.scenario == r.pid)]
        hit = cc[(cc.merge_seconds.astype(float) <= r.merge_seconds) & (cc[t].astype(float) >= r.get(t, np.nan))]
        dom.append(";".join(hit.params) if len(hit) else ("" if len(cc) else "no CM runs"))
    df["dominated_by_cm"] = dom
    df.to_csv(ROOT / "results/ablation.csv", index=False)
    cols = ["dataset", "pid", "step", "n_repeats", "merge_seconds", "merge_seconds_spread", "speedup_vs_original",
            "speedup_vs_previous", "merge_ndc", "qps_at_r95", "qps_r95_rel_original", "recall_at_ef80",
            "d_recall_ef80_vs_original", "recall_at_ef80_q_small", "recall_at_ef80_q_big", "speedup_vs_cm_at_same_qps", "dominated_by_cm"]
    print(df[[c for c in cols if c in df]].round(4).to_string())
    freeze(df, write="--freeze" in sys.argv)
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, axs = plt.subplots(1, 2, figsize=(13, 4))
        for (ds, pid), g in df.groupby(["dataset", "pid"]):
            axs[0].plot(g.step, g.merge_seconds / g.merge_seconds.iloc[0], marker="o", label=f"{ds} {pid}")
            axs[1].plot(g.step, g.recall_at_ef80, marker="o", label=f"{ds} {pid}")
        axs[0].set_ylabel("merge time relative to original RNSM"); axs[1].set_ylabel("Recall@10 at ef=80")
        for ax in axs:
            ax.tick_params(axis="x", rotation=45); ax.legend(fontsize=7)
        fig.suptitle("Phase 4 ablation (MEASURED, cumulative steps)")
        fig.tight_layout()
        (ROOT / "results/figures").mkdir(parents=True, exist_ok=True)
        for ext in ("png", "pdf"):
            fig.savefig(ROOT / f"results/figures/ablation.{ext}")
    except Exception as e:
        print("figure error", e)


if __name__ == "__main__":
    main()
