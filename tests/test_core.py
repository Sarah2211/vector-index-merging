import unittest
import numpy as np
from src.partitions import make_partition
from src.evaluation import recall_at_k, build_shard_lookup, connectivity_metrics
from src.groundtruth import exact_topk

class CoreTests(unittest.TestCase):
    def test_partition_coverage_and_sizes(self):
        x = np.random.default_rng(1).normal(size=(1000, 8)).astype("float32")
        for sid, expected in [("A", (500, 500)), ("B", (900, 100)), ("C", (900, 100))]:
            a, b, meta = make_partition(x, sid)
            self.assertEqual((len(a), len(b)), expected)
            self.assertEqual(len(np.union1d(a, b)), len(x))
            self.assertEqual(len(np.intersect1d(a, b)), 0)

    def test_recall(self):
        pred = np.array([[1, 2, 3], [4, 5, 6]])
        gt = np.array([[1, 3, 9], [4, 7, 8]])
        self.assertAlmostEqual(recall_at_k(pred, gt, 3), 0.5)

    def test_exact_l2(self):
        base = np.array([[0, 0], [1, 0], [3, 0]], dtype=np.float32)
        q = np.array([[0.2, 0]], dtype=np.float32)
        ids = exact_topk(base, q, k=2, metric="l2")
        self.assertEqual(ids.tolist(), [[0, 1]])

    def test_connectivity(self):
        shard = np.array([0, 0, 1, 1], dtype=np.int8)
        m = connectivity_metrics([(0, 1), (0, 2), (2, 3)], shard)
        self.assertAlmostEqual(m["cross_shard_edge_ratio"], 1/3)
        self.assertEqual(m["cross_shard_directed_edges"], 1)

if __name__ == "__main__":
    unittest.main()
