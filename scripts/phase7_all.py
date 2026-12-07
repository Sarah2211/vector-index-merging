"""Phase 7 checklist on every partition whose graphs are all kept (5 merges at repeat 0 with the Phase 5 parameters,
plus hnswlib_rebuild and fgim_rebuild graphs at repeat 0 or 1). SIFT and GloVe: full list; DEEP and GIST: short
list (--full 0: N1, N2, N6, H1, H2b, H4, H5). Runs that already have results/nsw_checklist/
<dataset>_<pid>.md are skipped. Workers are pinned to spare hyperthreads (default 92 to 95).

  python -m scripts.phase7_all [--cpus 92,93,94,95] [--datasets gist1m,deep1m,glove100,sift1m]
"""
import argparse
import json
import subprocess
import threading
import queue
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PIDS = "R50,R70,R90,R99,S50,S70,S90,S99,X50,X70,X90,X99".split(",")
FULL = {"sift1m": 1, "glove100": 1, "deep1m": 0, "gist1m": 0}


def tagp(p, r=0):
    return (p.replace("=", "").replace(",", "_") or "default") + f"_s100_r{r}"


def graph(ds, scen, method, params):
    for r in (0, 1):
        d = ROOT / "results/raw" / ds / scen / method / tagp(params, r)
        if (d / "graph_level0.csr").exists():
            return str(d.relative_to(ROOT))
    return None


def tasks(datasets):
    sel = json.load(open(ROOT / "results/phase2_selected_params.json"))
    pa = (ROOT / "results/phase4_frozen_pa.txt").read_text().strip()
    out = []
    for ds in datasets:
        p = sel[ds]; efn = p.split(",")[0].split("=")[1]
        rb, frb = graph(ds, "_shared", "hnswlib_rebuild", ""), graph(ds, "_shared", "fgim_rebuild", "")
        for pid in PIDS:
            if (ROOT / f"results/nsw_checklist/{ds}_{pid}.md").exists():
                continue
            runs = [graph(ds, pid, m, prm) for m, prm in (("cm", f"efN={efn}"), ("rnsm", p), ("rnsm_pa", p + "," + pa),
                                                           ("hnsw_merger", "lambda=4,alpha=1.05"), ("fgim", "sample_rate=0.3"))]
            if rb and frb and all(runs):
                out.append((ds, pid, rb, frb, ",".join(runs)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cpus", default="92,93,94,95")
    ap.add_argument("--datasets", default="gist1m,deep1m,glove100,sift1m")
    a = ap.parse_args()
    q = queue.Queue()
    for t in tasks(a.datasets.split(",")):
        q.put(t)
    print(q.qsize(), "partitions to check", flush=True)

    def worker(cpu):
        while True:
            try:
                ds, pid, rb, frb, runs = q.get_nowait()
            except queue.Empty:
                return
            log = ROOT / f"logs/phase7_{ds}_{pid}.log"
            rc = subprocess.run(["taskset", "-c", cpu, "python", "-m", "scripts.phase7_checklist", "--dataset", ds, "--pid", pid,
                                 "--rebuild", rb, "--fgim-rebuild", frb, "--runs", runs, "--full", str(FULL[ds])],
                                cwd=ROOT, stdout=open(log, "w"), stderr=subprocess.STDOUT).returncode
            print(f"phase7 {ds} {pid} rc={rc}", flush=True)

    ts = [threading.Thread(target=worker, args=(c,)) for c in a.cpus.split(",")]
    for t in ts:
        t.start()
    for t in ts:
        t.join()


if __name__ == "__main__":
    main()
