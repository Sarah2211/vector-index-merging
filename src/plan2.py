"""New plan (partition-aware and deletion-aware merging): data, partitions, runs.

Commands (python -m src.plan2 <cmd> ...):
  prepare     --dataset sift1m|gist1m|deep1m|glove100
  partitions  --dataset D [--ids R50,S50,...]
  run         --dataset D --pid R50 --method M [--params k=v,...] [--seed 100] [--repeat 0] [--lane 0]
  summary     print the partition sanity table (results/partitions_summary.csv)

Layout
  datasets/processed/<did>/base.fbin, queries.fbin, gt.npy (int32, nq x 100), meta.json
  datasets/partitions/<did>/<pid>/shard0.npy (big), shard1.npy (small), partition.json
  work/<did>/<pid>/shard{0,1}.fbin, ids{0,1}.i64bin, hnsw_M16_efc200_s<seed>_shard{0,1}.idx
  results/raw/<did>/<pid|_shared>/<method>/<tag>/result.json, eval.json
Rows go to results/processed/measurements.csv and search_curves.csv (same files as the
older study; new columns added, key extended).
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import shlex
import shutil
import subprocess
import sys
import time

import numpy as np

from .evaluation import per_query_recall
from .io_utils import read_fbin, read_fvecs, read_ivecs, read_i64mat, write_fbin, write_i64bin
from .runner import upsert_rows

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build/cpp"
MEASUREMENTS = ROOT / "results/processed/measurements.csv"
CURVES = ROOT / "results/processed/search_curves.csv"

M_HNSW, EFC = 16, 200
EFS = [10, 20, 40, 80, 120, 200, 300, 400]
THREADS = int(os.environ.get("VIM_THREADS", "24"))
PIDS = ["R50", "R70", "R90", "R99", "S50", "S70", "S90", "S99", "X50", "X70", "X90", "X99"]
SMALL_PCT = {"50": 50, "70": 30, "90": 10, "99": 1}
DATASETS = {
    "sift1m": {"seed": 1101, "metric": "l2", "dim": 128},
    "gist1m": {"seed": 1102, "metric": "l2", "dim": 960},
    "deep1m": {"seed": 1103, "metric": "l2", "dim": 96, "normalize": True},
    "glove100": {"seed": 1104, "metric": "cosine", "dim": 100, "normalize": True},
}

KEY = ["data_id", "scenario", "method", "params", "seed", "repeat", "delete_pattern", "delete_rate", "round"]
BASE_FIELDS = ["dataset", "data_id", "scenario", "method", "params", "seed", "repeat", "delete_pattern",
               "delete_rate", "round", "lane", "num_vectors", "dim", "num_queries", "shard0_size", "shard1_size",
               "M", "ef_construction", "build_threads", "merge_seconds", "merge_cpu_seconds", "distance_calls_merge",
               "full_build_seconds", "qps_at_r90", "qps_at_r95", "qps_at_r99", "ndc_at_r90", "ndc_at_r95",
               "ndc_at_r99", "recall_at_ef80", "recall_at_ef80_q_small", "recall_at_ef80_q_big",
               "recall_at_ef80_q_mixed", "max_recall", "run_dir", "timestamp", "notes"]
CURVE_FIELDS = ["dataset", "data_id", "scenario", "method", "params", "seed", "repeat", "delete_pattern",
                "delete_rate", "round", "ef", "recall_at_10", "qps", "median_search_seconds", "ndc_per_query",
                "recall_at_10_q_small", "recall_at_10_q_big", "recall_at_10_q_mixed",
                "num_queries_small", "num_queries_big", "num_queries_mixed"]


import fcntl
from contextlib import contextmanager


@contextmanager
def file_lock(name):
    """Inter-process lock (two lanes may run at once)."""
    lockdir = ROOT / "work/locks"
    lockdir.mkdir(parents=True, exist_ok=True)
    with open(lockdir / (name.replace("/", "_") + ".lock"), "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)


def log(msg):
    print(time.strftime("%H:%M:%S"), msg, flush=True)


def pdir(did):
    return ROOT / "datasets/processed" / did


# ------------------------------------------------------------------ data
def _faiss_topk(base, queries, k, exclude_self_ids=None):
    import faiss
    d = base.shape[1]
    index = faiss.IndexFlatL2(d)
    for s in range(0, len(base), 200_000):
        index.add(np.ascontiguousarray(base[s:s + 200_000], dtype=np.float32))
    kk = k + (1 if exclude_self_ids is not None else 0)
    D, I = index.search(np.ascontiguousarray(queries, dtype=np.float32), kk)
    if exclude_self_ids is not None:
        out = np.empty((len(queries), k), dtype=np.int64)
        for i in range(len(queries)):
            row = I[i][I[i] != exclude_self_ids[i]]
            out[i] = row[:k]
        return out
    return I.astype(np.int64)


def exact_gt(base, queries, k=100, alive=None):
    """Exact top-k (L2). With `alive` (bool mask), only live vectors are candidates."""
    if alive is None:
        return _faiss_topk(base, queries, k).astype(np.int32)
    live_ids = np.flatnonzero(alive)
    sub = _gather(base, live_ids)
    I = _faiss_topk(sub, queries, k)
    return live_ids[I].astype(np.int32)


def _gather(base, ids, chunk=200_000):
    out = np.empty((len(ids), base.shape[1]), dtype=np.float32)
    for s in range(0, len(ids), chunk):
        out[s:s + chunk] = base[ids[s:s + chunk]]
    return out


def _normalize(x):
    n = np.linalg.norm(x, axis=1, keepdims=True)
    n[n == 0] = 1
    return (x / n).astype(np.float32)


def prepare(dataset):
    raw = ROOT / "datasets/raw"
    out = pdir(dataset)
    out.mkdir(parents=True, exist_ok=True)
    cfg = DATASETS[dataset]
    shipped = None
    if dataset == "sift1m":
        base = read_fvecs(raw / "sift1m/sift_base.fvecs")
        q = read_fvecs(raw / "sift1m/sift_query.fvecs")
        shipped = read_ivecs(raw / "sift1m/sift_groundtruth.ivecs")
    elif dataset == "gist1m":
        base = read_fvecs(raw / "gist1m/gist_base.fvecs")
        q = read_fvecs(raw / "gist1m/gist_query.fvecs")
        shipped = read_ivecs(raw / "gist1m/gist_groundtruth.ivecs")
    elif dataset == "deep1m":
        import h5py
        with h5py.File(raw / "deep/deep-image-96-angular.hdf5", "r") as f:
            base = np.asarray(f["train"][:1_000_000], dtype=np.float32)
            q = np.asarray(f["test"][:10_000], dtype=np.float32)
    elif dataset == "glove100":
        import h5py
        with h5py.File(raw / "glove100/glove-100-angular.hdf5", "r") as f:
            base = np.asarray(f["train"][:], dtype=np.float32)
            q = np.asarray(f["test"][:10_000], dtype=np.float32)
    else:
        raise ValueError(dataset)
    if cfg.get("normalize"):
        norms = np.linalg.norm(base[:10000], axis=1)
        log(f"[{dataset}] norm before normalisation: min {norms.min():.4f} max {norms.max():.4f}")
        base, q = _normalize(base), _normalize(q)
    base = np.ascontiguousarray(base, dtype=np.float32)
    q = np.ascontiguousarray(q, dtype=np.float32)
    log(f"[{dataset}] base {base.shape}, queries {q.shape}; computing exact top-100 with faiss")
    t0 = time.time()
    gt = exact_gt(base, q, 100)
    gt_s = time.time() - t0
    meta = {"dataset": dataset, "num_vectors": int(len(base)), "dim": int(base.shape[1]),
            "num_queries": int(len(q)), "metric": cfg["metric"], "driver_metric": "l2",
            "normalized": bool(cfg.get("normalize", False)), "gt_k": 100, "gt_seconds": gt_s}
    if shipped is not None:
        kk = min(shipped.shape[1], 100)
        same_top1 = float((shipped[:, 0] == gt[:, 0]).mean())
        rec = float(np.mean([len(set(shipped[i, :kk]) & set(gt[i, :kk])) / kk for i in range(len(q))]))
        meta["shipped_gt_top1_agreement"] = same_top1
        meta["shipped_gt_topk_overlap"] = rec
        log(f"[{dataset}] shipped ground truth: top-1 agreement {same_top1:.5f}, top-{kk} overlap {rec:.5f}")
    write_fbin(out / "base.fbin", base)
    write_fbin(out / "queries.fbin", q)
    np.save(out / "gt.npy", gt)
    (out / "meta.json").write_text(json.dumps(meta, indent=2))
    log(f"[{dataset}] prepared in {out}")


def load(did, mmap=True):
    base = read_fbin(pdir(did) / "base.fbin", mmap=mmap)
    q = read_fbin(pdir(did) / "queries.fbin")
    gt = np.load(pdir(did) / "gt.npy")
    meta = json.loads((pdir(did) / "meta.json").read_text())
    return base, q, gt, meta


# ------------------------------------------------------------ partitions
def s_projection(base, seed, sample=100_000):
    """S recipe: 2-means on a 100k sample (seed per dataset, shared by all S/X ids), projection of every point
    on the centroid axis (relative to the midpoint of the two centroids)."""
    from sklearn.cluster import MiniBatchKMeans
    n = len(base)
    srng = np.random.default_rng(seed)
    idx = np.sort(srng.choice(n, size=min(sample, n), replace=False))
    km = MiniBatchKMeans(n_clusters=2, random_state=seed, batch_size=4096, n_init=5, max_iter=100,
                         reassignment_ratio=0.0).fit(np.asarray(base[idx], dtype=np.float32))
    c0, c1 = km.cluster_centers_
    axis = (c1 - c0) / np.linalg.norm(c1 - c0)
    proj = np.empty(n, dtype=np.float64)
    for a in range(0, n, 200_000):
        proj[a:a + 200_000] = (np.asarray(base[a:a + 200_000], dtype=np.float64) - (c0 + c1) / 2) @ axis
    return proj


def make_rsx(base, pid, seed, sample=100_000):
    """R / S / X partitions. Returns (big_ids, small_ids, recipe)."""
    from sklearn.cluster import MiniBatchKMeans
    n = len(base)
    kind, size = pid[0], pid[1:]
    s = int(round(n * SMALL_PCT[size] / 100.0))
    rng = np.random.default_rng(seed + 7919 * PIDS.index(pid))
    if kind == "R":
        perm = rng.permutation(n)
        small, big = np.sort(perm[:s]), np.sort(perm[s:])
        return big, small, {"recipe": "random permutation, first s to the small shard"}
    proj = s_projection(base, seed, sample)
    order = np.argsort(-proj, kind="stable")
    small = np.sort(order[:s])
    big = np.sort(order[s:])
    recipe = {"recipe": "2-means on 100k sample, projection on centroid axis, top s by projection = small shard",
              "projection_threshold": float(proj[order[s - 1]])}
    if kind == "X":
        m = int(round(0.25 * s))
        out_small = rng.choice(small, size=m, replace=False)
        in_big = rng.choice(big, size=m, replace=False)
        small = np.sort(np.concatenate([np.setdiff1d(small, out_small), in_big]))
        big = np.sort(np.concatenate([np.setdiff1d(big, in_big), out_small]))
        recipe = {"recipe": "S, then 25 percent of the small shard swapped with random big-shard points",
                  "swapped": int(m)}
    return big, small, recipe


def knn_pool(did, base, seed, pool=60_000, k=10):
    """Exact 10-NN (excluding self) of a fixed random pool of base points, computed once per dataset
    and reused by every partition's separation measurement."""
    f = pdir(did) / f"knn_pool{pool}.npz"
    if f.exists():
        z = np.load(f)
        return z["ids"], z["nn"]
    rng = np.random.default_rng(seed + 17)
    ids = np.sort(rng.choice(len(base), size=min(pool, len(base)), replace=False))
    t0 = time.time()
    nn = _faiss_topk(base, _gather(base, ids), k, exclude_self_ids=ids)
    np.savez(f, ids=ids, nn=nn)
    log(f"[{did}] exact 10-NN of a {len(ids)}-point pool in {time.time() - t0:.0f}s")
    return ids, nn


def measure_separation(base, big, small, seed, pool_ids, pool_nn, per_shard=20_000, k=10):
    n = len(base)
    lookup = np.zeros(n, dtype=np.int8)
    lookup[small] = 1
    rng = np.random.default_rng(seed)
    out = {"sample_source": "fixed random pool of base points with exact 10-NN; per shard the pool points "
                            "inside the shard, at most 20,000"}
    pl = lookup[pool_ids]
    for name, ids, sid in (("big", big, 0), ("small", small, 1)):
        rows = np.flatnonzero(pl == sid)
        if len(rows) > per_shard:
            rows = np.sort(rng.choice(rows, size=per_shard, replace=False))
        cross = (lookup[pool_nn[rows, :k]] != sid).mean(axis=1)
        out[f"{name}_cross_knn_share"] = float(cross.mean()) if len(rows) else None
        out[f"{name}_cross_knn_share_random_expectation"] = float((n - len(ids)) / (n - 1))
        out[f"{name}_sampled"] = int(len(rows))
    xs = _gather(base, np.sort(rng.choice(small, size=min(20000, len(small)), replace=False))).astype(np.float64)
    xb = _gather(base, np.sort(rng.choice(big, size=min(20000, len(big)), replace=False))).astype(np.float64)
    cs, cb = xs.mean(0), xb.mean(0)
    rs = np.linalg.norm(xs - cs, axis=1).mean()
    rb = np.linalg.norm(xb - cb, axis=1).mean()
    out["centroid_distance"] = float(np.linalg.norm(cs - cb))
    out["small_mean_point_centroid_distance"] = float(rs)
    out["big_mean_point_centroid_distance"] = float(rb)
    out["centroid_separation"] = float(np.linalg.norm(cs - cb) / ((rs + rb) / 2))
    return out


def query_groups(gt, small_lookup, k=10):
    """Per query: count of its true top-k in the small shard -> 'small' (all), 'big' (none), 'mixed'."""
    c = small_lookup[gt[:, :k]].sum(axis=1)
    return np.where(c == k, "small", np.where(c == 0, "big", "mixed"))


def partitions(dataset, ids=None):
    base, q, gt, meta = load(dataset)
    seed = DATASETS[dataset]["seed"]
    pool_ids, pool_nn = knn_pool(dataset, base, seed)
    rows = []
    for pid in (ids or PIDS):
        out = ROOT / "datasets/partitions" / dataset / pid
        if (out / "partition.json").exists():
            pj = json.loads((out / "partition.json").read_text())
            rows.append(_summary_row(dataset, pid, pj))
            log(f"[{dataset}/{pid}] exists")
            continue
        t0 = time.time()
        big, small, recipe = make_rsx(base, pid, seed)
        assert len(np.intersect1d(big, small)) == 0 and len(big) + len(small) == len(base)
        sep = measure_separation(base, big, small, seed, pool_ids, pool_nn)
        lookup = np.zeros(len(base), dtype=np.int8)
        lookup[small] = 1
        g = query_groups(gt, lookup)
        pj = {"dataset": dataset, "pid": pid, "seed": seed, "shard0": "big", "shard1": "small",
              "sizes": {"big": int(len(big)), "small": int(len(small))}, **recipe, "separation": sep,
              "query_groups": {x: int((g == x).sum()) for x in ("small", "big", "mixed")},
              "seconds": time.time() - t0}
        out.mkdir(parents=True, exist_ok=True)
        np.save(out / "shard0.npy", big.astype(np.int64))
        np.save(out / "shard1.npy", small.astype(np.int64))
        (out / "partition.json").write_text(json.dumps(pj, indent=2))
        rows.append(_summary_row(dataset, pid, pj))
        log(f"[{dataset}/{pid}] small={len(small)} cross(small)={sep['small_cross_knn_share']:.4f} "
            f"cross(big)={sep['big_cross_knn_share']:.4f} groups={pj['query_groups']} ({time.time() - t0:.0f}s)")
    upsert_rows(ROOT / "results/partitions_summary.csv", rows, ["dataset", "pid"], list(rows[0].keys()))


def _summary_row(dataset, pid, pj):
    s = pj["separation"]
    return {"dataset": dataset, "pid": pid, "big": pj["sizes"]["big"], "small": pj["sizes"]["small"],
            "small_cross_knn_share": round(s["small_cross_knn_share"], 5),
            "small_random_expectation": round(s["small_cross_knn_share_random_expectation"], 5),
            "big_cross_knn_share": round(s["big_cross_knn_share"], 5),
            "big_random_expectation": round(s["big_cross_knn_share_random_expectation"], 5),
            "centroid_separation": round(s["centroid_separation"], 4),
            "small_spread": round(s["small_mean_point_centroid_distance"], 4),
            "big_spread": round(s["big_mean_point_centroid_distance"], 4),
            "q_small": pj["query_groups"]["small"], "q_big": pj["query_groups"]["big"],
            "q_mixed": pj["query_groups"]["mixed"]}


def load_partition(did, pid):
    p = ROOT / "datasets/partitions" / did / pid
    return np.load(p / "shard0.npy"), np.load(p / "shard1.npy"), json.loads((p / "partition.json").read_text())


# ------------------------------------------------------------------ runs
def lane_prefix(lane):
    """24 physical cores of one NUMA node (first hardware thread of each core), memory on that node."""
    cpus = os.environ.get(f"VIM_LANE{lane}_CPUS")
    if not cpus:
        cpus = ",".join(str(c) for c in range(lane, 48, 2))  # node0: 0,2,..,46 ; node1: 1,3,..,47
    return ["numactl", f"--physcpubind={cpus}", f"--membind={lane}"]


def run_cmd(cmd, log_path):
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "w") as f:
        f.write("$ " + " ".join(shlex.quote(c) for c in cmd) + "\n\n")
        f.flush()
        p = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT)
    if p.returncode != 0:
        raise RuntimeError(f"command failed ({p.returncode}), log {log_path}:\n" + log_path.read_text()[-3000:])


def shard_files(did, pid):
    with file_lock(f"files_{did}_{pid}"):
        return _shard_files(did, pid)


def _shard_files(did, pid):
    w = ROOT / "work" / did / pid
    f = {"base0": w / "shard0.fbin", "base1": w / "shard1.fbin", "ids0": w / "ids0.i64bin", "ids1": w / "ids1.i64bin"}
    if all(p.exists() for p in f.values()):
        return f
    w.mkdir(parents=True, exist_ok=True)
    big, small, _ = load_partition(did, pid)
    base = read_fbin(pdir(did) / "base.fbin", mmap=True)
    write_fbin(f["base0"], _gather(base, big))
    write_fbin(f["base1"], _gather(base, small))
    write_i64bin(f["ids0"], big)
    write_i64bin(f["ids1"], small)
    return f


def ensure_shards(did, pid, seed, lane):
    """hnswlib shard indexes, built once per partition and seed (timing copy, M=16, efC=200)."""
    f = shard_files(did, pid)
    w = ROOT / "work" / did / pid
    with file_lock(f"shards_{did}_{pid}_{seed}"):
        return _ensure_shards(did, pid, seed, lane, f, w)


def _ensure_shards(did, pid, seed, lane, f, w):
    out = {}
    for s in (0, 1):
        idx = w / f"hnsw_M{M_HNSW}_efc{EFC}_s{seed}_shard{s}.idx"
        out[s] = idx
        if idx.exists():
            continue
        rd = ROOT / "results/raw" / did / pid / "_shards" / f"s{seed}_shard{s}"
        rd.mkdir(parents=True, exist_ok=True)
        cmd = lane_prefix(lane) + [str(BUILD / "vim_rnsm"), "--mode", "build-shard", "--out", str(rd),
                                   "--base", str(f[f"base{s}"]), "--ids", str(f[f"ids{s}"]), "--M", str(M_HNSW),
                                   "--efc", str(EFC), "--seed", str(seed), "--threads", str(THREADS),
                                   "--save", str(idx) + ".tmp"]
        log(f"[{did}/{pid}] building shard {s} (seed {seed})")
        run_cmd(cmd, rd / "driver.log")
        os.replace(str(idx) + ".tmp", idx)
    return out


def parse_params(s):
    out = {}
    for item in (s or "").split(","):
        if item.strip():
            k, v = item.split("=", 1)
            out[k.strip()] = v.strip()
    return out


def interp_at(curve, target, key):
    """Value of `key` on the recall curve at recall `target` (linear interpolation, curve sorted by ef)."""
    pts = sorted(((c["recall_at_10"], c[key]) for c in curve if c[key] is not None), key=lambda t: t[0])
    if not pts or pts[-1][0] < target:
        return None
    for (r0, v0), (r1, v1) in zip(pts, pts[1:]):
        if r0 <= target <= r1:
            if r1 == r0:
                return v1
            return v0 + (v1 - v0) * (target - r0) / (r1 - r0)
    return pts[0][1] if pts[0][0] >= target else None


def run(dataset, pid, method, params="", seed=100, repeat=0, lane=0, extra=None, gt_override=None,
        delete_pattern="", delete_rate="", round_="", tag_suffix="", force=False, keep_graph=False, deleted=None):
    """Run one method and record rows. extra: dict of additional driver args."""
    did = dataset
    base, q, gt, meta = load(did)
    if gt_override is not None:
        gt = gt_override
    extra = dict(extra or {})
    if deleted and method != "rebuild_live":
        extra["deleted"] = str(ROOT / deleted)
    pp = parse_params(params)
    shared = method in ("hnswlib_rebuild", "fgim_rebuild")
    scen = "_shared" if shared else pid
    tag = (params.replace("=", "").replace(",", "_") or "default") + f"_s{seed}_r{repeat}" + tag_suffix
    rd = ROOT / "results/raw" / did / scen / method / tag
    if keep_graph and (rd / "eval.json").exists() and not (rd / "graph_level0.csr").exists():
        force = True  # a later phase needs the graph of a run that was recorded without it: rerun (same config)
        log(f"[{did}/{scen}/{method}/{tag}] rerun to export the graph")
    if (rd / "eval.json").exists() and not force:
        log(f"[{did}/{scen}/{method}/{tag}] exists, re-recording rows")
        return _record(did, pid, method, params, seed, repeat, lane, rd, gt, delete_pattern, delete_rate, round_, deleted, tag_suffix)
    if rd.exists():
        shutil.rmtree(rd)
    rd.mkdir(parents=True)
    qfile = pdir(did) / "queries.fbin"
    common = ["--out", str(rd), "--queries", str(qfile), "--M", str(M_HNSW), "--efc", str(EFC), "--k", "10",
              "--efs", ",".join(map(str, EFS)), "--search-repeats", "3", "--search-warmup", "1000",
              "--threads", str(THREADS), "--export-graph", "1" if keep_graph else "0"]
    if method == "hnswlib_rebuild":
        cmd = [str(BUILD / "vim_rnsm"), "--mode", "rebuild", "--base", str(pdir(did) / "base.fbin"),
               "--seed", str(seed)] + common
    elif method == "rebuild_live":  # --base/--ids of the live vectors come in `extra`
        cmd = [str(BUILD / "vim_rnsm"), "--mode", "rebuild", "--seed", str(seed)] + common
    elif method == "fgim_rebuild":
        cmd = [str(BUILD / "vim_fgim"), "--mode", "rebuild", "--base", str(pdir(did) / "base.fbin"),
               "--metric", "l2"] + common
    elif method == "fgim":
        f = shard_files(did, pid)
        cmd = [str(BUILD / "vim_fgim"), "--mode", "merge", "--metric", "l2", "--base0", str(f["base0"]),
               "--ids0", str(f["ids0"]), "--base1", str(f["base1"]), "--ids1", str(f["ids1"]),
               "--fgim-sample-rate", pp.get("sample_rate", "0.3")] + common
    else:
        shards = ensure_shards(did, pid, seed, lane)
        mode = {"cm": "cm", "rnsm": "rnsm", "rnsm_pa": "rnsm-pa", "hnsw_merger": "hnsw-merger",
                "tomb": "rnsm", "lucene": "rnsm", "consolidate": "rnsm", "drnsm": "rnsm", "drnsm_nr": "rnsm", "drnsm_bud": "rnsm",
                "tomb_hm": "hnsw-merger"}[method]
        cmd = [str(BUILD / "vim_rnsm"), "--mode", mode, "--shard0", str(shards[0]), "--shard1", str(shards[1]),
               "--dim", str(meta["dim"]), "--seed", str(seed)] + common
        for k, v in pp.items():
            cmd += [f"--{k}", v]
    for k, v in extra.items():
        if k == "log-searches" and v == "auto":
            v = rd / "searches.csv"
        cmd += [f"--{k}", str(v)]
    cmd = lane_prefix(lane) + cmd
    (rd / "run.json").write_text(json.dumps({"command": cmd, "dataset": did, "pid": pid, "method": method,
                                             "params": params, "seed": seed, "repeat": repeat, "lane": lane,
                                             "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                                             "host": os.uname().nodename}, indent=2))
    t0 = time.time()
    log(f"[{did}/{scen}/{method}/{tag}] running (lane {lane})")
    run_cmd(cmd, rd / "driver.log")
    log(f"[{did}/{scen}/{method}/{tag}] driver done in {time.time() - t0:.1f}s")
    return _record(did, pid, method, params, seed, repeat, lane, rd, gt, delete_pattern, delete_rate, round_, deleted, tag_suffix)


def _record(did, pid, method, params, seed, repeat, lane, rd, gt, delete_pattern, delete_rate, round_, deleted=None,
            tag_suffix=""):
    """tag_suffix (e.g. _log for instrumented runs) is appended to the method in the CSV key, so instrumented
    runs never overwrite the timed rows of the same configuration. Deletion runs (suffix _<pat><rate>) already
    differ in the key through delete_pattern/delete_rate and keep the plain method name."""
    res = json.loads((rd / "result.json").read_text())
    meta = json.loads((pdir(did) / "meta.json").read_text())
    big, small, _ = load_partition(did, pid)
    lookup = np.zeros(meta["num_vectors"], dtype=np.int8)
    lookup[small] = 1
    groups = query_groups(gt, lookup)
    curve = []
    if (rd / "eval.json").exists():
        curve = json.loads((rd / "eval.json").read_text())["curve"]
    else:
        for e in res["search"]:
            ids = read_i64mat(rd / f"search_ef{e['ef']}.i64mat")
            r = per_query_recall(ids, gt, 10)
            med = float(np.median(e["elapsed_seconds"]))
            row = {"ef": e["ef"], "recall_at_10": float(r.mean()), "qps": len(gt) / med, "median_search_seconds": med,
                   "ndc_per_query": e.get("ndc_per_query")}
            for g in ("small", "big", "mixed"):
                m = groups == g
                row[f"recall_at_10_q_{g}"] = float(r[m].mean()) if m.any() else None
                row[f"num_queries_{g}"] = int(m.sum())
            curve.append(row)
        (rd / "eval.json").write_text(json.dumps({"curve": curve}, indent=2))
        for e in res["search"]:
            (rd / f"search_ef{e['ef']}.i64mat").unlink(missing_ok=True)
    keyvals = {"dataset": did, "data_id": did, "scenario": pid, "method": method + ("" if delete_pattern else tag_suffix), "params": params, "seed": seed,
               "repeat": repeat, "delete_pattern": delete_pattern, "delete_rate": delete_rate, "round": round_}
    row = dict(keyvals)
    for k, v in res.items():
        if isinstance(v, (int, float, str)) and k not in row:
            row[k] = v
    row.update({"lane": lane, "num_vectors": meta["num_vectors"], "dim": meta["dim"], "num_queries": len(gt),
                "run_dir": str(rd.relative_to(ROOT)), "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    if "build_seconds" in res and "full_build_seconds" not in res:
        row["full_build_seconds"] = res["build_seconds"]
    for t in (0.90, 0.95, 0.99):
        row[f"qps_at_r{int(t * 100)}"] = interp_at(curve, t, "qps")
        row[f"ndc_at_r{int(t * 100)}"] = interp_at(curve, t, "ndc_per_query")
    c80 = next((c for c in curve if c["ef"] == 80), None)
    if c80:
        row["recall_at_ef80"] = c80["recall_at_10"]
        for g in ("small", "big", "mixed"):
            row[f"recall_at_ef80_q_{g}"] = c80[f"recall_at_10_q_{g}"]
    row["max_recall"] = max(c["recall_at_10"] for c in curve)
    gpath = rd / "graph_level0.csr"
    gm_path = rd / "graph_metrics.json"
    if gpath.exists() and not gm_path.exists():
        from .graphmetrics import graph_metrics
        from .io_utils import read_i64bin
        dele = read_i64bin(ROOT / deleted) if deleted else None
        t0 = time.time()
        gm = graph_metrics(gpath, lookup, dele)
        gm["seconds"] = time.time() - t0
        gm_path.write_text(json.dumps(gm, indent=2))
    if gm_path.exists():
        for k, v in json.loads(gm_path.read_text()).items():
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                row[f"g_{k}"] = v
    fields = BASE_FIELDS + [k for k in row if k not in BASE_FIELDS]
    with file_lock("csv"):
        upsert_rows(MEASUREMENTS, [row], KEY, fields)
        upsert_rows(CURVES, [{**keyvals, **c} for c in curve], KEY + ["ef"], CURVE_FIELDS)
    log(f"[{did}/{pid}/{method}] merge {row.get('merge_seconds')} s, recall@ef80 {row.get('recall_at_ef80')}, "
        f"QPS@0.95 {row.get('qps_at_r95')}")
    return row


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("prepare")
    a.add_argument("--dataset", required=True, choices=list(DATASETS))
    a = sub.add_parser("partitions")
    a.add_argument("--dataset", required=True, choices=list(DATASETS))
    a.add_argument("--ids", default="")
    a = sub.add_parser("run")
    a.add_argument("--dataset", required=True, choices=list(DATASETS))
    a.add_argument("--pid", required=True)
    a.add_argument("--method", required=True)
    a.add_argument("--params", default="")
    a.add_argument("--seed", type=int, default=100)
    a.add_argument("--repeat", type=int, default=0)
    a.add_argument("--lane", type=int, default=0)
    a.add_argument("--force", action="store_true")
    a.add_argument("--keep-graph", action="store_true")
    a.add_argument("--extra", default="", help="extra driver args k=v,...")
    args = ap.parse_args(argv)
    if args.cmd == "prepare":
        prepare(args.dataset)
    elif args.cmd == "partitions":
        partitions(args.dataset, [x for x in args.ids.split(",") if x] or None)
    elif args.cmd == "run":
        run(args.dataset, args.pid, args.method, args.params, args.seed, args.repeat, args.lane,
            extra=parse_params(args.extra), force=args.force, keep_graph=args.keep_graph)


if __name__ == "__main__":
    main()


def load_gt_override(job):
    return np.load(ROOT / job["gt_file"])
