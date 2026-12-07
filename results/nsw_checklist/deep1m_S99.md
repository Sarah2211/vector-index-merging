# NSW/HNSW checklist: deep1m S99

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/deep1m/S99/cm/efN128_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.231 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.362 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.101 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0175 | 0.019 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.079 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9957 | 0.9947 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.79 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63042, 3861, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63042, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.00933171921406851, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3861, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.008384877140869697, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.013683831472812387, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 631, 'H2b_L1_cross_share': 0.015058023717159901, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 35, 'H2b_L2_cross_share': 0.015455921301551268, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 5, 'H2b_L3_cross_share': 0.03128371089536138, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.79 vs level-0-only 6.05 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S99/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2305 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.363 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.101 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0185 | 0.019 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.085 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9957 | 0.9947 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.793 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63042, 3861, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63042, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.00932950607065239, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3861, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.008384877140869697, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.013683831472812387, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 631, 'H2b_L1_cross_share': 0.015058023717159901, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 35, 'H2b_L2_cross_share': 0.015455921301551268, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 5, 'H2b_L3_cross_share': 0.03128371089536138, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.79 vs level-0-only 6.04 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S99/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.228 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.357 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.102 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0175 | 0.019 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.063 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9957 | 0.9947 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.788 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63042, 3861, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63042, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.009331636605068054, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3861, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.008384877140869697, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.013683831472812387, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 631, 'H2b_L1_cross_share': 0.015058023717159901, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 35, 'H2b_L2_cross_share': 0.015455921301551268, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 5, 'H2b_L3_cross_share': 0.03128371089536138, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.79 vs level-0-only 6.05 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S99/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.224 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.347 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.104 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.021 | 0.019 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.092 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9931 | 0.9947 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.78 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63042, 3861, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63042, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.0041911778525382, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3861, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.0040935123462585675, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.005799202609641174, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 631, 'H2b_L1_cross_share': 0.015058023717159901, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 35, 'H2b_L2_cross_share': 0.015455921301551268, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 5, 'H2b_L3_cross_share': 0.03128371089536138, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.78 vs level-0-only 6.04 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S99/fgim/sample_rate0.3_s100_r0 (reference: results/raw/deep1m/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9988 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9988 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2245 | 0.2085 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.391 | 6.241 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.101 | 1.131 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0135 | 0.0205 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.4242 | 0.5837 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.213 | 6.448 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.21 vs level-0-only 6.21 (rebuild 6.45 vs 6.45)