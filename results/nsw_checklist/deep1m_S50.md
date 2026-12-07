# NSW/HNSW checklist: deep1m S50

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/deep1m/S50/cm/efN128_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2125 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.489 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.092 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.146 | 0.176 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.703 | 1.087 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.977 | 0.9828 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.962 | 0.9708 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.187 | 1.189 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.47 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62909, 3909, 270, 12] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62909, 'H2b_L1_small_nodes': 31454, 'H2b_L1_cross_share': 0.12855759264608432, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3909, 'H2b_L2_small_nodes': 1955, 'H2b_L2_cross_share': 0.18324741759001403, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.24509803921568626, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.2857142857142857, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 31627, 'H2b_L1_cross_share': 0.13516242778075147, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1920, 'H2b_L2_cross_share': 0.19841089670828604, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 113, 'H2b_L3_cross_share': 0.2862279755483639, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.47 vs level-0-only 6.79 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S50/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.198 | 0.225 | NO | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.497 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.099 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1475 | 0.176 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.23 | 1.087 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.977 | 0.9828 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.962 | 0.9708 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.187 | 1.189 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.466 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62909, 3909, 270, 12] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62909, 'H2b_L1_small_nodes': 31454, 'H2b_L1_cross_share': 0.1285639200458538, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3909, 'H2b_L2_small_nodes': 1955, 'H2b_L2_cross_share': 0.18322766684442338, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.24509803921568626, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.2857142857142857, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 31627, 'H2b_L1_cross_share': 0.13516242778075147, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1920, 'H2b_L2_cross_share': 0.19841089670828604, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 113, 'H2b_L3_cross_share': 0.2862279755483639, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.47 vs level-0-only 6.78 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S50/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2035 | 0.225 | NO | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.517 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.102 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1385 | 0.176 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.007 | 1.087 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.977 | 0.9828 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.962 | 0.9708 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.187 | 1.189 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.458 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62909, 3909, 270, 12] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62909, 'H2b_L1_small_nodes': 31454, 'H2b_L1_cross_share': 0.1285585797851372, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3909, 'H2b_L2_small_nodes': 1955, 'H2b_L2_cross_share': 0.18324741759001403, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.24509803921568626, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.2857142857142857, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 31627, 'H2b_L1_cross_share': 0.13516242778075147, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1920, 'H2b_L2_cross_share': 0.19841089670828604, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 113, 'H2b_L3_cross_share': 0.2862279755483639, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.46 vs level-0-only 6.81 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S50/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2215 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.389 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.096 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1765 | 0.176 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 92.5 | 1.087 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9425 | 0.9828 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9752 | 0.9708 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.191 | 1.189 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.194 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62909, 3909, 270, 12] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62909, 'H2b_L1_small_nodes': 31454, 'H2b_L1_cross_share': 0.0927575501486089, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3909, 'H2b_L2_small_nodes': 1955, 'H2b_L2_cross_share': 0.1356199225571331, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.24382314694408322, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.4444444444444444, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 31627, 'H2b_L1_cross_share': 0.13516242778075147, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1920, 'H2b_L2_cross_share': 0.19841089670828604, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 113, 'H2b_L3_cross_share': 0.2862279755483639, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.19 vs level-0-only 6.71 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S50/fgim/sample_rate0.3_s100_r0 (reference: results/raw/deep1m/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9988 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9988 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.211 | 0.2085 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.372 | 6.241 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.111 | 1.131 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1775 | 0.1935 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.487 | 0.5837 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0 | 0 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 2.283 | 2.318 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.133 | 6.448 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.13 vs level-0-only 6.13 (rebuild 6.45 vs 6.45)