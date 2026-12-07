# NSW/HNSW checklist: deep1m R99

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/deep1m/R99/cm/efN128_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.223 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.35 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.105 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0165 | 0.0155 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.079 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.989 | 0.9967 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.949 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63043, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63043, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.010012201885745978, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.008214251916343333, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.011640596580574755, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 621, 'H2b_L1_cross_share': 0.01991513031194301, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 39, 'H2b_L2_cross_share': 0.020677260688611428, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.019057892844300612, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 6.95 vs level-0-only 6.27 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/R99/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2235 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.359 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.105 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0165 | 0.0155 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.078 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.989 | 0.9967 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.948 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63043, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63043, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.010012201885745978, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.008214251916343333, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.011640596580574755, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 621, 'H2b_L1_cross_share': 0.01991513031194301, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 39, 'H2b_L2_cross_share': 0.020677260688611428, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.019057892844300612, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 6.95 vs level-0-only 6.26 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/R99/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2025 | 0.225 | NO | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.41 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.114 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0185 | 0.0155 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.692 | 1.087 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.989 | 0.9967 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.894 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63043, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63043, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.010012201885745978, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.008214251916343333, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.011640596580574755, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 621, 'H2b_L1_cross_share': 0.01991513031194301, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 39, 'H2b_L2_cross_share': 0.020677260688611428, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.019057892844300612, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 6.89 vs level-0-only 6.40 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/R99/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2235 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.331 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.108 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.017 | 0.0155 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.085 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9896 | 0.9967 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.926 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63043, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63043, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.004527075029269405, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.0042905475645944775, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.005850091407678245, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 621, 'H2b_L1_cross_share': 0.01991513031194301, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 39, 'H2b_L2_cross_share': 0.020677260688611428, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.019057892844300612, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 6.93 vs level-0-only 6.26 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/R99/fgim/sample_rate0.3_s100_r0 (reference: results/raw/deep1m/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9988 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9988 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.222 | 0.2085 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.357 | 6.241 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.1 | 1.131 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0135 | 0.0125 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.4644 | 0.5837 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.271 | 6.448 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.27 vs level-0-only 6.27 (rebuild 6.45 vs 6.45)