"""Phase 2: grid selection and validation ratios vs the paper.

Selection rules (written before looking at the results, applied mechanically):
  ef_N: smallest ef_N in {64,128,200} whose CM QPS at recall 0.95 is within 2 percent of the best CM QPS@0.95
        (all three CM runs); CM at that ef_N is the reference.
  RNSM: among RNSM runs with that ef_N, the fastest merge (wall seconds) whose QPS@0.95 is >= 0.98 x CM's.
Tuning cost = sum of merge seconds of every CM and RNSM grid run (searches excluded).
Paper (REPORTED, Table 4 of arXiv 2602.17099 v2): CM/RNSM merge time SIFT 1.42, DEEP 1.38, GIST 1.26;
rebuild/RNSM 7.2 to 9.9.
Usage: python -m scripts.phase2_select --datasets sift1m,deep1m,gist1m [--pid R50]
"""
import argparse
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PAPER = {"sift1m": 1.42, "deep1m": 1.38, "gist1m": 1.26}


def recall_at_qps(curves, did, method, params, qps):
    """Check: recall@10 of a run at a given QPS, linear interpolation on its ef curve (QPS falls as
    ef grows). None if qps is outside the measured range."""
    c = curves[(curves.data_id == did) & (curves.scenario == "R50") & (curves.method == method) & (curves.params == params)]
    c = c[c.delete_pattern.isna()].sort_values("ef")
    q, r = c.qps.to_numpy(), c.recall_at_10.to_numpy()
    for i in range(len(c) - 1):
        if q[i] >= qps >= q[i + 1]:
            t = (q[i] - qps) / (q[i] - q[i + 1]) if q[i] != q[i + 1] else 0.0
            return float(r[i] + t * (r[i + 1] - r[i]))
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datasets", default="sift1m,deep1m,gist1m")
    ap.add_argument("--pid", default="R50")
    a = ap.parse_args()
    m = pd.read_csv(ROOT / "results/processed/measurements.csv", low_memory=False)
    m = m[m["params"].notna() | m["method"].isin(["hnswlib_rebuild", "fgim_rebuild"])]
    curves = pd.read_csv(ROOT / "results/processed/search_curves.csv", low_memory=False)
    out, sel = [], {}
    for did in a.datasets.split(","):
        d = m[(m.data_id == did) & (m.scenario == a.pid)]  # rebuild rows are recorded under the pid too
        d = d[d.delete_pattern.isna() | (d.delete_pattern == "")] if "delete_pattern" in d else d
        cm = d[d.method == "cm"].copy()
        rn = d[d.method == "rnsm"].copy()
        if cm.empty:
            print(f"{did}: no CM rows")
            continue
        cm["efN"] = cm.params.str.extract(r"efN=(\d+)").astype(int)
        rn["efN"] = rn.params.str.extract(r"efN=(\d+)").astype(float)
        # target recall: 0.95, or 0.90 if some CM run never reaches 0.95 (GIST); recorded in the output
        tcol = "qps_at_r95" if cm.qps_at_r95.notna().all() else "qps_at_r90"
        best = cm[tcol].max()
        ok = cm[cm[tcol] >= 0.98 * best].sort_values("efN")
        ref = ok.iloc[0]
        efN = int(ref.efN)
        cand = rn[(rn.efN == efN) & (rn[tcol] >= 0.98 * ref[tcol])].sort_values("merge_seconds")
        rule = "fastest within 2 percent of CM"
        if cand.empty and not rn[rn.efN == efN].empty:
            # fallback (added 2026-12-06 01:58 UTC after the first SIFT runs showed every RNSM run below the 2 percent
            # band, before the grids finished): the RNSM run with the highest QPS at the target recall, i.e. the
            # closest to CM quality. The QPS gap to CM is reported next to it.
            cand = rn[rn.efN == efN].sort_values(tcol, ascending=False)
            rule = "FALLBACK: no run within 2 percent of CM; highest QPS at target"
        tuning = float(cm.merge_seconds.sum() + rn.merge_seconds.sum())
        rb = d[d.method == "hnswlib_rebuild"]
        fr = d[d.method == "fgim_rebuild"]
        hm = d[(d.method == "hnsw_merger") & (d.params == "lambda=4,alpha=1.05")]
        fg = d[d.method == "fgim"]
        res = {"dataset": did, "pid": a.pid, "selection_target": tcol, "cm_efN": efN, "cm_params": ref.params, "cm_merge_s": ref.merge_seconds,
               "cm_merge_cpu_s": ref.merge_cpu_seconds, "cm_merge_ndc": ref.distance_calls_merge,
               "cm_qps_r95": ref.qps_at_r95, "cm_qps_r90": ref.qps_at_r90, "cm_recall_ef80": ref.recall_at_ef80, "n_cm_runs": len(cm),
               "n_rnsm_runs": len(rn), "tuning_merge_seconds_total": tuning}
        if not cand.empty:
            r = cand.iloc[0]
            sel[did] = r.params
            res.update({"rnsm_rule": rule, "rnsm_qps_rel_cm": r[tcol] / ref[tcol], "rnsm_params": r.params, "rnsm_merge_s": r.merge_seconds, "rnsm_merge_cpu_s": r.merge_cpu_seconds,
                        "rnsm_merge_ndc": r.distance_calls_merge, "rnsm_qps_r95": r.qps_at_r95, "rnsm_qps_r90": r.qps_at_r90,
                        "rnsm_recall_ef80": r.recall_at_ef80, "rnsm_pivot_ratio": r.get("pivot_ratio"),
                        "ratio_cm_over_rnsm_time": ref.merge_seconds / r.merge_seconds,
                        "ratio_cm_over_rnsm_ndc": ref.distance_calls_merge / r.distance_calls_merge,
                        "paper_cm_over_rnsm_time_REPORTED": PAPER.get(did),
                        "rnsm_ndc_r95_rel_cm": r.ndc_at_r95 / ref.ndc_at_r95 if "ndc_at_r95" in r else None})
            tgt = 0.95 if tcol == "qps_at_r95" else 0.90
            rq = recall_at_qps(curves, did, "rnsm", r.params, ref[tcol])
            res.update({"cm_qps_at_target": ref[tcol], "target_recall": tgt, "rnsm_recall_at_cm_qps": rq,
                        "A4_recall_gap_points": None if rq is None else 100 * (tgt - rq),
                        "A4_within_0p5_points": None if rq is None else bool(100 * (tgt - rq) <= 0.5)})
            for ph in ("expansion", "pivot_selection", "merge", "upper", "assemble"):
                res[f"rnsm_share_{ph}"] = r.get(f"phase_{ph}_seconds") / r.merge_seconds if r.merge_seconds else None
            if not rb.empty:
                res["hnswlib_rebuild_s"] = rb.iloc[0].full_build_seconds
                res["ratio_rebuild_over_cm"] = rb.iloc[0].full_build_seconds / ref.merge_seconds
                res["ratio_rebuild_over_rnsm"] = rb.iloc[0].full_build_seconds / r.merge_seconds
                res["rebuild_qps_r95"] = rb.iloc[0].qps_at_r95
                res["rebuild_qps_r90"] = rb.iloc[0].qps_at_r90
                res["rebuild_recall_ef80"] = rb.iloc[0].recall_at_ef80
            if not hm.empty:
                res["hnsw_merger_s"] = hm.iloc[0].merge_seconds
                res["hnsw_merger_qps_r95"] = hm.iloc[0].qps_at_r95
                res["hnsw_merger_qps_r90"] = hm.iloc[0].qps_at_r90
                res["hnsw_merger_recall_ef80"] = hm.iloc[0].recall_at_ef80
                res["hnsw_merger_ndc"] = hm.iloc[0].distance_calls_merge
                res["hnsw_merger_qps_rel_cm"] = hm.iloc[0][tcol] / ref[tcol]
                res["ratio_hm_over_rnsm_time"] = hm.iloc[0].merge_seconds / r.merge_seconds
            if not fg.empty:
                res["fgim_s"] = fg.iloc[0].merge_seconds
                res["fgim_qps_r95"] = fg.iloc[0].qps_at_r95
                res["fgim_qps_r90"] = fg.iloc[0].qps_at_r90
                res["fgim_recall_ef80"] = fg.iloc[0].recall_at_ef80
                res["fgim_qps_rel_cm"] = fg.iloc[0][tcol] / ref[tcol]
            if not fr.empty:
                res["fgim_rebuild_s"] = fr.iloc[0].full_build_seconds
                res["fgim_rebuild_qps_r95"] = fr.iloc[0].qps_at_r95
                res["fgim_rebuild_qps_r90"] = fr.iloc[0].qps_at_r90
        else:
            res["rnsm_params"] = "NONE within 2 percent of CM QPS@0.95"
        out.append(res)
        # grid table
        g = rn.sort_values(["efN", "merge_seconds"])[["params", "merge_seconds", "merge_cpu_seconds", "distance_calls_merge",
                                                       "pivot_ratio", "qps_at_r90", "qps_at_r95", "recall_at_ef80"]]
        g.to_csv(ROOT / f"results/phase2_grid_{did}.csv", index=False)
    pd.DataFrame(out).to_csv(ROOT / "results/phase2_validation.csv", index=False)
    (ROOT / "results/phase2_selected_params.json").write_text(json.dumps(sel, indent=2))
    print(pd.DataFrame(out).T.to_string())


if __name__ == "__main__":
    main()
