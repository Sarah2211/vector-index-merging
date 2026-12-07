"""Phase 2 extra check (DERIVED from MEASURED rows): is each RNSM grid run on the merge-time vs search-quality
Pareto front when CM at every efN is a competitor? A run is dominated if some CM run merges no slower AND has
QPS at the dataset's target recall no lower. Also: the CM efN that matches RNSM-selected quality, by linear
interpolation of CM merge seconds over QPS at target between the CM efN points.
Writes results/phase2_pareto.csv and results/figures/phase2_pareto.{png,pdf}.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def main():
    v = pd.read_csv(ROOT / "results/phase2_validation.csv").set_index("dataset")
    m = pd.read_csv(ROOT / "results/processed/measurements.csv", low_memory=False)
    m = m[(m.scenario == "R50") & (m.delete_pattern.isna())]
    out = []
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, len(v), figsize=(5 * len(v), 4))
    for ax, (ds, r) in zip(np.atleast_1d(axs), v.iterrows()):
        t = r.selection_target
        cm = m[(m.data_id == ds) & (m.method == "cm")].copy()
        rn = m[(m.data_id == ds) & (m.method == "rnsm")].copy()
        cm = cm.sort_values(t)
        for _, x in rn.iterrows():
            dom = cm[(cm.merge_seconds <= x.merge_seconds) & (cm[t] >= x[t])]
            # CM merge seconds at the same QPS (interpolated over the CM efN points; None outside the range)
            q, s = cm[t].to_numpy(), cm.merge_seconds.to_numpy()
            cm_s = float(np.interp(x[t], q, s)) if len(q) > 1 and q.min() <= x[t] <= q.max() else None
            out.append({"dataset": ds, "rnsm_params": x.params, "rnsm_merge_s": x.merge_seconds, "rnsm_qps_target": x[t],
                        "target": t, "dominated_by_cm": not dom.empty,
                        "dominating_cm": ";".join(dom.params) if not dom.empty else "",
                        "cm_merge_s_at_same_qps_interp": cm_s,
                        "speedup_vs_cm_at_same_qps": cm_s / x.merge_seconds if cm_s else None,
                        "selected": x.params == r.rnsm_params})
        ax.plot(cm.merge_seconds, cm[t], "o-", label="CM (efN 64/128/200)")
        ax.scatter(rn.merge_seconds, rn[t], s=12, c="C1", label="RNSM grid")
        sel = rn[rn.params == r.rnsm_params]
        ax.scatter(sel.merge_seconds, sel[t], s=60, facecolors="none", edgecolors="k", label="RNSM selected")
        for _, c in cm.iterrows():
            ax.annotate(c.params, (c.merge_seconds, c[t]), fontsize=7)
        ax.set_title(f"{ds} R50"); ax.set_xlabel("merge wall seconds"); ax.set_ylabel(f"QPS at recall {t[-2]}.{t[-1]}0".replace("r", ""))
        ax.legend(fontsize=7)
    fig.suptitle("Phase 2: merge time vs search quality (MEASURED)")
    fig.tight_layout()
    (ROOT / "results/figures").mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(ROOT / f"results/figures/phase2_pareto.{ext}")
    df = pd.DataFrame(out)
    df.to_csv(ROOT / "results/phase2_pareto.csv", index=False)
    print(df.groupby("dataset").dominated_by_cm.agg(["sum", "count"]).to_string())
    print(df[df.selected].to_string())
    print(df.groupby("dataset").speedup_vs_cm_at_same_qps.describe().to_string())


if __name__ == "__main__":
    main()
