# NSW/HNSW checklist: sift1m R50

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/sift1m/R50/cm/efN128_s100_r0 (reference: results/raw/sift1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.1925 | 0.174 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.993 | 6.673 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.163 | 1.191 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.423 | 0.4065 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 670.8 | 1154 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01708 | 0.02796 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.59 | 1.583 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.786 | 6.861 | yes | L within 20% |
| N5 | N5_all_p50 | 1.074 | 1.068 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.286 | 1.279 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0002542 | 0.0007456 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.05 | 1.384 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.2227 | 0.3127 | yes | dominated share within 2 pt |
| H5 | R_hops_full_mean | 7.104 | 7.029 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62906, 3908, 270, 12] vs rebuild [1000000, 63001, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62906, 'H2b_L1_small_nodes': 31453, 'H2b_L1_cross_share': 0.36390158220810565, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.38623719586447314, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.3723792160437557, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.3137254901960784, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63001, 'H2b_L1_small_nodes': 31207, 'H2b_L1_cross_share': 0.499440673915779, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1956, 'H2b_L2_cross_share': 0.5023506137122679, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 120, 'H2b_L3_cross_share': 0.4935897435897436, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.10 vs level-0-only 6.38 (rebuild 7.03 vs 6.10)

## results/raw/sift1m/R50/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/sift1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.183 | 0.174 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.917 | 6.673 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.169 | 1.191 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.4055 | 0.4065 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 745.7 | 1154 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.0181 | 0.02796 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.585 | 1.583 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.865 | 6.861 | yes | L within 20% |
| N5 | N5_all_p50 | 1.07 | 1.068 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.288 | 1.279 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0001945 | 0.0007456 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.107 | 1.384 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.2319 | 0.3127 | yes | dominated share within 2 pt |
| H5 | R_hops_full_mean | 7.061 | 7.029 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62906, 3908, 270, 12] vs rebuild [1000000, 63001, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62906, 'H2b_L1_small_nodes': 31453, 'H2b_L1_cross_share': 0.36390375305781675, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.3862464183381089, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.3723792160437557, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.3137254901960784, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63001, 'H2b_L1_small_nodes': 31207, 'H2b_L1_cross_share': 0.499440673915779, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1956, 'H2b_L2_cross_share': 0.5023506137122679, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 120, 'H2b_L3_cross_share': 0.4935897435897436, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.06 vs level-0-only 6.50 (rebuild 7.03 vs 6.10)

## results/raw/sift1m/R50/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/sift1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.1865 | 0.174 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.958 | 6.673 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.166 | 1.191 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.4125 | 0.4065 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 733 | 1154 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.0179 | 0.02796 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.58 | 1.583 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.833 | 6.861 | yes | L within 20% |
| N5 | N5_all_p50 | 1.07 | 1.068 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.287 | 1.279 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0001186 | 0.0007456 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.071 | 1.384 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.2259 | 0.3127 | yes | dominated share within 2 pt |
| H5 | R_hops_full_mean | 7.064 | 7.029 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62906, 3908, 270, 12] vs rebuild [1000000, 63001, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62906, 'H2b_L1_small_nodes': 31453, 'H2b_L1_cross_share': 0.3639022661910727, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.3862464183381089, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.3723792160437557, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.3137254901960784, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63001, 'H2b_L1_small_nodes': 31207, 'H2b_L1_cross_share': 0.499440673915779, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1956, 'H2b_L2_cross_share': 0.5023506137122679, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 120, 'H2b_L3_cross_share': 0.4935897435897436, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.06 vs level-0-only 6.58 (rebuild 7.03 vs 6.10)

## results/raw/sift1m/R50/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/sift1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.167 | 0.174 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.63 | 6.673 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.18 | 1.191 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.4395 | 0.4065 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 1390 | 1154 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.03726 | 0.02796 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.572 | 1.583 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.604 | 6.861 | yes | L within 20% |
| N5 | N5_all_p50 | 1.085 | 1.068 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.322 | 1.279 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.001301 | 0.0007456 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.25 | 1.384 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.4016 | 0.3127 | NO | dominated share within 2 pt |
| H5 | R_hops_full_mean | 6.956 | 7.029 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62906, 3908, 270, 12] vs rebuild [1000000, 63001, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62906, 'H2b_L1_small_nodes': 31453, 'H2b_L1_cross_share': 0.18359832596455428, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.24485261442749223, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.32665053577601105, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.4444444444444444, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63001, 'H2b_L1_small_nodes': 31207, 'H2b_L1_cross_share': 0.499440673915779, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1956, 'H2b_L2_cross_share': 0.5023506137122679, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 120, 'H2b_L3_cross_share': 0.4935897435897436, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.96 vs level-0-only 6.63 (rebuild 7.03 vs 6.10)

## results/raw/sift1m/R50/fgim/sample_rate0.3_s100_r0 (reference: results/raw/sift1m/_shared/fgim_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9995 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 0.9995 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.1275 | 0.124 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.359 | 6.22 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.302 | 1.322 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.4325 | 0.43 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 710.5 | 995.7 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01106 | 0.02458 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.501 | 1.701 | yes | L / L_rand < 2 |
| N4 | N4_L | 7.554 | 7.33 | yes | L within 20% |
| N5 | N5_all_p50 | 1.041 | 1.062 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.227 | 1.242 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0001807 | 0.0005137 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.9179 | 0.9747 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.2026 | 0.2887 | yes | dominated share within 2 pt |
| H5 | R_hops_full_mean | 6.619 | 6.34 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.62 vs level-0-only 6.62 (rebuild 6.34 vs 6.34)