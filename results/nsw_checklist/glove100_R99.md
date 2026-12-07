# NSW/HNSW checklist: glove100 R99

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/glove100/R99/cm/efN128_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0675 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.928 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.23 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.019 | 0.0195 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 487.3 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01125 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.219 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.153 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.048 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.218 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0001526 | 0.0005425 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.041 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1419 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9945 | 0.9939 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.404 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74604, 4587, 288, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.063, 0.0615, 0.0628, 0.0521] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74604, 'H2b_L1_small_nodes': 751, 'H2b_L1_cross_share': 0.007820005964558696, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4587, 'H2b_L2_small_nodes': 33, 'H2b_L2_cross_share': 0.006657412391285872, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.010165864098448368, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 766, 'H2b_L1_cross_share': 0.020354825096167428, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 52, 'H2b_L2_cross_share': 0.023071173724809973, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.014584479911942764, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 5.40 vs level-0-only 3.66 (rebuild 5.55 vs 3.75)

## results/raw/glove100/R99/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.068 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.926 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.23 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.018 | 0.0195 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 489.3 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01128 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.219 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.156 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.048 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.218 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0004082 | 0.0005425 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.047 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1417 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9945 | 0.9939 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.4 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74604, 4587, 288, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.063, 0.0615, 0.0628, 0.0521] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74604, 'H2b_L1_small_nodes': 751, 'H2b_L1_cross_share': 0.007819999165310296, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4587, 'H2b_L2_small_nodes': 33, 'H2b_L2_cross_share': 0.006657412391285872, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.010165864098448368, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 766, 'H2b_L1_cross_share': 0.020354825096167428, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 52, 'H2b_L2_cross_share': 0.023071173724809973, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.014584479911942764, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 5.40 vs level-0-only 3.64 (rebuild 5.55 vs 3.75)

## results/raw/glove100/R99/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.067 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 4 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.22 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.037 | 0.0195 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 341.6 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.008041 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.221 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.131 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.049 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.226 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.001776 | 0.0005425 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 4.078 | 3.041 | NO | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.09242 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9945 | 0.9939 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.381 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74604, 4587, 288, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.063, 0.0615, 0.0628, 0.0521] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74604, 'H2b_L1_small_nodes': 751, 'H2b_L1_cross_share': 0.007819999165310296, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4587, 'H2b_L2_small_nodes': 33, 'H2b_L2_cross_share': 0.006657412391285872, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.010165864098448368, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 766, 'H2b_L1_cross_share': 0.020354825096167428, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 52, 'H2b_L2_cross_share': 0.023071173724809973, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.014584479911942764, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 5.38 vs level-0-only 3.74 (rebuild 5.55 vs 3.75)

## results/raw/glove100/R99/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.067 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.918 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.231 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.02 | 0.0195 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 500.1 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01152 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.219 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.157 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.048 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.223 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.004228 | 0.0005425 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.047 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1441 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9933 | 0.9939 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.391 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74604, 4587, 288, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.063, 0.0615, 0.0628, 0.0521] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74604, 'H2b_L1_small_nodes': 751, 'H2b_L1_cross_share': 0.00284667293472967, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4587, 'H2b_L2_small_nodes': 33, 'H2b_L2_cross_share': 0.0027897755434397793, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.004027926960257788, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 766, 'H2b_L1_cross_share': 0.020354825096167428, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 52, 'H2b_L2_cross_share': 0.023071173724809973, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.014584479911942764, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 5.39 vs level-0-only 3.65 (rebuild 5.55 vs 3.75)

## results/raw/glove100/R99/fgim/sample_rate0.3_s100_r0 (reference: results/raw/glove100/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9997 | 0.9886 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9997 | 0.9886 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.075 | 0.0535 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.925 | 3.692 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.235 | 1.261 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.028 | 0.0215 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 80.1 | 349.5 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.001811 | 0.00883 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.215 | 1.358 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.167 | 5.588 | yes | L within 20% |
| N5 | N5_all_p50 | 1.053 | 1.047 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.212 | 1.181 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.001442 | 0.0003503 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.534 | 2.053 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1396 | 0.1421 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 4.152 | 4.543 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514] vs rebuild [1183514]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 4.15 vs level-0-only 4.15 (rebuild 4.54 vs 4.54)