"""Phase 3 (Layer 1): mechanism tables, cost-model fit, figures.

Reads the instrumented runs results/raw/<did>/<pid>/<method>/<tag>/ (result.json, searches.csv,
searches.csv.samples.csv) and partition.json; writes results/layer1/*.csv and figures.

Cost models, fitted per dataset on 50 percent of the logged searches of every
partition (random split, seed 0), tested on the other 50 percent:
  paper:  NDC_pivot = gamma                    NDC_slide = beta * d(p, y)
  ours:   NDC_pivot = a0 + a1 * sep(p)         NDC_slide = b0 + b1 * d(p, y) + b2 * g(y)
          sep(p) = distance from p to the target centroid / mean target point-centroid distance
          g(y)   = distance from y to the pivot's best target result
Predicted total search NDC per partition = sum over the test searches, scaled x2 (to all searches);
compared with the measured total of all logged searches. R^2 on test searches.
Usage: python -m scripts.phase3_analysis --datasets sift1m,gist1m --method rnsm --tag <tag>
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/layer1"


def lstsq(X, y):
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    return coef


def r2(y, yh):
    ss = ((y - y.mean()) ** 2).sum()
    return float(1 - ((y - yh) ** 2).sum() / ss) if ss > 0 else float("nan")


def load_run(did, pid, method, tag):
    rd = ROOT / "results/raw" / did / pid / method / tag
    res = json.loads((rd / "result.json").read_text())
    s = pd.read_csv(rd / "searches.csv") if (rd / "searches.csv").exists() else None
    smp = pd.read_csv(rd / "searches.csv.samples.csv") if (rd / "searches.csv.samples.csv").exists() else None
    pj = json.loads((ROOT / "datasets/partitions" / did / pid / "partition.json").read_text())
    return res, s, smp, pj


def q(v, p):
    return float(np.quantile(v, p)) if len(v) else float("nan")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datasets", default="sift1m,gist1m")
    ap.add_argument("--method", default="rnsm")
    ap.add_argument("--tag", default="auto", help="run tag, or auto = Phase 2 selected params per dataset + _s100_r0_log")
    ap.add_argument("--cm-tag", default="")
    ap.add_argument("--pids", default="R50,R70,R90,R99,S50,S70,S90,S99,X50,X70,X90,X99")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "figures").mkdir(exist_ok=True)
    mech, fits, preds = [], [], []
    sel = json.loads((ROOT / "results/phase2_selected_params.json").read_text())
    for did in a.datasets.split(","):
        tag = a.tag
        if tag == "auto":
            p = sel[did] if a.method == "rnsm" else "efN=" + sel[did].split("efN=")[1].split(",")[0]
            tag = p.replace("=", "").replace(",", "_") + "_s100_r0_log"
        runs = {}
        for pid in a.pids.split(","):
            try:
                runs[pid] = load_run(did, pid, a.method, tag)
            except FileNotFoundError:
                print(f"missing {did}/{pid}/{a.method}/{tag}")
        # ---------------- mechanism table
        for pid, (res, s, smp, pj) in runs.items():
            sep = pj["separation"]
            row = {"dataset": did, "pid": pid, "run_tag": tag, "small_share": pj["sizes"]["small"] / sum(pj["sizes"].values()),
                   "small_cross_knn_share": sep["small_cross_knn_share"], "big_cross_knn_share": sep["big_cross_knn_share"],
                   "centroid_separation": sep["centroid_separation"],
                   "merge_seconds": res["merge_seconds"], "merge_cpu_seconds": res["merge_cpu_seconds"],
                   "merge_ndc": res["distance_calls_merge"], "pivot_ratio": res["pivot_ratio"],
                   "num_pivots": res["num_pivots"], "num_followers": res["num_followers"]}
            for ph in ("assemble", "auto", "expansion", "pivot_selection", "merge", "upper", "target_repair"):
                row[f"phase_{ph}_seconds"] = res.get(f"phase_{ph}_seconds")
                row[f"phase_{ph}_ndc"] = res.get(f"phase_{ph}_ndc")
            tot = sum((row[f"phase_{ph}_seconds"] or 0) for ph in ("assemble", "expansion", "pivot_selection", "merge", "upper"))
            for ph in ("assemble", "expansion", "pivot_selection", "merge", "upper"):
                row[f"phase_{ph}_time_share"] = (row[f"phase_{ph}_seconds"] or 0) / tot if tot else None
            fd = res.get("follower_distance") or {}
            row.update({"fdist_median_over_max": fd.get("p50", np.nan) / fd["max"] if fd.get("max") else None,
                        "fdist_p99_over_max": fd.get("p99", np.nan) / fd["max"] if fd.get("max") else None,
                        "fdist_mean_over_max": fd.get("mean", np.nan) / fd["max"] if fd.get("max") else None,
                        "rkNN_skew": (res.get("reverse_count") or {}).get("skew"),
                        "followers_per_pivot_mean": (res.get("followers_per_pivot") or {}).get("mean"),
                        "cross_survival_share": res.get("cross_survival_share"),
                        "cross_kept_mean": res.get("cross_kept_mean"),
                        "target_zero_cross_share": res.get("target_zero_cross_share"),
                        "source_zero_cross_share": res.get("source_zero_cross_share"),
                        "target_list_overflows": res.get("target_list_overflows"),
                        "reverse_received_mean": (res.get("reverse_edges_received") or {}).get("mean"),
                        "reverse_received_p99": (res.get("reverse_edges_received") or {}).get("p99"),
                        "reverse_received_max": (res.get("reverse_edges_received") or {}).get("max"),
                        "source_knn_dist_median": (res.get("source_knn_distance") or {}).get("p50"),
                        "sample_follower_recall10_mean": (res.get("sample_follower_recall10") or {}).get("mean"),
                        "sample_pivot_recall10_mean": (res.get("sample_pivot_recall10") or {}).get("mean"),
                        "sample_pivot_best_over_nn_p50": (res.get("sample_pivot_best_over_nn") or {}).get("p50"),
                        "sample_follower_best_over_nn_p50": (res.get("sample_follower_best_over_nn") or {}).get("p50")})
            dec = res.get("cross_survival_by_distance_decile") or []
            for d in dec:
                row[f"survival_dec{d['decile']}"] = d["survival"]
            if s is not None:
                pv, fl = s[s.kind == 0], s[s.kind == 1]
                row.update({"pivot_ndc_mean": pv.ndc.mean(), "pivot_ndc_p50": q(pv.ndc, .5), "pivot_ndc_p90": q(pv.ndc, .9),
                            "pivot_sep_mean": pv.g.mean(), "slide_ndc_mean": fl.ndc.mean(), "slide_ndc_p50": q(fl.ndc, .5),
                            "slide_ndc_p90": q(fl.ndc, .9), "slide_dpy_mean": fl.d_py.mean(),
                            "corr_slide_ndc_dpy": float(np.corrcoef(fl.ndc, fl.d_py)[0, 1]) if len(fl) > 2 else None,
                            "corr_slide_ndc_g": float(np.corrcoef(fl.ndc, fl.g)[0, 1]) if len(fl) > 2 else None,
                            "corr_pivot_ndc_sep": float(np.corrcoef(pv.ndc, pv.g)[0, 1]) if len(pv) > 2 else None,
                            "search_ndc_total": float(s.ndc.sum())})
            if smp is not None:
                f = smp[smp.kind == "follower"]
                if len(f) > 2:
                    row["corr_slide_recall_nn_dist"] = float(np.corrcoef(f.recall10, f.nn_dist)[0, 1])
            mech.append(row)
        # ---------------- cost model fit (pooled per dataset)
        train, test = [], []
        rng = np.random.default_rng(0)
        for pid, (res, s, smp, pj) in runs.items():
            if s is None:
                continue
            s = s.copy()
            s["pid"] = pid
            m = rng.random(len(s)) < 0.5
            train.append(s[m])
            test.append(s[~m])
        if not train:
            continue
        tr, te = pd.concat(train), pd.concat(test)
        P, F = tr[tr.kind == 0], tr[tr.kind == 1]
        if len(F) < 10:  # CM: no followers, no cost model to fit
            continue
        gamma = float(P.ndc.mean())
        beta = float((F.ndc * F.d_py).sum() / max(1e-12, (F.d_py ** 2).sum()))  # no-intercept least squares
        acoef = lstsq(np.c_[np.ones(len(P)), P.g], P.ndc.values)
        b = lstsq(np.c_[np.ones(len(F)), F.d_py, F.g], F.ndc.values)
        # per-partition constant (simpler variant)
        gamma_pp = P.groupby("pid").ndc.mean().to_dict()

        def predict(df, model):
            pv = df.kind == 0
            out = np.zeros(len(df))
            if model == "paper":
                out[pv] = gamma
                out[~pv] = beta * df.d_py[~pv]
            elif model == "ours":
                out[pv] = acoef[0] + acoef[1] * df.g[pv]
                out[~pv] = b[0] + b[1] * df.d_py[~pv] + b[2] * df.g[~pv]
            elif model == "ours_gamma_per_partition":
                out[pv] = df.pid[pv].map(gamma_pp).values
                out[~pv] = b[0] + b[1] * df.d_py[~pv] + b[2] * df.g[~pv]
            return out

        for model in ("paper", "ours", "ours_gamma_per_partition"):
            yh = predict(te, model)
            pv = (te.kind == 0).values
            fits.append({"dataset": did, "model": model, "r2_all_test": r2(te.ndc.values, yh),
                         "r2_pivot_test": r2(te.ndc.values[pv], yh[pv]), "r2_slide_test": r2(te.ndc.values[~pv], yh[~pv]),
                         "gamma": gamma, "beta": beta, "a0": acoef[0], "a1": acoef[1], "b0": b[0], "b1": b[1], "b2": b[2],
                         "n_train": len(tr), "n_test": len(te)})
            for pid in runs:
                sub = te[te.pid == pid]
                if not len(sub):
                    continue
                full = runs[pid][1]
                pred_total = float(predict(sub, model).sum() * len(full) / len(sub))
                meas = float(full.ndc.sum())
                preds.append({"dataset": did, "pid": pid, "model": model, "predicted_search_ndc": pred_total,
                              "measured_search_ndc": meas, "relative_error": (pred_total - meas) / meas,
                              "measured_merge_ndc": runs[pid][0]["distance_calls_merge"]})
        # ---------------- figures
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots(1, 3, figsize=(15, 4))
            for pid, (res, s, smp, pj) in runs.items():
                if s is None:
                    continue
                fl = s[s.kind == 1]
                bins = np.quantile(fl.d_py, np.linspace(0, 1, 21))
                idx = np.clip(np.digitize(fl.d_py, bins) - 1, 0, 19)
                xs = [fl.d_py[idx == i].mean() for i in range(20)]
                ys = [fl.ndc[idx == i].mean() for i in range(20)]
                ax[0].plot(xs, ys, label=pid, lw=1)
                pv = s[s.kind == 0]
                ax[1].scatter(pj["separation"]["small_cross_knn_share"], pv.ndc.mean(), label=pid)
                ax[1].annotate(pid, (pj["separation"]["small_cross_knn_share"], pv.ndc.mean()), fontsize=7)
                bins = np.quantile(fl.g, np.linspace(0, 1, 21))
                idx = np.clip(np.digitize(fl.g, bins) - 1, 0, 19)
                ax[2].plot([fl.g[idx == i].mean() for i in range(20)], [fl.ndc[idx == i].mean() for i in range(20)], lw=1, label=pid)
            ax[0].set_xlabel("d(p, y) (L2)"); ax[0].set_ylabel("slide NDC (mean per bin)"); ax[0].legend(fontsize=6, ncol=2)
            ax[1].set_xlabel("small-shard cross 10-NN share (separation)"); ax[1].set_ylabel("pivot naive-search NDC (mean)")
            ax[2].set_xlabel("g(y) = d(y, pivot best result)"); ax[2].set_ylabel("slide NDC (mean per bin)")
            fig.suptitle(f"{did}: RNSM search costs per partition (MEASURED)")
            fig.tight_layout()
            for ext in ("png", "pdf"):
                fig.savefig(OUT / "figures" / f"{did}_search_costs.{ext}")
            plt.close(fig)
        except Exception as e:  # figures are optional
            print("figure error", e)
    md = pd.DataFrame(mech)
    md.to_csv(OUT / f"mechanism_{a.method}.csv", index=False)
    try:  # summary figure: mechanism metrics vs small-shard share, one line per distribution kind (R/S/X)
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        metrics = [c for c in ("pivot_ndc_mean", "slide_ndc_mean", "merge_ndc", "merge_seconds", "pivot_ratio",
                               "cross_survival_share", "target_zero_cross_share", "source_zero_cross_share",
                               "reverse_received_p99", "fdist_p99_over_max", "source_knn_dist_median",
                               "sample_follower_recall10_mean") if c in md and md[c].notna().any()]
        for did, g in md.groupby("dataset"):
            ncol = 4
            nrow = (len(metrics) + ncol - 1) // ncol
            fig, axs = plt.subplots(nrow, ncol, figsize=(4 * ncol, 3 * nrow))
            for ax, c in zip(axs.flat, metrics):
                for kind, gk in g.groupby(g.pid.str[0]):
                    gk = gk.sort_values("small_share", ascending=False)
                    ax.plot(gk.small_share, gk[c].astype(float), marker="o", label=kind)
                ax.set_title(c, fontsize=9); ax.set_xlabel("small shard share"); ax.legend(fontsize=7)
            for ax in list(axs.flat)[len(metrics):]:
                ax.axis("off")
            fig.suptitle(f"{did}: {a.method} mechanism vs partition shape (MEASURED; R random, S separated, X mixed)")
            fig.tight_layout()
            for ext in ("png", "pdf"):
                fig.savefig(OUT / "figures" / f"{did}_{a.method}_mechanism.{ext}")
            plt.close(fig)
    except Exception as e:
        print("summary figure error", e)
    pd.DataFrame(fits).to_csv(OUT / f"cost_model_fit_{a.method}.csv", index=False)
    pd.DataFrame(preds).to_csv(OUT / f"cost_model_partition_error_{a.method}.csv", index=False)
    print(pd.DataFrame(fits).to_string())
    if preds:
        print(pd.DataFrame(preds).pivot_table(index=["dataset", "pid"], columns="model", values="relative_error").round(3).to_string())


if __name__ == "__main__":
    main()
