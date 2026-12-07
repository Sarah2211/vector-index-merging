# Merging Graph Vector Indexes under Shard Heterogeneity and Deletions

Code, configurations and results for the CS 594 (Vector Databases, Fall 2026, UIC) research project
by Sarah Zahir Syeda. The final report is in [`paper/`](paper/).

Vector databases build a graph index (HNSW) on each shard and later merge the shard graphs instead of
rebuilding from scratch. Recent merge methods (HNSW-Merger, FGIM, RNSM) were evaluated mostly on random,
equal-sized shards without deleted vectors. This project studies pairwise HNSW merging when shards differ
in **size**, are **separated** by content, and contain **deleted** vectors.

**Research questions**

- **RQ1.** How does shard shape (size ratio and separation) affect the cost and quality of search-based
  HNSW merging?
- **RQ2.** Can RNSM adapt its search effort to the shard shape, without ground truth?
- **RQ3.** How should a pairwise merge handle shards that contain deleted vectors?

## What this repository contains

1. **RNSM-PA**, a partition-aware variant of RNSM (`cpp/rnsm_driver.cpp`, mode `rnsm-pa`). It sets each
   follower's search effort from its distance to its pivot, turns target-side repair on by shard size, and
   picks its parameters from a 1% sample instead of a grid search against ground truth. It also contains a
   cost model for merge search work (`scripts/phase3_analysis.py`).
2. **A comparison of merge methods across shard shapes**: HNSW-Merger, FGIM, RNSM and RNSM-PA, with a
   cross-query merge (CM) and a full rebuild as references, on 4 datasets x 4 size ratios x 3 distributions
   (48 partitions). It includes logging of every merge search, a comparison at matched search quality, and an
   NSW/HNSW structure check of 155 merged graphs.
3. **DRNSM**, a deletion-aware RNSM that repairs deleted vectors inside the merge pass, compared with
   tombstone merging, Lucene-style cleanup, consolidate-then-merge (FreshDiskANN-style) and a rebuild on the
   live vectors, including repeated merges.

RNSM has no public code, so it is implemented here on hnswlib following the paper
(see [`docs/RNSM_IMPLEMENTATION.md`](docs/RNSM_IMPLEMENTATION.md)).

## Main findings

All numbers were measured on one Chameleon node ([`ENV.md`](ENV.md)); the report gives the details.

- Every merge beats its own-library rebuild on every partition, by 1.8x to 44.7x.
- **Size ratio sets the cost.** CM and RNSM merge time falls about 10x from 50:50 to 99:1, down to the fixed
  cost of copying both graphs. FGIM's time barely changes with the ratio.
- **Measured separation sets the quality risk.** On separated shards, pruning removes almost all cross-shard
  candidates (SIFT: 10.6% survive at R50, 0.8% at S50), but recall loss passes 1 point only on SIFT S50.
  The partition label alone is misleading: GloVe's "separated" split still shares 35% of neighbours.
- **HNSW-Merger at its default (lambda = 4)** loses 1.1 to 3.2 points on random and mixed splits; with
  lambda = 64 it matches the best methods.
- **Rankings change at matched quality.** RNSM is 1.04x to 1.52x faster than CM at equal settings, but
  0.78x to 1.05x at matched search quality.
- **RNSM-PA** matches RNSM's speed (0.87x to 1.13x) and recall (-0.06 to +0.13 points) without ground truth
  or a grid search, but is not faster: each slide has a large fixed cost (about 789 distance computations on
  SIFT), so lowering the effort for close followers saves little.
- **DRNSM** gives the cheapest clean merge with deletions (no stale edges, 4% to 59% of the rebuild's cost),
  but live degree falls 15.5% over 10 repeated merges, so it needs periodic degree top-ups.

## Repository layout

```
cpp/                  C++ drivers
  rnsm_driver.cpp       vim_rnsm: shard build, rebuild, CM, RNSM, RNSM-PA, HNSW-Merger,
                        deletion variants (tombstone, Lucene-style, consolidate, DRNSM)
  fgim_driver.cpp       vim_fgim: FGIM merge and FGIM-library rebuild
  hnswmerger_driver.cpp vim_hnswmerger: upstream HNSW-Merger driver
  common/               shared I/O and HNSW helpers
src/                  Python pipeline
  plan2.py              data preparation, R/S/X partitions, run one method on one partition
  graphmetrics.py       NSW/HNSW structure metrics
  evaluation.py, groundtruth.py, partitions.py, io_utils.py, runner.py, ...
scripts/              experiment queues, job lists and analysis (one script per stage)
configs/              dataset/method settings and the job lists (configs/jobs/*.json)
patches/              changes to third-party code (hnswlib distance counter, FGIM fixes)
tests/                unit and integration tests
results/              processed results, tables and figures (see results/README.md)
docs/                 implementation notes (RNSM, FGIM fixes, smoke test)
paper/                final report (LaTeX source and figures)
third_party/          upstream code as git submodules (HNSW-Merger, FGIM)
```

## Setup and build

Tested on Ubuntu 24.04, gcc 13.3, cmake 3.28, Python 3.12 (full environment in [`ENV.md`](ENV.md)).

```bash
git clone --recursive <this repository>
cd vector-index-merging
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && pip install h5py faiss-cpu
bash scripts/build_all.sh        # applies patches/, builds vim_rnsm, vim_fgim, vim_hnswmerger
python -m unittest discover -s tests -v
```

## Running the experiments

```bash
export PYTHONPATH=.
bash scripts/download_data.sh                                   # SIFT1M, GIST1M, DEEP1M, GloVe-100
python -m src.plan2 prepare --dataset sift1m
python -m src.plan2 partitions --dataset sift1m                 # 12 partitions: R/S/X x 50/70/90/99
python -m src.plan2 run --dataset sift1m --pid S50 --method rnsm_pa
```

Method names: `hnswlib_rebuild`, `fgim`, `fgim_rebuild`, `cm`, `rnsm`, `rnsm_pa`, `hnsw_merger`, and for
deletions `tomb`, `tomb_hm`, `lucene`, `consolidate`, `drnsm`, `drnsm_nr`, `drnsm_bud`, `rebuild_live`.

[`REPRODUCE.md`](REPRODUCE.md) lists every command, stage by stage, that produced the results in
`results/` and the report. All runs used M = 16, efConstruction = 200, 24 build/merge threads pinned to one
NUMA node, and single-thread search (median of 3 passes, ef from 10 to 400).

## Datasets and partitions

| Dataset | Vectors | Dim | Metric | Queries |
|---|---|---|---|---|
| SIFT1M | 1,000,000 | 128 | L2 | 10,000 |
| GIST1M | 1,000,000 | 960 | L2 | 1,000 |
| DEEP1M | 1,000,000 | 96 | L2 | 10,000 |
| GloVe-100 | 1,183,514 | 100 | cosine | 10,000 |

Each dataset is split into 12 partitions: size ratios 50:50, 70:30, 90:10 and 99:1, times three
distributions: **R** (random), **S** (separated: 2-means, vectors furthest along the centroid axis form the
small shard) and **X** (S with 25% of the small shard swapped at random). Partition names give the
distribution and the big shard's share (S90 = separated 90:10). Separation is measured as the share of the
true 10 nearest neighbours of small-shard points that lie in the other shard
(`results/partitions_summary.csv`).

## Upstream code

- HNSW-Merger: <https://github.com/Kimchuls/HNSWMerger> (submodule `third_party/HNSWMerger`)
- FGIM: <https://github.com/Mingle-2012/pg-fast-merging> (submodule `third_party/pg-fast-merging`)

Upstream code is not edited in place. `patches/hnswlib/0001-threadlocal-counter.patch` replaces the shared
distance counter with a per-thread one so parallel timing is fair, and
`patches/pg-fast-merging/0001-fgim-merge-fixes.patch` fixes three defects that stopped FGIM's merge from
running correctly ([`docs/IMPLEMENTATION_NOTES.md`](docs/IMPLEMENTATION_NOTES.md)).

## Earlier study

The project started as a SIFT1M study of FGIM and HNSW-Merger on three scenarios (configs
`configs/scenario_a.yaml` to `scenario_c.yaml`). Its outputs are kept in `results/report/` and
`results/report_pilot_n50000/`.

## References

- C. Jin, Y. Zhang, J. Liu, J. Wang. Efficient Vector Index Merging in Vector Databases. PACMMOD (SIGMOD) 2026.
- Z. Wu et al. FGIM: A Fast Graph-based Indexes Merging Framework for Approximate Nearest Neighbor Search.
  PACMMOD (SIGMOD) 2026.
- L. Jing, M. Yang, L. Li, J. Qin, W. Wang. Reverse Neighbor Sliding and Order Selection for Efficient
  Multi-Proximity Graph Merging. SIGMOD 2027 (arXiv:2602.17099).
- A. Singh et al. FreshDiskANN: A Fast and Accurate Graph-Based ANN Index for Streaming Similarity Search.
  arXiv:2105.09613, 2021.

## Acknowledgments

Experiments ran on the Chameleon Cloud testbed, supported by the National Science Foundation
(allocation CHI-261767).
