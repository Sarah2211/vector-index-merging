# NSW/HNSW checklist: glove100 S90

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/glove100/S90/cm/efN128_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.065 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.942 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.237 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0895 | 0.0955 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 369.1 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.008809 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.22 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.106 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.05 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.222 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0002292 | 0.0004981 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.931 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1259 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.6538 | 0.8846 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9944 | 0.9958 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.331 | 1.312 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.428 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74398, 4557, 287, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0629, 0.0613, 0.063, 0.0523] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74398, 'H2b_L1_small_nodes': 7311, 'H2b_L1_cross_share': 0.05395702829737878, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4557, 'H2b_L2_small_nodes': 435, 'H2b_L2_cross_share': 0.06170703575547866, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 287, 'H2b_L3_small_nodes': 28, 'H2b_L3_cross_share': 0.07628865979381444, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.031914893617021274, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 7553, 'H2b_L1_cross_share': 0.09419771797878121, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 443, 'H2b_L2_cross_share': 0.10239596113437971, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 23, 'H2b_L3_cross_share': 0.10621904237754541, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.24761904761904763, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.43 vs level-0-only 3.58 (rebuild 5.55 vs 3.75)

## results/raw/glove100/S90/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.066 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.941 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.236 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0895 | 0.0955 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 387.5 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.009121 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.22 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.128 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.049 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.22 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.000236 | 0.0004981 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.977 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1285 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.6538 | 0.8846 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9944 | 0.9958 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.331 | 1.312 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.418 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74398, 4557, 287, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0629, 0.0613, 0.063, 0.0523] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74398, 'H2b_L1_small_nodes': 7311, 'H2b_L1_cross_share': 0.05395785023514519, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4557, 'H2b_L2_small_nodes': 435, 'H2b_L2_cross_share': 0.06170703575547866, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 287, 'H2b_L3_small_nodes': 28, 'H2b_L3_cross_share': 0.07628865979381444, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.031914893617021274, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 7553, 'H2b_L1_cross_share': 0.09419771797878121, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 443, 'H2b_L2_cross_share': 0.10239596113437971, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 23, 'H2b_L3_cross_share': 0.10621904237754541, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.24761904761904763, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.42 vs level-0-only 3.58 (rebuild 5.55 vs 3.75)

## results/raw/glove100/S90/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0645 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.945 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.236 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.091 | 0.0955 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 264.4 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.006588 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.22 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.042 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.052 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.249 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.001744 | 0.0004981 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.711 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.09112 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.6538 | 0.8846 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9944 | 0.9958 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.331 | 1.312 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.414 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74398, 4557, 287, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0629, 0.0613, 0.063, 0.0523] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74398, 'H2b_L1_small_nodes': 7311, 'H2b_L1_cross_share': 0.05395460935232922, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4557, 'H2b_L2_small_nodes': 435, 'H2b_L2_cross_share': 0.06172056342901631, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 287, 'H2b_L3_small_nodes': 28, 'H2b_L3_cross_share': 0.07628865979381444, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.031914893617021274, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 7553, 'H2b_L1_cross_share': 0.09419771797878121, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 443, 'H2b_L2_cross_share': 0.10239596113437971, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 23, 'H2b_L3_cross_share': 0.10621904237754541, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.24761904761904763, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.41 vs level-0-only 3.63 (rebuild 5.55 vs 3.75)

## results/raw/glove100/S90/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.064 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.889 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.241 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.101 | 0.0955 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 537.5 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.0126 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.219 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.128 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.051 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.233 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.002653 | 0.0004981 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.999 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1549 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.7308 | 0.8846 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9972 | 0.9958 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.371 | 1.312 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.389 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74398, 4557, 287, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0629, 0.0613, 0.063, 0.0523] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74398, 'H2b_L1_small_nodes': 7311, 'H2b_L1_cross_share': 0.021557165751134255, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4557, 'H2b_L2_small_nodes': 435, 'H2b_L2_cross_share': 0.029322866679081495, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 287, 'H2b_L3_small_nodes': 28, 'H2b_L3_cross_share': 0.060362173038229376, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.042105263157894736, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 7553, 'H2b_L1_cross_share': 0.09419771797878121, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 443, 'H2b_L2_cross_share': 0.10239596113437971, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 23, 'H2b_L3_cross_share': 0.10621904237754541, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.24761904761904763, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.39 vs level-0-only 3.59 (rebuild 5.55 vs 3.75)

## results/raw/glove100/S90/fgim/sample_rate0.3_s100_r0 (reference: results/raw/glove100/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9997 | 0.9886 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9997 | 0.9886 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.061 | 0.0535 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.863 | 3.692 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.24 | 1.261 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0905 | 0.087 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 108.6 | 349.5 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.002385 | 0.00883 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.207 | 1.358 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.181 | 5.588 | yes | L within 20% |
| N5 | N5_all_p50 | 1.052 | 1.047 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.209 | 1.181 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0006102 | 0.0005259 | yes | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.269 | 2.053 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1403 | 0.1421 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0 | 1 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 0 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 2.098 | 2.005 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 3.727 | 4.543 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514] vs rebuild [1183514]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 3.73 vs level-0-only 3.73 (rebuild 4.54 vs 4.54)