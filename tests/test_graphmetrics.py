"""Tests for src.graphmetrics.graph_metrics on hand-made CSR files (full id range and id subsets, deletions)."""
import tempfile
import unittest
from pathlib import Path

import numpy as np

from src.graphmetrics import graph_metrics


def write_csr(path, node_ids, adj, entry, upper=()):
    """adj: dict node -> list of neighbours (original ids); upper: list of (src, dst) edges on layers >= 1."""
    node_ids = np.asarray(node_ids, dtype=np.int32)
    nb = [np.asarray(adj.get(int(u), []), dtype=np.int32) for u in node_ids]
    off = np.zeros(len(node_ids) + 1, dtype=np.int64)
    off[1:] = np.cumsum([len(x) for x in nb])
    with open(path, "wb") as f:
        np.array([len(node_ids), off[-1], entry], dtype="<i8").tofile(f)
        node_ids.astype("<i4").tofile(f)
        off.astype("<i8").tofile(f)
        (np.concatenate(nb) if len(nb) else np.zeros(0)).astype("<i4").tofile(f)
        np.array([len(upper)], dtype="<i8").tofile(f)
        np.array([u for u, _ in upper], dtype="<i4").tofile(f)
        np.array([v for _, v in upper], dtype="<i4").tofile(f)


class GraphMetricsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def test_full_range_ring(self):
        n = 10
        adj = {i: [(i + 1) % n] for i in range(n)}
        p = self.tmp / "ring.csr"
        write_csr(p, range(n), adj, 0)
        lookup = np.zeros(n, np.int8); lookup[5:] = 1
        m = graph_metrics(p, lookup, None, scc=True)
        self.assertEqual(m["n"], n)
        self.assertAlmostEqual(m["reach_level0"], 1.0)
        self.assertAlmostEqual(m["largest_scc_share"], 1.0)
        self.assertAlmostEqual(m["zero_in_degree_share"], 0.0)
        self.assertAlmostEqual(m["big_cross_edge_share"], 1 / 5)  # 4 -> 5 is the only big -> small edge

    def test_subset_ids_and_deletions(self):
        # graph holds ids {100, 200, 300, 400}; chain 100 -> 200 -> 300 -> 400, 300 deleted
        ids = [100, 200, 300, 400]
        adj = {100: [200], 200: [300], 300: [400], 400: [100]}
        p = self.tmp / "sub.csr"
        write_csr(p, ids, adj, 100)
        m = graph_metrics(p, None, [300], scc=True)
        self.assertEqual(m["n"], 4)
        self.assertAlmostEqual(m["reach_all_layers"], 1.0)  # live nodes 100, 200, 400 reachable via dead 300
        self.assertAlmostEqual(m["live_reach_all_layers_live_only"], 2 / 3)  # 400 only through the dead node
        self.assertAlmostEqual(m["stale_edge_share"], 1 / 3)  # 200 -> 300 out of 3 live-source edges
        self.assertAlmostEqual(m["largest_scc_share"], 1.0)
        self.assertFalse(m["entry_is_dead"])


if __name__ == "__main__":
    unittest.main()
