"""Exact (brute-force) top-k neighbours, blocked over queries and base rows."""
import numpy as np


def _normalize(x):
    x = np.asarray(x, dtype=np.float32)
    return x / np.maximum(np.linalg.norm(x, axis=1, keepdims=True), 1e-12)


def exact_topk(base, queries, k=100, metric="l2", block_size=20000, query_block=256,
               exclude_self_ids=None):
    """Exact top-k row IDs of `base` for every query.

    metric "l2" ranks by squared Euclidean distance; "cosine" ranks by cosine
    similarity (vectors are normalised internally). `base` may be a memmap.
    `exclude_self_ids` (optional, one base ID per query) removes that ID from
    the query's result, used when the queries are themselves base points.
    """
    queries = np.asarray(queries, dtype=np.float32)
    if metric not in ("l2", "cosine"):
        raise ValueError("metric must be 'l2' or 'cosine'")
    if base.ndim != 2 or queries.ndim != 2 or base.shape[1] != queries.shape[1]:
        raise ValueError("base/query matrices must be 2-D with equal dimensions")
    n = len(base)
    extra = 1 if exclude_self_ids is not None else 0
    if k <= 0 or k + extra > n:
        raise ValueError("k must be between 1 and number of base vectors")
    kk = k + extra
    if metric == "cosine":
        queries = _normalize(queries)

    result = np.empty((len(queries), k), dtype=np.int64)
    for qs in range(0, len(queries), query_block):
        q = queries[qs:qs + query_block]
        nq = len(q)
        best_d = np.full((nq, kk), np.inf, dtype=np.float32)
        best_i = np.full((nq, kk), -1, dtype=np.int64)
        qq = np.einsum("ij,ij->i", q, q)[:, None]
        for bs in range(0, n, block_size):
            xb = np.asarray(base[bs:bs + block_size], dtype=np.float32)
            if metric == "cosine":
                xb = _normalize(xb)
                d = -(q @ xb.T)  # smaller is better
            else:
                xx = np.einsum("ij,ij->i", xb, xb)[None, :]
                d = qq + xx - 2.0 * (q @ xb.T)
            take = min(kk, d.shape[1])
            loc = np.argpartition(d, take - 1, axis=1)[:, :take]
            cand_d = np.concatenate([best_d, np.take_along_axis(d, loc, 1)], axis=1)
            cand_i = np.concatenate([best_i, loc.astype(np.int64) + bs], axis=1)
            keep = np.argpartition(cand_d, kk - 1, axis=1)[:, :kk]
            best_d = np.take_along_axis(cand_d, keep, 1)
            best_i = np.take_along_axis(cand_i, keep, 1)
        order = np.argsort(best_d, axis=1, kind="stable")
        best_i = np.take_along_axis(best_i, order, 1)
        if exclude_self_ids is not None:
            self_ids = np.asarray(exclude_self_ids[qs:qs + nq], dtype=np.int64)[:, None]
            out = np.empty((nq, k), dtype=np.int64)
            for r in range(nq):
                row = best_i[r][best_i[r] != self_ids[r, 0]]
                out[r] = row[:k]
            result[qs:qs + nq] = out
        else:
            result[qs:qs + nq] = best_i
    return result
