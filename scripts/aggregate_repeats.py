"""Combine repeated runs into mean +- std tables.

Reads results/repeats/run*/measurements.csv and writes
results/repeats/summary_<data_id>.csv and summary_<data_id>.md.

Recall and connectivity do not depend on hardware, so all runs are combined.
Times and QPS do: if the runs come from different CPUs (see HOST.txt in each
run directory), report time/QPS statistics only from runs on the same node type.
"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
QUALITY = ["recall_at_10", "recall_at_10_q_shard0", "recall_at_10_q_shard1", "recall_at_10_q_mixed",
           "cross_shard_edge_ratio", "average_cross_shard_degree", "reachable_fraction"]
COST = ["shard0_build_seconds", "shard1_build_seconds", "merge_seconds", "insertion_seconds",
        "full_rebuild_seconds", "end_to_end_seconds", "qps"]
ORDER = ["fgim", "hnsw_merger", "full_rebuild", "incremental_insertion", "hnswlib_rebuild"]
LABEL = {"fgim": "FGIM", "hnsw_merger": "HNSW-Merger", "full_rebuild": "Full rebuild",
         "incremental_insertion": "Incremental insertion", "hnswlib_rebuild": "hnswlib rebuild (control)"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-id", default="sift1m")
    ap.add_argument("--runs", nargs="*", default=None, help="subset of run names, e.g. run2 run3")
    a = ap.parse_args()

    base = ROOT / "results/repeats"
    run_dirs = sorted(base.glob("run*"), key=lambda p: int(p.name[3:]) if p.name[3:].isdigit() else 0)
    if a.runs:
        run_dirs = [d for d in run_dirs if d.name in a.runs]
    frames, hosts = [], {}
    for d in run_dirs:
        f = d / "measurements.csv"
        if not f.exists():
            continue
        df = pd.read_csv(f)
        df = df[df.data_id == a.data_id].copy()
        df["run"] = d.name
        frames.append(df)
        h = d / "HOST.txt"
        hosts[d.name] = h.read_text().strip() if h.exists() else "unknown"
    if not frames:
        raise SystemExit(f"No runs with data_id={a.data_id} under {base}")
    all_runs = pd.concat(frames, ignore_index=True)

    rows = []
    for (sid, method), g in all_runs.groupby(["scenario", "method"]):
        row = {"scenario": sid, "method": method, "n_runs": len(g)}
        for c in QUALITY + COST:
            if c in g and g[c].notna().any():
                v = g[c].dropna().astype(float)
                row[f"{c}_mean"] = v.mean()
                row[f"{c}_std"] = v.std(ddof=1) if len(v) > 1 else np.nan
                row[f"{c}_min"] = v.min()
                row[f"{c}_max"] = v.max()
        rows.append(row)
    summ = pd.DataFrame(rows)
    summ["_o"] = summ.method.map({m: i for i, m in enumerate(ORDER)})
    summ = summ.sort_values(["scenario", "_o"]).drop(columns="_o")
    out_csv = base / f"summary_{a.data_id}.csv"
    summ.to_csv(out_csv, index=False)

    def ms(r, c, nd=4):
        m, s = r.get(f"{c}_mean"), r.get(f"{c}_std")
        if m is None or pd.isna(m):
            return "N/A"
        return f"{m:.{nd}f}" + ("" if s is None or pd.isna(s) else f" ± {s:.{nd}f}")

    lines = [f"# Repeated runs: {a.data_id}", "",
             f"Runs: {', '.join(d.name for d in run_dirs)} (mean ± sample std over n runs).", "",
             "Hosts per run:", ""] + [f"- {k}: {v}" for k, v in hosts.items()] + [""]
    if len(set(v.split(' date=')[0] for v in hosts.values())) > 1:
        lines += ["**Runs come from different or unknown hosts: use the time/QPS columns only for runs "
                  "on the same node type (`--runs ...`). Recall and connectivity are hardware-independent.**", ""]
    lines += ["| scen. | method | n | Recall@10 | R@10 shard-1 queries | cross-edge ratio | merge s | insert s | rebuild s | QPS |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for _, r in summ.iterrows():
        lines.append(f"| {r.scenario} | {LABEL.get(r.method, r.method)} | {int(r.n_runs)} | {ms(r, 'recall_at_10')} | "
                     f"{ms(r, 'recall_at_10_q_shard1')} | {ms(r, 'cross_shard_edge_ratio')} | "
                     f"{ms(r, 'merge_seconds', 2)} | {ms(r, 'insertion_seconds', 2)} | "
                     f"{ms(r, 'full_rebuild_seconds', 2)} | {ms(r, 'qps', 0)} |")
    out_md = base / f"summary_{a.data_id}.md"
    out_md.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"\nWritten: {out_csv}\n         {out_md}")


if __name__ == "__main__":
    main()
