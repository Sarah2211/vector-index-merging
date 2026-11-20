import numpy as np

def exact_topk(base, queries, k=100, metric="l2", block_size=20000):
    """Exact top-k row IDs. Uses blockwise matrix operations to bound memory."""
    base = np.asarray(base, dtype=np.float32)
    queries = np.asarray(queries, dtype=np.float32)
    if metric not in ("l2", "cosine"):
        raise ValueError("metric must be 'l2' or 'cosine'")
    if base.ndim != 2 or queries.ndim != 2 or base.shape[1] != queries.shape[1]:
        raise ValueError("base/query matrices must be 2-D with equal dimensions")
    if k <= 0 or k > len(base):
        raise ValueError("k must be between 1 and number of base vectors")
    if metric == "cosine":
        bn = base / np.maximum(np.linalg.norm(base, axis=1, keepdims=True), 1e-12)
        qn = queries / np.maximum(np.linalg.norm(queries, axis=1, keepdims=True), 1e-12)
    result = np.empty((len(queries), k), dtype=np.int64)
    for qi, q in enumerate(queries):
        best_scores = np.full(k, -np.inf if metric == "cosine" else np.inf, dtype=np.float32)
        best_ids = np.full(k, -1, dtype=np.int64)
        qv = qn[qi] if metric == "cosine" else q
        for start in range(0, len(base), block_size):
            end = min(start + block_size, len(base))
            xb = bn[start:end] if metric == "cosine" else base[start:end]
            if metric == "cosine":
                scores = xb @ qv
                local_n = min(k, len(scores))
                local = np.argpartition(scores, -local_n)[-local_n:]
                ids = local.astype(np.int64) + start
                vals = scores[local]
                cand_scores = np.concatenate([best_scores, vals])
                cand_ids = np.concatenate([best_ids, ids])
                keep = np.argpartition(cand_scores, -k)[-k:]
                best_scores, best_ids = cand_scores[keep], cand_ids[keep]
            else:
                # Squared L2; matrix formula avoids a 3-D broadcast.
                d = np.sum(xb*xb, axis=1) + np.dot(qv, qv) - 2.0*(xb @ qv)
                local_n = min(k, len(d))
                local = np.argpartition(d, local_n-1)[:local_n]
                cand_scores = np.concatenate([best_scores, d[local]])
                cand_ids = np.concatenate([best_ids, local.astype(np.int64)+start])
                keep = np.argpartition(cand_scores, k-1)[:k]
                best_scores, best_ids = cand_scores[keep], cand_ids[keep]
        order = np.argsort(-best_scores if metric == "cosine" else best_scores)
        result[qi] = best_ids[order]
    return result
