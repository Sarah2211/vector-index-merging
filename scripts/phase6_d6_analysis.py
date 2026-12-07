"""Phase 6, D6 (repeated merges) analysis and the repair term of the cost model.

  python -m scripts.phase6_d6_analysis

D6 rows: measurements.csv, scenario "D6" (scripts/phase6_rounds.py). Per method and round: recall@10 at ef=80 vs live
ground truth, QPS and NDC at recall 0.95, mean live out-degree (level 0, live neighbours only), share of live
nodes below half of their first-seen degree, stale edge share, live reachability, cumulative merge cost.

Degree-decay rule (the fourth D5 trigger; fixed before any D6 run finished):
  decay if, at the last round (15 in the rule; 10 on SIFT), the share of live nodes below half of their first-seen degree is above 5 percent,
  OR mean live out-degree fell more than 15 percent from round 1 to the last round,
  OR recall@10 at ef=80 is more than 1 point below rebuild_live at any checkpoint round (1, 5, 10, 15).

Repair term: on every DRNSM run (D5 settings and D6 rounds), fit
  phase_dead_repair_ndc = c1 x target_nodes_dead_repaired (least squares through 0) and report R^2 and the
  repair share of merge NDC and time (MODEL fit on MEASURED counts).

Writes results/phase6_d6_rounds.csv, results/phase6_d6_decay.csv, results/phase6_repair_term.csv,
results/figures/phase6_d6_*.png.
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CPS = (1, 5, 10, 15)
COLS = ["method", "round", "recall_at_ef80", "qps_at_r95", "ndc_at_r95", "live_mean_live_out_degree",
        "live_share_below_half_first_degree", "stale_edge_share", "live_reach_dead_route", "live_reach_live_only",
        "merge_seconds", "pre_seconds", "full_build_seconds", "cumulative_merge_seconds", "distance_calls_merge",
        "live_n", "index_n", "deleted_in_index"]


def main():
    m = pd.read_csv(ROOT / "results/processed/measurements.csv", low_memory=False)
    d = m[m.scenario == "D6"].copy()
    d["round"] = d["round"].astype(float).astype(int)
    d = d[[c for c in COLS if c in d]].sort_values(["method", "round"])
    d.to_csv(ROOT / "results/phase6_d6_rounds.csv", index=False)
    pd.set_option("display.width", 250)
    print(d.round(4).to_string())
    reb = d[d.method == "rebuild_live"].set_index("round")
    out = []
    for meth, g in d[d.method != "rebuild_live"].groupby("method"):
        g = g.set_index("round")
        last = g.index.max()
        r = {"method": meth, "rounds": int(last)}
        r["below_half_last"] = g.live_share_below_half_first_degree.get(last)
        r["deg_round1"] = g.live_mean_live_out_degree.get(1)
        r["deg_last"] = g.live_mean_live_out_degree.get(last)
        r["deg_change"] = r["deg_last"] / r["deg_round1"] - 1 if r["deg_round1"] else np.nan  # DERIVED
        gaps = {}
        for cp in CPS:
            if cp in g.index and cp in reb.index:
                gaps[cp] = 100 * (g.recall_at_ef80[cp] - reb.recall_at_ef80[cp])
                r[f"d_recall_r{cp}_points"] = gaps[cp]
                if pd.notna(g.ndc_at_r95.get(cp)) and pd.notna(reb.ndc_at_r95.get(cp)):
                    r[f"ndc_r95_rel_r{cp}"] = g.ndc_at_r95[cp] / reb.ndc_at_r95[cp]
        r["cum_merge_seconds_last"] = g.cumulative_merge_seconds.get(last)
        r["rebuild_seconds_last"] = reb.full_build_seconds.get(last) if last in reb.index else np.nan
        trig = []
        if pd.notna(r["below_half_last"]) and r["below_half_last"] > 0.05:
            trig.append(f"below-half {r['below_half_last']:.3f}")
        if pd.notna(r["deg_change"]) and r["deg_change"] < -0.15:
            trig.append(f"degree {100 * r['deg_change']:.1f} pct")
        for cp, v in gaps.items():
            if v < -1:
                trig.append(f"recall r{cp} {v:.2f} pt")
        r["decay_triggers"] = "; ".join(trig)
        r["decay"] = bool(trig)
        out.append(r)
    dec = pd.DataFrame(out)
    dec.to_csv(ROOT / "results/phase6_d6_decay.csv", index=False)
    print(dec.round(4).to_string())

    # repair term: fitted per dataset on single-merge DRNSM runs (all routing variants); the D6 rounds are NOT fitted,
    # they are predicted with the SIFT c1 (out-of-sample check, fit = "no").
    dr = m[m.method.astype(str).str.startswith("drnsm") & m.phase_dead_repair_ndc.notna()
           & m.target_nodes_dead_repaired.notna() & (m.target_nodes_dead_repaired > 0)].copy()
    rows = []
    c1s = {}
    for did in sorted(dr.data_id.unique()):
        f = dr[(dr.data_id == did) & (dr.scenario != "D6")]
        if not len(f):
            continue
        x = f.target_nodes_dead_repaired.astype(float).values
        y = f.phase_dead_repair_ndc.astype(float).values
        c1 = float((x @ y) / (x @ x)) if (x @ x) > 0 else np.nan
        r2 = 1 - ((y - c1 * x) ** 2).sum() / ((y - y.mean()) ** 2).sum() if len(y) > 1 else np.nan
        c1s[did] = (c1, r2)
        print(f"repair term {did}: c1 = {c1:.1f} NDC per repaired node, R^2 = {r2:.3f}, n = {len(f)} (MODEL fit)")
    for _, row in dr.iterrows():
        if row.data_id not in c1s:
            continue
        c1, r2 = c1s[row.data_id]
        pred = c1 * float(row.target_nodes_dead_repaired)
        rows.append({"dataset": row.data_id, "fit": "no" if row.scenario == "D6" else "yes", "method": row.method,
                     "scenario": row.scenario, "delete_pattern": row.delete_pattern, "delete_rate": row.delete_rate,
                     "round": row.get("round"), "target_nodes_dead_repaired": row.target_nodes_dead_repaired,
                     "repair_ndc": row.phase_dead_repair_ndc, "predicted_repair_ndc": pred,
                     "repair_share_of_merge_ndc": row.phase_dead_repair_ndc / row.distance_calls_merge,
                     "repair_share_of_merge_seconds": (row.phase_dead_repair_seconds or 0) / row.merge_seconds,
                     "c1": c1, "r2": r2})
    d6 = [r for r in rows if r["fit"] == "no"]
    if d6:
        e = [(r["predicted_repair_ndc"] - r["repair_ndc"]) / r["repair_ndc"] for r in d6]
        print(f"D6 rounds predicted with c1 (out of sample): relative error {min(e):+.2f} to {max(e):+.2f}, n = {len(d6)}")
    pd.DataFrame(rows).to_csv(ROOT / "results/phase6_repair_term.csv", index=False)

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        (ROOT / "results/figures").mkdir(parents=True, exist_ok=True)
        fig, axs = plt.subplots(1, 4, figsize=(16, 3.4))
        for meth, g in d.groupby("method"):
            st = "o" if meth == "rebuild_live" else "."
            ls = "none" if meth == "rebuild_live" else "-"
            axs[0].plot(g["round"], g.recall_at_ef80, marker=st, ls=ls, label=meth)
            axs[1].plot(g["round"], g.live_mean_live_out_degree, marker=st, ls=ls, label=meth)
            axs[2].plot(g["round"], g.live_share_below_half_first_degree, marker=st, ls=ls, label=meth)
            if meth != "rebuild_live":
                axs[3].plot(g["round"], g.cumulative_merge_seconds, marker=st, label=meth)
            else:
                axs[3].plot(g["round"], g.full_build_seconds, marker=st, ls=ls, label="rebuild_live (one build)")
        for ax, t in zip(axs, ["recall@10 at ef=80 (live GT)", "mean live out-degree, level 0",
                               "live nodes below half first degree", "seconds (cumulative merges / one rebuild)"]):
            ax.set_title(t, fontsize=9)
            ax.set_xlabel("round")
        axs[0].legend(fontsize=7)
        fig.suptitle(f"D6: {int(d['round'].max())} rounds of (delete 2 percent, merge 50k) on SIFT (MEASURED)")
        fig.tight_layout()
        for ext in ("png", "pdf"):
            fig.savefig(ROOT / f"results/figures/phase6_d6_rounds.{ext}")
        plt.close(fig)
    except Exception as e:
        print("figure error", e)


if __name__ == "__main__":
    main()
