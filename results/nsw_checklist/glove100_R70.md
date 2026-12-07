# NSW/HNSW checklist: glove100 R70

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/glove100/R70/cm/efN128_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.085 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.997 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.218 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.3735 | 0.391 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 310.4 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.008176 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.233 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.013 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.053 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.224 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.00018 | 0.0002691 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.802 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1197 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.7857 | 0.6786 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.611 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74287, 4652, 302, 11, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.0626, 0.0649, 0.0364] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74287, 'H2b_L1_small_nodes': 22202, 'H2b_L1_cross_share': 0.19253304830595686, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4652, 'H2b_L2_small_nodes': 1396, 'H2b_L2_cross_share': 0.24739180280882775, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 302, 'H2b_L3_small_nodes': 90, 'H2b_L3_cross_share': 0.3319570602807597, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 11, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.1, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 22403, 'H2b_L1_cross_share': 0.42013575660520097, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 1392, 'H2b_L2_cross_share': 0.42206427775662453, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 87, 'H2b_L3_cross_share': 0.42350027517886624, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.34285714285714286, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.61 vs level-0-only 3.71 (rebuild 5.55 vs 3.75)

## results/raw/glove100/R70/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.074 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.92 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.227 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.3695 | 0.391 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 346.9 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.008704 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.227 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.058 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.053 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.227 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.000139 | 0.0002691 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.825 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1219 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.7857 | 0.6786 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.59 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74287, 4652, 302, 11, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.0626, 0.0649, 0.0364] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74287, 'H2b_L1_small_nodes': 22202, 'H2b_L1_cross_share': 0.19253199488364534, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4652, 'H2b_L2_small_nodes': 1396, 'H2b_L2_cross_share': 0.24740258809704646, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 302, 'H2b_L3_small_nodes': 90, 'H2b_L3_cross_share': 0.3319570602807597, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 11, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.1, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 22403, 'H2b_L1_cross_share': 0.42013575660520097, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 1392, 'H2b_L2_cross_share': 0.42206427775662453, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 87, 'H2b_L3_cross_share': 0.42350027517886624, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.34285714285714286, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.59 vs level-0-only 3.72 (rebuild 5.55 vs 3.75)

## results/raw/glove100/R70/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0795 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.97 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.221 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.3605 | 0.391 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 327.2 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.008332 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.228 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.043 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.053 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.228 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0001612 | 0.0002691 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.745 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1188 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.7857 | 0.6786 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.58 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74287, 4652, 302, 11, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.0626, 0.0649, 0.0364] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74287, 'H2b_L1_small_nodes': 22202, 'H2b_L1_cross_share': 0.1925312816073424, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4652, 'H2b_L2_small_nodes': 1396, 'H2b_L2_cross_share': 0.24740258809704646, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 302, 'H2b_L3_small_nodes': 90, 'H2b_L3_cross_share': 0.3319570602807597, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 11, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.1, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 22403, 'H2b_L1_cross_share': 0.42013575660520097, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 1392, 'H2b_L2_cross_share': 0.42206427775662453, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 87, 'H2b_L3_cross_share': 0.42350027517886624, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.34285714285714286, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.58 vs level-0-only 3.72 (rebuild 5.55 vs 3.75)

## results/raw/glove100/R70/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0725 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.932 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.225 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.393 | 0.391 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 592.2 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01459 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.22 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.056 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.061 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.255 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.001576 | 0.0002691 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 3.024 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1896 | 0.1418 | NO | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.75 | 0.6786 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.505 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74287, 4652, 302, 11, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.0626, 0.0649, 0.0364] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74287, 'H2b_L1_small_nodes': 22202, 'H2b_L1_cross_share': 0.06391165335627388, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4652, 'H2b_L2_small_nodes': 1396, 'H2b_L2_cross_share': 0.08835035094408902, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 302, 'H2b_L3_small_nodes': 90, 'H2b_L3_cross_share': 0.16789667896678967, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 11, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.17777777777777778, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 22403, 'H2b_L1_cross_share': 0.42013575660520097, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 1392, 'H2b_L2_cross_share': 0.42206427775662453, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 87, 'H2b_L3_cross_share': 0.42350027517886624, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 3, 'H2b_L4_cross_share': 0.34285714285714286, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.50 vs level-0-only 3.74 (rebuild 5.55 vs 3.75)

## results/raw/glove100/R70/fgim/sample_rate0.3_s100_r0 (reference: results/raw/glove100/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9999 | 0.9886 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9886 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0565 | 0.0535 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.893 | 3.692 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.251 | 1.261 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.3935 | 0.395 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 198 | 349.5 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.003707 | 0.00883 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.175 | 1.358 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.304 | 5.588 | yes | L within 20% |
| N5 | N5_all_p50 | 1.048 | 1.047 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.213 | 1.181 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0002432 | 0.0002276 | yes | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.207 | 2.053 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1336 | 0.1421 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 3.89 | 4.543 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514] vs rebuild [1183514]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 3.89 vs level-0-only 3.89 (rebuild 4.54 vs 4.54)