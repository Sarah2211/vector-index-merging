# RNSM reimplementation: what the code does and why

Code: cpp/rnsm_driver.cpp (binary build/cpp/vim_rnsm), helpers cpp/common/vim_hnsw_utils.h.
Paper: Jing, Yang, Li, Qin, Wang, arXiv 2602.17099 v2 (no public code).

## One hnswlib copy for every hnswlib method

vim_rnsm includes the HNSW-Merger headers from build/patched/hnswlib (upstream HNSW-Merger hnswlib plus
patches/hnswlib/0001-threadlocal-counter.patch). Modes build-shard, rebuild, hnsw-merger, cm, rnsm, rnsm-pa all
use the same index class, the same distance function and the same counter. Shards are built once per
partition and seed (mode build-shard, saved with saveIndex) and every merge mode loads fresh copies from disk.

## Merged index layout

The merged index holds the target shard (the larger one) at internal ids [0, nT) and the source shard (the
smaller one; for equal sizes shard0) at [nT, nT + nS). Both shards are copied in full (vectors, labels,
level-0 lists with their stored distances, upper-layer lists, levels, delete flags). Labels are original row
ids, so search results are in original id space.

## The three RNSM phases (paper Algorithm 2)

1. Neighbour expansion: every source node v runs a level-0 beam search in the ORIGINAL source index starting
   from v itself with ef = k+ (v excluded from the results). The first k results are N_k(v).
   Switch --skip-expansion 1 (rnsm-pa): N_k(v) = the k closest entries of v's existing level-0 list.
2. Reverse lists and pivots: R_k(x) = {y : x in N_k(y)}; lazy greedy max-coverage with a max-heap keyed by
   |R_k(x) minus Covered| (stale keys are re-inserted with the current gain). The popped node becomes a pivot,
   its uncovered reverse neighbours become its followers. Runs single-threaded.
3. Merge (parallel over pivots, OpenMP dynamic schedule):
   - pivot p: greedy descent (ef = 1) in the ORIGINAL target index from its entry point to level 1, then a
     level-0 beam search with ef_N. UpdateGraph(p).
   - each follower y of p: level-0 beam search in the target starting from the ef_L best results of the pivot
     (multi-entry beam search; --entry-k changes the count) with ef = ef_L. UpdateGraph(y).
   - UpdateGraph(s): candidates = cross results + s's current list (stored distances, no recomputation);
     duplicates removed; hnswlib's heuristic (getNeighborsByHeuristic2, alpha 1.0) prunes to the level maximum
     (2M on level 0, M above); then a reverse edge t -> s for every selected target node t. If t's list is
     full, t's list plus s is pruned with the same heuristic (as hnswlib does on overflow).
   - Target nodes are never searched: they get cross links only as reverse edges.

All searches read the original (unchanged) target and source indexes; all writes go to the merged index under
hnswlib's per-node locks. So a search never sees a half-written list, and results do not depend on thread
timing except through the order of reverse-edge insertions into full target lists.

The multi-entry beam search is a function in the driver (beam_search), not a patch to the hnswlib copy: it
reads the copy's lists and calls its (counted) distance function. It routes through deleted nodes and, when
asked, does not return them.

## Upper layers (not described in the paper; our choice)

Both shards' upper layers are kept. Every source node with level l >= 1 does one greedy descent in the target
from the target entry point down to layer min(l, Lt) (Lt = target top level), then on each layer from
min(l, Lt) down to 1 a beam search with --ef-upper (default 32) gives cross candidates; UpdateGraph on that
layer (prune to M) adds reverse edges into target nodes on that layer. The descent continues from the best
result of each layer. Source layers above Lt keep their source-only lists. The global entry point is the
entry of the shard with the higher top level (ties: target). The cost of this step is measured separately
(phase_upper_* in result.json).

## CM (cross-query merge baseline)

Mode cm: every source node is a pivot (no expansion, no pivot selection, no followers), so it is RNSM with
100 percent pivots, sharing every other piece of code.

## ef_L rules (rnsm-pa)

- fixed (original RNSM): ef_L = --efL for every follower (the paper grid-searches it).
- global: ef_L = ceil(lambda * Q_q(d(p, y))) for every follower (Q_q = q-quantile over all followers).
- perfollower: ef_L(y) = clamp(ceil(lambda * d(p, y)), ef_min, ef_max).
- lambda: from --lambda-l, or from the automatic step, or (default) lambda = efL / max d(p, y): the grid-tuned
  efL of original RNSM is read as the paper's rule ef_L = lambda x max d(p, y). Then the robust global rule gives
  ef_L = efL x Q_q / max and the per-follower rule efL x d(p, y) / max (clamped to [ef_min, ef_max]). This matches
  the comparison in the preliminary MODEL (per-follower vs max rule and vs p99 rule). Distances are L2 (square root
  of hnswlib's squared L2).

## Automatic parameters (rnsm-pa --auto-params 1, no ground truth, cost counted in the merge)

On a sample of 1 percent of the source nodes (at least 200): reference answer = target beam search with
ef = 400. ef_N = smallest of {32, 48, 64, 96, 128, 200} whose top-10 overlaps the reference by 0.98 or more on
average. For lambda: every sample node slides (like a follower) from the ef_N results of its nearest source
neighbour (stand-in pivot); lambda = smallest of {4, 6, 8, 12, 16, 24, 32, 48, 64} / median d whose mean top-10
overlap with the reference reaches 0.98.

## Target-side repair (rnsm-pa --target-repair 1)

After the merge, target nodes with no level-0 cross link that appeared in some source node's search results run
a beam search in the source index (ef = --ef-repair, default 32) from that source node; UpdateGraph adds the
results (and reverse edges into the source nodes). --repair-min-small-share switches it on only when the
small shard holds at least that share of all vectors.

## Deletions (Phase 6)

--deleted <i64bin of original ids> marks those ids deleted (tombstones) in both loaded shards.
- TOMB: merge as usual; deleted nodes stay in the graph, route searches, and are filtered from results.
- --pre lucene: per shard, lists minus deleted neighbours; a node with fewer than 0.85 of its links left is
  repaired by a search in its own graph (ef = efC) and re-pruned. Then the merge.
- --pre consolidate: per shard, FreshDiskANN-style consolidation (live neighbours + live neighbours of each
  dead neighbour, pruned). Then the merge.
- --del-mode drnsm: deleted nodes are never pivots/followers and never edge targets; each live source node's
  candidates also get the live neighbours of its dead neighbours (two-hop replacement) in the same pruning;
  live target nodes with dead neighbours get the same two-hop repair after the merge; dead entry point
  replaced by a live node on the highest layer that has one.

## Instrumentation

result.json: per phase wall seconds, CPU seconds and distance computations (assemble, auto, expansion,
pivot_selection, merge, upper, dead_repair, target_repair); totals merge_seconds, merge_cpu_seconds,
distance_calls_merge; pivot ratio, followers per pivot, reverse-count skewness, follower distance quantiles;
reverse edges received per target node, zero-cross shares, overflows; pruning survival overall and per decile
of distance to the target; source k-NN distance; sampled exact checks (--gt-sample N pivots and N followers:
recall@10 of their target results vs exact target top-10, best-result distance over exact NN distance).
--log-searches FILE: one row per search (kind, node, pivot, d(p,y), ef, NDC, best distance, g, cross candidates,
cross kept). The extra distances for g, centroid features and exact checks use the uncounted distance function
and run after the timed section (except g and the pivot feature, one uncounted distance per search, logged
only when --log-searches is given).
