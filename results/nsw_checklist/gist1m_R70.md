# NSW/HNSW checklist: gist1m R70

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/gist1m/R70/cm/efN200_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9796 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9796 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.083 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.776 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.075 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.357 | 0.407 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.268 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.8293 | 0.878 | NO | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.047 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62652, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62652, 'H2b_L1_small_nodes': 18691, 'H2b_L1_cross_share': 0.16304907384007714, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.1852230678980777, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.18901209677419356, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.06666666666666667, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18850, 'H2b_L1_cross_share': 0.41886558579135846, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1169, 'H2b_L2_cross_share': 0.41591741591741593, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 70, 'H2b_L3_cross_share': 0.42948717948717946, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.38461538461538464, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.05 vs level-0-only 7.05 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/R70/rnsm/efN200_efL64_krev3_kplus20_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9791 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.979 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.088 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.782 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.076 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.358 | 0.407 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.827 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.8293 | 0.878 | NO | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.004 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62652, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62652, 'H2b_L1_small_nodes': 18691, 'H2b_L1_cross_share': 0.16304907384007714, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.18521749593887252, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.18901209677419356, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.06666666666666667, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18850, 'H2b_L1_cross_share': 0.41886558579135846, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1169, 'H2b_L2_cross_share': 0.41591741591741593, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 70, 'H2b_L3_cross_share': 0.42948717948717946, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.38461538461538464, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.00 vs level-0-only 7.07 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/R70/rnsm_pa/efN200_efL64_krev3_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9776 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9776 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.085 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.811 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.077 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.378 | 0.407 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.311 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.8293 | 0.878 | NO | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.035 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62652, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62652, 'H2b_L1_small_nodes': 18691, 'H2b_L1_cross_share': 0.16305064058884755, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.18521192431489336, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.18901209677419356, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.06666666666666667, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18850, 'H2b_L1_cross_share': 0.41886558579135846, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1169, 'H2b_L2_cross_share': 0.41591741591741593, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 70, 'H2b_L3_cross_share': 0.42948717948717946, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.38461538461538464, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.04 vs level-0-only 7.00 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/R70/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9815 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9815 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.085 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.665 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.078 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.382 | 0.407 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 13.72 | 6.284 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.7805 | 0.878 | NO | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.04 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62652, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62652, 'H2b_L1_small_nodes': 18691, 'H2b_L1_cross_share': 0.14464052685748363, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.1690312428618563, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.22103092783505154, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.21621621621621623, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18850, 'H2b_L1_cross_share': 0.41886558579135846, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1169, 'H2b_L2_cross_share': 0.41591741591741593, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 70, 'H2b_L3_cross_share': 0.42948717948717946, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.38461538461538464, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.04 vs level-0-only 6.89 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/R70/fgim/sample_rate0.3_s100_r0 (reference: results/raw/gist1m/_shared/fgim_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9722 | 0.8222 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9719 | 0.822 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.071 | 0.068 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.815 | 5.669 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.09 | 1.095 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.378 | 0.37 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 7.921 | 6.906 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.849 | 4.737 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 5.85 vs level-0-only 5.85 (rebuild 4.74 vs 4.74)