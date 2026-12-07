# NSW/HNSW checklist: glove100 X70

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/glove100/X70/cm/efN128_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.073 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.929 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.226 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.293 | 0.3045 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 258.7 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.006702 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.226 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.009 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.053 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.227 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0002785 | 0.0002745 | yes | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.745 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1084 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9148 | 0.8612 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.683 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74288, 4652, 302, 11, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.0626, 0.0649, 0.0364] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74288, 'H2b_L1_small_nodes': 22202, 'H2b_L1_cross_share': 0.16131882750608115, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4652, 'H2b_L2_small_nodes': 1396, 'H2b_L2_cross_share': 0.21040556331404794, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 302, 'H2b_L3_small_nodes': 90, 'H2b_L3_cross_share': 0.2907679033649698, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 11, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.07692307692307693, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 22388, 'H2b_L1_cross_share': 0.3296668824421977, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 1431, 'H2b_L2_cross_share': 0.3577019080255532, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 100, 'H2b_L3_cross_share': 0.4270776004402862, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 8, 'H2b_L4_cross_share': 0.5333333333333333, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.68 vs level-0-only 3.91 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X70/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0725 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.928 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.226 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.288 | 0.3045 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 291.9 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.007238 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.223 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.06 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.053 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.226 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0002409 | 0.0002745 | yes | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.815 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1104 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9148 | 0.8612 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.655 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74288, 4652, 302, 11, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.0626, 0.0649, 0.0364] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74288, 'H2b_L1_small_nodes': 22202, 'H2b_L1_cross_share': 0.1613133927059284, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4652, 'H2b_L2_small_nodes': 1396, 'H2b_L2_cross_share': 0.21040856169751898, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 302, 'H2b_L3_small_nodes': 90, 'H2b_L3_cross_share': 0.2907679033649698, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 11, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.07692307692307693, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 22388, 'H2b_L1_cross_share': 0.3296668824421977, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 1431, 'H2b_L2_cross_share': 0.3577019080255532, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 100, 'H2b_L3_cross_share': 0.4270776004402862, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 8, 'H2b_L4_cross_share': 0.5333333333333333, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.66 vs level-0-only 3.92 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X70/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0755 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.913 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.225 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.299 | 0.3045 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 267.2 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.006743 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.223 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.035 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.053 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.227 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0001836 | 0.0002745 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.708 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1032 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9148 | 0.8612 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.668 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74288, 4652, 302, 11, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.0626, 0.0649, 0.0364] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74288, 'H2b_L1_small_nodes': 22202, 'H2b_L1_cross_share': 0.1613150061776929, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4652, 'H2b_L2_small_nodes': 1396, 'H2b_L2_cross_share': 0.21041156016644816, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 302, 'H2b_L3_small_nodes': 90, 'H2b_L3_cross_share': 0.2907679033649698, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 11, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.07692307692307693, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 22388, 'H2b_L1_cross_share': 0.3296668824421977, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 1431, 'H2b_L2_cross_share': 0.3577019080255532, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 100, 'H2b_L3_cross_share': 0.4270776004402862, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 8, 'H2b_L4_cross_share': 0.5333333333333333, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.67 vs level-0-only 3.95 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X70/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.066 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.91 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.224 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.3185 | 0.3045 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 603.1 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01479 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.218 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.055 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.059 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.253 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.001723 | 0.0002745 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.972 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1806 | 0.1418 | NO | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.8927 | 0.8612 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.635 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74288, 4652, 302, 11, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.0626, 0.0649, 0.0364] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74288, 'H2b_L1_small_nodes': 22202, 'H2b_L1_cross_share': 0.05837368628092614, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4652, 'H2b_L2_small_nodes': 1396, 'H2b_L2_cross_share': 0.07974578301368318, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 302, 'H2b_L3_small_nodes': 90, 'H2b_L3_cross_share': 0.17200317544323895, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 11, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.17777777777777778, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 22388, 'H2b_L1_cross_share': 0.3296668824421977, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 1431, 'H2b_L2_cross_share': 0.3577019080255532, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 100, 'H2b_L3_cross_share': 0.4270776004402862, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 8, 'H2b_L4_cross_share': 0.5333333333333333, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.63 vs level-0-only 3.93 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X70/fgim/sample_rate0.3_s100_r0 (reference: results/raw/glove100/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9999 | 0.9886 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9886 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.063 | 0.0535 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.889 | 3.692 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.245 | 1.261 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.323 | 0.31 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 175.7 | 349.5 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.003463 | 0.00883 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.186 | 1.358 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.266 | 5.588 | yes | L within 20% |
| N5 | N5_all_p50 | 1.049 | 1.047 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.207 | 1.181 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0002355 | 0.0002058 | yes | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.321 | 2.053 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1334 | 0.1421 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 1 | 0 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 3.675 | 4.543 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514] vs rebuild [1183514]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 3.67 vs level-0-only 3.67 (rebuild 4.54 vs 4.54)