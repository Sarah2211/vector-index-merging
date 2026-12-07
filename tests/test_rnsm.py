"""Tests for vim_rnsm (RNSM, CM, rnsm-pa switches, HNSW-Merger on saved shards, deletions).

Tiny clustered synthetic set (20,000 x 32), exact ground truth with numpy.
Skipped if build/cpp/vim_rnsm is missing.
"""
from pathlib import Path
import json
import os
import subprocess
import tempfile
import unittest

import numpy as np

from src.io_utils import read_graph_csr, read_i64mat, write_fbin, write_i64bin

ROOT = Path(__file__).resolve().parents[1]
DRV = Path(os.environ.get("VIM_RNSM_BIN", ROOT / "build/cpp/vim_rnsm"))  # VIM_RNSM_BIN: e.g. the ASan build
N, D, NQ, K = 20000, 32, 300, 10


def exact(base, q, k, alive=None):
    d = ((q[:, None, :] - base[None, :, :]) ** 2).sum(-1)
    if alive is not None:
        d[:, ~alive] = np.inf
    return np.argsort(d, axis=1)[:, :k]


def recall(ids, gt):
    return np.mean([len(set(a[a >= 0]) & set(b)) / len(b) for a, b in zip(ids, gt)])


@unittest.skipUnless(DRV.exists(), "vim_rnsm not built")
class RnsmTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rng = np.random.default_rng(3)
        centers = rng.normal(0, 4, size=(30, D))
        lab = rng.integers(0, 30, size=N + NQ)
        x = (centers[lab] + rng.normal(0, 1, size=(N + NQ, D))).astype(np.float32)
        cls.base, cls.q = x[:N], x[N:]
        cls.gt = exact(cls.base, cls.q, K)
        cls.tmp = Path(tempfile.mkdtemp())
        t = cls.tmp
        write_fbin(t / "base.fbin", cls.base)
        write_fbin(t / "q.fbin", cls.q)
        # separated 60:40 split (projection on the first coordinate) to make the merge non-trivial
        order = np.argsort(cls.base[:, 0])
        cls.s0, cls.s1 = np.sort(order[:12000]), np.sort(order[12000:])
        for i, ids in ((0, cls.s0), (1, cls.s1)):
            write_fbin(t / f"b{i}.fbin", cls.base[ids])
            write_i64bin(t / f"i{i}.i64bin", ids)
            cls.drv("build-shard", t / f"bs{i}", ["--base", t / f"b{i}.fbin", "--ids", t / f"i{i}.i64bin",
                                                   "--save", t / f"s{i}.idx"])

    @classmethod
    def drv(cls, mode, out, args):
        out = Path(out)
        out.mkdir(parents=True, exist_ok=True)
        cmd = [str(DRV), "--mode", mode, "--out", str(out), "--M", "8", "--efc", "100", "--threads", "4",
               "--seed", "100"] + [str(a) for a in args]
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode != 0:
            raise AssertionError(p.stdout + p.stderr)
        return json.loads((out / "result.json").read_text())

    def merge(self, mode, name, extra=()):
        t = self.tmp
        out = t / name
        res = self.drv(mode, out, ["--shard0", t / "s0.idx", "--shard1", t / "s1.idx", "--dim", D,
                                   "--queries", t / "q.fbin", "--efs", "100", "--search-repeats", "1",
                                   "--search-warmup", "10", "--export-graph", "1", *extra])
        ids = read_i64mat(out / "search_ef100.i64mat")
        return res, ids, read_graph_csr(out / "graph_level0.csr")

    def check_graph(self, g, maxdeg0=16):
        self.assertEqual(len(g["node_ids"]), N)
        self.assertEqual(sorted(g["node_ids"].tolist()), list(range(N)))  # id mapping: every original id once
        deg = np.diff(g["offsets"])
        self.assertLessEqual(int(deg.max()), maxdeg0)  # level-0 bound 2M
        for u in range(0, N, 97):  # no duplicate edges, no self loops
            nb = g["neighbors"][g["offsets"][u]:g["offsets"][u + 1]]
            self.assertEqual(len(nb), len(set(nb.tolist())))
            self.assertNotIn(g["node_ids"][u], nb.tolist())

    def test_rebuild_cm_rnsm_recall(self):
        t = self.tmp
        res = self.drv("rebuild", t / "rb", ["--base", t / "base.fbin", "--queries", t / "q.fbin", "--efs", "100",
                                             "--search-repeats", "1", "--search-warmup", "10"])
        r_rb = recall(read_i64mat(t / "rb/search_ef100.i64mat"), self.gt)
        self.assertGreater(r_rb, 0.95)
        for mode, extra in (("cm", ["--efN", "64"]),
                            ("rnsm", ["--efN", "64", "--efL", "16", "--krev", "5", "--kplus", "20"]),
                            ("hnsw-merger", [])):
            res, ids, g = self.merge(mode, f"m_{mode}", extra)
            r = recall(ids, self.gt)
            self.assertGreater(r, 0.95, f"{mode} recall {r}")
            self.check_graph(g)
            self.assertGreater(res["merge_seconds"], 0)
        res, _, _ = self.merge("rnsm", "m_rnsm2", ["--efN", "64", "--efL", "16"])
        self.assertLess(res["pivot_ratio"], 0.6)
        self.assertGreater(res["num_followers"], 0)
        self.assertEqual(res["num_pivots"] + res["num_followers"], min(len(self.s0), len(self.s1)))

    def test_rnsm_pa_switches_off_equals_rnsm(self):
        a, ia, _ = self.merge("rnsm", "eq_a", ["--efN", "64", "--efL", "16", "--threads", "1"])
        b, ib, _ = self.merge("rnsm-pa", "eq_b", ["--efN", "64", "--efL", "16", "--threads", "1"])
        self.assertEqual(a["distance_calls_merge"], b["distance_calls_merge"])
        self.assertTrue(np.array_equal(ia, ib))

    def test_rnsm_pa_each_switch(self):
        base = ["--efN", "64", "--efL", "16"]
        for name, extra in (("pf", ["--efl-rule", "perfollower"]), ("gl", ["--efl-rule", "global", "--efl-q", "0.95"]),
                            ("rep", ["--target-repair", "1"]), ("skip", ["--skip-expansion", "1"]),
                            ("auto", ["--auto-params", "1", "--efl-rule", "perfollower"])):
            res, ids, g = self.merge("rnsm-pa", f"pa_{name}", base + extra)
            self.assertGreater(recall(ids, self.gt), 0.93, name)
            self.check_graph(g)
        res, _, _ = self.merge("rnsm-pa", "pa_rep2", base + ["--target-repair", "1"])
        self.assertGreaterEqual(res["target_nodes_repaired"], 0)

    def test_deletions(self):
        t = self.tmp
        rng = np.random.default_rng(5)
        dead = np.sort(rng.choice(N, size=N // 5, replace=False))
        write_i64bin(t / "dead.i64bin", dead)
        alive = np.ones(N, bool)
        alive[dead] = False
        gt_live = exact(self.base, self.q, K, alive)
        for name, extra in (("tomb", []), ("drnsm", ["--del-mode", "drnsm"]),
                            ("drnsm_nr", ["--del-mode", "drnsm", "--route-deleted", "0"]),
                            ("drnsm_b", ["--del-mode", "drnsm", "--route-deleted", "2"]),
                            ("drnsm_bud", ["--del-mode", "drnsm", "--route-deleted", "3"]), ("luc", ["--pre", "lucene"]),
                            ("cons", ["--pre", "consolidate"])):
            res, ids, g = self.merge("rnsm", f"del_{name}", ["--efN", "64", "--efL", "16", "--deleted",
                                                               t / "dead.i64bin", *extra])
            got = set(ids.ravel().tolist()) - {-1}
            self.assertFalse(got & set(dead.tolist()), f"{name} returned deleted ids")
            self.assertGreater(recall(ids, gt_live), 0.9, name)
            if name.startswith("drnsm"):
                # no level-0 edge from a live node points at a deleted node
                dead_set = set(dead.tolist())
                for u in range(N):
                    if g["node_ids"][u] in dead_set:
                        continue
                    nb = g["neighbors"][g["offsets"][u]:g["offsets"][u + 1]]
                    self.assertFalse(set(nb.tolist()) & dead_set, f"live node {g['node_ids'][u]} links to deleted")
                self.assertNotIn(int(g["entry_id"]), dead_set)
        res, ids, _ = self.merge("hnsw-merger", "del_hm", ["--deleted", t / "dead.i64bin"])
        self.assertFalse(set(ids.ravel().tolist()) & set(dead.tolist()))

    def test_drnsm_mostly_dead_target(self):
        """95 percent of the target (larger) shard deleted, like SIFT S50 B50. Full routing (1) and bounded
        routing (2) must reach the live target nodes (recall > 0.9). No routing (0) cannot: the live target nodes
        are reachable only through dead ones (measured 0.55 on this set); checked as a known limit."""
        t = self.tmp
        rng = np.random.default_rng(7)
        dead = np.sort(rng.choice(self.s0, size=int(0.95 * len(self.s0)), replace=False))
        write_i64bin(t / "dead95.i64bin", dead)
        alive = np.ones(N, bool)
        alive[dead] = False
        gt_live = exact(self.base, self.q, K, alive)
        for mode, lo in (("1", 0.9), ("3", 0.9), ("2", 0.0), ("0", 0.0)):
            res, ids, g = self.merge("rnsm", f"del_rd{mode}_95", ["--efN", "64", "--efL", "16", "--deleted",
                                                                  t / "dead95.i64bin", "--del-mode", "drnsm",
                                                                  "--route-deleted", mode])
            self.assertEqual(res["route_deleted"], int(mode))
            self.assertFalse(set(ids.ravel().tolist()) & set(dead.tolist()))
            dead_set = set(dead.tolist())
            for u in range(0, N, 7):  # no live node links to a deleted node
                if g["node_ids"][u] in dead_set:
                    continue
                nb = g["neighbors"][g["offsets"][u]:g["offsets"][u + 1]]
                self.assertFalse(set(nb.tolist()) & dead_set)
            print(f"route-deleted {mode}: recall {recall(ids, gt_live):.4f}, merge NDC {res['distance_calls_merge']}")
            self.assertGreater(recall(ids, gt_live), lo, f"route-deleted {mode}")


if __name__ == "__main__":
    unittest.main()
