"""Dataset preparation: one processed, metric-consistent copy per dataset.

`prepare_dataset` writes datasets/processed/<data_id>/:
    base.fbin         float32 base vectors in original row order
    queries.fbin      float32 query vectors
    groundtruth.npy   int64 exact top-K IDs (original row IDs)
    dataset.json      provenance: source files + sha256, metric, normalisation

Cosine datasets (GloVe) are L2-normalised here. For unit vectors
||x - q||^2 = 2 - 2 cos(x, q), so L2 ranking equals cosine ranking. Every
driver then runs with L2, which removes the HNSW-Merger L2-only restriction
without modifying its code and keeps all methods on one identical metric.
"""
from pathlib import Path
import hashlib
import json
import time

import numpy as np
import yaml

from .groundtruth import exact_topk
from .io_utils import load_matrix, read_fbin, write_fbin

ROOT = Path(__file__).resolve().parents[1]


def load_dataset_config(name):
    cfg = yaml.safe_load((ROOT / "configs/datasets.yaml").read_text())["datasets"]
    if name not in cfg:
        raise ValueError(f"Unknown dataset {name}. Available: {', '.join(cfg)}")
    return cfg[name]


def data_id(name, limit=0):
    """Identifier used for processed data, partitions and results."""
    return f"{name}_n{int(limit)}" if limit else name


def processed_dir(did):
    return ROOT / "datasets/processed" / did


def sha256_file(path, chunk=1 << 24):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def _normalize_rows(x):
    x = np.asarray(x, dtype=np.float32)
    norms = np.linalg.norm(x, axis=1, keepdims=True)
    zero = int((norms[:, 0] == 0).sum())
    return x / np.maximum(norms, 1e-12), zero


def load_processed(did, mmap=True):
    d = processed_dir(did)
    meta_path = d / "dataset.json"
    if not meta_path.exists():
        raise FileNotFoundError(
            f"{did} is not prepared. Run: python -m src.cli prepare --dataset <name> [--limit N]")
    meta = json.loads(meta_path.read_text())
    base = read_fbin(d / "base.fbin", mmap=mmap)
    queries = read_fbin(d / "queries.fbin")
    gt = np.load(d / "groundtruth.npy")
    return base, queries, gt, meta


def prepare_dataset(name, limit=0, gt_k=100, check_queries=100, recompute_gt=False, log=print):
    cfg = load_dataset_config(name)
    did = data_id(name, limit)
    out = processed_dir(did)
    out.mkdir(parents=True, exist_ok=True)
    metric = cfg["metric"]
    if metric not in ("l2", "cosine"):
        raise ValueError(f"{name}: metric must be l2 or cosine")

    base_path = ROOT / cfg["base"]
    query_path = ROOT / cfg["queries"]
    for p in (base_path, query_path):
        if not p.exists():
            raise FileNotFoundError(f"{name}: missing {p}. See README section 2 (datasets).")

    t0 = time.time()
    base = load_matrix(base_path)
    queries = load_matrix(query_path)
    log(f"[{did}] loaded base {base.shape} and queries {queries.shape} in {time.time() - t0:.1f}s")
    if limit:
        base = base[:limit]
    if cfg.get("expected_dim") and base.shape[1] != cfg["expected_dim"]:
        raise ValueError(f"{name}: expected dim {cfg['expected_dim']}, got {base.shape[1]}")
    if base.shape[1] != queries.shape[1]:
        raise ValueError(f"{name}: base/query dimensions differ")
    if not np.all(np.isfinite(base)) or not np.all(np.isfinite(queries)):
        raise ValueError(f"{name}: non-finite values in base or queries")

    raw_base, raw_queries = base, queries  # kept for ground-truth metric detection
    zero_base = zero_q = 0
    if metric == "cosine":
        base, zero_base = _normalize_rows(base)
        queries, zero_q = _normalize_rows(queries)
        log(f"[{did}] L2-normalised vectors for cosine (zero-norm rows: base={zero_base}, queries={zero_q})")
    base = np.ascontiguousarray(base, dtype=np.float32)
    queries = np.ascontiguousarray(queries, dtype=np.float32)
    write_fbin(out / "base.fbin", base)
    write_fbin(out / "queries.fbin", queries)

    # ---------------------------------------------------------- ground truth
    gt_source = None
    gt_check = None
    gt_cfg = cfg.get("groundtruth")
    gt_path = ROOT / gt_cfg if gt_cfg else None
    use_file = gt_path is not None and gt_path.exists() and not limit and not recompute_gt
    if use_file:
        gt = load_matrix(gt_path).astype(np.int64)
        if len(gt) != len(queries):
            raise ValueError(f"{name}: ground truth has {len(gt)} rows, queries have {len(queries)}")
        if gt.shape[1] < 10:
            raise ValueError(f"{name}: ground truth has fewer than 10 neighbours per query")
        if gt.min() < 0 or gt.max() >= len(base):
            raise ValueError(f"{name}: ground-truth IDs out of range")
        # Spot-check the supplied file against exact search under BOTH metrics,
        # so a metric mismatch is reported precisely instead of silently used.
        gt_check = check_groundtruth_metric(raw_base, raw_queries, gt, check_queries)
        agree = gt_check[metric]
        log(f"[{did}] supplied ground truth top-10 agreement: l2={gt_check['l2']:.4f} "
            f"cosine={gt_check['cosine']:.4f} (configured metric: {metric})")
        if agree < 0.98:
            other = "l2" if metric == "cosine" else "cosine"
            hint = (f"The file matches {other} (agreement {gt_check[other]:.3f}): either set "
                    f"`metric: {other}` for {name} in configs/datasets.yaml, or keep `{metric}` and rerun "
                    "prepare with --recompute-gt to compute exact ground truth for it."
                    if gt_check[other] >= 0.98 else
                    "It matches neither metric; check that base/query/ground-truth files belong together, "
                    "or rerun prepare with --recompute-gt.")
            raise ValueError(f"{name}: supplied ground truth disagrees with exact {metric} search "
                             f"(agreement {agree:.3f}). {hint}")
        gt = gt[:, :gt_k] if gt.shape[1] >= gt_k else gt
        gt_source = str(gt_cfg)
    else:
        t0 = time.time()
        gt = exact_topk(base, queries, k=gt_k, metric="l2")
        gt_source = "computed_exact_l2_on_processed_vectors"
        log(f"[{did}] computed exact top-{gt_k} ground truth in {time.time() - t0:.1f}s")
    np.save(out / "groundtruth.npy", gt.astype(np.int64))

    meta = {
        "data_id": did,
        "dataset": name,
        "limit": int(limit),
        "num_vectors": int(len(base)),
        "dim": int(base.shape[1]),
        "num_queries": int(len(queries)),
        "metric": metric,
        "driver_metric": "l2",
        "normalized": metric == "cosine",
        "zero_norm_rows": {"base": zero_base, "queries": zero_q},
        "groundtruth_source": gt_source,
        "groundtruth_k": int(gt.shape[1]),
        "groundtruth_check": gt_check,
        "sources": {
            "base": {"path": cfg["base"], "sha256": sha256_file(base_path)},
            "queries": {"path": cfg["queries"], "sha256": sha256_file(query_path)},
            "groundtruth": ({"path": gt_cfg, "sha256": sha256_file(gt_path)} if use_file else None),
        },
        "source_url": cfg.get("source_url"),
        "prepared_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    (out / "dataset.json").write_text(json.dumps(meta, indent=2))
    return did, meta


def check_groundtruth_metric(base, queries, gt, check_queries=100, seed=12345):
    """Top-10 agreement of a supplied ground-truth file with exact L2 and exact
    cosine search on the RAW (unnormalised) vectors, on a query sample."""
    nchk = min(check_queries, len(queries))
    rng = np.random.default_rng(seed)
    qi = np.sort(rng.choice(len(queries), nchk, replace=False))
    q = np.asarray(queries[qi], dtype=np.float32)
    out = {"checked_queries": int(nchk)}
    for m in ("l2", "cosine"):
        exact = exact_topk(base, q, k=10, metric=m)
        out[m] = float(np.mean([len(set(a) & set(b[:10])) / 10 for a, b in zip(exact, gt[qi])]))
    return out


def make_synthetic(name, n=50000, dim=64, num_queries=1000, clusters=24, seed=7, metric="l2"):
    """Clustered Gaussian-mixture data for smoke tests (NOT a research dataset)."""
    from .io_utils import write_fvecs

    rng = np.random.default_rng(seed)
    centers = rng.normal(size=(clusters, dim)).astype(np.float32) * 3.0
    scales = rng.uniform(0.6, 1.4, size=clusters).astype(np.float32)
    weights = rng.dirichlet(np.full(clusters, 2.0))

    def sample(m):
        c = rng.choice(clusters, size=m, p=weights)
        return (centers[c] + rng.normal(size=(m, dim)).astype(np.float32) * scales[c, None]).astype(np.float32)

    x, q = sample(n), sample(num_queries)
    if metric == "cosine":
        x += 0.5  # give cosine data a non-trivial direction structure
        q += 0.5
    out = ROOT / "datasets/raw" / name
    out.mkdir(parents=True, exist_ok=True)
    write_fvecs(out / "base.fvecs", x)
    write_fvecs(out / "query.fvecs", q)
    return out
