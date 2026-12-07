# results/: what every file and column means

All numbers here are MEASURED on the node described in ENV.md unless a column name says otherwise
(`*_REPORTED` = from a paper, `MODEL_*` = preliminary model estimate). Ratios computed by the analysis scripts are
DERIVED (the formula is in the script that writes them).

## Files

| file | written by | content |
|---|---|---|
| processed/measurements.csv | src/plan2.py (`_record`), scripts/phase6_rounds.py | one row per run (key below) |
| processed/search_curves.csv | src/plan2.py | one row per run and search ef (recall-QPS curve) |
| partitions_summary.csv | src/plan2.py partitions | 48 partitions: sizes, separation, query groups |
| phase0/, phase0_t1/ | scripts/phase0_counter_check.py | counter patch check (24 threads, 1 thread) |
| phase2_validation.csv | scripts/phase2_select.py | per dataset: selected CM and RNSM, paper check, baselines |
| phase2_grid_<did>.csv | scripts/phase2_select.py | every RNSM grid run of Phase 2 |
| phase2_selected_params.json | scripts/phase2_select.py | selected original-RNSM parameters per dataset |
| layer1/mechanism_<method>.csv | scripts/phase3_analysis.py | Phase 3 per-partition mechanism table |
| layer1/cost_model_fit_<method>.csv | scripts/phase3_analysis.py | cost-model fit (R^2 on held-out searches) |
| layer1/cost_model_partition_error_<method>.csv | scripts/phase3_analysis.py | predicted vs measured search NDC per partition |
| ablation.csv | scripts/phase4_analysis.py | Phase 4 cumulative ablation table |
| phase4_freeze_candidates.csv, phase4_frozen_pa.txt | scripts/phase4_analysis.py | freeze rule output |
| nsw_checklist.csv, nsw_checklist/*.md | scripts/phase7_checklist.py | Phase 7 checklist (one row per graph x metric) |
| phase2_pareto.csv | scripts/phase2_select.py | RNSM vs CM at matched QPS (Phase 2) |
| phase5_summary.csv | scripts/phase5_analysis.py | Phase 5: one row per dataset x partition x method, with speedup vs own-library rebuild and vs CM, recall gaps at ef 40/80/120 |
| phase5_flags.csv | scripts/phase5_analysis.py | partitions where a method is more than 1 point below its own-library rebuild, or the speed ranking differs from R50 |
| phase5_costmodel.csv | scripts/phase5_analysis.py | predicted (Phase 3 means) vs measured search NDC for rnsm and rnsm_pa |
| phase5_curves.csv | scripts/phase5_analysis.py | recall-QPS-NDC curves used by the Phase 5 figures |
| phase5_tables.md | scripts/phase5_report_tables.py | markdown tables of the Phase 5 results |
| phase5_extras_{hm,cm_match,repeats,gist_efl,glove_fgim}.csv | scripts/phase5_extras.py | HNSW-Merger lambda sweep, CM matched quality, 3-seed repeats, GIST efL diagnostic, GloVe FGIM |
| phase6_summary.csv, phase6_gap.csv, phase6_failed.csv | scripts/phase6_analysis.py | Phase 6 deletion runs, D5 gap check against rebuild_live, runs that did not finish |
| phase6_repair_term.csv | scripts/phase6_d6_analysis.py | DRNSM repair NDC vs repaired nodes (cost-model repair term) |
| phase6_d6_rounds.csv, phase6_d6_decay.csv | scripts/phase6_d6_analysis.py | D6 repeated merges per round; degree-decay rule () |
| phase6_tables.md | scripts/phase6_report_tables.py | markdown tables of the Phase 6 results |
| graphs/MANIFEST.md | scripts/graph_manifest.py | kept merged graphs: path, size, sha256, M, efC, entry point (graphs stay in raw/, not in git) |
| raw/<did>/<pid or _shared>/<method>/<tag>/ | drivers | result.json (driver output), eval.json (recall curve), run.json (command), driver.log; searches.csv for instrumented runs (not copied to git) |
| figures/ | analysis scripts | PNG and PDF figures |

## Key of measurements.csv and search_curves.csv

`data_id, scenario, method, params, seed, repeat, delete_pattern, delete_rate, round`.
- scenario: partition id (R/S/X x 50/70/90/99, e.g. S90), or D6 for repeated merges. Full rebuilds are recorded under
  the partition id of the job that ran them, with run_dir under `_shared`.
- method: hnswlib_rebuild, fgim_rebuild, cm, rnsm, rnsm_pa, hnsw_merger, fgim; deletions: rebuild_live, tomb,
  tomb_hm, lucene, consolidate, drnsm (routes through dead nodes), drnsm_nr (no routing, live entry), drnsm_bud
  (routing with a dead-expansion budget). Suffix `_log` = instrumented run (search logging on; its timing is not used).
- params: driver parameters as `k=v` pairs (efN, efL, krev, kplus; rnsm-pa switches; lambda and alpha for
  HNSW-Merger; sample_rate for FGIM).
- seed: hnswlib level seed (100; 101, 102 for repeats). repeat: repeat index.
- delete_pattern / delete_rate: U, BIG, SMALL, K, B and percent of all vectors (empty without deletions);
  D6 rows: U2_per_round and 2. round: D6 round number.

## Main columns of measurements.csv

| column | meaning |
|---|---|
| merge_seconds, merge_cpu_seconds | wall and CPU seconds of the merge (shards loaded, not counted; search excluded) |
| distance_calls_merge | distance computations during the merge (thread-local counters, summed) |
| full_build_seconds | full build time (rebuild methods) |
| qps_at_r90 / r95 / r99 | queries per second (1 thread) at recall@10 = 0.90 / 0.95 / 0.99, linear interpolation on the ef curve; empty if never reached |
| ndc_at_r90 / r95 / r99 | distance computations per query at that recall |
| recall_at_ef80, recall_at_ef80_q_small / big / mixed | recall@10 at ef = 80, overall and per query group (group = where the query's true top-10 lies) |
| max_recall | recall@10 at ef = 400 |
| phase_<stage>_seconds / _cpu_seconds / _ndc | per-stage cost of RNSM: assemble (copy both graphs into the merged index), auto (rnsm-pa sample), expansion (k+ neighbour search inside the source), pivot_selection, merge (pivot searches, follower slides, pruning, reverse edges), upper (upper layers), dead_repair, target_repair |
| num_pivots, num_followers, pivot_ratio | pivot selection result (pivot_ratio = pivots / live source nodes) |
| follower_distance_max, follower_distance_q, lambda_l_final, efl_global | ef_L rule inputs and outputs |
| target_zero_cross_share, source_zero_cross_share | share of target / source nodes with no cross-shard level-0 edge after the merge |
| target_list_overflows | reverse edges that hit a full target list (re-pruned) |
| cross_candidates_mean, cross_kept_mean, cross_survival_share | cross candidates per source node and share kept by pruning |
| target_nodes_repaired, target_nodes_dead_repaired | nodes touched by target-side repair / DRNSM dead repair |
| live_n, index_n, deleted_in_index, stale_edge_share, live_reach_* | deletion runs: live vectors, index size, dead nodes still in the index, share of live-source edges pointing at dead nodes, reachability of live nodes from the entry point (dead nodes may route / live only) |
| live_mean_live_out_degree, live_share_below_half_first_degree, cumulative_merge_seconds | D6 per-round degree and cost |
| efN_used, lambda_l_used, auto_sample_size, auto_params | rnsm-pa automatic parameters: efN and lambda chosen from the source sample (no ground truth) |
| target_repair, repair_min_small_share | rnsm-pa target-side repair switch and its gate (repair only if small share >= this; 0 = always) |
| route_deleted, dead_budget | DRNSM merge-search routing mode (0 none, 1 full, 2 beam-fill, 3 budget) and the dead-expansion budget factor (mode 3) |
| g_stale_edge_share, g_live_* | deletion graph metrics: share of live edges to dead nodes, live reachability, live out-degree |
| g_* | graph metrics of the exported merged graph (src/graphmetrics.py), only for runs with keep_graph |
| peak_rss_mib* | peak resident memory |
| lane | 0 or 1 (NUMA node the job was pinned to) |

Columns after `role` (driver_metric ... upper_layer_edges) come from the earlier pilot runs (scenarios A, B, C,
data_id sift1m_n50000 and sift1m) of the original repository and are kept as they were.
