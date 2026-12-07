# NSW/HNSW checklist: glove100 X99

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/glove100/X99/cm/efN128_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0625 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.942 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.233 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0145 | 0.015 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 473.2 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.0109 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.22 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.163 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.048 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.217 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0003808 | 0.0006389 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.032 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1409 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9984 | 0.9947 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.439 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74605, 4587, 288, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.063, 0.0615, 0.0628, 0.0521] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74605, 'H2b_L1_small_nodes': 751, 'H2b_L1_cross_share': 0.00834875055371707, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4587, 'H2b_L2_small_nodes': 33, 'H2b_L2_cross_share': 0.006567400781294231, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.006775067750677507, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 806, 'H2b_L1_cross_share': 0.015596498023790768, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 51, 'H2b_L2_cross_share': 0.01654186233447561, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 3, 'H2b_L3_cross_share': 0.014309301045679693, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 5.44 vs level-0-only 3.64 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X99/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.062 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.943 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.233 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0145 | 0.015 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 476.4 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01095 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.22 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.166 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.047 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.216 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.000241 | 0.0006389 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.035 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1407 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9984 | 0.9947 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.435 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74605, 4587, 288, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.063, 0.0615, 0.0628, 0.0521] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74605, 'H2b_L1_small_nodes': 751, 'H2b_L1_cross_share': 0.008349611877242553, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4587, 'H2b_L2_small_nodes': 33, 'H2b_L2_cross_share': 0.006567400781294231, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.006775067750677507, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 806, 'H2b_L1_cross_share': 0.015596498023790768, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 51, 'H2b_L2_cross_share': 0.01654186233447561, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 3, 'H2b_L3_cross_share': 0.014309301045679693, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 5.43 vs level-0-only 3.64 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X99/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.066 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.956 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.229 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.023 | 0.015 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 388.1 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.009018 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.218 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.14 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.048 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.227 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.003026 | 0.0006389 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 5.241 | 3.041 | NO | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1125 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9984 | 0.9947 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.421 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74605, 4587, 288, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.063, 0.0615, 0.0628, 0.0521] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74605, 'H2b_L1_small_nodes': 751, 'H2b_L1_cross_share': 0.008348757805246028, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4587, 'H2b_L2_small_nodes': 33, 'H2b_L2_cross_share': 0.006567400781294231, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.006775067750677507, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 806, 'H2b_L1_cross_share': 0.015596498023790768, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 51, 'H2b_L2_cross_share': 0.01654186233447561, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 3, 'H2b_L3_cross_share': 0.014309301045679693, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 5.42 vs level-0-only 3.66 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X99/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.061 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.947 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.233 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0165 | 0.015 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 496.1 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01141 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.22 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.165 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.048 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.22 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.002918 | 0.0006389 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.038 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1449 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9984 | 0.9947 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.431 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74605, 4587, 288, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.063, 0.0615, 0.0628, 0.0521] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74605, 'H2b_L1_small_nodes': 751, 'H2b_L1_cross_share': 0.0034971437100442654, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4587, 'H2b_L2_small_nodes': 33, 'H2b_L2_cross_share': 0.0032139772614648374, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.004332520985648524, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 806, 'H2b_L1_cross_share': 0.015596498023790768, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 51, 'H2b_L2_cross_share': 0.01654186233447561, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 3, 'H2b_L3_cross_share': 0.014309301045679693, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 5.43 vs level-0-only 3.64 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X99/fgim/sample_rate0.3_s100_r0 (reference: results/raw/glove100/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9996 | 0.9886 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9996 | 0.9886 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0765 | 0.0535 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.902 | 3.692 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.233 | 1.261 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.016 | 0.011 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 80.65 | 349.5 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.001817 | 0.00883 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.215 | 1.358 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.175 | 5.588 | yes | L within 20% |
| N5 | N5_all_p50 | 1.053 | 1.047 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.21 | 1.181 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.000298 | 0.0004956 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.813 | 2.053 | NO | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1398 | 0.1421 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 4.022 | 4.543 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514] vs rebuild [1183514]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 4.02 vs level-0-only 4.02 (rebuild 4.54 vs 4.54)