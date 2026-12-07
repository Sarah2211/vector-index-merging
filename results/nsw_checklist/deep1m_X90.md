# NSW/HNSW checklist: deep1m X90

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/deep1m/X90/cm/efN128_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.233 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.381 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.101 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.115 | 0.12 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.072 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9703 | 0.9654 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 7.093 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6140, 'H2b_L1_cross_share': 0.07180629157107356, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.07836625632216815, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.07763337893296854, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.05714285714285714, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 6294, 'H2b_L1_cross_share': 0.12175985961736904, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 409, 'H2b_L2_cross_share': 0.13777903897086644, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 23, 'H2b_L3_cross_share': 0.12944983818770225, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.38461538461538464, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.09 vs level-0-only 6.64 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X90/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2255 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.397 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.104 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1225 | 0.12 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.068 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9703 | 0.9654 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 7.086 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6140, 'H2b_L1_cross_share': 0.07180573304914395, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.07835016128108717, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.07763337893296854, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.05714285714285714, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 6294, 'H2b_L1_cross_share': 0.12175985961736904, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 409, 'H2b_L2_cross_share': 0.13777903897086644, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 23, 'H2b_L3_cross_share': 0.12944983818770225, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.38461538461538464, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.09 vs level-0-only 6.63 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X90/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.184 | 0.225 | NO | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.348 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.119 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.121 | 0.12 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.131 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9703 | 0.9654 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 7.048 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6140, 'H2b_L1_cross_share': 0.0717974748365202, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.07841752705204298, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.07763337893296854, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.05714285714285714, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 6294, 'H2b_L1_cross_share': 0.12175985961736904, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 409, 'H2b_L2_cross_share': 0.13777903897086644, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 23, 'H2b_L3_cross_share': 0.12944983818770225, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.38461538461538464, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.05 vs level-0-only 6.70 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X90/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2245 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.357 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.108 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1395 | 0.12 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.291 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.967 | 0.9654 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 7.093 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6140, 'H2b_L1_cross_share': 0.03473907041366736, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.043278898013643284, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.037643778319972114, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.05714285714285714, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 6294, 'H2b_L1_cross_share': 0.12175985961736904, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 409, 'H2b_L2_cross_share': 0.13777903897086644, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 23, 'H2b_L3_cross_share': 0.12944983818770225, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.38461538461538464, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.09 vs level-0-only 6.64 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X90/fgim/sample_rate0.3_s100_r0 (reference: results/raw/deep1m/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9988 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9988 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.206 | 0.2085 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.377 | 6.241 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.109 | 1.131 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1175 | 0.122 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.4822 | 0.5837 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.947 | 6.448 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 5.95 vs level-0-only 5.95 (rebuild 6.45 vs 6.45)