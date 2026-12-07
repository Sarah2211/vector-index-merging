"""Job lists for Phases 3, 4, 5 from the Phase 2 selected parameters (results/phase2_selected_params.json).

  python -m scripts.make_jobs phase3 --datasets sift1m,gist1m
  python -m scripts.make_jobs phase4 --datasets sift1m,gist1m,glove100 --pids R50,S50
  python -m scripts.make_jobs phase5 --datasets sift1m,gist1m --pa "<frozen rnsm-pa extra params>"
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIDS = "R50,R70,R90,R99,S50,S70,S90,S99,X50,X70,X90,X99"


def selected():
    return json.loads((ROOT / "results/phase2_selected_params.json").read_text())


def efn_of(p):
    return re.search(r"efN=(\d+)", p).group(1)


def phase3(datasets, pids):
    sel = selected()
    J = []
    for pid in pids:  # interleave datasets so both lanes stay busy with mixed sizes
        for ds in datasets:
            p = sel[ds]
            J.append(dict(dataset=ds, pid=pid, method="rnsm", params=p, tag_suffix="_log",
                          extra={"log-searches": "auto", "gt-sample": 2000}))
            J.append(dict(dataset=ds, pid=pid, method="cm", params=f"efN={efn_of(p)}", tag_suffix="_log",
                          extra={"log-searches": "auto", "gt-sample": 2000}))
    return J


ABLATION = [  # cumulative order
    ("A1_global_q99", "efl-rule=global,efl-q=0.99"),
    ("A1b_global_q95", "efl-rule=global,efl-q=0.95"),
    ("A2_perfollower", "efl-rule=perfollower,efl-q=0.99"),
    ("A3_auto", "efl-rule=perfollower,efl-q=0.99,auto-params=1"),
    ("A4_repair", "efl-rule=perfollower,efl-q=0.99,auto-params=1,target-repair=1"),
    ("A5_skipexp_all", "efl-rule=perfollower,efl-q=0.99,auto-params=1,target-repair=1,skip-expansion=1"),
]


def phase4(datasets, pids, repeat=0, seed=100):
    sel = selected()
    J = []
    for ds in datasets:
        p = sel[ds]
        for pid in pids:
            J.append(dict(dataset=ds, pid=pid, method="rnsm", params=p, seed=seed, repeat=repeat))
            for name, sw in ABLATION:
                J.append(dict(dataset=ds, pid=pid, method="rnsm_pa", params=p + "," + sw, seed=seed, repeat=repeat))
    return J


def phase5(datasets, pids, pa, keep_graph_pids=()):
    sel = selected()
    J = []
    for ds in datasets:
        p = sel[ds]
        J.append(dict(dataset=ds, pid="R50", method="hnswlib_rebuild", keep_graph=True))
        J.append(dict(dataset=ds, pid="R50", method="fgim_rebuild", keep_graph=True))
        for pid in pids:
            kg = pid in keep_graph_pids
            J += [dict(dataset=ds, pid=pid, method="cm", params=f"efN={efn_of(p)}", keep_graph=kg),
                  dict(dataset=ds, pid=pid, method="rnsm", params=p, keep_graph=kg),
                  dict(dataset=ds, pid=pid, method="rnsm_pa", params=p + "," + pa, keep_graph=kg),
                  dict(dataset=ds, pid=pid, method="hnsw_merger", params="lambda=4,alpha=1.05", keep_graph=kg),
                  dict(dataset=ds, pid=pid, method="fgim", params="sample_rate=0.3", keep_graph=kg)]
    return J


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("phase")
    ap.add_argument("--datasets", default="sift1m,gist1m")
    ap.add_argument("--pids", default=PIDS)
    ap.add_argument("--pa", default="")
    ap.add_argument("--repeat", type=int, default=0)
    ap.add_argument("--seed", type=int, default=100)
    ap.add_argument("--keep-graph-pids", default="")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    ds, pids = a.datasets.split(","), a.pids.split(",")
    if a.phase == "phase3":
        J = phase3(ds, pids)
    elif a.phase == "phase4":
        J = phase4(ds, pids, a.repeat, a.seed)
    elif a.phase == "phase5":
        J = phase5(ds, pids, a.pa, a.keep_graph_pids.split(","))
    else:
        raise SystemExit("unknown phase")
    Path(a.out).write_text(json.dumps(J, indent=1))
    print(f"{len(J)} jobs -> {a.out}")


if __name__ == "__main__":
    main()
