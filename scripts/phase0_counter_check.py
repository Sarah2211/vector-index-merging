"""Phase 0 step 5: HNSW-Merger with the thread-local counter patch vs the unpatched upstream
hnswlib. Same data, same seed, same threads: recall must be unchanged; report build/merge times.
Usage: python -m scripts.phase0_counter_check --n 100000 --dim 64 --threads 24 --out results/phase0"""
import argparse, json, subprocess, time
from pathlib import Path
import numpy as np
from src.datasets import make_synthetic  # noqa: F401 (kept for reference)
from src.io_utils import write_fbin, write_i64bin, read_i64mat
from src.plan2 import exact_gt, lane_prefix

ROOT = Path(__file__).resolve().parents[1]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=100000); ap.add_argument("--dim", type=int, default=64)
    ap.add_argument("--threads", type=int, default=24); ap.add_argument("--out", default="results/phase0")
    ap.add_argument("--lane", type=int, default=0)
    a = ap.parse_args()
    out = ROOT / a.out; work = ROOT / "work/phase0"; work.mkdir(parents=True, exist_ok=True); out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(7)
    centers = rng.normal(0, 3, size=(64, a.dim))
    lab = rng.integers(0, 64, size=a.n + 1000)
    x = (centers[lab] + rng.normal(0, 1, size=(a.n + 1000, a.dim))).astype(np.float32)
    base, q = x[:a.n], x[a.n:]
    gt = exact_gt(base, q, 10)
    perm = rng.permutation(a.n); s0, s1 = np.sort(perm[: a.n // 2]), np.sort(perm[a.n // 2:])
    write_fbin(work / "q.fbin", q)
    for i, ids in ((0, s0), (1, s1)):
        write_fbin(work / f"b{i}.fbin", base[ids]); write_i64bin(work / f"i{i}.i64bin", ids)
    rows = []
    for name in ("vim_hnswmerger_orig", "vim_hnswmerger"):
        rd = out / name; rd.mkdir(parents=True, exist_ok=True)
        cmd = lane_prefix(a.lane) + [str(ROOT / "build/cpp" / name), "--mode", "merge", "--out", str(rd), "--metric", "l2",
               "--base0", str(work / "b0.fbin"), "--ids0", str(work / "i0.i64bin"),
               "--base1", str(work / "b1.fbin"), "--ids1", str(work / "i1.i64bin"), "--queries", str(work / "q.fbin"),
               "--M", "16", "--efc", "200", "--k", "10", "--efs", "10,40,100,200", "--search-repeats", "3",
               "--search-warmup", "200", "--threads", str(a.threads), "--seed", "100", "--lambda", "4",
               "--alpha", "1.05", "--export-graph", "0"]
        t0 = time.time(); subprocess.run(cmd, check=True, stdout=open(rd / "driver.log", "w"), stderr=subprocess.STDOUT)
        res = json.loads((rd / "result.json").read_text())
        rec = {}
        for e in res["search"]:
            ids = read_i64mat(rd / f"search_ef{e['ef']}.i64mat")
            rec[e["ef"]] = float(np.mean([len(set(a_) & set(b_)) / 10 for a_, b_ in zip(ids, gt)]))
        rows.append({"binary": name, "shard_build_seconds": res["shard0_build_seconds"] + res["shard1_build_seconds"],
                     "merge_seconds": res["merge_seconds"], "distance_calls_merge": res["distance_calls_merge"],
                     "distance_calls_shard_builds": res["distance_calls_shard_builds"],
                     "recall_by_ef": rec, "qps_ef100": len(q) / float(np.median(next(e for e in res["search"] if e["ef"] == 100)["elapsed_seconds"])),
                     "wall_total": time.time() - t0})
        print(json.dumps(rows[-1]), flush=True)
    (out / "counter_check.json").write_text(json.dumps({"n": a.n, "dim": a.dim, "threads": a.threads, "rows": rows}, indent=2))

if __name__ == "__main__":
    main()
