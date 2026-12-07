# NSW/HNSW checklist: deep1m X50

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/deep1m/X50/cm/efN128_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2175 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.476 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.099 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.338 | 0.3275 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.8632 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.8222 | 0.7778 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.7073 | 0.7073 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.197 | 1.231 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.311 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62911, 3908, 270, 12] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62911, 'H2b_L1_small_nodes': 31454, 'H2b_L1_cross_share': 0.2973733463458212, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.32709993868792153, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.39425202652910835, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.2545454545454545, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 31457, 'H2b_L1_cross_share': 0.40962812950076977, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1902, 'H2b_L2_cross_share': 0.42546348846008325, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 127, 'H2b_L3_cross_share': 0.44911902193455594, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.31 vs level-0-only 6.60 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X50/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2135 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.458 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.102 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.36 | 0.3275 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.8509 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.8222 | 0.7778 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.7073 | 0.7073 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.197 | 1.231 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.288 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62911, 3908, 270, 12] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62911, 'H2b_L1_small_nodes': 31454, 'H2b_L1_cross_share': 0.29737359731904295, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.32709993868792153, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.39425202652910835, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.2545454545454545, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 31457, 'H2b_L1_cross_share': 0.40962812950076977, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1902, 'H2b_L2_cross_share': 0.42546348846008325, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 127, 'H2b_L3_cross_share': 0.44911902193455594, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.29 vs level-0-only 6.48 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X50/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.21 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.418 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.103 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.3555 | 0.3275 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.835 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.8222 | 0.7778 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.7073 | 0.7073 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.197 | 1.231 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.279 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62911, 3908, 270, 12] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62911, 'H2b_L1_small_nodes': 31454, 'H2b_L1_cross_share': 0.2973704536043141, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.3270932537655065, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.39425202652910835, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.2545454545454545, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 31457, 'H2b_L1_cross_share': 0.40962812950076977, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1902, 'H2b_L2_cross_share': 0.42546348846008325, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 127, 'H2b_L3_cross_share': 0.44911902193455594, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.28 vs level-0-only 6.42 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X50/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2175 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.165 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.113 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.3915 | 0.3275 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.281 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.6444 | 0.7778 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.6829 | 0.7073 | NO | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.203 | 1.231 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.005 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62911, 3908, 270, 12] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62911, 'H2b_L1_small_nodes': 31454, 'H2b_L1_cross_share': 0.15412012448853568, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.18514813389765294, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.2736061875604254, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.4444444444444444, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 31457, 'H2b_L1_cross_share': 0.40962812950076977, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1902, 'H2b_L2_cross_share': 0.42546348846008325, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 127, 'H2b_L3_cross_share': 0.44911902193455594, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.00 vs level-0-only 6.33 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X50/fgim/sample_rate0.3_s100_r0 (reference: results/raw/deep1m/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9988 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9988 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.189 | 0.2085 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.239 | 6.241 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.139 | 1.131 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.3615 | 0.3475 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.7194 | 0.5837 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0 | 0 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 2.294 | 2.343 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.297 | 6.448 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.30 vs level-0-only 6.30 (rebuild 6.45 vs 6.45)