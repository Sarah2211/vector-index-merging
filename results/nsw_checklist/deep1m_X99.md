# NSW/HNSW checklist: deep1m X99

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/deep1m/X99/cm/efN128_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.224 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.308 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.104 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0185 | 0.019 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.084 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9957 | 0.9929 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.968 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63042, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63042, 'H2b_L1_small_nodes': 646, 'H2b_L1_cross_share': 0.01005564084372195, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.00988882166086825, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.009009009009009009, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 656, 'H2b_L1_cross_share': 0.018125031039791635, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 45, 'H2b_L2_cross_share': 0.02101778282255013, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 6, 'H2b_L3_cross_share': 0.042071197411003236, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.97 vs level-0-only 7.21 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X99/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.222 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.308 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.104 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.021 | 0.019 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.088 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9957 | 0.9929 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.972 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63042, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63042, 'H2b_L1_small_nodes': 646, 'H2b_L1_cross_share': 0.010056736552463048, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.00988882166086825, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.009009009009009009, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 656, 'H2b_L1_cross_share': 0.018125031039791635, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 45, 'H2b_L2_cross_share': 0.02101778282255013, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 6, 'H2b_L3_cross_share': 0.042071197411003236, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.97 vs level-0-only 7.21 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X99/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.197 | 0.225 | NO | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.343 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.113 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.023 | 0.019 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.315 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9957 | 0.9929 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.946 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63042, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63042, 'H2b_L1_small_nodes': 646, 'H2b_L1_cross_share': 0.01005898363090791, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.00988882166086825, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.009009009009009009, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 656, 'H2b_L1_cross_share': 0.018125031039791635, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 45, 'H2b_L2_cross_share': 0.02101778282255013, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 6, 'H2b_L3_cross_share': 0.042071197411003236, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.95 vs level-0-only 7.07 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X99/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.216 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.306 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.106 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0215 | 0.019 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.093 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9913 | 0.9929 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.968 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63042, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63042, 'H2b_L1_small_nodes': 646, 'H2b_L1_cross_share': 0.00442073457136005, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.004314912944738835, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.005228302544440571, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 656, 'H2b_L1_cross_share': 0.018125031039791635, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 45, 'H2b_L2_cross_share': 0.02101778282255013, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 6, 'H2b_L3_cross_share': 0.042071197411003236, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.97 vs level-0-only 7.20 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X99/fgim/sample_rate0.3_s100_r0 (reference: results/raw/deep1m/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9988 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9988 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.218 | 0.2085 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.378 | 6.241 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.109 | 1.131 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.023 | 0.021 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.4256 | 0.5837 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.333 | 6.448 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.33 vs level-0-only 6.33 (rebuild 6.45 vs 6.45)