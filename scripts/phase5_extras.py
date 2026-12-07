"""Extra sweeps run before Phase 5 (configs/jobs/phase2_hm_sweep.json), all DERIVED from MEASURED rows:

  python -m scripts.phase5_extras

1. HNSW-Merger lambda sweep (R50, lambda 4..64, alpha 1.05): merge time vs QPS at the Phase 2 target recall, and
   whether any lambda reaches CM's (selected efN) quality; fair-tuning rule (a sweep given to RNSM also to baselines).
2. CM efN sweep (32, 48, 64, 128, 200) on R50 and S50: matched-quality check of original RNSM (A0), A2 per-follower
   and A5 (frozen) against CM: CM merge seconds interpolated at the method's QPS at target; dominated = some CM run
   merges no slower and has QPS no lower.
3. Repeats (seeds 100, 101, 102) of rnsm, A2 and A5 on SIFT R50, SIFT S50, GIST S50: mean and spread (max - min) of
   merge seconds, QPS at target, recall@10 ef=80; and the Phase 4 freeze condition on the mean of 3 runs.
4. GIST R50 RNSM efL 128 and 256 (efN 200, krev 3): does the recall gap to CM close? (A4 check of Phase 2)
5. GloVe FGIM merge and FGIM rebuild (missing from Phase 2).
Writes results/phase5_extras_{hm,cm_match,repeats,gist_efl,glove_fgim}.csv and figures/phase5_cm_match.png.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TARGET = {"sift1m": "qps_at_r95", "deep1m": "qps_at_r95", "gist1m": "qps_at_r90", "glove100": "qps_at_r90"}  # Phase 2
A2 = "efl-rule=perfollower,efl-q=0.99"


def interp_cm(cm, t, qps):
    cm = cm.dropna(subset=[t]).sort_values(t)
    q, s = cm[t].to_numpy(), cm.merge_seconds.to_numpy()
    if len(q) < 2 or not (q.min() <= qps <= q.max()):
        return np.nan
    return float(np.interp(qps, q, s))


def main():
    sel = json.load(open(ROOT / "results/phase2_selected_params.json"))
    frozen = (ROOT / "results/phase4_frozen_pa.txt").read_text().strip()
    m = pd.read_csv(ROOT / "results/processed/measurements.csv", low_memory=False)
    m = m[m.delete_pattern.isna()].copy()
    m["seed"] = m.seed.fillna(100)
    m["repeat"] = m["repeat"].fillna(0)
    c = pd.read_csv(ROOT / "results/processed/search_curves.csv", low_memory=False)
    c = c[c.delete_pattern.isna()]
    pd.set_option("display.width", 250)

    # 1. HNSW-Merger lambda sweep
    rows = []
    for ds, t in TARGET.items():
        g = m[(m.data_id == ds) & (m.scenario == "R50") & (m.seed == 100)]
        cmq = g[(g.method == "cm") & (g.params == "efN=" + sel[ds].split(",")[0].split("=")[1])]
        cm_q = cmq[t].iloc[0] if len(cmq) else np.nan
        for _, x in g[g.method == "hnsw_merger"].iterrows():
            rows.append({"dataset": ds, "params": x.params, "lambda": x.get("lambda"), "merge_seconds": x.merge_seconds,
                         "distance_calls_merge": x.distance_calls_merge, "target": t, "qps_at_target": x[t],
                         "qps_rel_cm": x[t] / cm_q if pd.notna(cm_q) else np.nan, "recall_at_ef80": x.recall_at_ef80,
                         "cm_merge_s_at_same_qps": interp_cm(g[g.method == "cm"], t, x[t])})
    hm = pd.DataFrame(rows).sort_values(["dataset", "lambda"])
    hm.to_csv(ROOT / "results/phase5_extras_hm.csv", index=False)
    print("== HNSW-Merger lambda sweep (R50)\n", hm.round(3).to_string())

    # 2. CM efN sweep, matched quality
    rows = []
    for ds in ("sift1m", "gist1m", "glove100"):
        t = TARGET[ds]
        for pid in ("R50", "S50"):
            g = m[(m.data_id == ds) & (m.scenario == pid) & (m.seed == 100)]
            cm = g[g.method == "cm"]
            for lab, meth, p in (("A0_original", "rnsm", sel[ds]), ("A2_perfollower", "rnsm_pa", sel[ds] + "," + A2),
                                 ("A5_frozen", "rnsm_pa", sel[ds] + "," + frozen)):
                x = g[(g.method == meth) & (g.params == p)]
                if x.empty:
                    continue
                x = x.iloc[-1]
                dom = cm[(cm.merge_seconds <= x.merge_seconds) & (cm[t] >= x[t])]
                cs = interp_cm(cm, t, x[t])
                rows.append({"dataset": ds, "pid": pid, "step": lab, "merge_seconds": x.merge_seconds, "target": t,
                             "qps_at_target": x[t], "recall_at_ef80": x.recall_at_ef80, "cm_efN_points": len(cm),
                             "cm_merge_s_at_same_qps": cs, "speedup_vs_cm_at_same_qps": cs / x.merge_seconds if pd.notna(cs) else np.nan,
                             "dominated_by_cm": not dom.empty, "dominating_cm": ";".join(dom.params)})
    cmm = pd.DataFrame(rows)
    cmm.to_csv(ROOT / "results/phase5_extras_cm_match.csv", index=False)
    print("== matched quality vs CM (efN 32..200)\n", cmm.round(3).to_string())

    # 3. repeats
    rows = []
    for ds, pid in (("sift1m", "R50"), ("sift1m", "S50"), ("gist1m", "S50")):
        t = TARGET[ds]
        for lab, meth, p in (("A0_original", "rnsm", sel[ds]), ("A2_perfollower", "rnsm_pa", sel[ds] + "," + A2),
                             ("A5_frozen", "rnsm_pa", sel[ds] + "," + frozen)):
            x = m[(m.data_id == ds) & (m.scenario == pid) & (m.method == meth) & (m.params == p)]
            if x.empty:
                continue
            r = {"dataset": ds, "pid": pid, "step": lab, "runs": len(x), "seeds": ",".join(str(int(s)) for s in sorted(x.seed))}
            for k in ("merge_seconds", t, "recall_at_ef80"):
                r[f"{k}_mean"] = x[k].mean()
                r[f"{k}_min"] = x[k].min()
                r[f"{k}_max"] = x[k].max()
                r[f"{k}_spread_rel"] = (x[k].max() - x[k].min()) / x[k].mean()
            rows.append(r)
    rp = pd.DataFrame(rows)
    if len(rp):
        base = rp[rp.step == "A0_original"].set_index(["dataset", "pid"])
        for col, src in (("speedup_mean_vs_original", "merge_seconds_mean"),):
            rp[col] = [base.loc[(x.dataset, x.pid), src] / getattr(x, src) if (x.dataset, x.pid) in base.index else np.nan
                       for x in rp.itertuples()]
        qcol = {ds: TARGET[ds] for ds in rp.dataset}
        rp["qps_mean_rel_original"] = [getattr(x, f"{qcol[x.dataset]}_mean") / base.loc[(x.dataset, x.pid), f"{qcol[x.dataset]}_mean"]
                                       for x in rp.itertuples()]
        rp["recall_mean_minus_original_points"] = [100 * (x.recall_at_ef80_mean - base.loc[(x.dataset, x.pid), "recall_at_ef80_mean"])
                                                   for x in rp.itertuples()]
        rp["freeze_quality_holds_on_mean"] = (rp.qps_mean_rel_original >= 0.98) & (rp.recall_mean_minus_original_points >= -0.3)
    rp.to_csv(ROOT / "results/phase5_extras_repeats.csv", index=False)
    print("== repeats\n", rp.round(4).to_string())

    # 4. GIST efL diagnostic (A4 check: RNSM recall at CM's QPS, CM selected efN 200)
    rows = []
    g = m[(m.data_id == "gist1m") & (m.scenario == "R50") & (m.seed == 100)]
    cm = g[(g.method == "cm") & (g.params == "efN=200")]
    if len(cm):
        cq = cm.iloc[0].qps_at_r90
        for _, x in g[(g.method == "rnsm") & g.params.str.startswith("efN=200,") & g.params.str.contains("krev=3")].iterrows():
            cc = c[(c.data_id == "gist1m") & (c.scenario == "R50") & (c.method == "rnsm") & (c.params == x.params)
                   & (c.seed.fillna(100) == 100)].sort_values("qps")
            rec = float(np.interp(cq, cc.qps.to_numpy(), cc.recall_at_10.to_numpy())) if len(cc) > 1 else np.nan
            cmc = c[(c.data_id == "gist1m") & (c.scenario == "R50") & (c.method == "cm") & (c.params == "efN=200")].sort_values("qps")
            cmrec = float(np.interp(cq, cmc.qps.to_numpy(), cmc.recall_at_10.to_numpy())) if len(cmc) > 1 else np.nan
            rows.append({"params": x.params, "merge_seconds": x.merge_seconds, "qps_at_r90": x.qps_at_r90,
                         "recall_at_ef80": x.recall_at_ef80, "rnsm_recall_at_cm_qps": rec, "cm_recall_at_cm_qps": cmrec,
                         "gap_points": 100 * (cmrec - rec), "cm_merge_seconds": cm.iloc[0].merge_seconds})
    ge = pd.DataFrame(rows)
    if len(ge):
        ge["efL"] = ge.params.str.extract(r"efL=(\d+)").astype(int)
        ge = ge.sort_values("efL")
    ge.to_csv(ROOT / "results/phase5_extras_gist_efl.csv", index=False)
    print("== GIST R50 efL diagnostic (efN 200, krev 3)\n", ge.round(4).to_string())

    # 5. GloVe FGIM
    g = m[(m.data_id == "glove100") & (m.scenario == "R50") & m.method.isin(["fgim", "fgim_rebuild", "hnswlib_rebuild", "cm", "rnsm"])]
    gf = g[["method", "params", "merge_seconds", "full_build_seconds", "qps_at_r90", "recall_at_ef80"]]
    gf.to_csv(ROOT / "results/phase5_extras_glove_fgim.csv", index=False)
    print("== GloVe R50\n", gf.round(4).to_string())

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, axs = plt.subplots(2, 3, figsize=(15, 8), squeeze=False)
        for j, ds in enumerate(("sift1m", "gist1m", "glove100")):
            t = TARGET[ds]
            for i, pid in enumerate(("R50", "S50")):
                ax = axs[i][j]
                g = m[(m.data_id == ds) & (m.scenario == pid) & (m.seed == 100)]
                cm = g[g.method == "cm"].sort_values("merge_seconds")
                ax.plot(cm.merge_seconds, cm[t], "o-", label="CM efN 32..200")
                for _, x in cm.iterrows():
                    ax.annotate(x.params, (x.merge_seconds, x[t]), fontsize=6)
                hmx = g[g.method == "hnsw_merger"].sort_values("merge_seconds")
                if len(hmx):
                    ax.plot(hmx.merge_seconds, hmx[t], "s--", label="HNSW-Merger")
                for lab, meth, p, mk in (("RNSM original", "rnsm", sel[ds], "^"), ("A2 per-follower", "rnsm_pa", sel[ds] + "," + A2, "v"),
                                         ("A5 frozen", "rnsm_pa", sel[ds] + "," + frozen, "D")):
                    x = g[(g.method == meth) & (g.params == p)]
                    if len(x):
                        ax.scatter(x.merge_seconds, x[t], marker=mk, s=40, label=lab)
                ax.set_title(f"{ds} {pid}", fontsize=9)
                ax.set_xlabel("merge seconds")
                ax.set_ylabel(t.replace("qps_at_r", "QPS at recall 0."))
                ax.legend(fontsize=6)
        fig.suptitle("Merge time vs search quality, CM efN sweep and RNSM variants (MEASURED)")
        fig.tight_layout()
        for ext in ("png", "pdf"):
            fig.savefig(ROOT / f"results/figures/phase5_cm_match.{ext}")
        plt.close(fig)
    except Exception as e:
        print("figure error", e)


if __name__ == "__main__":
    main()
