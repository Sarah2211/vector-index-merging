import numpy as np
import time

def recall_at_k(predicted_ids, groundtruth_ids, k=10):
    p = np.asarray(predicted_ids)
    gt = np.asarray(groundtruth_ids)
    if p.ndim != 2 or gt.ndim != 2 or len(p) != len(gt):
        raise ValueError("predicted and ground-truth IDs must be 2-D with same query count")
    if k <= 0 or p.shape[1] < k or gt.shape[1] < k:
        raise ValueError("Both arrays must contain at least k neighbors")
    vals = []
    for pred, truth in zip(p[:, :k], gt[:, :k]):
        vals.append(len(set(map(int, pred)) & set(map(int, truth))) / k)
    return float(np.mean(vals))

def qps_from_elapsed(num_queries, elapsed_seconds):
    if elapsed_seconds <= 0:
        raise ValueError("elapsed_seconds must be positive")
    return float(num_queries / elapsed_seconds)

def connectivity_metrics(edges, shard_by_original_id):
    """
    edges: iterable of (source_original_id, destination_original_id).
    shard_by_original_id: 1-D array indexed by original dataset row ID.
    Edges to self are ignored; duplicate directed edges count once.
    """
    shard = np.asarray(shard_by_original_id, dtype=np.int8)
    seen = set()
    cross = 0
    degree = {}
    for u, v in edges:
        u, v = int(u), int(v)
        if u == v:
            continue
        if u < 0 or v < 0 or u >= len(shard) or v >= len(shard):
            raise ValueError(f"Graph edge ID out of range: ({u}, {v})")
        if (u, v) in seen:
            continue
        seen.add((u, v))
        degree[u] = degree.get(u, 0) + 1
        if shard[u] != shard[v]:
            cross += 1
    n_edges = len(seen)
    n_nodes = len(degree)
    cross_degree_sum = {}
    for u, v in seen:
        if shard[u] != shard[v]:
            cross_degree_sum[u] = cross_degree_sum.get(u, 0) + 1
    return {
        "total_directed_edges": n_edges,
        "cross_shard_directed_edges": cross,
        "cross_shard_edge_ratio": (cross / n_edges) if n_edges else None,
        "average_cross_shard_degree": (
            float(sum(cross_degree_sum.values()) / len(shard)) if len(shard) else None
        ),
        "nodes_with_edges": n_nodes,
    }

def build_shard_lookup(num_vectors, shard0_ids, shard1_ids):
    lookup = np.full(num_vectors, -1, dtype=np.int8)
    lookup[np.asarray(shard0_ids, dtype=np.int64)] = 0
    lookup[np.asarray(shard1_ids, dtype=np.int64)] = 1
    if np.any(lookup < 0):
        raise ValueError("Shard assignments do not cover all original IDs")
    return lookup
