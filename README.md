# Shard Heterogeneity and Distribution Separation in Graph-Based Vector Index Merging

Experiment implementation for the CS 594/597 Vector Databases project.

**Research question.** How do shard-size imbalance and vector-distribution
heterogeneity affect the quality, efficiency and cross-shard connectivity of
graph-based vector index merging, compared with rebuilding an index from the
complete dataset?

Merging methods studied: **FGIM** (Wu et al., SIGMOD 2026) and **HNSW-Merger**
(Jin et al., SIGMOD 2026), against **full HNSW rebuild** and **incremental
insertion** baselines.

**Phase 1 (current): SIFT1M only.** SIFT1M is the one dataset both papers'
code supports at this scale, it ships with exact L2 ground truth, and L2 is
native to every method, so no metric conversion is involved. GloVe-100 stays
fully supported as Phase 2 (see "Adding GloVe later"); nothing in the code has
to change to add it.

## Status

| Component | Implemented | Compiled | Executed (synthetic smoke data) | Experimentally validated (SIFT1M / GloVe) |
|---|---|---|---|---|
| SIFT1M runbook (`scripts/run_sift1m.sh`: build, download, check, prepare, pilot, full run, report) | yes | n/a | yes (on a fake SIFT-format archive) | **not yet run** |
| Data preparation, partitions A/B/C, separation diagnostics | yes | n/a | yes | **not yet run** |
| FGIM merge (`vim_fgim --mode merge`) | yes | yes | yes | **not yet run** |
| HNSW-Merger merge (`vim_hnswmerger --mode merge`) | yes | yes | yes | **not yet run** |
| Full rebuild (`vim_fgim --mode rebuild`) | yes | yes | yes | **not yet run** |
| Incremental insertion (`vim_fgim --mode insert`) | yes | yes | yes | **not yet run** |
| hnswlib rebuild control (`vim_hnswmerger --mode rebuild`) | yes | yes | yes | **not yet run** |
| Shared evaluation (Recall@10, QPS, connectivity, reachability) | yes | n/a | yes | **not yet run** |
| Report generator (tables, plots, scenario effects) | yes | n/a | yes | **not yet run** |
| Unit + driver integration tests | 18 tests | n/a | pass | n/a |

Compiled and executed with GCC 13.3 / CMake 3.28 / OpenMP 4.5 on Ubuntu 24.04
(the same toolchain as the Chameleon node). SIFT1M was **not** reachable from
the build environment, so no research results exist yet; see
`docs/SMOKE_TEST.md` for what was executed and `docs/IMPLEMENTATION_NOTES.md`
for the upstream defects that were found and fixed.

## Quick start: the SIFT1M study (Chameleon node)

```bash
cd ~/vector-index-merging
git submodule update --init --recursive      # FGIM and HNSW-Merger sources
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

VIM_THREADS=40 VIM_COMMAND_PREFIX="numactl --cpunodebind=0 --membind=0" \
  scripts/run_sift1m.sh
```

`scripts/run_sift1m.sh` runs the whole SIFT1M study and logs to `logs/`:

| Step | What happens | Output |
|---|---|---|
| 1 | build both drivers, run the 18 tests | `build/cpp/`, `build/BUILD_INFO.txt` |
| 2 | download SIFT1M from TEXMEX (skipped if present) | `datasets/raw/sift1m/` |
| 3 | confirm the supplied ground truth is exact L2 | printed agreement |
| 4 | prepare + validate: processed copy, A/B/C partitions, measured separation | `datasets/processed/sift1m/`, `datasets/partitions/sift1m/` |
| 5 | **pilot** on the first 100,000 vectors (own data_id `sift1m_n100000`, never mixed into the main results) | `results/report_pilot_n100000/report.md` |
| 6 | full run: 11 runs (FGIM, rebuild, insertion in A/B/C; HNSW-Merger and the hnswlib control in C) | `results/raw/sift1m/`, `results/processed/*.csv` |
| 7 | report on the full SIFT1M rows only | `results/report/report.md` + figures |

Options: `SLICE=50000` changes the pilot size, `SLICE=0` skips it,
`SKIP_FULL=1` stops after the pilot so you can inspect it first, `FORCE=1`
re-runs experiments that already have results. Rerunning the script is safe:
finished steps are reused.

Runtime on the Xeon 8380 node has not been measured yet; most of it is the
single-thread search timing (10 ef values x 3 timed passes x 10,000 queries
per run).

Individual commands, if you prefer to go step by step:

```bash
scripts/build_all.sh
python -m unittest discover -s tests -v
scripts/download_datasets.sh sift1m
python -m src.cli check-gt --dataset sift1m           # expected: exact l2
python -m src.cli prepare  --dataset sift1m
python -m src.cli validate --dataset sift1m           # sizes + measured separation of A/B/C
python -m src.cli run-all  --dataset sift1m
python -m src.cli run      --dataset sift1m --scenario C --method fgim --force   # redo one run
python -m src.cli report                              # table in the terminal
python -m src.cli analyze                             # results/report/report.md + figures
```

`analyze` uses only full-dataset results by default. Pilot (`--limit`) and
synthetic results are reported separately with `--data-ids <id> --out <dir>`.

Pipeline check without any download (about two minutes):

```bash
python -m src.cli make-synthetic --name synthetic
python -m src.cli prepare --dataset synthetic
python -m src.cli run-all --dataset synthetic
python -m src.cli analyze --data-ids synthetic --out results/report_synthetic
```

## SIFT1M: download, preprocess, use

Source: TEXMEX corpus (http://corpus-texmex.irisa.fr), archive
`ftp://ftp.irisa.fr/local/texmex/corpus/sift.tar.gz` (161 MB): 1,000,000 x 128
base vectors, 10,000 queries, exact L2 top-100 ground truth. The
`sift_learn.fvecs` training file in the archive is not used.

### Step 1: download

```bash
scripts/download_datasets.sh sift1m
```

The script downloads the archive into `datasets/raw/_downloads/`, extracts it,
finds the base / query / ground-truth files by name
(`scripts/organize_dataset.py`), checks their headers and sizes, moves them to
`datasets/raw/sift1m/` and writes `SHA256SUMS`.

If the node cannot reach the FTP server, download `sift.tar.gz` on your laptop
and copy it over; the script then uses the local copy:

```bash
scp sift.tar.gz cc@<node-ip>:~/vector-index-merging/datasets/raw/_downloads/
scripts/download_datasets.sh sift1m
```

### Step 2: confirm the ground truth

```bash
python -m src.cli check-gt --dataset sift1m      # expected: "the file is exact l2 ground truth"
```

`prepare` repeats this check and refuses a file that does not match exact
search, so a corrupted or mismatched file cannot slip through.

### Step 3: preprocess (once)

```bash
python -m src.cli prepare  --dataset sift1m
python -m src.cli validate --dataset sift1m
```

`prepare` does, in order:
1. loads the raw files and checks dimensions, finite values and query/ground-truth row counts;
2. writes `datasets/processed/sift1m/base.fbin`, `queries.fbin`, `groundtruth.npy` (top-100) and `dataset.json` (source paths, sha256, ground-truth check);
3. builds the A/B/C partitions with their fixed seeds (`datasets/partitions/sift1m/<S>/`);
4. measures the separation of each partition (cross-shard nearest-neighbour share vs. random, separation index, where the queries' true neighbours live) into `partition.json`.

`validate` prints sizes, the ground-truth check and the measured separation.
Look at it before the long runs: in A and C the cross-shard neighbour share
should be far below the random expectation, in B close to it.

### Step 4: run and analyse

```bash
python -m src.cli run-all --dataset sift1m
python -m src.cli analyze
```

Each run writes the scenario's shard files once (`work/sift1m/<S>/`, vectors
in shard order plus their original row IDs) and passes them to the C++ driver;
results come back in original row IDs and are scored against `groundtruth.npy`.

Disk space for SIFT1M, computed from the file sizes: raw files 0.5 GB,
processed copy 0.5 GB, shard files 0.5 GB per scenario, about 3 GB in total
plus the 161 MB archive (delete `datasets/raw/_downloads/` afterwards).
Level-0 graph exports (about 0.3 GB each) are deleted after their metrics are
computed unless `keep_graphs: true`.

## Adding GloVe later (Phase 2)

Everything is already in place; no code changes are needed.

1. `scripts/download_datasets.sh glove` downloads the SSG copy
   (`http://downloads.zjulearning.org.cn/data/glove-100.tar.gz`, 424 MB,
   1,183,514 x 100, the copy FGIM's README points to).
2. `python -m src.cli check-gt --dataset glove`. SSG is an L2 library, so its
   ground truth may be L2, while GloVe is normally evaluated with cosine
   (FGIM's code treats GloVe as angular). If it reports `l2` or there is no
   ground-truth file, prepare with `--recompute-gt` to compute exact cosine
   ground truth.
3. `python -m src.cli prepare --dataset glove [--recompute-gt]`: GloVe is
   L2-normalised here, so every method (including the L2-only HNSW-Merger)
   runs with L2, which ranks identically to cosine for unit vectors.
4. `python -m src.cli run-all --dataset glove`, then `python -m src.cli analyze`
   (covers both datasets).

Or in one go: `DATASETS="sift1m glove" PREPARE_ARGS_glove="--recompute-gt" scripts/run_full_experiment.sh`.
Note that HNSW-Merger's own paper used GloVe-25, not GloVe-100.

## Experimental design (unchanged)

| Scenario | Shard ratio | Distribution | Seed |
|---|---|---|---|
| A | 50:50 | strongly separated | 59401 |
| B | 90:10 | random | 59402 |
| C (main) | 90:10 | strongly separated | 59403 |

| Method | A | B | C |
|---|---|---|---|
| FGIM | yes | yes | yes |
| Full HNSW rebuild | yes | yes | yes |
| Incremental insertion | yes | yes | yes |
| HNSW-Merger | no | no | yes |
| hnswlib rebuild (reference control) | no | no | yes |

The hnswlib rebuild is a **control, not an extra method**: HNSW-Merger runs
on its own modified hnswlib, while FGIM and both baselines run on the FGIM
library's HNSW. The control lets HNSW-Merger's quality be judged against a
rebuild in the same implementation. Disable it with `run-all --skip-controls`
or `enabled: false` in `configs/methods.yaml`.

Scenario effects reported by `analyze`:
- **imbalance effect** = C minus A (separation fixed, size ratio changes)
- **separation effect** = C minus B (size ratio fixed, separation changes)

## How each method maps to upstream code

| Method | Driver | Upstream code actually executed |
|---|---|---|
| FGIM | `cpp/fgim_driver.cpp --mode merge` | `hnsw::HNSW(dataset, M, efC).build()` per shard, then `MGraph(M, efC).Combine({h0, h1})`, the construction used by upstream `tests/test_merge_from_raw.cpp` |
| Incremental insertion | `cpp/fgim_driver.cpp --mode insert` | `Dataset::aggregate` of the two shards, `HNSW::partial_build(1, n0)` (shard 0), then `HNSW::partial_build(n0, n)` (shard 1 inserted with `addPoint`) |
| Full rebuild | `cpp/fgim_driver.cpp --mode rebuild` | `hnsw::HNSW(full, M, efC).build()` |
| HNSW-Merger | `cpp/hnswmerger_driver.cpp --mode merge` | hnswlib `addPoint` per shard (labels = original row IDs), then `hnswlib::HNSWMerger(i0, i1, &space, lambda, alpha)` |
| hnswlib control | `cpp/hnswmerger_driver.cpp --mode rebuild` | hnswlib `addPoint` over all vectors |

FGIM is compiled from a patched **copy** (`build/patched/`) made by
`scripts/build_all.sh`; the submodule stays at upstream commit
`ac608609`. HNSW-Merger (commit `88f6b717`) is used unmodified. Three FGIM
fixes are required for any FGIM merge to work at that commit; they are in
`patches/pg-fast-merging/` and explained, with evidence, in
`docs/IMPLEMENTATION_NOTES.md`.

## Fixed settings (`configs/experiment.yaml`)

- HNSW `M = 32` (level 0 degree 64 in both libraries), `efConstruction = 200`
- FGIM `sample_rate = 0.3`; HNSW-Merger `lambda = 4`, `alpha = 1.05`
- Search: k = 10, ef in {10, 20, 40, 60, 80, 100, 150, 200, 300, 400}, headline ef = 100,
  1 search thread, 1000 untimed warm-up queries, 3 timed passes (median)
- Build/merge threads: `threads` (0 = all available) or `VIM_THREADS`
- Cosine data (GloVe) is L2-normalised once in `prepare`; every method then runs
  with L2, which ranks identically to cosine for unit vectors. This is how
  HNSW-Merger's L2-only `HNSWMerger()` is used on GloVe without changing its code.

## Metrics (all computed by the same code for every method)

| Metric | Definition |
|---|---|
| `shard0_build_seconds`, `shard1_build_seconds` | independent shard index construction (merge methods; insertion has shard 0 only) |
| `merge_seconds` | merge only, excluding shard builds (FGIM: `Combine`, includes its upper-layer reconstruction; HNSW-Merger: `HNSWMerger`) |
| `full_rebuild_seconds` | full index build over all vectors |
| `insertion_seconds` | inserting shard 1 into the shard 0 index |
| `end_to_end_seconds` | sum of the applicable stages above (shard builds counted sequentially) |
| `recall_at_10` | mean of \|top-10 returned ∩ exact top-10\| / 10 at the headline ef |
| `qps` | queries / median timed pass, 1 thread |
| `recall_at_10_q_shard0/shard1/mixed` | Recall@10 split by where a query's exact top-10 neighbours live (all in shard 0, all in shard 1, or both) |
| `cross_shard_edge_ratio` | cross-shard level-0 edges / all level-0 edges (unique directed, no self loops) |
| `average_cross_shard_degree` | cross-shard level-0 out-edges / number of nodes (original harness definition) |
| `shard{0,1}_avg_cross_degree`, `shard{0,1}_frac_nodes_with_cross_edge` | the same, per shard |
| `reachable_fraction`, `shard{0,1}_reachable_fraction` | share of nodes reachable from the global entry point through the union of all layers; an unreachable node can never be returned |
| `zero_in_degree_nodes` | level-0 nodes nobody points to |
| `peak_rss_mib` | peak resident memory of the driver process |
| curves (`search_curves.csv`) | Recall@10 and QPS for every ef; `analyze` also derives QPS at Recall 0.90 / 0.95 / 0.99 |

Time columns are empty (N/A) when a stage does not apply; they are never 0.
Connectivity for full rebuild is computed under each scenario's shard labels,
giving the "natural" cross-shard edge ratio that merged graphs are compared to.

**Partition separation is measured, not assumed.** `prepare` records in each
`partition.json` the share of a point's exact 10 nearest neighbours that lie in
the other shard (with the value expected under a random split), a centroid
separation index, and how the queries' true neighbours divide between shards.

## Outputs

```text
datasets/processed/<data_id>/      base.fbin, queries.fbin, groundtruth.npy, dataset.json (sha256, metric)
datasets/partitions/<data_id>/<S>/ shard0.npy, shard1.npy, metadata.csv, partition.json (+ separation)
results/raw/<data_id>/<S>/<method>/        run.json, driver.log, result.json, connectivity_<S>.json
results/raw/<data_id>/_shared/<method>/    full_rebuild and hnswlib_rebuild (built once per dataset)
results/processed/measurements.csv         one row per data_id x scenario x method
results/processed/search_curves.csv        one row per ... x ef
results/report/                            report.md, derived_comparisons.csv, scenario_effects.csv, figures/
```

`run.json` records the exact command, both configs, dataset checksums, host,
CPU, RAM, compiler and submodule commits, and environment overrides.

## Repository layout

```text
cpp/                      C++ drivers (vim_fgim, vim_hnswmerger) + CMake
patches/pg-fast-merging/  FGIM fixes applied to the build copy
scripts/                  run_sift1m.sh (Phase 1 runbook), build_all.sh, download_datasets.sh, organize_dataset.py,
                          convert_hdf5.py, run_full_experiment.sh
src/                      Python harness (cli, datasets, partitions, experiment, evaluation, analysis)
configs/                  datasets.yaml, methods.yaml, experiment.yaml, scenario_*.yaml
tests/                    test_core.py (original), test_pipeline.py (new, includes driver tests)
docs/                     IMPLEMENTATION_NOTES.md, SMOKE_TEST.md
third_party/              submodules (unmodified)
```

## Reproducibility checklist

- Run every timed experiment on the same Chameleon node type; do not mix hosts
  (the report warns if run.json files disagree).
- Keep `configs/experiment.yaml` fixed across methods; it is copied into every run.json.
- Build with `scripts/build_all.sh` on the benchmark host (`-march=native`); `build/BUILD_INFO.txt` records compiler and commits.
- Pin threads and memory to one socket (`VIM_COMMAND_PREFIX="numactl --cpunodebind=0 --membind=0"`).
- Repeat key runs (`run ... --force`) to estimate run-to-run variance before interpreting small recall gaps.
- macOS is not a supported benchmark platform (native flags, OpenMP); use it for editing only.
