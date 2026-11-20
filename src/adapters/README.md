# Algorithm adapters

All methods run through two C++ drivers built from `cpp/` by `scripts/build_all.sh`:

| Method | Driver / mode | Algorithm code used |
|---|---|---|
| `fgim` | `vim_fgim --mode merge` | FGIM `hnsw::HNSW` per shard, then `MGraph::Combine` (patched copy of `third_party/pg-fast-merging`) |
| `incremental_insertion` | `vim_fgim --mode insert` | FGIM `hnsw::HNSW` over shard 0, then `HNSW::partial_build` inserts shard 1 |
| `full_rebuild` | `vim_fgim --mode rebuild` | FGIM `hnsw::HNSW::build` over all vectors |
| `hnsw_merger` | `vim_hnswmerger --mode merge` | hnswlib build per shard, then upstream `hnswlib::HNSWMerger` (unmodified) |
| `hnswlib_rebuild` (control) | `vim_hnswmerger --mode rebuild` | hnswlib build over all vectors |

`drivers.py` builds the command lines from `configs/experiment.yaml`.

Driver contract (see `cpp/common/vim_common.h`):
- inputs: `.fbin` vectors, `.i64bin` original row IDs per shard, `.fbin` queries
- outputs, all in **original row-ID space**:
  - `result.json` with stage timings (`null` when a stage does not apply),
    per-ef search timings, parameters, peak RSS
  - `search_ef<ef>.i64mat` top-k result IDs per query
  - `graph_level0.csr` level-0 adjacency + entry point

Why `insert` uses `partial_build` instead of `HNSW::add`: `HNSW::add()` grows
the dataset but keeps the `VisitedListPool` sized for the original shard, so
searches during insertion index past the end of the visited array. Using
`partial_build` over the pre-aggregated `[shard0; shard1]` dataset runs the
same `addPoint` insertion routine without that defect and without modifying
upstream code.
