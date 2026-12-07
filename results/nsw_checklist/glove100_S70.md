# NSW/HNSW checklist: glove100 S70

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/glove100/S70/cm/efN128_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0785 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.986 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.22 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.218 | 0.236 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 239 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.006073 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.221 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.018 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.052 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.225 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0003046 | 0.0003023 | yes | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.724 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.09396 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.5591 | 0.7312 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9879 | 0.9704 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.357 | 1.323 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.712 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74289, 4652, 302, 11, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.0626, 0.0649, 0.0364] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74289, 'H2b_L1_small_nodes': 22202, 'H2b_L1_cross_share': 0.11554476148873424, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4652, 'H2b_L2_small_nodes': 1396, 'H2b_L2_cross_share': 0.1609559499398996, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 302, 'H2b_L3_small_nodes': 90, 'H2b_L3_cross_share': 0.24745861167586408, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 11, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.12048192771084337, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 22392, 'H2b_L1_cross_share': 0.21533704744548635, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 1408, 'H2b_L2_cross_share': 0.25571491023959614, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 88, 'H2b_L3_cross_share': 0.3302146395156852, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 4, 'H2b_L4_cross_share': 0.41904761904761906, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.71 vs level-0-only 3.94 (rebuild 5.55 vs 3.75)

## results/raw/glove100/S70/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.071 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.986 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.227 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.227 | 0.236 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 265.9 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.00652 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.221 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.069 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.051 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.222 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0003561 | 0.0003023 | yes | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.802 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.0961 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.5591 | 0.7312 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9879 | 0.9704 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.357 | 1.323 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.694 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74289, 4652, 302, 11, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.0626, 0.0649, 0.0364] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74289, 'H2b_L1_small_nodes': 22202, 'H2b_L1_cross_share': 0.11554881073169543, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4652, 'H2b_L2_small_nodes': 1396, 'H2b_L2_cross_share': 0.1609559499398996, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 302, 'H2b_L3_small_nodes': 90, 'H2b_L3_cross_share': 0.24745861167586408, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 11, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.12048192771084337, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 22392, 'H2b_L1_cross_share': 0.21533704744548635, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 1408, 'H2b_L2_cross_share': 0.25571491023959614, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 88, 'H2b_L3_cross_share': 0.3302146395156852, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 4, 'H2b_L4_cross_share': 0.41904761904761906, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.69 vs level-0-only 3.95 (rebuild 5.55 vs 3.75)

## results/raw/glove100/S70/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.075 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.982 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.219 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.224 | 0.236 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 196.6 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.005043 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.216 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 4.984 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.054 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.245 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0006229 | 0.0003023 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.651 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.08359 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.5591 | 0.7312 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9879 | 0.9704 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.357 | 1.323 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.702 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74289, 4652, 302, 11, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.0626, 0.0649, 0.0364] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74289, 'H2b_L1_small_nodes': 22202, 'H2b_L1_cross_share': 0.11554727147421841, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4652, 'H2b_L2_small_nodes': 1396, 'H2b_L2_cross_share': 0.1609559499398996, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 302, 'H2b_L3_small_nodes': 90, 'H2b_L3_cross_share': 0.24745861167586408, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 11, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.12048192771084337, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 22392, 'H2b_L1_cross_share': 0.21533704744548635, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 1408, 'H2b_L2_cross_share': 0.25571491023959614, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 88, 'H2b_L3_cross_share': 0.3302146395156852, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 4, 'H2b_L4_cross_share': 0.41904761904761906, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.70 vs level-0-only 3.93 (rebuild 5.55 vs 3.75)

## results/raw/glove100/S70/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.069 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.892 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.232 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.2595 | 0.236 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 610.6 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01492 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.217 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.058 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.055 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.248 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.002812 | 0.0003023 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.917 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1715 | 0.1418 | NO | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.6667 | 0.7312 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9649 | 0.9704 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.319 | 1.323 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.665 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74289, 4652, 302, 11, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0628, 0.0626, 0.0649, 0.0364] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74289, 'H2b_L1_small_nodes': 22202, 'H2b_L1_cross_share': 0.047927101929043106, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4652, 'H2b_L2_small_nodes': 1396, 'H2b_L2_cross_share': 0.06851593068753493, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 302, 'H2b_L3_small_nodes': 90, 'H2b_L3_cross_share': 0.16216216216216217, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 11, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.17777777777777778, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 22392, 'H2b_L1_cross_share': 0.21533704744548635, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 1408, 'H2b_L2_cross_share': 0.25571491023959614, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 88, 'H2b_L3_cross_share': 0.3302146395156852, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 4, 'H2b_L4_cross_share': 0.41904761904761906, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.67 vs level-0-only 3.96 (rebuild 5.55 vs 3.75)

## results/raw/glove100/S70/fgim/sample_rate0.3_s100_r0 (reference: results/raw/glove100/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9998 | 0.9886 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9998 | 0.9886 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0795 | 0.0535 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.882 | 3.692 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.235 | 1.261 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.2345 | 0.241 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 124.8 | 349.5 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.002702 | 0.00883 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.201 | 1.358 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.179 | 5.588 | yes | L within 20% |
| N5 | N5_all_p50 | 1.051 | 1.047 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.206 | 1.181 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0002743 | 0.0001722 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.242 | 2.053 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1369 | 0.1421 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0 | 1 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 0 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.899 | 1.831 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 3.377 | 4.543 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514] vs rebuild [1183514]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 3.38 vs level-0-only 3.38 (rebuild 4.54 vs 4.54)