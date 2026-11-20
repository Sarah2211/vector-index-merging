# Smoke test record (pipeline validation only, NOT research results)

Executed in the implementation environment on 2026-11-20:
Ubuntu 24.04, GCC 13.3.0, CMake 3.28.3, OpenMP 4.5, Python 3.13,
2 vCPUs (Intel Xeon @ 2.10GHz), 7.8 GiB RAM. SIFT1M and GloVe were not
reachable from that environment, so everything below uses synthetic data.

## What was executed

| Check | Result |
|---|---|
| Unmodified upstream FGIM `test_merge_from_raw` (20k x 32 synthetic) | aborts: `Cannot merge datasets that are subsets of each other` |
| Same test with the aggregate fix only | runs, but Recall = 0 at every L (empty merged graph, CrossQuery skipped) |
| Same test with both fixes | Recall@10 0.958 (L=20) to 0.999 (L=65) |
| `scripts/build_all.sh` from a clean tree | builds `vim_fgim` and `vim_hnswmerger`, no warnings |
| `python -m unittest discover -s tests` | 18 tests pass (4 original + 14 new, incl. all 5 driver modes) |
| AddressSanitizer, all driver modes | clean (see IMPLEMENTATION_NOTES.md section 3 for the benign hnswlib prefetch read) |
| AddressSanitizer, FGIM `HNSW::add()` | heap-buffer-overflow (why insertion uses `partial_build`) |
| Cosine path (`synthetic-cosine`) | processed vectors unit-norm; normalised-L2 ground truth equals raw-cosine ground truth (agreement 1.0) |
| Supplied ground-truth file | accepted with top-10 agreement 1.0; a deliberately shuffled file is rejected (agreement 0.005) |
| `--limit` | creates a separate `data_id` (`sift1m_n10000`) and recomputes exact ground truth |
| `scripts/run_sift1m.sh` on a fake SIFT-format archive (60k x 128, 500 queries, TEXMEX layout incl. `sift_learn.fvecs`), `SLICE=20000` | all 7 steps pass in 2.5 minutes: archive organised, ground truth confirmed as exact L2 (agreement 1.0), pilot report (11 runs) and full report (11 runs) written to separate directories |
| Full pipeline from clean state: `make-synthetic` (100k x 64, 2000 queries, 24-cluster Gaussian mixture), `prepare`, `run-all`, `analyze` | all 11 runs succeed in about 4 minutes; report in `docs/smoke_test_report/` |

## What the smoke run shows (and does not)

It shows that every method runs on the same partitions and queries, that
timings, recall, QPS, per-shard query recall, cross-shard connectivity and
reachability are produced for each run, and that the report and figures build.

It does **not** answer the research question: the synthetic data is easy
(Recall@10 near 0.99 for every method at ef=100), it ran on 2 vCPUs, and
each configuration ran once. In scenario C only 22 of 2000 synthetic queries
had all their true neighbours in shard 1, so per-shard recall there is noisy.
Use `docs/smoke_test_report/report.md` only as an example of the output format.
