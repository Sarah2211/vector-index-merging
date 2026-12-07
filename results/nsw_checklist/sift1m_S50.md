# NSW/HNSW checklist: sift1m S50

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/sift1m/S50/cm/efN128_s100_r0 (reference: results/raw/sift1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2135 | 0.174 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 7.447 | 6.673 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.108 | 1.191 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.033 | 0.241 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 717.5 | 1154 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01584 | 0.02796 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.354 | 1.583 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.044 | 6.861 | yes | L within 20% |
| N5 | N5_all_p50 | 1.065 | 1.068 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.315 | 1.279 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.2032 | 0.0001906 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.315 | 1.384 | NO | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1932 | 0.3127 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.999 | 0.9969 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9959 | 0.999 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.222 | 1.236 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.615 | 7.029 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62910, 3908, 270, 12] vs rebuild [1000000, 63001, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62910, 'H2b_L1_small_nodes': 31453, 'H2b_L1_cross_share': 0.029744886405607244, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.049959410877884726, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.07677450507001449, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.2, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63001, 'H2b_L1_small_nodes': 31277, 'H2b_L1_cross_share': 0.013666258379789915, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1941, 'H2b_L2_cross_share': 0.023165776766151162, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 112, 'H2b_L3_cross_share': 0.1264957264957265, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 5, 'H2b_L4_cross_share': 0.5128205128205128, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.62 vs level-0-only 6.92 (rebuild 7.03 vs 6.10)

## results/raw/sift1m/S50/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/sift1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.212 | 0.174 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 7.524 | 6.673 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.107 | 1.191 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0365 | 0.241 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 722.4 | 1154 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.0159 | 0.02796 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.363 | 1.583 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.092 | 6.861 | yes | L within 20% |
| N5 | N5_all_p50 | 1.064 | 1.068 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.309 | 1.279 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.1911 | 0.0001906 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.269 | 1.384 | NO | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1936 | 0.3127 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.999 | 0.9969 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9959 | 0.999 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.222 | 1.236 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.615 | 7.029 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62910, 3908, 270, 12] vs rebuild [1000000, 63001, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62910, 'H2b_L1_small_nodes': 31453, 'H2b_L1_cross_share': 0.029744886405607244, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.049959410877884726, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.07677450507001449, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.2, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63001, 'H2b_L1_small_nodes': 31277, 'H2b_L1_cross_share': 0.013666258379789915, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1941, 'H2b_L2_cross_share': 0.023165776766151162, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 112, 'H2b_L3_cross_share': 0.1264957264957265, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 5, 'H2b_L4_cross_share': 0.5128205128205128, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.62 vs level-0-only 6.89 (rebuild 7.03 vs 6.10)

## results/raw/sift1m/S50/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/sift1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.204 | 0.174 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 7.542 | 6.673 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.111 | 1.191 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.016 | 0.241 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 625 | 1154 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01368 | 0.02796 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.358 | 1.583 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.079 | 6.861 | yes | L within 20% |
| N5 | N5_all_p50 | 1.065 | 1.068 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.337 | 1.279 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.1322 | 0.0001906 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.26 | 1.384 | NO | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1524 | 0.3127 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.999 | 0.9969 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9959 | 0.999 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.222 | 1.236 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.605 | 7.029 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62910, 3908, 270, 12] vs rebuild [1000000, 63001, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62910, 'H2b_L1_small_nodes': 31453, 'H2b_L1_cross_share': 0.029744886405607244, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.049959410877884726, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.07677450507001449, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.2, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63001, 'H2b_L1_small_nodes': 31277, 'H2b_L1_cross_share': 0.013666258379789915, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1941, 'H2b_L2_cross_share': 0.023165776766151162, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 112, 'H2b_L3_cross_share': 0.1264957264957265, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 5, 'H2b_L4_cross_share': 0.5128205128205128, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.61 vs level-0-only 7.04 (rebuild 7.03 vs 6.10)

## results/raw/sift1m/S50/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/sift1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2315 | 0.174 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 7.221 | 6.673 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.102 | 1.191 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0255 | 0.241 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 1273 | 1154 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.03456 | 0.02796 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.372 | 1.583 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.743 | 6.861 | yes | L within 20% |
| N5 | N5_all_p50 | 1.078 | 1.068 | yes | p50 within 20% |
| N5 | N5_all_p95 | 2.006 | 1.279 | NO | p95 within 20% |
| N5 | N5_cross_long_share | 0.5849 | 0.0001906 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 86.25 | 1.384 | NO | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.346 | 0.3127 | NO | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.9979 | 0.9969 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.999 | 0.999 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.221 | 1.236 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.212 | 7.029 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62910, 3908, 270, 12] vs rebuild [1000000, 63001, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62910, 'H2b_L1_small_nodes': 31453, 'H2b_L1_cross_share': 0.056448886071799854, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.10887478884265173, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.21951219512195122, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.4444444444444444, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63001, 'H2b_L1_small_nodes': 31277, 'H2b_L1_cross_share': 0.013666258379789915, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1941, 'H2b_L2_cross_share': 0.023165776766151162, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 112, 'H2b_L3_cross_share': 0.1264957264957265, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 5, 'H2b_L4_cross_share': 0.5128205128205128, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.21 vs level-0-only 6.83 (rebuild 7.03 vs 6.10)

## results/raw/sift1m/S50/fgim/sample_rate0.3_s100_r0 (reference: results/raw/sift1m/_shared/fgim_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9995 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 0.9995 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.1595 | 0.124 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.742 | 6.22 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.177 | 1.322 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.252 | 0.332 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 268.5 | 995.7 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.005226 | 0.02458 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.506 | 1.701 | yes | L / L_rand < 2 |
| N4 | N4_L | 7.007 | 7.33 | yes | L within 20% |
| N5 | N5_all_p50 | 1.064 | 1.062 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.252 | 1.242 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0 | 0 | yes | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.8113 | 0.9747 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.2217 | 0.2887 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0 | 0 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 3.305 | 3.347 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.372 | 6.34 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 7.37 vs level-0-only 7.37 (rebuild 6.34 vs 6.34)