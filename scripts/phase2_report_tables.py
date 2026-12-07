"""Markdown tables from results/phase2_validation.csv and phase2_grid_*.csv (no hand copying).
  python -m scripts.phase2_report_tables > results/phase2_tables.md
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def f(x, nd=2):
    if x is None or (isinstance(x, float) and pd.isna(x)):
        return "n/a"
    if isinstance(x, (int, float)):
        return f"{x:,.{nd}f}"
    return str(x)


def main():
    v = pd.read_csv(ROOT / "results/phase2_validation.csv")
    print("## Table 1. Selected parameters and the paper check (R50, MEASURED unless marked)\n")
    print("| dataset | target recall | CM efN | RNSM params (rule) | CM merge s | RNSM merge s | CM/RNSM time (DERIVED) | paper CM/RNSM (REPORTED) | CM/RNSM NDC (DERIVED) | RNSM QPS / CM QPS at target (DERIVED) | RNSM recall at CM QPS | gap, points (DERIVED) | A4 within 0.5 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for _, r in v.iterrows():
        rule = "fallback" if str(r.get("rnsm_rule", "")).startswith("FALLBACK") else "2% rule"
        print(f"| {r.dataset} | {f(r.get('target_recall'))} | {f(r.cm_efN, 0)} | {r.rnsm_params} ({rule}) | {f(r.cm_merge_s)} | "
              f"{f(r.get('rnsm_merge_s'))} | {f(r.get('ratio_cm_over_rnsm_time'))} | {f(r.get('paper_cm_over_rnsm_time_REPORTED'))} | "
              f"{f(r.get('ratio_cm_over_rnsm_ndc'))} | {f(r.get('rnsm_qps_rel_cm'), 3)} | {f(r.get('rnsm_recall_at_cm_qps'), 4)} | "
              f"{f(r.get('A4_recall_gap_points'))} | {r.get('A4_within_0p5_points')} |")
    print("\n## Table 2. RNSM stage shares of merge wall time (selected run, MEASURED; paper REPORTED: expansion about 10%, pivot selection under 5%, merge about 85%)\n")
    print("| dataset | assemble | expansion | pivot selection | merge (pivots + followers + reverse edges) | upper layers |")
    print("|---|---|---|---|---|---|")
    for _, r in v.iterrows():
        print(f"| {r.dataset} | " + " | ".join(f(100 * r.get(f'rnsm_share_{p}', float('nan')), 1) + "%" for p in
                                             ("assemble", "expansion", "pivot_selection", "merge", "upper")) + " |")
    print("\n## Table 3. All methods on R50 (MEASURED; QPS at the dataset's target recall)\n")
    print("| dataset | method | build or merge s | merge NDC | QPS at target | recall@10 ef=80 | QPS / CM QPS (DERIVED) |")
    print("|---|---|---|---|---|---|---|")
    for _, r in v.iterrows():
        t = "r95" if r.selection_target == "qps_at_r95" else "r90"
        cmq = r[f"cm_qps_{t}"]
        rows = [("CM (selected efN)", r.cm_merge_s, r.cm_merge_ndc, cmq, r.cm_recall_ef80),
                ("RNSM (selected)", r.get("rnsm_merge_s"), r.get("rnsm_merge_ndc"), r.get(f"rnsm_qps_{t}"), r.get("rnsm_recall_ef80")),
                ("HNSW-Merger (lambda 4)", r.get("hnsw_merger_s"), r.get("hnsw_merger_ndc"), r.get(f"hnsw_merger_qps_{t}") if f"hnsw_merger_qps_{t}" in r else None, r.get("hnsw_merger_recall_ef80")),
                ("FGIM merge (sample 0.3)", r.get("fgim_s"), None, r.get(f"fgim_qps_{t}") if f"fgim_qps_{t}" in r else None, r.get("fgim_recall_ef80")),
                ("hnswlib rebuild (full build)", r.get("hnswlib_rebuild_s"), None, r.get(f"rebuild_qps_{t}") if f"rebuild_qps_{t}" in r else None, r.get("rebuild_recall_ef80")),
                ("FGIM rebuild (full build)", r.get("fgim_rebuild_s"), None, r.get(f"fgim_rebuild_qps_{t}") if f"fgim_rebuild_qps_{t}" in r else None, None)]
        for name, s, ndc, q, rec in rows:
            rel = q / cmq if q is not None and not pd.isna(q) and cmq else None
            print(f"| {r.dataset} | {name} | {f(s)} | {f(ndc, 0)} | {f(q, 0)} | {f(rec, 4)} | {f(rel, 3)} |")
    print("\n## Table 4. Tuning cost (sum of merge seconds over every CM and RNSM grid run, MEASURED)\n")
    print("| dataset | CM runs | RNSM runs | total merge seconds |")
    print("|---|---|---|---|")
    for _, r in v.iterrows():
        print(f"| {r.dataset} | {r.n_cm_runs} | {r.n_rnsm_runs} | {f(r.tuning_merge_seconds_total, 1)} |")
    for did in v.dataset:
        p = ROOT / f"results/phase2_grid_{did}.csv"
        if p.exists():
            g = pd.read_csv(p)
            print(f"\n### Grid {did} (MEASURED, sorted by efN then merge seconds)\n")
            print("| params | merge s | merge NDC | pivot ratio | QPS@0.90 | QPS@0.95 | recall ef=80 |")
            print("|---|---|---|---|---|---|---|")
            for _, x in g.iterrows():
                print(f"| {x.params} | {f(x.merge_seconds)} | {f(x.distance_calls_merge, 0)} | {f(x.pivot_ratio, 3)} | "
                      f"{f(x.qps_at_r90, 0)} | {f(x.qps_at_r95, 0)} | {f(x.recall_at_ef80, 4)} |")


if __name__ == "__main__":
    main()
