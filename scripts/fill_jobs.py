"""Job lists for the cases cut on 2026-12-06 (), in priority order:

  python -m scripts.fill_jobs --out-dir configs/jobs

q1_phase5.json  Phase 5 on every partition not run yet (GIST 6, DEEP 11, GloVe 10 + missing methods), graphs kept;
                the gated rnsm_pa (repair-min-small-share=0.3, post-hoc) on new partitions with small share < 0.3;
                graph exports for Phase 7 of partitions already measured: rerun as repeat 1 (seed 100), so the
                repeat-0 rows used by the reports stay untouched and the pair gives a run-to-run spread.
q3_phase3.json  Phase 3 instrumented runs (rnsm and cm with search logs) on DEEP and GloVe, 12 partitions.
"""
import argparse
import json
from pathlib import Path

from scripts.make_jobs import PIDS, efn_of, selected

ROOT = Path(__file__).resolve().parents[1]
SKEW = {"R90", "R99", "S90", "S99", "X90", "X99"}


def tag(params, seed, repeat):
    return (params.replace("=", "").replace(",", "_") or "default") + f"_s{seed}_r{repeat}"


def done(ds, pid, method, params, repeat=0):
    t = tag(params, 100, repeat)
    return any((ROOT / "results/raw" / ds / d / method / t / "eval.json").exists() for d in (pid, "_shared"))


def q1():
    sel = selected()
    pa = (ROOT / "results/phase4_frozen_pa.txt").read_text().strip()
    new, regraph = [], []
    for ds in ("gist1m", "deep1m", "glove100", "sift1m"):
        p = sel[ds]
        for m in ("hnswlib_rebuild", "fgim_rebuild"):
            j = dict(dataset=ds, pid="R50", method=m, params="", keep_graph=True)
            if done(ds, "R50", m, ""):
                g = ROOT / "results/raw" / ds / "_shared" / m / tag("", 100, 0) / "graph_level0.csr"
                if not g.exists():
                    regraph.append(dict(j, repeat=1))
            else:
                new.append(j)
        for pid in PIDS.split(","):
            meths = [("cm", f"efN={efn_of(p)}"), ("rnsm", p), ("rnsm_pa", p + "," + pa),
                     ("hnsw_merger", "lambda=4,alpha=1.05"), ("fgim", "sample_rate=0.3")]
            if pid in SKEW:
                meths.append(("rnsm_pa", p + "," + pa + ",repair-min-small-share=0.3"))
            for m, prm in meths:
                j = dict(dataset=ds, pid=pid, method=m, params=prm, keep_graph=True)
                if not done(ds, pid, m, prm):
                    new.append(j)
                elif "repair-min" not in prm:
                    g = ROOT / "results/raw" / ds / pid / m / tag(prm, 100, 0) / "graph_level0.csr"
                    if not g.exists():
                        regraph.append(dict(j, repeat=1))
    return new, regraph


def q3():
    sel = selected()
    J = []
    for pid in PIDS.split(","):
        for ds in ("deep1m", "glove100"):
            p = sel[ds]
            for m, prm in (("rnsm", p), ("cm", f"efN={efn_of(p)}")):
                if not (ROOT / "results/raw" / ds / pid / m / (tag(prm, 100, 0) + "_log") / "eval.json").exists():
                    J.append(dict(dataset=ds, pid=pid, method=m, params=prm, tag_suffix="_log",
                                  extra={"log-searches": "auto", "gt-sample": 2000}))
    return J


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default="configs/jobs")
    ap.add_argument("--no-regraph", action="store_true", help="skip graph re-exports (decision 12:20 UTC)")
    a = ap.parse_args()
    new, regraph = q1()
    if a.no_regraph:
        regraph = []
    # order: new Phase 5 cells first (GIST, DEEP, GloVe), then graph exports (SIFT, GIST, ...)
    out = Path(a.out_dir)
    json.dump(new + regraph, open(out / "q1_phase5.json", "w"), indent=1)
    j3 = q3()
    json.dump(j3, open(out / "q3_phase3.json", "w"), indent=1)
    from collections import Counter
    print("q1 new", len(new), Counter(j["dataset"] for j in new), "regraph", len(regraph), Counter(j["dataset"] for j in regraph))
    print("q3", len(j3))


if __name__ == "__main__":
    main()
