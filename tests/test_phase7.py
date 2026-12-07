"""Test for scripts/phase7_checklist.analyse on a tiny rebuild and RNSM merge (20,000 x 32, M=8).
Skipped if build/cpp/vim_rnsm is missing."""
import unittest

import numpy as np

from tests.test_rnsm import DRV, RnsmTests


@unittest.skipUnless(DRV.exists(), "vim_rnsm not built")
class Phase7Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        RnsmTests.setUpClass()
        cls.R = RnsmTests

    def test_analyse_rebuild_and_merge(self):
        from scripts import phase7_checklist as p7
        t = self.R.tmp
        self.R.drv("rebuild", t / "rb", ["--base", t / "base.fbin", "--queries", t / "q.fbin", "--efs", "50",
                                         "--search-repeats", "1", "--search-warmup", "10", "--export-graph", "1"])
        self.R.drv("rnsm", t / "rn", ["--shard0", t / "s0.idx", "--shard1", t / "s1.idx", "--dim", 32,
                                      "--queries", t / "q.fbin", "--efs", "50", "--search-repeats", "1",
                                      "--search-warmup", "10", "--export-graph", "1", "--efN", 64, "--efL", 16])
        X = self.R.base
        shard = np.zeros(len(X), np.int8); shard[self.R.s1] = 1
        gt = np.argsort(((self.R.q[:, None] - X[None]) ** 2).sum(-1), axis=1)[:, :10]
        rng = np.random.default_rng(0)
        nodes = np.sort(rng.choice(len(X), 500, replace=False))
        d = np.sqrt(((X[nodes][:, None] - X[None]) ** 2).sum(-1))
        knn10 = np.sort(d, axis=1)[:, 10]  # column 0 is the node itself
        p7.N_SRC, p7.N_TGT = 20, 500
        out = {}
        for name in ("rb", "rn"):
            r = p7.analyse(t / name, X, self.R.q, gt, shard, 1, 1, nodes, knn10)
            out[name] = r
            self.assertGreaterEqual(r["N1_reach_level0"], 0.99)
            self.assertLessEqual(r["N6_max_out_degree"], 16)
            # greedy ef=1 ends in a local minimum: exact NN only sometimes (measured 0.31 on this set), but close to it
            self.assertGreater(r["R_succ_full_mean"], 0.1)
            self.assertLess(r["R_ratio_full_p50"], 1.5)
            self.assertGreaterEqual(r["R_ratio_full_p50"], 1.0)
            self.assertGreater(r["N3_C_over_rand"], 10)
            self.assertTrue(0 <= r["H3_dominated_level0"] <= 1)
            self.assertEqual(r["H1_layer_sizes"][0], len(X))
        self.assertGreater(out["rn"]["N5_cross_n"], 0)  # the merge created cross-shard edges
        self.assertEqual(out["rb"]["N5_all_n"], out["rb"]["N5_within_n"] + out["rb"]["N5_cross_n"])


if __name__ == "__main__":
    unittest.main()
