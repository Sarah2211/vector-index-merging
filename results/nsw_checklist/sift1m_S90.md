# NSW/HNSW checklist: sift1m S90

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/sift1m/S90/cm/efN128_s100_r0 (reference: results/raw/sift1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.1705 | 0.174 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.587 | 6.673 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.197 | 1.191 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.082 | 0.0885 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 996.3 | 1154 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.02543 | 0.02796 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.596 | 1.583 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.807 | 6.861 | yes | L within 20% |
| N5 | N5_all_p50 | 1.072 | 1.068 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.297 | 1.279 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.001403 | 0.0001196 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.769 | 1.384 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.2925 | 0.3127 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.9576 | 0.9576 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9877 | 0.9789 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.195 | 1.21 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.083 | 7.029 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63001, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6140, 'H2b_L1_cross_share': 0.05846294940179865, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.08156066047559343, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.07075064710957722, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.029411764705882353, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63001, 'H2b_L1_small_nodes': 6244, 'H2b_L1_cross_share': 0.07056051515721738, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 373, 'H2b_L2_cross_share': 0.09151439086132443, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 29, 'H2b_L3_cross_share': 0.1123931623931624, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.28205128205128205, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.08 vs level-0-only 6.31 (rebuild 7.03 vs 6.10)

## results/raw/sift1m/S90/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/sift1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.173 | 0.174 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.608 | 6.673 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.199 | 1.191 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.089 | 0.0885 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 1021 | 1154 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.02565 | 0.02796 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.592 | 1.583 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.823 | 6.861 | yes | L within 20% |
| N5 | N5_all_p50 | 1.071 | 1.068 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.29 | 1.279 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.001194 | 0.0001196 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.676 | 1.384 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.2937 | 0.3127 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.9576 | 0.9576 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9877 | 0.9789 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.195 | 1.21 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.071 | 7.029 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63001, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6140, 'H2b_L1_cross_share': 0.05846621196283056, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.08156066047559343, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.07075064710957722, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.029411764705882353, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63001, 'H2b_L1_small_nodes': 6244, 'H2b_L1_cross_share': 0.07056051515721738, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 373, 'H2b_L2_cross_share': 0.09151439086132443, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 29, 'H2b_L3_cross_share': 0.1123931623931624, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.28205128205128205, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.07 vs level-0-only 6.31 (rebuild 7.03 vs 6.10)

## results/raw/sift1m/S90/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/sift1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.1765 | 0.174 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.609 | 6.673 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.192 | 1.191 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.087 | 0.0885 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 991.1 | 1154 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.02485 | 0.02796 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.594 | 1.583 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.834 | 6.861 | yes | L within 20% |
| N5 | N5_all_p50 | 1.07 | 1.068 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.289 | 1.279 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.001154 | 0.0001196 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.644 | 1.384 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.2824 | 0.3127 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.9576 | 0.9576 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9877 | 0.9789 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.195 | 1.21 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.083 | 7.029 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63001, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6140, 'H2b_L1_cross_share': 0.058466009369715674, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.08156066047559343, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.07075064710957722, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.029411764705882353, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63001, 'H2b_L1_small_nodes': 6244, 'H2b_L1_cross_share': 0.07056051515721738, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 373, 'H2b_L2_cross_share': 0.09151439086132443, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 29, 'H2b_L3_cross_share': 0.1123931623931624, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.28205128205128205, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.08 vs level-0-only 6.31 (rebuild 7.03 vs 6.10)

## results/raw/sift1m/S90/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/sift1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.1765 | 0.174 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.597 | 6.673 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.203 | 1.191 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1005 | 0.0885 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 1211 | 1154 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.03008 | 0.02796 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.594 | 1.583 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.857 | 6.861 | yes | L within 20% |
| N5 | N5_all_p50 | 1.071 | 1.068 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.283 | 1.279 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.004994 | 0.0001196 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 5.201 | 1.384 | NO | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.3236 | 0.3127 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.9576 | 0.9576 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9619 | 0.9789 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.21 | 1.21 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.057 | 7.029 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62838, 3899, 252, 13, 1] vs rebuild [1000000, 63001, 3873, 247, 13, 1]; ratios merged [0.0628, 0.062, 0.0646, 0.0516] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62838, 'H2b_L1_small_nodes': 6140, 'H2b_L1_cross_share': 0.031498172228495686, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3899, 'H2b_L2_small_nodes': 371, 'H2b_L2_cross_share': 0.04474736998073789, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 252, 'H2b_L3_small_nodes': 18, 'H2b_L3_cross_share': 0.043156059285091544, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.05714285714285714, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63001, 'H2b_L1_small_nodes': 6244, 'H2b_L1_cross_share': 0.07056051515721738, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 373, 'H2b_L2_cross_share': 0.09151439086132443, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 29, 'H2b_L3_cross_share': 0.1123931623931624, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.28205128205128205, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.06 vs level-0-only 6.30 (rebuild 7.03 vs 6.10)

## results/raw/sift1m/S90/fgim/sample_rate0.3_s100_r0 (reference: results/raw/sift1m/_shared/fgim_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9995 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 0.9995 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.1395 | 0.124 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.439 | 6.22 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.244 | 1.322 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.088 | 0.101 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 288.2 | 995.7 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.005418 | 0.02458 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.509 | 1.701 | yes | L / L_rand < 2 |
| N4 | N4_L | 7.108 | 7.33 | yes | L within 20% |
| N5 | N5_all_p50 | 1.06 | 1.062 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.249 | 1.242 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0001949 | 9.114e-05 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.834 | 0.9747 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.215 | 0.2887 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0 | 0 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 4.068 | 4.111 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.095 | 6.34 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.09 vs level-0-only 6.09 (rebuild 6.34 vs 6.34)