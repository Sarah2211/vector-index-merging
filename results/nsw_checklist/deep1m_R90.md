# NSW/HNSW checklist: deep1m R90

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/deep1m/R90/cm/efN128_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.218 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.519 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.096 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1285 | 0.1455 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.9824 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9287 | 0.9183 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 7.069 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6142, 'H2b_L1_cross_share': 0.09298107568029618, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.09919250708242595, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.07742878013148284, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.05714285714285714, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 6271, 'H2b_L1_cross_share': 0.17879361435611058, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 367, 'H2b_L2_cross_share': 0.1722096102913356, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 22, 'H2b_L3_cross_share': 0.16576770945702984, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.07 vs level-0-only 6.51 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/R90/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.218 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.519 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.098 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.13 | 0.1455 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.002 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9287 | 0.9183 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 7.053 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6142, 'H2b_L1_cross_share': 0.09298178676922624, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.0991905954904606, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.07742878013148284, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.05714285714285714, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 6271, 'H2b_L1_cross_share': 0.17879361435611058, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 367, 'H2b_L2_cross_share': 0.1722096102913356, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 22, 'H2b_L3_cross_share': 0.16576770945702984, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.05 vs level-0-only 6.49 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/R90/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2155 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.468 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.105 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1355 | 0.1455 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.9067 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9287 | 0.9183 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 7.07 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6142, 'H2b_L1_cross_share': 0.09298189204060421, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.09919250708242595, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.07742878013148284, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.05714285714285714, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 6271, 'H2b_L1_cross_share': 0.17879361435611058, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 367, 'H2b_L2_cross_share': 0.1722096102913356, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 22, 'H2b_L3_cross_share': 0.16576770945702984, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.07 vs level-0-only 6.51 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/R90/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.1905 | 0.225 | NO | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.353 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.112 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.161 | 0.1455 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.047 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.896 | 0.9183 | NO | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 7.045 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6142, 'H2b_L1_cross_share': 0.03934331816522854, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.04816087421844195, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.04522058823529412, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.05714285714285714, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 6271, 'H2b_L1_cross_share': 0.17879361435611058, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 367, 'H2b_L2_cross_share': 0.1722096102913356, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 22, 'H2b_L3_cross_share': 0.16576770945702984, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.05 vs level-0-only 6.64 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/R90/fgim/sample_rate0.3_s100_r0 (reference: results/raw/deep1m/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9988 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9988 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.1985 | 0.2085 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.301 | 6.241 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.119 | 1.131 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.147 | 0.145 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.6076 | 0.5837 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.534 | 6.448 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.53 vs level-0-only 6.53 (rebuild 6.45 vs 6.45)