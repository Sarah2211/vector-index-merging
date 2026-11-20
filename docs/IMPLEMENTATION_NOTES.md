# Implementation notes

What was built in the implementation phase, what was found in the upstream
code, and the evidence for each finding. Status words follow the handover's
convention: *implemented*, *compiled*, *executed*, *experimentally validated*.

## 1. Answers to the handover's open questions

**FGIM**

| Question | Answer |
|---|---|
| Does `Dataset::aggregate()` fail due to the self-comparison? | **Yes, always.** Executed the unmodified upstream `test_merge_from_raw` on a 20k-vector dataset: it aborts with `Cannot merge datasets that are subsets of each other`. The loop compares `datasets[0]` with itself on its first iteration, and `Matrix::belong` is a pointer-equality test. |
| Smallest correct fix | Check every *distinct pair* of datasets for shared storage, then pick the first full dataset as before (patch part 1). |
| Any other blocker? | **Yes, a second, silent one.** After fixing aggregate, the same upstream test reported Recall = 0 at every L with ~500k QPS: the merged base layer was empty. Commit `da7dd1e` ("Add DFS-based Traversal") changed `start_iter_{0}` to `start_iter_{1}`, but `FGIM::Combine` and `MGraph::Combine` still use `start_iter_ == 0` to mean "fresh merge", so `CrossQuery()` never runs. Fixed by tracking checkpoint resumption explicitly (`resumed_from_checkpoint_`, set only when `load_latest` actually loads a checkpoint). With both fixes the same test gives Recall@10 0.958 (L=20) to 0.999 (L=65). |
| Third defect | `Dataset::getInstance(path, metric)` never stores the metric in `distance_`, so `aggregate()` builds an **L2** oracle for the merged dataset even when the shards are angular. One-line fix (patch part 3). It does not affect our runs (all drivers use L2 on normalised data) but would silently change the metric for anyone using `angular`. |
| How are independently loaded shards represented? | Each shard is written by the harness as its own `.fbin` (rows in shard order) and loaded with `Dataset::getInstance(path, L2)`. `aggregate()` concatenates them as `[shard0 ; shard1]`, matching the offsets `CrossQuery` uses. |
| How does MGraph expose its graph and IDs? | `extractHGraph()` (layers) and the public `enter_point_`. Local ID `i < n0` is shard-0 row `i`, otherwise shard-1 row `i - n0`; the driver maps both to original row IDs before writing anything. |
| Cross-shard statistics without changing behaviour? | Yes: the driver exports the final graph after `Combine` returns; nothing inside FGIM is instrumented. |
| C++ to Python interface | Drivers write `result.json`, `search_ef<ef>.i64mat` and `graph_level0.csr`, all in original-ID space (format in `cpp/common/vim_common.h`). |

**HNSW-Merger**

| Question | Answer |
|---|---|
| Build dependencies / FAISS? | **FAISS is not needed.** The Makefile's `CFLAG_FAISS` only adds `-I/usr/local/include -L/usr/local/lib -fopenmp`; nothing includes or links FAISS. The code is header-only hnswlib plus `extension.h`. Our driver includes the headers directly (`-O3 -march=native -fopenmp`). |
| Input format | Not needed: the driver builds both shard indexes in-process with the upstream `HierarchicalNSW::addPoint`, then calls `hnswlib::HNSWMerger`. |
| Globally unique IDs | Each point's hnswlib label is its original dataset row ID, so labels are unique across shards and search results come back in original-ID space directly. The driver refuses to merge without explicit ID files. |
| Recall@100 vs Recall@10 | The upstream evaluation loop is not used. All methods are evaluated by the shared Python code (Recall@10 against exact ground truth), so the algorithm is untouched. |
| L2 only | `HNSWMerger()` takes `L2Space*`. GloVe is L2-normalised in `prepare`; for unit vectors L2 ranking equals cosine ranking (verified: ground truth from normalised-L2 equals raw-cosine ground truth, agreement 1.0, on the synthetic cosine set). |
| `global_counter` | `extension.h` declares `extern float global_counter` (defined in upstream `experiment.cpp`, which we do not compile); the driver defines it. |

**Common framework**

| Question | Answer |
|---|---|
| Identical partitions and queries | Every method reads the same `datasets/processed/<id>/queries.fbin` and the same partition files; shard files are materialised once per scenario from those. |
| Separate timings | Measured inside the drivers with `steady_clock` around each stage only (file I/O excluded). Stages that do not happen are written as `null`. |
| Cross-shard connectivity | One function (`src/evaluation.py::graph_connectivity`) on each driver's level-0 export, plus reachability through all layers from the entry point. |
| Structured outputs / reproducibility | `measurements.csv`, `search_curves.csv`, and per-run `run.json` with command, configs, checksums, host and commits. |

## 2. Incremental insertion: why not `HNSW::add()`

FGIM's `HNSW::add(dataset)` appends the new vectors but keeps the
`VisitedListPool` sized for the original shard. Searches during insertion
then write past the end of the visited array. **Evidence:** a small program
calling `build()` then `add()` under AddressSanitizer reports
`heap-buffer-overflow ... graph::search_layer ... called from HNSW::addPoint
... HNSW::add`. The baseline therefore aggregates `[shard0 ; shard1]` first and
uses `partial_build(1, n0)` then `partial_build(n0, n)`: the same native
`addPoint` insertion routine, timed separately, without the defect and without
modifying upstream code.

## 3. Sanitizer checks of the drivers

All five driver modes were run under AddressSanitizer on a 20k-vector set:

- `vim_fgim` merge / insert / rebuild: clean.
- `vim_hnswmerger` merge / rebuild: clean when compiled with
  `-DNO_MANUAL_VECTORIZATION`. With SIMD enabled ASan reports a 4-byte read
  past a neighbour list in `searchBaseLayer`; this is the well-known hnswlib
  prefetch pattern `_mm_prefetch(visited_array + *(datal + j + 1))`, present
  identically in upstream nmslib/hnswlib, used only as a prefetch address and
  harmless in practice. Left unmodified.

## 4. Other upstream behaviours to be aware of (not changed)

- The HNSW-Merger hnswlib wraps every distance computation with a global atomic
  counter (`fstdistfunc_wrapper`). This adds overhead to its builds, merges and
  searches, equally for HNSW-Merger and the hnswlib control. The counts are
  recorded (`distance_calls_merge`, etc.).
- FGIM's HNSW leaves a small share of nodes unreachable from the entry point
  (about 0.3% on the synthetic set for the rebuild). This is measured
  (`reachable_fraction`), not corrected.
- The upstream README argument order for `test_merge_from_raw` is wrong; the
  parser expects `base query groundtruth metric M`. Irrelevant to our drivers.

## 5. Files added or changed

| File | Change |
|---|---|
| `cpp/` | new: `fgim_driver.cpp`, `hnswmerger_driver.cpp`, `common/vim_common.h`, `CMakeLists.txt` |
| `patches/pg-fast-merging/0001-fgim-merge-fixes.patch` | new: the three FGIM fixes |
| `scripts/` | new: `build_all.sh`, `download_datasets.sh`, `convert_hdf5.py`, `run_full_experiment.sh` |
| `src/datasets.py`, `src/experiment.py`, `src/analysis.py`, `src/adapters/drivers.py` | new |
| `src/cli.py` | rewritten: same commands plus `make-synthetic`, `run-all`, `analyze`; `run` now executes |
| `src/evaluation.py` | vectorised; original function signatures kept; added grouped recall, connectivity on driver exports, reachability |
| `src/groundtruth.py` | blocked over queries (matrix products); same signature; optional self-exclusion |
| `src/io_utils.py` | vectorised fvecs/ivecs; added fbin writer, driver file readers |
| `src/partitions.py` | partitioning unchanged; added `separation_diagnostics` |
| `src/runner.py` | scope adds the `hnswlib_rebuild` control for C; CSV upsert |
| `src/adapters/base.py`, `external.py` | removed (replaced by `drivers.py`) |
| `configs/` | `methods.yaml` filled in, `experiment.yaml` new, synthetic datasets added |
| `tests/test_pipeline.py` | new: 14 tests incl. every driver mode end to end |
| `third_party/` | **unchanged** |
