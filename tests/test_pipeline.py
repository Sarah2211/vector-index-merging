"""Tests for the evaluation, I/O and driver integration added in the
implementation phase. Driver tests are skipped when build/cpp is missing."""
from pathlib import Path
import json
import subprocess
import tempfile
import unittest

import numpy as np

from src.evaluation import build_shard_lookup, graph_connectivity, grouped_recall, per_query_recall, recall_at_k
from src.groundtruth import exact_topk
from src.io_utils import (read_fbin, read_fvecs, read_graph_csr, read_i64bin, read_i64mat, write_fbin,
                          write_fvecs, write_i64bin)
from src.partitions import make_partition, separation_diagnostics
from src.runner import METHODS, validate_method_scope

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build/cpp"


def _naive_topk(base, q, k, metric):
    if metric == "cosine":
        b = base / np.linalg.norm(base, axis=1, keepdims=True)
        qq = q / np.linalg.norm(q, axis=1, keepdims=True)
        return np.argsort(-(qq @ b.T), axis=1, kind="stable")[:, :k]
    d = ((q[:, None, :] - base[None]) ** 2).sum(-1)
    return np.argsort(d, axis=1, kind="stable")[:, :k]


class IoTests(unittest.TestCase):
    def test_roundtrips(self):
        rng = np.random.default_rng(0)
        x = rng.normal(size=(37, 5)).astype(np.float32)
        with tempfile.TemporaryDirectory() as d:
            write_fvecs(f"{d}/a.fvecs", x)
            np.testing.assert_array_equal(read_fvecs(f"{d}/a.fvecs"), x)
            write_fbin(f"{d}/a.fbin", x, chunk_rows=10)
            np.testing.assert_array_equal(read_fbin(f"{d}/a.fbin"), x)
            np.testing.assert_array_equal(read_fbin(f"{d}/a.fbin", mmap=True), x)
            ids = np.array([5, 1, 99], dtype=np.int64)
            write_i64bin(f"{d}/i.i64bin", ids)
            np.testing.assert_array_equal(read_i64bin(f"{d}/i.i64bin"), ids)

    def test_truncated_fvecs_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            write_fvecs(f"{d}/a.fvecs", np.ones((3, 4), np.float32))
            raw = Path(f"{d}/a.fvecs").read_bytes()
            Path(f"{d}/a.fvecs").write_bytes(raw[:-4])
            with self.assertRaises(ValueError):
                read_fvecs(f"{d}/a.fvecs")


class GroundTruthTests(unittest.TestCase):
    def test_blocked_matches_naive(self):
        rng = np.random.default_rng(1)
        base = rng.normal(size=(500, 8)).astype(np.float32)
        q = rng.normal(size=(23, 8)).astype(np.float32)
        for metric in ("l2", "cosine"):
            got = exact_topk(base, q, k=7, metric=metric, block_size=64, query_block=5)
            np.testing.assert_array_equal(got, _naive_topk(base, q, 7, metric))

    def test_exclude_self(self):
        base = np.array([[0, 0], [1, 0], [3, 0], [10, 0]], dtype=np.float32)
        got = exact_topk(base, base[:2], k=2, metric="l2", exclude_self_ids=np.array([0, 1]))
        self.assertEqual(got.tolist(), [[1, 2], [0, 2]])


class EvaluationTests(unittest.TestCase):
    def test_recall_ignores_duplicates_and_missing(self):
        pred = np.array([[1, 1, -1], [4, 5, 6]])
        gt = np.array([[1, 2, 3], [4, 5, 6]])
        np.testing.assert_allclose(per_query_recall(pred, gt, 3), [1 / 3, 1.0])
        self.assertAlmostEqual(recall_at_k(pred, gt, 3), 2 / 3)

    def test_grouped_recall(self):
        lookup = np.array([0, 0, 0, 1, 1, 1], dtype=np.int8)
        gt = np.array([[0, 1], [3, 4], [0, 3]])
        pred = np.array([[0, 1], [3, 5], [2, 3]])
        g = grouped_recall(pred, gt, lookup, k=2)
        self.assertEqual((g["num_queries_shard0"], g["num_queries_shard1"], g["num_queries_mixed"]), (1, 1, 1))
        self.assertAlmostEqual(g["recall_at_2_q_shard0"], 1.0)
        self.assertAlmostEqual(g["recall_at_2_q_shard1"], 0.5)
        self.assertAlmostEqual(g["recall_at_2_q_mixed"], 0.5)

    def test_graph_connectivity_and_hierarchical_reachability(self):
        # nodes 0,1 in shard 0; 2,3 in shard 1. Level 0: 0->1, 2->3 (no cross edges);
        # an upper-layer edge 1->2 makes shard 1 reachable from entry 0.
        graph = {"node_ids": np.array([0, 1, 2, 3]), "offsets": np.array([0, 1, 1, 2, 2]),
                 "neighbors": np.array([1, 3]), "entry_id": 0,
                 "upper_src": np.array([1]), "upper_dst": np.array([2])}
        lookup = build_shard_lookup(4, [0, 1], [2, 3])
        m = graph_connectivity(graph, lookup)
        self.assertEqual(m["cross_shard_directed_edges"], 0)
        self.assertEqual(m["reachable_fraction"], 1.0)
        graph["upper_src"] = graph["upper_dst"] = np.array([], dtype=np.int64)
        m = graph_connectivity(graph, lookup)
        self.assertEqual(m["reachable_fraction"], 0.5)
        self.assertEqual(m["shard1_reachable_fraction"], 0.0)


class PartitionTests(unittest.TestCase):
    def test_separation_diagnostics(self):
        rng = np.random.default_rng(2)
        x = np.vstack([rng.normal(size=(600, 4)), rng.normal(size=(600, 4)) + 20]).astype(np.float32)
        a, b, _ = make_partition(x, "A")
        sep = separation_diagnostics(x, a, b, sample_per_shard=100, k=5)
        self.assertLess(sep["shard0_mixing_ratio"], 0.05)
        a, b, _ = make_partition(x, "B")
        sep = separation_diagnostics(x, a, b, sample_per_shard=100, k=5)
        self.assertGreater(sep["shard1_mixing_ratio"], 0.7)

    def test_scope(self):
        validate_method_scope("C", "hnsw_merger")
        with self.assertRaises(ValueError):
            validate_method_scope("A", "hnsw_merger")
        self.assertEqual(METHODS["A"], METHODS["B"])


@unittest.skipUnless((BUILD / "vim_fgim").exists() and (BUILD / "vim_hnswmerger").exists(),
                     "drivers not built (scripts/build_all.sh)")
class DriverTests(unittest.TestCase):
    """End-to-end check of every driver mode on a tiny clustered dataset."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        d = Path(cls.tmp.name)
        rng = np.random.default_rng(3)
        centers = rng.normal(size=(8, 16)) * 4
        x = (centers[rng.integers(0, 8, 4000)] + rng.normal(size=(4000, 16))).astype(np.float32)
        q = (centers[rng.integers(0, 8, 100)] + rng.normal(size=(100, 16))).astype(np.float32)
        s0, s1, _ = make_partition(x, "C")
        write_fbin(d / "base.fbin", x)
        write_fbin(d / "q.fbin", q)
        write_fbin(d / "s0.fbin", x[s0])
        write_fbin(d / "s1.fbin", x[s1])
        write_i64bin(d / "i0.i64bin", s0)
        write_i64bin(d / "i1.i64bin", s1)
        cls.d, cls.gt, cls.n = d, exact_topk(x, q, k=10), len(x)
        cls.lookup = build_shard_lookup(len(x), s0, s1)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def _run(self, driver, mode):
        d = self.d
        out = d / f"{driver}_{mode}"
        out.mkdir()
        args = [str(BUILD / driver), "--mode", mode, "--out", str(out), "--queries", str(d / "q.fbin"),
                "--efs", "10,100", "--M", "16", "--efc", "100", "--threads", "2", "--search-repeats", "1",
                "--search-warmup", "10"]
        if mode == "rebuild":
            args += ["--base", str(d / "base.fbin")]
        else:
            args += ["--base0", str(d / "s0.fbin"), "--ids0", str(d / "i0.i64bin"),
                     "--base1", str(d / "s1.fbin"), "--ids1", str(d / "i1.i64bin")]
        subprocess.run(args, check=True, capture_output=True, text=True)
        res = json.loads((out / "result.json").read_text())
        ids = read_i64mat(out / "search_ef100.i64mat")
        graph = read_graph_csr(out / "graph_level0.csr")
        return res, ids, graph

    def _check(self, driver, mode, stage_keys, min_recall=0.9):
        res, ids, graph = self._run(driver, mode)
        for k in stage_keys:
            self.assertIsNotNone(res[k], k)
            self.assertGreater(res[k], 0)
        self.assertGreaterEqual(recall_at_k(ids, self.gt, 10), min_recall)
        self.assertEqual(sorted(graph["node_ids"].tolist()), list(range(self.n)))
        conn = graph_connectivity(graph, self.lookup)
        self.assertGreater(conn["total_directed_edges"], self.n)
        self.assertGreater(conn["reachable_fraction"], 0.95)
        return res, conn

    def test_fgim_merge(self):
        res, conn = self._check("vim_fgim", "merge", ["shard0_build_seconds", "shard1_build_seconds", "merge_seconds"])
        self.assertIsNone(res["full_build_seconds"])
        self.assertGreater(conn["cross_shard_directed_edges"], 0)

    def test_fgim_insert(self):
        res, _ = self._check("vim_fgim", "insert", ["shard0_build_seconds", "insertion_seconds"])
        self.assertIsNone(res["merge_seconds"])

    def test_fgim_rebuild(self):
        res, _ = self._check("vim_fgim", "rebuild", ["full_build_seconds"])
        self.assertIsNone(res["merge_seconds"])

    def test_hnsw_merger(self):
        res, conn = self._check("vim_hnswmerger", "merge",
                                ["shard0_build_seconds", "shard1_build_seconds", "merge_seconds"])
        self.assertGreater(conn["cross_shard_directed_edges"], 0)

    def test_hnswlib_rebuild(self):
        self._check("vim_hnswmerger", "rebuild", ["full_build_seconds"])


if __name__ == "__main__":
    unittest.main()
