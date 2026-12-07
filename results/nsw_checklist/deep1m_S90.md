# NSW/HNSW checklist: deep1m S90

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/deep1m/S90/cm/efN128_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.225 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.367 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.103 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0785 | 0.083 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.064 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9545 | 0.9659 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9879 | 0.9872 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.17 | 1.147 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.123 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6140, 'H2b_L1_cross_share': 0.046879305593827504, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.06264192016814607, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.06636553161917999, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.08333333333333333, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 6272, 'H2b_L1_cross_share': 0.06497000866355074, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 397, 'H2b_L2_cross_share': 0.08446840711312902, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 26, 'H2b_L3_cross_share': 0.11938151743976987, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.38461538461538464, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.12 vs level-0-only 6.28 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S90/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.226 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.34 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.104 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0765 | 0.083 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.056 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9545 | 0.9659 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9879 | 0.9872 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.17 | 1.147 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.118 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6140, 'H2b_L1_cross_share': 0.046892430633025034, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.06250351934230532, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.06636553161917999, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.08333333333333333, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 6272, 'H2b_L1_cross_share': 0.06497000866355074, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 397, 'H2b_L2_cross_share': 0.08446840711312902, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 26, 'H2b_L3_cross_share': 0.11938151743976987, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.38461538461538464, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.12 vs level-0-only 6.29 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S90/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.229 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.349 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.104 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.07 | 0.083 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.032 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9545 | 0.9659 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9879 | 0.9872 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.17 | 1.147 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.114 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6140, 'H2b_L1_cross_share': 0.046889357782466716, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.06262785503819229, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.06636553161917999, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.08333333333333333, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 6272, 'H2b_L1_cross_share': 0.06497000866355074, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 397, 'H2b_L2_cross_share': 0.08446840711312902, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 26, 'H2b_L3_cross_share': 0.11938151743976987, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.38461538461538464, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.11 vs level-0-only 6.29 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S90/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.224 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.298 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.11 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.102 | 0.083 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.695 | 1.087 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9545 | 0.9659 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9725 | 0.9872 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.164 | 1.147 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.912 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6140, 'H2b_L1_cross_share': 0.02755994445711704, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.03686944863415452, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.035218783351120594, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.05714285714285714, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 6272, 'H2b_L1_cross_share': 0.06497000866355074, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 397, 'H2b_L2_cross_share': 0.08446840711312902, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 26, 'H2b_L3_cross_share': 0.11938151743976987, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.38461538461538464, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.91 vs level-0-only 6.29 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S90/fgim/sample_rate0.3_s100_r0 (reference: results/raw/deep1m/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9988 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9988 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2215 | 0.2085 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.409 | 6.241 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.101 | 1.131 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0845 | 0.0915 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.4422 | 0.5837 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0 | 0 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 2.504 | 2.53 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.581 | 6.448 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.58 vs level-0-only 6.58 (rebuild 6.45 vs 6.45)