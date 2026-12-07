"""Markdown tables from results/layer1/*.csv and measurements.csv (instrumented runs
rnsm_log / cm_log). python -m scripts.phase3_report_tables > results/layer1/tables.md"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
L1 = ROOT / "results/layer1"
ORDER = ["R50", "R70", "R90", "R99", "S50", "S70", "S90", "S99", "X50", "X70", "X90", "X99"]


def f(x, nd=3):
    if x is None or pd.isna(x):
        return "n/a"
    return f"{x:,.{nd}f}"


def table(df, cols, names, nds):
    print("| " + " | ".join(names) + " |")
    print("|" + "---|" * len(names))
    for _, r in df.iterrows():
        print("| " + " | ".join(str(r[c]) if isinstance(r[c], str) else f(r[c], nd) for c, nd in zip(cols, nds)) + " |")


def main():
    rn = pd.read_csv(L1 / "mechanism_rnsm.csv")
    cm = pd.read_csv(L1 / "mechanism_cm.csv")
    for d in (rn, cm):
        d["o"] = d.pid.map(ORDER.index)
    rn, cm = rn.sort_values(["dataset", "o"]), cm.sort_values(["dataset", "o"])
    m = pd.read_csv(ROOT / "results/processed/measurements.csv", low_memory=False)
    m = m[m.method.isin(["rnsm_log", "cm_log"])]
    q = m.pivot_table(index=["data_id", "scenario"], columns="method",
                      values=["recall_at_ef80", "recall_at_ef80_q_small", "recall_at_ef80_q_big"], aggfunc="first")
    for did in rn.dataset.unique():
        r, c = rn[rn.dataset == did].copy(), cm[cm.dataset == did].set_index("pid")
        print(f"\n## {did}: partition shape and merge cost (MEASURED; instrumented runs, run tag {r.run_tag.iloc[0]})\n")
        r["cm_merge_seconds"] = r.pid.map(c.merge_seconds)
        r["ratio_cm_rnsm"] = r.cm_merge_seconds / r.merge_seconds
        r["ratio_ndc"] = r.pid.map(c.merge_ndc) / r.merge_ndc
        table(r, ["pid", "small_share", "small_cross_knn_share", "merge_seconds", "cm_merge_seconds", "ratio_cm_rnsm",
                  "ratio_ndc", "merge_ndc"],
              ["pid", "small share", "small cross 10-NN share (separation)", "RNSM merge s", "CM merge s",
               "CM/RNSM time (DERIVED)", "CM/RNSM NDC (DERIVED)", "RNSM merge NDC"], [0, 2, 3, 2, 2, 2, 2, 0])
        print(f"\n### {did}: RNSM stages per partition (MEASURED)\n")
        table(r, ["pid", "pivot_ratio", "followers_per_pivot_mean", "phase_expansion_time_share",
                  "phase_pivot_selection_time_share", "phase_merge_time_share", "pivot_ndc_mean", "pivot_ndc_p90",
                  "slide_ndc_mean", "slide_ndc_p90", "slide_dpy_mean"],
              ["pid", "pivot ratio", "followers/pivot", "expansion share", "pivot sel. share", "merge share",
               "pivot NDC mean", "pivot NDC p90", "slide NDC mean", "slide NDC p90", "mean d(p,y)"],
              [0, 3, 2, 3, 3, 3, 0, 0, 0, 0, 2])
        print(f"\n### {did}: cross links, pruning and reverse edges (MEASURED; CM columns from the CM run at the same efN)\n")
        r["cm_target_zero"] = r.pid.map(c.target_zero_cross_share)
        r["cm_source_zero"] = r.pid.map(c.source_zero_cross_share)
        r["cm_survival"] = r.pid.map(c.cross_survival_share)
        table(r, ["pid", "cross_survival_share", "cm_survival", "target_zero_cross_share", "cm_target_zero",
                  "source_zero_cross_share", "cm_source_zero", "reverse_received_mean", "reverse_received_p99",
                  "reverse_received_max", "target_list_overflows"],
              ["pid", "cross survival RNSM", "cross survival CM", "target zero-cross RNSM", "target zero-cross CM",
               "source zero-cross RNSM", "source zero-cross CM", "reverse recv. mean", "reverse recv. p99",
               "reverse recv. max", "target list overflows"], [0, 3, 3, 3, 3, 3, 3, 2, 0, 0, 0])
        print(f"\n### {did}: follower distances, source density, sampled search quality (MEASURED)\n")
        table(r, ["pid", "fdist_median_over_max", "fdist_p99_over_max", "rkNN_skew", "source_knn_dist_median",
                  "sample_pivot_recall10_mean", "sample_follower_recall10_mean", "sample_pivot_best_over_nn_p50",
                  "sample_follower_best_over_nn_p50", "corr_slide_ndc_dpy", "corr_slide_ndc_g", "corr_pivot_ndc_sep"],
              ["pid", "median/max d(p,y)", "p99/max d(p,y)", "reverse-count skew", "source 10-NN dist median",
               "pivot recall@10 (sample)", "follower recall@10 (sample)", "pivot best/NN p50", "follower best/NN p50",
               "corr(slide NDC, d(p,y))", "corr(slide NDC, g)", "corr(pivot NDC, sep)"],
              [0, 3, 3, 2, 1, 3, 3, 3, 3, 2, 2, 2])
        print(f"\n### {did}: search quality of the merged graphs (MEASURED, recall@10 at ef = 80)\n")
        print("| pid | RNSM all | CM all | RNSM small-group queries | CM small-group | RNSM big-group | CM big-group |")
        print("|---|---|---|---|---|---|---|")
        for pid in ORDER:
            if (did, pid) not in q.index:
                continue
            x = q.loc[(did, pid)]
            g = lambda a, b: f(x.get((a, b)), 4)
            print(f"| {pid} | {g('recall_at_ef80', 'rnsm_log')} | {g('recall_at_ef80', 'cm_log')} | "
                  f"{g('recall_at_ef80_q_small', 'rnsm_log')} | {g('recall_at_ef80_q_small', 'cm_log')} | "
                  f"{g('recall_at_ef80_q_big', 'rnsm_log')} | {g('recall_at_ef80_q_big', 'cm_log')} |")
    fit = pd.read_csv(L1 / "cost_model_fit_rnsm.csv")
    print("\n## Cost model fit (fit on a random half of the logged searches, tested on the other half; MEASURED NDC, MODEL predictions)\n")
    table(fit, ["dataset", "model", "r2_all_test", "r2_pivot_test", "r2_slide_test", "gamma", "beta", "a0", "a1", "b0", "b1", "b2"],
          ["dataset", "model", "R2 all", "R2 pivots", "R2 slides", "gamma", "beta", "a0", "a1", "b0", "b1", "b2"],
          [0, 0, 3, 3, 3, 0, 3, 0, 1, 0, 3, 3])
    err = pd.read_csv(L1 / "cost_model_partition_error_rnsm.csv")
    pv = err.pivot_table(index=["dataset", "pid"], columns="model", values="relative_error").reset_index()
    pv["o"] = pv.pid.map(ORDER.index)
    pv = pv.sort_values(["dataset", "o"])
    print("\n### Relative error of predicted total search NDC per partition ((predicted - measured) / measured)\n")
    table(pv, ["dataset", "pid", "paper", "ours", "ours_gamma_per_partition"],
          ["dataset", "pid", "paper model", "our model", "ours, gamma per partition"], [0, 0, 3, 3, 3])
    for mdl in ("paper", "ours", "ours_gamma_per_partition"):
        e = err[err.model == mdl].relative_error.abs()
        print(f"\nmean |error| {mdl}: {e.mean():.3f}, max |error| {e.max():.3f} (DERIVED)")


if __name__ == "__main__":
    main()
