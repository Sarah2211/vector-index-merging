"""Markdown tables from results/phase6_summary.csv, phase6_gap.csv, phase6_failed.csv and
(if present) phase6_d6_rounds.csv / phase6_d6_decay.csv / phase6_repair_term.csv.
  python -m scripts.phase6_report_tables > results/phase6_tables.md
  python -m scripts.phase6_report_tables --dataset gist1m > results/phase6_tables_gist1m.md   (single-merge tables only)"""
import argparse
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "results"
METHODS = ["tomb", "tomb_hm", "lucene", "consolidate", "drnsm", "drnsm_nr", "drnsm_bud"]


def f(x, nd=2):
    if x is None or (not isinstance(x, str) and pd.isna(x)):
        return "n/a"
    return x if isinstance(x, str) else f"{x:,.{nd}f}"


def table(df, cols, names, nds):
    print("| " + " | ".join(names) + " |")
    print("|" + "---|" * len(names))
    for _, r in df.iterrows():
        print("| " + " | ".join(f(r[c], nd) for c, nd in zip(cols, nds)) + " |")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="sift1m")
    a = ap.parse_args()
    sfx = "" if a.dataset == "sift1m" else f"_{a.dataset}"
    t0 = "95" if a.dataset in ("sift1m", "deep1m") else "90"
    s = pd.read_csv(R / f"phase6_summary{sfx}.csv")
    g = pd.read_csv(R / f"phase6_gap{sfx}.csv")
    s["setting"] = s.scenario + " " + s.delete_pattern + s.delete_rate.astype(str)
    g["setting"] = g.pid + " " + g.pattern + g.rate.astype(str)
    order = sorted(s.setting.unique(), key=lambda x: (x.split()[1][0] != "K", x.split()[1][0] != "B", x))

    print("\n### Reference: rebuild_live per setting (MEASURED)\n")
    rb = s[s.method == "rebuild_live"].set_index("setting").reindex(order).reset_index()
    table(rb, ["setting", "cost_seconds", "recall_ef40", "recall_ef80", f"ndc_at_r{t0}", f"qps_at_r{t0}", "g_mean_out_degree"],
          ["setting", "build s", "recall@10 ef40", "recall@10 ef80", f"NDC/query at r0.{t0}", f"QPS at r0.{t0}", "mean out-degree"],
          [0, 1, 4, 4, 0, 0, 2])

    for metric, lab, nd in (("d_recall_ef80_points", "recall@10 at ef=80 minus rebuild_live, points (DERIVED)", 2),
                            ("d_recall_ef40_points", "recall@10 at ef=40 minus rebuild_live, points (DERIVED)", 2),
                            (f"ndc_r{t0}_rel", f"NDC per query at recall 0.{t0}, relative to rebuild_live (DERIVED)", 2),
                            (f"qps_r{t0}_rel", f"QPS at recall 0.{t0}, relative to rebuild_live (DERIVED; single runs)", 2),
                            ("cost_rel_rebuild", "merge cost (merge + preprocessing seconds) / rebuild_live build seconds (DERIVED)", 2),
                            ("stale_edge_share", "share of level-0 edges pointing at deleted nodes (MEASURED)", 3)):
        print(f"\n### {lab}\n")
        pv = g.pivot_table(index="setting", columns="method", values=metric, aggfunc="first")
        pv = pv.reindex(index=order, columns=[m for m in METHODS if m in pv.columns]).reset_index()
        table(pv, ["setting"] + [m for m in METHODS if m in pv.columns], ["setting"] + [m for m in METHODS if m in pv.columns],
              [0] + [nd] * (pv.shape[1] - 1))

    print("\n### Gap triggers per method (gap rule; count of settings with at least one trigger)\n")
    print("| method | settings with data | settings with a gap | recall trigger | NDC trigger | QPS-only trigger | never reaches a target recall |")
    print("|---|---|---|---|---|---|---|")
    for m in METHODS:
        x = g[g.method == m]
        if x.empty:
            continue
        t = x.triggers.fillna("")
        rec = t.str.contains("recall ef").sum()
        ndc = t.str.contains("NDC@").sum()
        qps_only = (t.str.contains("QPS@") & ~t.str.contains("NDC@") & ~t.str.contains("recall ef")).sum()
        nev = t.str.contains("never reaches").sum()
        print(f"| {m} | {len(x)} | {int(x.gap.sum())} | {rec} | {ndc} | {qps_only} | {nev} |")

    fp = R / f"phase6_failed{sfx}.csv"
    if fp.exists() and fp.stat().st_size > 1:
        fl = pd.read_csv(fp)
        if len(fl):
            print("\n### Runs that did not finish (kept, not dropped)\n")
            table(fl, ["pid", "pattern", "rate", "method", "cause", "stage_at_kill", "time"],
                  ["pid", "pattern", "rate", "method", "cause", "stage when stopped", "time (UTC)"], [0, 0, 0, 0, 0, 0, 0])

    if a.dataset == "sift1m" and (R / "phase6_d6_rounds.csv").exists():
        d = pd.read_csv(R / "phase6_d6_rounds.csv")
        if len(d):
            print("\n### D6: per round (MEASURED)\n")
            table(d, ["method", "round", "recall_at_ef80", "ndc_at_r95", "qps_at_r95", "live_mean_live_out_degree",
                      "live_share_below_half_first_degree", "stale_edge_share", "cumulative_merge_seconds", "full_build_seconds"],
                  ["method", "round", "recall@10 ef80", "NDC r0.95", "QPS r0.95", "mean live out-degree",
                   "share below half first degree", "stale edges", "cumulative merge s", "rebuild s"],
                  [0, 0, 4, 0, 0, 2, 4, 3, 1, 1])
            dec = pd.read_csv(R / "phase6_d6_decay.csv")
            print("\n### D6: degree-decay rule ()\n")
            cols = [c for c in dec.columns if c not in ("decay",)]
            table(dec, cols, cols, [0 if c in ("method", "decay_triggers", "rounds") else 3 for c in cols])
    rp = R / "phase6_repair_term.csv"
    if a.dataset == "sift1m" and rp.exists() and rp.stat().st_size > 1:
        r = pd.read_csv(rp)
        if "dataset" in r:  # fit rows of this dataset only (D6 rounds are an out-of-sample check)
            r = r[(r.dataset == a.dataset) & (r.fit == "yes")]
        if len(r):
            print(f"\n### Repair term of the cost model (MODEL fit on MEASURED counts): c1 = {r.c1.iloc[0]:.1f} NDC per "
                  f"repaired target node, R^2 = {r.r2.iloc[0]:.3f}, n = {len(r)}; repair share of merge NDC "
                  f"{r.repair_share_of_merge_ndc.min():.3f} to {r.repair_share_of_merge_ndc.max():.3f}, of merge seconds "
                  f"{r.repair_share_of_merge_seconds.min():.3f} to {r.repair_share_of_merge_seconds.max():.3f}\n")


if __name__ == "__main__":
    main()
