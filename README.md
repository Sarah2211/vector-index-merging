# Vector Index Merging Experiment Harness

This package is the experiment harness for the study:

**Shard Heterogeneity and Distribution Separation in Graph-Based Vector Index Merging**

It is designed to live in the root of the existing `vector-index-merging` repository.
It does not copy or modify the third-party repositories. Keep these submodules:

- `third_party/HNSWMerger`
- `third_party/pg-fast-merging`

## Research design encoded here

Datasets:
- SIFT1M
- GloVe (100-dimensional release)

Scenarios:
- A: 50:50, strongly separated
- B: 90:10, random
- C: 90:10, strongly separated

Methods:
- FGIM: A, B, C
- Full HNSW rebuild: A, B, C
- Incremental insertion: A, B, C
- HNSW-Merger: C only

Metrics:
- merge/build/insertion time (reported separately)
- Recall@10
- QPS
- cross-shard edge ratio
- average cross-shard degree

## Important implementation boundary

The data preparation, deterministic partitioning, ID/shard metadata, exact
ground-truth generation, recall/QPS evaluator, graph-connectivity evaluator,
result schema, and orchestration are implemented here.

The two research repositories expose different C++ APIs and file conventions.
This package deliberately does **not** guess undocumented command-line
arguments or silently claim that an adapter has been validated. The FGIM and
HNSW-Merger adapter modules therefore provide strict integration points and
fail with actionable messages until the repository-specific build/export
commands are confirmed on the Chameleon instance. This avoids producing
scientifically invalid measurements.

In particular:
- The inspected HNSW-Merger builder is hardcoded to L2. Do not use it for a
  cosine GloVe comparison without a documented code change and validation.
- HNSW-Merger must use unique external labels across shards.
- All methods must be evaluated with the same query vectors and exact
  ground truth.
- `merge_time` is N/A for full rebuild; `build_time` is N/A for a merge-only
  stage; incremental insertion time is recorded separately.
- Connectivity is only computed from a graph export whose node IDs are
  explicitly mapped to original vector IDs.

## 1. Environment

Recommended target: the Chameleon compute instance, not the Mac laptop,
because the FGIM build uses native CPU flags and OpenMP.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The FGIM repository requires a C++17 compiler and OpenMP. Its CMake build
should be run from the Chameleon Linux environment after confirming compiler
compatibility.

## 2. Expected dataset files

Place the source files under `datasets/raw/`. The default configurations use:

```text
datasets/raw/sift1m/
  sift_base.fvecs
  sift_query.fvecs
  sift_groundtruth.ivecs

datasets/raw/glove/
  glove_base_100d.fvecs
  glove_query_100d.fvecs
  glove_groundtruth.ivecs
```

Change paths in `configs/datasets.yaml` if your filenames differ.

Supported vector formats:
- `fvecs`: one int32 dimension followed by that many float32 values per row
- `ivecs`: one int32 dimension followed by that many int32 values per row
- `fbin`: int32 row count, int32 dimension, then float32 matrix
- `ibin`: int32 row count, int32 dimension, then int32 matrix
- `.npy`: NumPy arrays

The reader validates dimensions and truncated files. It does not download
datasets or invent missing ground truth.

## 3. Prepare partitions

Run a small smoke test first:

```bash
python -m src.cli prepare --dataset sift1m --limit 20000
```

Then prepare the full dataset:

```bash
python -m src.cli prepare --dataset sift1m
python -m src.cli prepare --dataset glove
```

Partitions are saved in `datasets/partitions/<dataset>/<scenario>/`.
Each partition includes:
- `shard0.npy`, `shard1.npy`: row indices into the original base matrix
- `metadata.csv`: original row ID and shard ID
- `partition.json`: seed, method, sizes, and separation diagnostics

The original vector matrix is never rewritten by partitioning. The shard files
contain row indices, preserving the link to the source dataset.

### Strong separation

The implementation uses deterministic two-cluster KMeans on a seeded sample
of the base vectors, then orders vectors by their nearest-centroid assignment.
For 50:50, the two ends of that ordering form the shards. For 90:10, the
small shard is selected from the farthest end of the ordering. The script
reports centroid distance and average cross-shard nearest-centroid distance
as diagnostics. This is an operational partition definition, not a claim that
all datasets have naturally occurring two-cluster structure.

Random partitions use a fixed seed and exact requested sizes.

## 4. Exact ground truth

If a dataset ground-truth file is supplied, it is used as-is after validating
that its query count is correct. Otherwise, exact top-k ground truth can be
generated with a blocked brute-force calculation:

```bash
python -m src.cli groundtruth --dataset sift1m --k 100
```

The metric is configured per dataset. Do not compare cosine and L2 results
as if they were equivalent. For cosine, vectors are normalized and inner
product is used; for L2, squared Euclidean distance is used.

## 5. Run the harness

```bash
python -m src.cli validate --dataset sift1m
python -m src.cli report --input results/processed/measurements.csv
```

`run` is intentionally fail-fast until the FGIM and HNSW-Merger adapter
commands have been validated and configured. It will not silently substitute
a different algorithm. See `configs/methods.yaml` and
`src/adapters/README.md`.

## 6. Result schema

`results/processed/measurements.csv` uses one row per dataset/scenario/method.
Unavailable stage timings are blank/NA, never zero.

The evaluator functions can be used by any adapter that returns:
- query result IDs in original-dataset row-ID space
- query elapsed time (or a per-query latency array)
- graph edges in original-dataset row-ID space, if connectivity is measured

## 7. Reproducibility checklist

Record:
- Chameleon node model, CPU, RAM, kernel, compiler, CMake and OpenMP versions
- git commit and submodule commit IDs
- dataset checksums and source URLs
- random seed and partition metadata
- HNSW `M`, `efConstruction`, search `ef`, and thread count
- same query vectors, exact ground truth, and top-k for all methods
- warm-up policy and number of timed queries

Do not mix timings from different hardware or compiler builds.
