# NSW/HNSW checklist: gist1m S70

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/gist1m/S70/cm/efN200_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9758 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9758 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.088 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.756 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.075 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.092 | 0.103 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.033 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9677 | 0.9839 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9797 | 0.9615 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.122 | 1.113 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.947 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62651, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62651, 'H2b_L1_small_nodes': 18691, 'H2b_L1_cross_share': 0.07154709050498412, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.09395894082648523, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.11584028082492322, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.12121212121212122, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18714, 'H2b_L1_cross_share': 0.09416776489308178, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1109, 'H2b_L2_cross_share': 0.12071262071262072, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 81, 'H2b_L3_cross_share': 0.18864468864468864, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.28205128205128205, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.95 vs level-0-only 6.27 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/S70/rnsm/efN200_efL64_krev3_kplus20_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9755 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9755 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.083 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.782 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.076 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.093 | 0.103 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.459 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9677 | 0.9839 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9797 | 0.9615 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.122 | 1.113 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.939 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62651, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62651, 'H2b_L1_small_nodes': 18691, 'H2b_L1_cross_share': 0.07154940969796107, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.09395894082648523, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.11584028082492322, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.12121212121212122, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18714, 'H2b_L1_cross_share': 0.09416776489308178, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1109, 'H2b_L2_cross_share': 0.12071262071262072, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 81, 'H2b_L3_cross_share': 0.18864468864468864, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.28205128205128205, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.94 vs level-0-only 6.30 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/S70/rnsm_pa/efN200_efL64_krev3_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.975 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.975 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.089 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.771 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.075 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.091 | 0.103 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.315 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9677 | 0.9839 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9797 | 0.9615 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.122 | 1.113 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.935 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62651, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62651, 'H2b_L1_small_nodes': 18691, 'H2b_L1_cross_share': 0.0715536666040761, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.09395894082648523, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.11584028082492322, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.12121212121212122, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18714, 'H2b_L1_cross_share': 0.09416776489308178, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1109, 'H2b_L2_cross_share': 0.12071262071262072, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 81, 'H2b_L3_cross_share': 0.18864468864468864, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.28205128205128205, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.93 vs level-0-only 6.26 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/S70/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9764 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9764 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.083 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.576 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.079 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.12 | 0.103 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 125 | 6.284 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9758 | 0.9839 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9716 | 0.9615 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.118 | 1.113 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.605 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62651, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62651, 'H2b_L1_small_nodes': 18691, 'H2b_L1_cross_share': 0.10625238425948569, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.12207087312770733, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.14655839133797371, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.21621621621621623, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18714, 'H2b_L1_cross_share': 0.09416776489308178, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1109, 'H2b_L2_cross_share': 0.12071262071262072, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 81, 'H2b_L3_cross_share': 0.18864468864468864, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.28205128205128205, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.61 vs level-0-only 6.26 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/S70/fgim/sample_rate0.3_s100_r0 (reference: results/raw/gist1m/_shared/fgim_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9499 | 0.8222 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9494 | 0.822 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.084 | 0.068 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.724 | 5.669 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.08 | 1.095 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.117 | 0.149 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.777 | 6.906 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0 | 0 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 2.119 | 2.099 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.906 | 4.737 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 5.91 vs level-0-only 5.91 (rebuild 4.74 vs 4.74)