"""Graph metrics from driver exports (graph_level0.csr + graph_level0.csr.layers).

Phase 5 cheap metrics: cross-shard edge share and zero-cross share per shard (level 0), reachability from the
entry point over level 0 only and over all layers, largest strongly connected component of level 0.
Phase 6 deletion metrics: stale edges (live -> deleted share of live out-edges), live reachability (deleted
nodes route, and deleted nodes removed), live out-degree counting live neighbours only.
All on the FULL graph (never an induced subgraph of a sample).
"""
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import breadth_first_order, connected_components

from .io_utils import read_graph_csr


def read_layers(path):
    path = Path(str(path) + ".layers")
    if not path.exists():
        return None
    with open(path, "rb") as f:
        n = int(np.frombuffer(f.read(8), dtype=np.int64)[0])
        node_ids = np.frombuffer(f.read(4 * n), dtype=np.int32)
        levels = np.frombuffer(f.read(4 * n), dtype=np.int32)
        u = int(np.frombuffer(f.read(8), dtype=np.int64)[0])
        layer = np.frombuffer(f.read(4 * u), dtype=np.int32)
        deleted = np.frombuffer(f.read(4 * n), dtype=np.int32)
    return {"node_ids": node_ids, "levels": levels, "layer": layer, "deleted": deleted.astype(bool)}


def _bfs_mask(src, dst, n, entry, allowed=None):
    if allowed is not None:
        keep = allowed[src] & allowed[dst]
        src, dst = src[keep], dst[keep]
    adj = csr_matrix((np.ones(len(src), dtype=np.int8), (src, dst)), shape=(n, n))
    order = breadth_first_order(adj, int(entry), directed=True, return_predecessors=False)
    m = np.zeros(n, dtype=bool)
    m[order] = True
    return m


def graph_metrics(csr_path, small_lookup=None, deleted_ids=None, scc=True):
    """small_lookup: int8 array over original ids (1 = small shard). deleted_ids: original ids deleted."""
    g = read_graph_csr(csr_path)
    lay = read_layers(csr_path)
    n = len(g["node_ids"])
    deg = np.diff(g["offsets"])
    src = np.repeat(g["node_ids"].astype(np.int64), deg)
    dst = g["neighbors"].astype(np.int64)
    out = {"n": n, "level0_edges": int(len(dst)), "mean_out_degree": float(deg.mean()), "max_out_degree": int(deg.max())}
    us, ud = g.get("upper_src"), g.get("upper_dst")
    us = us.astype(np.int64) if us is not None else np.zeros(0, np.int64)
    ud = ud.astype(np.int64) if ud is not None else np.zeros(0, np.int64)
    entry = int(g["entry_id"])
    # node ids are original ids: 0..n-1 for full graphs, a subset for indexes that hold part of a dataset (D6).
    # Arrays are indexed by original id (size N); `present` marks the ids in this graph.
    N = int(max(g["node_ids"].max(), dst.max() if len(dst) else 0, entry, us.max() if len(us) else 0,
                ud.max() if len(ud) else 0)) + 1
    if small_lookup is not None:
        N = max(N, len(small_lookup))
    present = np.zeros(N, dtype=bool)
    present[g["node_ids"].astype(np.int64)] = True
    dead = np.zeros(N, dtype=bool)
    if deleted_ids is not None and len(deleted_ids):
        d = np.asarray(deleted_ids, dtype=np.int64)
        dead[d[d < N]] = True
    dead &= present
    live = present & ~dead
    n_nodes, n = n, N
    indeg = np.bincount(dst, minlength=N)[g["node_ids"].astype(np.int64)]
    out["zero_in_degree_share"] = float((indeg == 0).mean())
    out["max_in_degree"] = int(indeg.max())
    m0 = _bfs_mask(src, dst, n, entry)
    mall = _bfs_mask(np.concatenate([src, us]), np.concatenate([dst, ud]), n, entry)
    out["reach_level0"] = float(m0[live].mean())
    out["reach_all_layers"] = float(mall[live].mean())
    out["entry_is_small"] = int(small_lookup[entry]) if small_lookup is not None else None
    if small_lookup is not None:
        cross = small_lookup[src] != small_lookup[dst]
        for name, sid in (("big", 0), ("small", 1)):
            sel = small_lookup[src] == sid
            out[f"{name}_cross_edge_share"] = float(cross[sel].mean()) if sel.any() else None
            has = np.zeros(n, dtype=bool)
            np.logical_or.at(has, src[cross & sel], True)
            nodes = (small_lookup == sid) & live
            out[f"{name}_zero_cross_share"] = float((~has[nodes]).mean()) if nodes.any() else None
            out[f"{name}_reach_level0"] = float(m0[nodes].mean()) if nodes.any() else None
            out[f"{name}_reach_all_layers"] = float(mall[nodes].mean()) if nodes.any() else None
        if lay is not None and len(us):
            # upper-layer bridges: per layer, cross-edge share and whether BFS on that layer alone from
            # the layer's best-connected node reaches both shards
            layer = lay["layer"]
            for l in range(1, int(layer.max()) + 1):
                sel = layer == l
                s_l, d_l = us[sel], ud[sel]
                if not len(s_l):
                    continue
                c = small_lookup[s_l] != small_lookup[d_l]
                out[f"L{l}_edges"] = int(len(s_l))
                out[f"L{l}_cross_edge_share"] = float(c.mean())
    if dead.any():
        live_src = live[src]
        stale = live_src & dead[dst]
        out["stale_edge_share"] = float(stale.sum() / max(1, live_src.sum()))
        mlive = _bfs_mask(np.concatenate([src, us]), np.concatenate([dst, ud]), n, entry, allowed=live) if live[entry] else np.zeros(n, bool)
        out["live_reach_all_layers_dead_route"] = out["reach_all_layers"]
        out["live_reach_all_layers_live_only"] = float(mlive[live].mean())
        live_deg = np.bincount(src[live_src & live[dst]], minlength=n)
        out["live_mean_live_out_degree"] = float(live_deg[live].mean())
        out["live_share_below_half_2M"] = None  # filled by callers that know M
        out["live_deg_hist_p10"] = float(np.quantile(live_deg[live], 0.1))
        out["entry_is_dead"] = bool(dead[entry])
    if scc:
        adj = csr_matrix((np.ones(len(src), dtype=np.int8), (src, dst)), shape=(n, n))
        k, lab = connected_components(adj, directed=True, connection="strong")
        out["scc_count"] = int(k)
        out["largest_scc_share"] = float(np.bincount(lab[present]).max() / n_nodes)
    return out
