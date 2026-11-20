"""Shared evaluation: Recall@k, QPS, and cross-shard graph connectivity.

Every method is evaluated by these same functions on the same queries and
exact ground truth. All IDs are original dataset row IDs.
"""
import numpy as np


# ------------------------------------------------------------------ recall
def per_query_recall(predicted_ids, groundtruth_ids, k=10):
    p = np.asarray(predicted_ids)
    gt = np.asarray(groundtruth_ids)
    if p.ndim != 2 or gt.ndim != 2 or len(p) != len(gt):
        raise ValueError("predicted and ground-truth IDs must be 2-D with same query count")
    if k <= 0 or p.shape[1] < k or gt.shape[1] < k:
        raise ValueError("Both arrays must contain at least k neighbors")
    p = p[:, :k]
    g = gt[:, :k]
    # |pred ∩ truth| per row; -1 (missing result) never matches a real ID.
    hits = (p[:, :, None] == g[:, None, :]).any(axis=2)
    # Guard against duplicate predicted IDs counting twice.
    dup = np.zeros_like(hits)
    srt = np.sort(p, axis=1)
    if np.any(srt[:, 1:] == srt[:, :-1]):
        for r in np.flatnonzero((srt[:, 1:] == srt[:, :-1]).any(axis=1)):
            _, first = np.unique(p[r], return_index=True)
            mask = np.ones(k, dtype=bool)
            mask[first] = False
            dup[r] = mask
    return (hits & ~dup).sum(axis=1) / k


def recall_at_k(predicted_ids, groundtruth_ids, k=10):
    return float(np.mean(per_query_recall(predicted_ids, groundtruth_ids, k)))


def qps_from_elapsed(num_queries, elapsed_seconds):
    if elapsed_seconds <= 0:
        raise ValueError("elapsed_seconds must be positive")
    return float(num_queries / elapsed_seconds)


def query_home_groups(groundtruth_ids, shard_lookup, k=10):
    """Classify each query by where its true top-k neighbours live.

    Returns (groups, shard1_fraction): groups is an array of
    "shard0" (all k true neighbours in shard 0), "shard1" (all in shard 1) or
    "mixed"; shard1_fraction is the per-query share of true neighbours in shard 1.
    """
    gt = np.asarray(groundtruth_ids)[:, :k]
    frac1 = (shard_lookup[gt] == 1).mean(axis=1)
    groups = np.where(frac1 == 0.0, "shard0", np.where(frac1 == 1.0, "shard1", "mixed"))
    return groups, frac1


def grouped_recall(predicted_ids, groundtruth_ids, shard_lookup, k=10):
    r = per_query_recall(predicted_ids, groundtruth_ids, k)
    groups, _ = query_home_groups(groundtruth_ids, shard_lookup, k)
    out = {}
    for g in ("shard0", "shard1", "mixed"):
        m = groups == g
        out[f"recall_at_{k}_q_{g}"] = float(r[m].mean()) if m.any() else None
        out[f"num_queries_{g}"] = int(m.sum())
    return out


# ------------------------------------------------------------ connectivity
def build_shard_lookup(num_vectors, shard0_ids, shard1_ids):
    lookup = np.full(num_vectors, -1, dtype=np.int8)
    lookup[np.asarray(shard0_ids, dtype=np.int64)] = 0
    lookup[np.asarray(shard1_ids, dtype=np.int64)] = 1
    if np.any(lookup < 0):
        raise ValueError("Shard assignments do not cover all original IDs")
    return lookup


def _edge_arrays_metrics(src, dst, shard, num_nodes=None):
    shard = np.asarray(shard, dtype=np.int8)
    n = len(shard)
    src = np.asarray(src, dtype=np.int64)
    dst = np.asarray(dst, dtype=np.int64)
    if src.size and (src.min() < 0 or dst.min() < 0 or src.max() >= n or dst.max() >= n):
        bad = np.flatnonzero((src < 0) | (dst < 0) | (src >= n) | (dst >= n))[0]
        raise ValueError(f"Graph edge ID out of range: ({src[bad]}, {dst[bad]})")
    keep = src != dst  # self loops ignored
    src, dst = src[keep], dst[keep]
    # duplicate directed edges count once
    key = np.unique(src * n + dst)
    src, dst = key // n, key % n
    cross = shard[src] != shard[dst]
    n_edges = int(len(key))
    n_cross = int(cross.sum())
    out_deg = np.bincount(src, minlength=n)
    in_deg = np.bincount(dst, minlength=n)
    cross_out = np.bincount(src[cross], minlength=n)
    res = {
        "total_directed_edges": n_edges,
        "cross_shard_directed_edges": n_cross,
        "cross_shard_edge_ratio": (n_cross / n_edges) if n_edges else None,
        # Kept from the original harness: cross-shard out-edges per node.
        "average_cross_shard_degree": float(n_cross / n) if n else None,
        "nodes_with_edges": int((out_deg > 0).sum()),
        "zero_out_degree_nodes": int((out_deg == 0).sum()),
        "zero_in_degree_nodes": int((in_deg == 0).sum()),
        "average_out_degree": float(n_edges / n) if n else None,
    }
    for s in (0, 1):
        m = shard == s
        cnt = int(m.sum())
        res[f"shard{s}_avg_cross_degree"] = float(cross_out[m].mean()) if cnt else None
        res[f"shard{s}_frac_nodes_with_cross_edge"] = float((cross_out[m] > 0).mean()) if cnt else None
    return res, src, dst


def connectivity_metrics(edges, shard_by_original_id):
    """
    edges: iterable of (source_original_id, destination_original_id).
    shard_by_original_id: 1-D array indexed by original dataset row ID.
    Edges to self are ignored; duplicate directed edges count once.
    """
    arr = np.asarray(list(edges), dtype=np.int64).reshape(-1, 2)
    res, _, _ = _edge_arrays_metrics(arr[:, 0], arr[:, 1], shard_by_original_id)
    return res


def graph_connectivity(graph, shard_lookup):
    """Connectivity metrics for a driver CSR export (original-ID space)."""
    node_ids = graph["node_ids"]
    deg = np.diff(graph["offsets"])
    src = np.repeat(node_ids, deg)
    dst = graph["neighbors"]
    n = len(shard_lookup)
    if len(node_ids) != n or len(np.unique(node_ids)) != n:
        raise ValueError("Graph does not contain every original ID exactly once")
    res, s, d = _edge_arrays_metrics(src, dst, shard_lookup)
    # Reachability from the global entry point through the union of all layers
    # (search descends the upper layers, then walks level 0). A node that is
    # unreachable here can never be returned by any search.
    us, ud = graph.get("upper_src"), graph.get("upper_dst")
    if us is not None and len(us):
        hs, hd = np.concatenate([s, us]), np.concatenate([d, ud])
    else:
        hs, hd = s, d
    mask = _reachable_mask(hs, hd, n, graph["entry_id"])
    res["reachable_fraction"] = float(mask.mean())
    for sid in (0, 1):
        res[f"shard{sid}_reachable_fraction"] = float(mask[shard_lookup == sid].mean())
    res["unreachable_nodes"] = int((~mask).sum())
    res["upper_layer_edges"] = int(len(us)) if us is not None else 0
    return res


def _reachable_mask(src, dst, n, entry):
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import breadth_first_order

    adj = csr_matrix((np.ones(len(src), dtype=np.int8), (src, dst)), shape=(n, n))
    order = breadth_first_order(adj, int(entry), directed=True, return_predecessors=False)
    mask = np.zeros(n, dtype=bool)
    mask[order] = True
    return mask


def reachable_fraction(src, dst, n, entry):
    return float(_reachable_mask(src, dst, n, entry).mean())
