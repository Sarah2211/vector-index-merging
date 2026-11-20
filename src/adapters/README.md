# Algorithm adapter contract

Adapters must return result IDs in **original dataset row-ID space**.

A validated adapter must implement:
1. `build_shard_indexes(...)`
2. `merge(...)` (for merge methods)
3. `search(...)` returning an `n_queries x k` integer array and elapsed seconds
4. `export_edges(...)` returning directed edges in original row-ID space

Do not infer original IDs from graph-local IDs. Export an explicit mapping.

## FGIM

The inspected `test_merge_two_pg_indexes` command accepts:
`<graph1> <base path1> <graph2> <base path2> <M> <metric> <output>`

However, a valid end-to-end pipeline also needs a verified way to:
- build and save each shard graph in the exact FGIM graph format;
- write each shard's vectors in the corresponding expected format;
- search the merged graph and export graph edges;
- translate local graph IDs to original row IDs.

The raw merge test constructs indexes internally, but its default split is not
the experiment's controlled partition. Do not use it as-is for the study.

## HNSW-Merger

The inspected `build_index.cpp` accepts a config file containing:
`dim`, `max_elements`, `nb`, `M`, `ef_construction`, `lrange`, `rrange`,
`base_filepath`, and `index_path`.

It builds an L2 index over `[lrange, rrange)` and uses the row number as the
external label. The merge implementation uses external labels as lookup keys.
For separately built shards, ensure labels are globally unique and preserve a
separate mapping to original IDs. The inspected builder uses L2Space, so only
use it with an L2 experiment unless the implementation is deliberately changed
and revalidated.

The experiment executable uses a different config parser from `build_index`.
Do not pass one config format to the other.
