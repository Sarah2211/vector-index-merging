# NSW/HNSW checklist: glove100 R90

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/glove100/R90/cm/efN128_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.064 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.892 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.234 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1425 | 0.1545 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 430.8 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01043 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.221 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.091 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.05 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.222 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 4.82e-05 | 0.0003251 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.944 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1394 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.8996 | 0.9247 | NO | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.428 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74400, 4558, 287, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0629, 0.0613, 0.063, 0.0523] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74400, 'H2b_L1_small_nodes': 7312, 'H2b_L1_cross_share': 0.07235324775431727, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4558, 'H2b_L2_small_nodes': 436, 'H2b_L2_cross_share': 0.08768345865751004, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 287, 'H2b_L3_small_nodes': 28, 'H2b_L3_cross_share': 0.1271352562307477, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.031914893617021274, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 7255, 'H2b_L1_cross_share': 0.17511007585073185, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 457, 'H2b_L2_cross_share': 0.17995797549040346, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 27, 'H2b_L3_cross_share': 0.1678591084204733, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.13333333333333333, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.43 vs level-0-only 3.75 (rebuild 5.55 vs 3.75)

## results/raw/glove100/R90/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0625 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.881 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.234 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1385 | 0.1545 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 448.9 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01066 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.22 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.113 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.05 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.224 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 2.147e-05 | 0.0003251 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.977 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1385 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.8996 | 0.9247 | NO | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.401 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74400, 4558, 287, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0629, 0.0613, 0.063, 0.0523] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74400, 'H2b_L1_small_nodes': 7312, 'H2b_L1_cross_share': 0.07235406031344492, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4558, 'H2b_L2_small_nodes': 436, 'H2b_L2_cross_share': 0.08768345865751004, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 287, 'H2b_L3_small_nodes': 28, 'H2b_L3_cross_share': 0.1271352562307477, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.031914893617021274, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 7255, 'H2b_L1_cross_share': 0.17511007585073185, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 457, 'H2b_L2_cross_share': 0.17995797549040346, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 27, 'H2b_L3_cross_share': 0.1678591084204733, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.13333333333333333, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.40 vs level-0-only 3.71 (rebuild 5.55 vs 3.75)

## results/raw/glove100/R90/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0625 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.893 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.234 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.156 | 0.1545 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 369.1 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.008948 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.224 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.101 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.05 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.222 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0003492 | 0.0003251 | yes | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.734 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1149 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.8996 | 0.9247 | NO | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.398 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74400, 4558, 287, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0629, 0.0613, 0.063, 0.0523] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74400, 'H2b_L1_small_nodes': 7312, 'H2b_L1_cross_share': 0.07235493624938247, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4558, 'H2b_L2_small_nodes': 436, 'H2b_L2_cross_share': 0.08769794700163719, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 287, 'H2b_L3_small_nodes': 28, 'H2b_L3_cross_share': 0.1271352562307477, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.031914893617021274, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 7255, 'H2b_L1_cross_share': 0.17511007585073185, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 457, 'H2b_L2_cross_share': 0.17995797549040346, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 27, 'H2b_L3_cross_share': 0.1678591084204733, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.13333333333333333, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.40 vs level-0-only 3.73 (rebuild 5.55 vs 3.75)

## results/raw/glove100/R90/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0625 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.916 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.227 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.164 | 0.1545 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 525.3 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01237 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.218 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.12 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.055 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.242 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.002166 | 0.0003251 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.977 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1605 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9135 | 0.9247 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.419 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74400, 4558, 287, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0629, 0.0613, 0.063, 0.0523] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74400, 'H2b_L1_small_nodes': 7312, 'H2b_L1_cross_share': 0.023456781534426412, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4558, 'H2b_L2_small_nodes': 436, 'H2b_L2_cross_share': 0.03160403773530721, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 287, 'H2b_L3_small_nodes': 28, 'H2b_L3_cross_share': 0.05695664494190989, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.042105263157894736, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 7255, 'H2b_L1_cross_share': 0.17511007585073185, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 457, 'H2b_L2_cross_share': 0.17995797549040346, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 27, 'H2b_L3_cross_share': 0.1678591084204733, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.13333333333333333, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.42 vs level-0-only 3.71 (rebuild 5.55 vs 3.75)

## results/raw/glove100/R90/fgim/sample_rate0.3_s100_r0 (reference: results/raw/glove100/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9999 | 0.9886 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9886 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0715 | 0.0535 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.921 | 3.692 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.239 | 1.261 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.162 | 0.1545 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 120.3 | 349.5 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.002449 | 0.00883 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.195 | 1.358 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.253 | 5.588 | yes | L within 20% |
| N5 | N5_all_p50 | 1.052 | 1.047 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.213 | 1.181 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0005687 | 0.0002832 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.326 | 2.053 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1343 | 0.1421 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 3.531 | 4.543 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514] vs rebuild [1183514]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 3.53 vs level-0-only 3.53 (rebuild 4.54 vs 4.54)