"""Phase 6: deletion baselines summary, D5 gap check, figures.

  python -m scripts.phase6_analysis --dataset sift1m

Reads deletion rows (delete_pattern not empty, scenario = partition id) from results/processed/measurements.csv and
search_curves.csv. For every setting (partition, pattern, rate) and method it lists recall@10 at matched ef, QPS and
NDC per query at recall 0.95 and 0.99, live reachability, stale edges and merge cost; then applies the D5 gap rule
(written before the runs) to TOMB, TOMB_HM and LUCENE against REBUILD_LIVE:
  gap if recall@10 lower by > 1 point at any matched ef in {40, 80, 120};
      or NDC per query at recall 0.95 / 0.99 higher by > 15 percent (preferred over QPS: not timing noise);
      or QPS at recall 0.95 / 0.99 lower by > 15 percent (reported; single runs, so QPS alone is flagged weak);
      or live reachability from the entry point (dead nodes may route) below 99.5 percent.
Degree decay across repeated merges (the fourth trigger) comes from D6 (scripts/phase6_rounds.py).
Writes results/phase6_summary.csv, results/phase6_gap.csv, results/figures/phase6_*.png/pdf (SIFT). Other datasets
write results/phase6_summary_<dataset>.csv, phase6_gap_<dataset>.csv, phase6_failed_<dataset>.csv, and use the
dataset's Phase 2 target recall: SIFT/DEEP 0.95 and 0.99, GIST/GloVe 0.90 and 0.95 (TARGETS).
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {"sift1m": ("95", "99"), "deep1m": ("95", "99"), "gist1m": ("90", "95"), "glove100": ("90", "95")}
METHODS = ["rebuild_live", "tomb", "tomb_hm", "lucene", "consolidate", "drnsm", "drnsm_nr", "drnsm_bud"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="sift1m")
    a = ap.parse_args()
    sfx = "" if a.dataset == "sift1m" else f"_{a.dataset}"
    tg = TARGETS[a.dataset]
    m = pd.read_csv(ROOT / "results/processed/measurements.csv", low_memory=False)
    c = pd.read_csv(ROOT / "results/processed/search_curves.csv", low_memory=False)
    m = m[(m.data_id == a.dataset) & m.delete_pattern.notna() & (m.scenario != "D6") & m.method.isin(METHODS)].copy()
    c = c[(c.data_id == a.dataset) & c.delete_pattern.notna() & c.method.isin(METHODS)].copy()
    m["delete_rate"] = m.delete_rate.astype(float).astype(int)
    c["delete_rate"] = c.delete_rate.astype(float).astype(int)
    keep = ["scenario", "delete_pattern", "delete_rate", "method", "merge_seconds", "merge_cpu_seconds",
            "distance_calls_merge", "full_build_seconds", "pre_seconds", "phase_dead_repair_seconds",
            "phase_dead_repair_ndc", "target_nodes_dead_repaired", "qps_at_r90", "qps_at_r95", "qps_at_r99", "ndc_at_r90",
            "ndc_at_r95", "ndc_at_r99", "recall_at_ef80", "recall_at_ef80_q_small", "recall_at_ef80_q_big", "max_recall",
            "g_stale_edge_share", "g_live_reach_all_layers_dead_route", "g_live_reach_all_layers_live_only",
            "g_reach_all_layers", "g_live_mean_live_out_degree", "g_live_deg_hist_p10", "g_largest_scc_share",
            "g_mean_out_degree"]
    s = m[[k for k in keep if k in m]].copy()
    pre = s["pre_seconds"].fillna(0) if "pre_seconds" in s else 0.0
    s["cost_seconds"] = s.merge_seconds.fillna(s.full_build_seconds) + pre
    for ef in (40, 80, 120):
        r = c[c.ef == ef].set_index(["scenario", "delete_pattern", "delete_rate", "method"]).recall_at_10
        s[f"recall_ef{ef}"] = [r.get((x.scenario, x.delete_pattern, x.delete_rate, x.method)) for x in s.itertuples()]
    s = s.sort_values(["scenario", "delete_pattern", "delete_rate", "method"])
    s.to_csv(ROOT / f"results/phase6_summary{sfx}.csv", index=False)
    gaps = []
    for (pid, pat, rate), g in s.groupby(["scenario", "delete_pattern", "delete_rate"]):
        ref = g[g.method == "rebuild_live"]
        if ref.empty:
            continue
        ref = ref.iloc[0]
        for _, x in g[g.method != "rebuild_live"].iterrows():
            row = {"pid": pid, "pattern": pat, "rate": rate, "method": x.method}
            trig = []
            for ef in (40, 80, 120):
                d = 100 * (x[f"recall_ef{ef}"] - ref[f"recall_ef{ef}"]) if pd.notna(x[f"recall_ef{ef}"]) else np.nan
                row[f"d_recall_ef{ef}_points"] = d
                if pd.notna(d) and d < -1:
                    trig.append(f"recall ef{ef} {d:.2f} pt")
            for t in tg:
                nd = x[f"ndc_at_r{t}"] / ref[f"ndc_at_r{t}"] if pd.notna(x[f"ndc_at_r{t}"]) and pd.notna(ref[f"ndc_at_r{t}"]) else np.nan
                qp = x[f"qps_at_r{t}"] / ref[f"qps_at_r{t}"] if pd.notna(x[f"qps_at_r{t}"]) and pd.notna(ref[f"qps_at_r{t}"]) else np.nan
                row[f"ndc_r{t}_rel"] = nd
                row[f"qps_r{t}_rel"] = qp
                if pd.notna(nd) and nd > 1.15:
                    trig.append(f"NDC@{t} x{nd:.2f}")
                if pd.notna(qp) and qp < 0.85:
                    trig.append(f"QPS@{t} x{qp:.2f} (weak: single run)")
                if pd.isna(x[f"qps_at_r{t}"]) and pd.notna(ref[f"qps_at_r{t}"]):
                    trig.append(f"never reaches recall 0.{t}")
            lr = x.get("g_live_reach_all_layers_dead_route")
            row["live_reach_dead_route"] = lr
            row["live_reach_live_only"] = x.get("g_live_reach_all_layers_live_only")
            if pd.notna(lr) and lr < 0.995:
                trig.append(f"live reach {lr:.4f}")
            row["stale_edge_share"] = x.get("g_stale_edge_share")
            row["cost_rel_rebuild"] = x.cost_seconds / ref.cost_seconds if ref.cost_seconds else np.nan
            row["triggers"] = "; ".join(trig)
            row["gap"] = bool(trig)
            gaps.append(row)
    gp = pd.DataFrame(gaps)
    gp.to_csv(ROOT / f"results/phase6_gap{sfx}.csv", index=False)
    # failed runs (queue FAILED lines) with the cause: watchdog cap (logs/watchdog.log) or crash signal
    import ast, re
    killed = set()
    wd = ROOT / "logs/watchdog.log"
    if wd.exists():
        for ln in wd.read_text().splitlines():
            mo = re.search(r"results/raw/(\S+)$", ln)
            if mo:
                killed.add(mo.group(1))
    fails = []
    for lf in sorted((ROOT / "logs").glob("q_*.log")):
        for ln in lf.read_text().splitlines():
            mo = re.match(r"(\d\d:\d\d:\d\d) FAILED (\{.*?\}): command failed \((-?\d+)\)", ln)
            if not mo:
                continue
            j = ast.literal_eval(mo.group(2))
            if not j.get("delete_pattern") or j.get("dataset") != a.dataset:
                continue
            rd = [k for k in killed if f"/{j['pid']}/{j['method']}/" in f"/{k}/" and k.endswith(j.get("tag_suffix", ""))]
            rc = int(mo.group(3))
            stage = ""
            if rd:
                rdir = ROOT / "results/raw" / rd[0]
                done = sorted(rdir.glob("search_ef*.i64mat"))
                stage = f"search ({len(done)} of 8 ef values done)" if done else "merge"
            fails.append({"log": lf.name, "time": mo.group(1), "pid": j["pid"], "pattern": j["delete_pattern"],
                          "rate": j["delete_rate"], "method": j["method"], "returncode": rc,
                          "cause": "30-min cap (watchdog)" if rd else ("segfault" if rc == -11 else f"rc {rc}"),
                          "stage_at_kill": stage})
    pd.DataFrame(fails).to_csv(ROOT / f"results/phase6_failed{sfx}.csv", index=False)
    if fails:
        print(pd.DataFrame(fails).to_string())
    pd.set_option("display.width", 250)
    print(gp[["pid", "pattern", "rate", "method", "d_recall_ef80_points", f"ndc_r{tg[0]}_rel", f"ndc_r{tg[1]}_rel", f"qps_r{tg[0]}_rel",
              "live_reach_dead_route", "stale_edge_share", "cost_rel_rebuild", "triggers"]].round(3).to_string())
    print("\nGAP (TOMB / TOMB_HM / LUCENE):",
          gp[gp.method.isin(["tomb", "tomb_hm", "lucene"]) & gp.gap].groupby("method").size().to_dict())
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        for metric, lab in (("recall_ef80", "Recall@10 at ef=80"), (f"ndc_at_r{tg[0]}", f"NDC per query at recall 0.{tg[0]}"),
                            ("cost_seconds", "merge / build seconds")):
            pids = sorted(s.scenario.unique())
            pats = sorted(s.delete_pattern.unique())
            fig, axs = plt.subplots(len(pids), len(pats), figsize=(4 * len(pats), 3 * len(pids)), squeeze=False)
            for i, pid in enumerate(pids):
                for j, pat in enumerate(pats):
                    ax = axs[i][j]
                    g = s[(s.scenario == pid) & (s.delete_pattern == pat)]
                    for meth in METHODS:
                        gm = g[g.method == meth].sort_values("delete_rate")
                        if len(gm):
                            ax.plot(gm.delete_rate, gm[metric], marker="o", label=meth)
                    ax.set_title(f"{pid} {pat}", fontsize=9); ax.set_xlabel("deleted percent")
                    if j == 0:
                        ax.set_ylabel(lab, fontsize=8)
            axs[0][0].legend(fontsize=7)
            fig.suptitle(f"{a.dataset}: {lab} vs deletion rate (MEASURED)")
            fig.tight_layout()
            (ROOT / "results/figures").mkdir(parents=True, exist_ok=True)
            for ext in ("png", "pdf"):
                fig.savefig(ROOT / f"results/figures/phase6_{a.dataset}_{metric}.{ext}")
            plt.close(fig)
    except Exception as e:
        print("figure error", e)


if __name__ == "__main__":
    main()
