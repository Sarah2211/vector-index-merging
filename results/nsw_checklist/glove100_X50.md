# NSW/HNSW checklist: glove100 X50

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/glove100/X50/cm/efN128_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.071 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 4.03 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.213 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.4565 | 0.4295 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 213.6 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.006057 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.246 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 4.96 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.055 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.219 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 8.925e-05 | 0.0002534 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.06 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.08565 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.619 | 0.7619 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.6071 | 0.7143 | NO | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.476 | 1.353 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.351 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74293, 4606, 328, 14, 2] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.062, 0.0712, 0.0427] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74293, 'H2b_L1_small_nodes': 37146, 'H2b_L1_cross_share': 0.24883615485598898, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4606, 'H2b_L2_small_nodes': 2303, 'H2b_L2_cross_share': 0.3189683550644778, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 328, 'H2b_L3_small_nodes': 164, 'H2b_L3_cross_share': 0.4726775956284153, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 14, 'H2b_L4_small_nodes': 7, 'H2b_L4_cross_share': 0.37037037037037035, 'H2b_L4_connects_shards': True, 'H2b_L5_nodes': 2, 'H2b_L5_small_nodes': 1, 'H2b_L5_cross_share': 1.0, 'H2b_L5_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 37047, 'H2b_L1_cross_share': 0.44167691383797075, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 2272, 'H2b_L2_cross_share': 0.4457559475962827, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 160, 'H2b_L3_cross_share': 0.5013758943313154, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 7, 'H2b_L4_cross_share': 0.5333333333333333, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.35 vs level-0-only 3.97 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X50/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0705 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.984 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.221 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.455 | 0.4295 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 252.8 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.006659 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.236 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.024 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.054 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.221 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 9.202e-05 | 0.0002534 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.958 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.09092 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.619 | 0.7619 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.6071 | 0.7143 | NO | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.476 | 1.353 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.295 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74293, 4606, 328, 14, 2] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.062, 0.0712, 0.0427] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74293, 'H2b_L1_small_nodes': 37146, 'H2b_L1_cross_share': 0.24883572164169399, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4606, 'H2b_L2_small_nodes': 2303, 'H2b_L2_cross_share': 0.3189911828695752, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 328, 'H2b_L3_small_nodes': 164, 'H2b_L3_cross_share': 0.4726775956284153, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 14, 'H2b_L4_small_nodes': 7, 'H2b_L4_cross_share': 0.37037037037037035, 'H2b_L4_connects_shards': True, 'H2b_L5_nodes': 2, 'H2b_L5_small_nodes': 1, 'H2b_L5_cross_share': 1.0, 'H2b_L5_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 37047, 'H2b_L1_cross_share': 0.44167691383797075, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 2272, 'H2b_L2_cross_share': 0.4457559475962827, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 160, 'H2b_L3_cross_share': 0.5013758943313154, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 7, 'H2b_L4_cross_share': 0.5333333333333333, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.30 vs level-0-only 4.01 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X50/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.07 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.986 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.217 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.4625 | 0.4295 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 237.8 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.006377 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.236 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 4.998 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.054 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.221 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0001127 | 0.0002534 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.928 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.0864 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.619 | 0.7619 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.6071 | 0.7143 | NO | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.476 | 1.353 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.325 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74293, 4606, 328, 14, 2] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.062, 0.0712, 0.0427] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74293, 'H2b_L1_small_nodes': 37146, 'H2b_L1_cross_share': 0.2488376976968357, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4606, 'H2b_L2_small_nodes': 2303, 'H2b_L2_cross_share': 0.3190100625509927, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 328, 'H2b_L3_small_nodes': 164, 'H2b_L3_cross_share': 0.4726775956284153, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 14, 'H2b_L4_small_nodes': 7, 'H2b_L4_cross_share': 0.37037037037037035, 'H2b_L4_connects_shards': True, 'H2b_L5_nodes': 2, 'H2b_L5_small_nodes': 1, 'H2b_L5_cross_share': 1.0, 'H2b_L5_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 37047, 'H2b_L1_cross_share': 0.44167691383797075, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 2272, 'H2b_L2_cross_share': 0.4457559475962827, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 160, 'H2b_L3_cross_share': 0.5013758943313154, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 7, 'H2b_L4_cross_share': 0.5333333333333333, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.33 vs level-0-only 3.89 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X50/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0775 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 4.04 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.217 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.4625 | 0.4295 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 680.8 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01741 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.231 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.047 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.06 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.242 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0004005 | 0.0002534 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 4.372 | 3.041 | NO | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.2073 | 0.1418 | NO | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.619 | 0.7619 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.6429 | 0.7143 | NO | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.42 | 1.353 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.154 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74293, 4606, 328, 14, 2] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.062, 0.0712, 0.0427] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74293, 'H2b_L1_small_nodes': 37146, 'H2b_L1_cross_share': 0.09787407729049066, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4606, 'H2b_L2_small_nodes': 2303, 'H2b_L2_cross_share': 0.13641999059467316, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 328, 'H2b_L3_small_nodes': 164, 'H2b_L3_cross_share': 0.24722287875206808, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 14, 'H2b_L4_small_nodes': 7, 'H2b_L4_cross_share': 0.4, 'H2b_L4_connects_shards': True, 'H2b_L5_nodes': 2, 'H2b_L5_small_nodes': 1, 'H2b_L5_cross_share': 1.0, 'H2b_L5_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 37047, 'H2b_L1_cross_share': 0.44167691383797075, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 2272, 'H2b_L2_cross_share': 0.4457559475962827, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 160, 'H2b_L3_cross_share': 0.5013758943313154, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 7, 'H2b_L4_cross_share': 0.5333333333333333, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.15 vs level-0-only 3.75 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X50/fgim/sample_rate0.3_s100_r0 (reference: results/raw/glove100/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9886 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 0.9886 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0755 | 0.0535 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.917 | 3.692 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.238 | 1.261 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.4465 | 0.439 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 196.6 | 349.5 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.003721 | 0.00883 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.174 | 1.358 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.281 | 5.588 | yes | L within 20% |
| N5 | N5_all_p50 | 1.05 | 1.047 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.217 | 1.181 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0002584 | 0.0001926 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.215 | 2.053 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1371 | 0.1421 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0 | 1 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 0 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.852 | 1.883 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 3.644 | 4.543 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514] vs rebuild [1183514]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 3.64 vs level-0-only 3.64 (rebuild 4.54 vs 4.54)