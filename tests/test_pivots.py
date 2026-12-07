"""Pivot selection on a hand-made 10-node source (the logic of the paper's Fig. 7: lazy greedy maximum coverage
over reverse k-NN lists). Black-box test of vim_rnsm: the search log lists every pivot (kind 0) and every
follower with its pivot (kind 1), in source internal ids (= order of the ids file with 1 build thread).

Source points on a line (second coordinate 0), internal ids 0..9 at positions
  0, 1, 2, 10, 11, 12, 13, 20, 21, 30.   k = 2 (exact k-NN, k+ = 20 > n).
Reverse lists: R0={1,2} R1={0,2} R2={0,1} R3={4} R4={3,5,6} R5={3,4,6} R6={5,7,8} R7={8,9} R8={7,9} R9={}.
Lazy greedy (ties: larger id first, as std::priority_queue on (count, id)):
  pivot 6 -> followers {5,7,8}; pivot 2 -> {0,1}; pivot 4 (gain re-evaluated 3 -> 1) -> {3}; pivot 9 -> {}.
"""
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from src.io_utils import write_fbin, write_i64bin

ROOT = Path(__file__).resolve().parents[1]
DRV = Path(os.environ.get("VIM_RNSM_BIN", ROOT / "build/cpp/vim_rnsm"))  # VIM_RNSM_BIN: e.g. the ASan build


@unittest.skipUnless(DRV.exists(), "vim_rnsm not built")
class PivotTests(unittest.TestCase):
    def test_hand_made_pivots(self):
        t = Path(tempfile.mkdtemp())
        src = np.array([[x, 0.0] for x in (0, 1, 2, 10, 11, 12, 13, 20, 21, 30)], dtype=np.float32)
        tgt = np.array([[x + 0.5, 3.0] for x in range(0, 48, 4)], dtype=np.float32)  # 12 points: the larger shard is the target
        write_fbin(t / "t.fbin", tgt); write_i64bin(t / "t.i64bin", np.arange(10, 22))
        write_fbin(t / "s.fbin", src); write_i64bin(t / "s.i64bin", np.arange(0, 10))
        write_fbin(t / "q.fbin", src[:3])

        def drv(mode, out, args):
            Path(out).mkdir(parents=True, exist_ok=True)
            cmd = [str(DRV), "--mode", mode, "--out", str(out), "--M", "8", "--efc", "50", "--threads", "1",
                   "--seed", "100"] + [str(a) for a in args]
            p = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            return json.loads((Path(out) / "result.json").read_text())

        drv("build-shard", t / "b0", ["--base", t / "t.fbin", "--ids", t / "t.i64bin", "--save", t / "s0.idx"])
        drv("build-shard", t / "b1", ["--base", t / "s.fbin", "--ids", t / "s.i64bin", "--save", t / "s1.idx"])
        res = drv("rnsm", t / "m", ["--shard0", t / "s0.idx", "--shard1", t / "s1.idx", "--dim", 2,
                                    "--queries", t / "q.fbin", "--efs", "10", "--search-repeats", "1",
                                    "--search-warmup", "1", "--efN", 16, "--efL", 8, "--krev", 2, "--kplus", 20,
                                    "--log-searches", t / "m" / "searches.csv"])
        log = pd.read_csv(t / "m" / "searches.csv")
        piv = sorted(log[log.kind == 0].node.tolist())
        fol = {int(r.node): int(r.pivot) for r in log[log.kind == 1].itertuples()}
        self.assertEqual(res["num_pivots"], 4)
        self.assertEqual(piv, [2, 4, 6, 9])
        self.assertEqual(fol, {5: 6, 7: 6, 8: 6, 0: 2, 1: 2, 3: 4})


if __name__ == "__main__":
    unittest.main()
