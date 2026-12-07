# NSW/HNSW checklist: gist1m R99

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/gist1m/R99/cm/efN200_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9765 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9765 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.076 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.754 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.079 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.026 | 0.019 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.242 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9912 | 0.9956 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.22 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63041, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63041, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.006108513490720728, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.005737636093929301, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.010309278350515464, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 630, 'H2b_L1_cross_share': 0.020767359956546792, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 43, 'H2b_L2_cross_share': 0.021728271728271728, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 3, 'H2b_L3_cross_share': 0.029304029304029304, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 6.22 vs level-0-only 5.71 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/R99/rnsm/efN200_efL64_krev3_kplus20_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9765 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9765 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.078 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.763 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.079 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.022 | 0.019 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.261 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9912 | 0.9956 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.216 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63041, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63041, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.006108513490720728, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.005737636093929301, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.010309278350515464, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 630, 'H2b_L1_cross_share': 0.020767359956546792, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 43, 'H2b_L2_cross_share': 0.021728271728271728, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 3, 'H2b_L3_cross_share': 0.029304029304029304, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 6.22 vs level-0-only 5.68 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/R99/rnsm_pa/efN200_efL64_krev3_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9726 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9726 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.08 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.845 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.079 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.026 | 0.019 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.335 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9912 | 0.9956 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.158 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63041, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63041, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.006108513490720728, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.005737636093929301, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.010309278350515464, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 630, 'H2b_L1_cross_share': 0.020767359956546792, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 43, 'H2b_L2_cross_share': 0.021728271728271728, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 3, 'H2b_L3_cross_share': 0.029304029304029304, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 6.16 vs level-0-only 5.63 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/R99/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9766 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9766 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.078 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.764 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.078 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.02 | 0.019 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.343 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.988 | 0.9956 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.207 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63041, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63041, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.006000825437283172, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.004970123415424136, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.006744604316546762, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 630, 'H2b_L1_cross_share': 0.020767359956546792, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 43, 'H2b_L2_cross_share': 0.021728271728271728, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 3, 'H2b_L3_cross_share': 0.029304029304029304, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 6.21 vs level-0-only 5.68 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/R99/fgim/sample_rate0.3_s100_r0 (reference: results/raw/gist1m/_shared/fgim_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.945 | 0.8222 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9446 | 0.822 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.072 | 0.068 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.815 | 5.669 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.084 | 1.095 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.016 | 0.012 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.895 | 6.906 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.798 | 4.737 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 5.80 vs level-0-only 5.80 (rebuild 4.74 vs 4.74)