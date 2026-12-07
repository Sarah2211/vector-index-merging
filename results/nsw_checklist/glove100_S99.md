# NSW/HNSW checklist: glove100 S99

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/glove100/S99/cm/efN128_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.071 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.975 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.229 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.014 | 0.013 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 471.1 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01085 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.221 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.165 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.047 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.217 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.000652 | 0.000838 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.032 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1406 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 1 | 0.9979 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.657 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74605, 4587, 288, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.063, 0.0615, 0.0628, 0.0521] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74605, 'H2b_L1_small_nodes': 751, 'H2b_L1_cross_share': 0.007888890817265138, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4587, 'H2b_L2_small_nodes': 33, 'H2b_L2_cross_share': 0.005386834068544282, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.004341926729986432, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 774, 'H2b_L1_cross_share': 0.011514094301706187, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 45, 'H2b_L2_cross_share': 0.012226593899395016, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 4, 'H2b_L3_cross_share': 0.017611447440836543, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 5.66 vs level-0-only 3.93 (rebuild 5.55 vs 3.75)

## results/raw/glove100/S99/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.071 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.976 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.229 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.014 | 0.013 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 473.6 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01089 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.221 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.167 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.047 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.216 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0 | 0.000838 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.034 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1403 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 1 | 0.9979 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.658 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74605, 4587, 288, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.063, 0.0615, 0.0628, 0.0521] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74605, 'H2b_L1_small_nodes': 751, 'H2b_L1_cross_share': 0.00789147358126595, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4587, 'H2b_L2_small_nodes': 33, 'H2b_L2_cross_share': 0.005386834068544282, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.004341926729986432, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 774, 'H2b_L1_cross_share': 0.011514094301706187, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 45, 'H2b_L2_cross_share': 0.012226593899395016, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 4, 'H2b_L3_cross_share': 0.017611447440836543, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 5.66 vs level-0-only 3.93 (rebuild 5.55 vs 3.75)

## results/raw/glove100/S99/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0715 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.967 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.23 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0145 | 0.013 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 449.6 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01031 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.22 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.166 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.047 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.217 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.003194 | 0.000838 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.054 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1327 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 1 | 0.9979 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.654 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74605, 4587, 288, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.063, 0.0615, 0.0628, 0.0521] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74605, 'H2b_L1_small_nodes': 751, 'H2b_L1_cross_share': 0.00789064005040013, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4587, 'H2b_L2_small_nodes': 33, 'H2b_L2_cross_share': 0.005386834068544282, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.004341926729986432, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 774, 'H2b_L1_cross_share': 0.011514094301706187, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 45, 'H2b_L2_cross_share': 0.012226593899395016, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 4, 'H2b_L3_cross_share': 0.017611447440836543, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 5.65 vs level-0-only 3.93 (rebuild 5.55 vs 3.75)

## results/raw/glove100/S99/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.071 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.976 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.23 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.014 | 0.013 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 504.7 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.0116 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.221 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.168 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.048 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.218 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.003615 | 0.000838 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.037 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1438 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9995 | 0.9979 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.658 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74605, 4587, 288, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.063, 0.0615, 0.0628, 0.0521] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74605, 'H2b_L1_small_nodes': 751, 'H2b_L1_cross_share': 0.003547662221605254, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4587, 'H2b_L2_small_nodes': 33, 'H2b_L2_cross_share': 0.0029843146684016236, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.004341926729986432, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 774, 'H2b_L1_cross_share': 0.011514094301706187, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 45, 'H2b_L2_cross_share': 0.012226593899395016, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 4, 'H2b_L3_cross_share': 0.017611447440836543, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 5.66 vs level-0-only 3.93 (rebuild 5.55 vs 3.75)

## results/raw/glove100/S99/fgim/sample_rate0.3_s100_r0 (reference: results/raw/glove100/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9996 | 0.9886 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9996 | 0.9886 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0675 | 0.0535 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.888 | 3.692 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.231 | 1.261 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0125 | 0.012 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 81.61 | 349.5 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.001826 | 0.00883 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.212 | 1.358 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.174 | 5.588 | yes | L within 20% |
| N5 | N5_all_p50 | 1.053 | 1.047 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.212 | 1.181 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0004131 | 0.0008563 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.163 | 2.053 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1403 | 0.1421 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 3.408 | 4.543 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514] vs rebuild [1183514]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 3.41 vs level-0-only 3.41 (rebuild 4.54 vs 4.54)