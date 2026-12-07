import unittest

import numpy as np
from scipy.sparse import csr_matrix

from scripts.phase7_live import live_metrics


class LiveTests(unittest.TestCase):
    def test_dead_entry_and_cut(self):
        # ring 0->1->2->3->4->0 ; node 2 dead: live graph 3->4->0->1, 1 has no live out-edge except to dead 2
        src = np.array([0, 1, 2, 3, 4]); dst = np.array([1, 2, 3, 4, 0])
        A = csr_matrix((np.ones(5, np.int8), (src, dst)), shape=(5, 5))
        levels = np.array([0, 0, 1, 0, 0])  # entry 2 on layer 1 is dead; no other node on layer 1
        live = np.array([True, True, False, True, True])
        r = live_metrics(A, levels, {}, 2, live)
        self.assertTrue(r["entry_was_dead"])
        self.assertEqual(r["live_n"], 4)
        self.assertEqual(r["N6_max_out_degree"], 1)
        self.assertAlmostEqual(r["N6_mean_out_degree"], 3 / 4)
        self.assertAlmostEqual(r["N1_largest_scc_share"], 1 / 4)  # chain, no cycle without node 2
        self.assertLessEqual(r["N1_reach_level0"], 1.0)


if __name__ == "__main__":
    unittest.main()
