# NSW/HNSW checklist: glove100 X90

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/glove100/X90/cm/efN128_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0655 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.968 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.226 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1155 | 0.1215 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 389.4 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.009339 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.221 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.103 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.05 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.222 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0002443 | 0.0003883 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.94 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1334 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9797 | 0.9665 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.434 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74398, 4557, 287, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0629, 0.0613, 0.063, 0.0523] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74398, 'H2b_L1_small_nodes': 7310, 'H2b_L1_cross_share': 0.06669557849692805, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4557, 'H2b_L2_small_nodes': 435, 'H2b_L2_cross_share': 0.07414314006100294, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 287, 'H2b_L3_small_nodes': 28, 'H2b_L3_cross_share': 0.0889903023388477, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.021505376344086023, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 7549, 'H2b_L1_cross_share': 0.13380422660070349, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 432, 'H2b_L2_cross_share': 0.12869653509328596, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 22, 'H2b_L3_cross_share': 0.11502476609796368, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.24761904761904763, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.43 vs level-0-only 3.78 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X90/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.061 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.966 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.229 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.117 | 0.1215 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 408.6 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.00964 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.22 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.124 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.049 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.223 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0002446 | 0.0003883 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.985 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.133 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9797 | 0.9665 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.43 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74398, 4557, 287, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0629, 0.0613, 0.063, 0.0523] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74398, 'H2b_L1_small_nodes': 7310, 'H2b_L1_cross_share': 0.06669982504592, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4557, 'H2b_L2_small_nodes': 435, 'H2b_L2_cross_share': 0.07414314006100294, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 287, 'H2b_L3_small_nodes': 28, 'H2b_L3_cross_share': 0.0889903023388477, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.021505376344086023, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 7549, 'H2b_L1_cross_share': 0.13380422660070349, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 432, 'H2b_L2_cross_share': 0.12869653509328596, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 22, 'H2b_L3_cross_share': 0.11502476609796368, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.24761904761904763, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.43 vs level-0-only 3.79 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X90/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.071 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.985 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.219 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.1245 | 0.1215 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 299.5 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.007301 | 0.01133 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.226 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.099 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.051 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.222 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.000373 | 0.0003883 | yes | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.835 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.09665 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9797 | 0.9665 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.446 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74398, 4557, 287, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0629, 0.0613, 0.063, 0.0523] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74398, 'H2b_L1_small_nodes': 7310, 'H2b_L1_cross_share': 0.06669633469020912, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4557, 'H2b_L2_small_nodes': 435, 'H2b_L2_cross_share': 0.07414314006100294, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 287, 'H2b_L3_small_nodes': 28, 'H2b_L3_cross_share': 0.0889903023388477, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.021505376344086023, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 7549, 'H2b_L1_cross_share': 0.13380422660070349, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 432, 'H2b_L2_cross_share': 0.12869653509328596, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 22, 'H2b_L3_cross_share': 0.11502476609796368, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.24761904761904763, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.45 vs level-0-only 3.83 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X90/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/glove100/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.0595 | 0.072 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.947 | 3.933 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.229 | 1.229 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.13 | 0.1215 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 529.3 | 493.1 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01242 | 0.01133 | yes | C within 20% |
| N4 | N4_L_over_rand | 1.219 | 1.22 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.127 | 5.165 | yes | L within 20% |
| N5 | N5_all_p50 | 1.052 | 1.048 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.241 | 1.217 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.002725 | 0.0003883 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.995 | 3.041 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1585 | 0.1418 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 0.9832 | 0.9665 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 5.446 | 5.553 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514, 74398, 4557, 287, 15, 1] vs rebuild [1183514, 74640, 4595, 288, 15, 1]; ratios merged [0.0629, 0.0613, 0.063, 0.0523] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 74398, 'H2b_L1_small_nodes': 7310, 'H2b_L1_cross_share': 0.02385400738626183, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4557, 'H2b_L2_small_nodes': 435, 'H2b_L2_cross_share': 0.030621335785722497, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 287, 'H2b_L3_small_nodes': 28, 'H2b_L3_cross_share': 0.059038515603036266, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.042105263157894736, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 74640, 'H2b_L1_small_nodes': 7549, 'H2b_L1_cross_share': 0.13380422660070349, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 4595, 'H2b_L2_small_nodes': 432, 'H2b_L2_cross_share': 0.12869653509328596, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 288, 'H2b_L3_small_nodes': 22, 'H2b_L3_cross_share': 0.11502476609796368, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 15, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.24761904761904763, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.45 vs level-0-only 3.79 (rebuild 5.55 vs 3.75)

## results/raw/glove100/X90/fgim/sample_rate0.3_s100_r0 (reference: results/raw/glove100/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9998 | 0.9886 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9998 | 0.9886 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.074 | 0.0535 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 3.933 | 3.692 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.236 | 1.261 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.125 | 0.112 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 116.8 | 349.5 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.002488 | 0.00883 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.205 | 1.358 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.22 | 5.588 | yes | L within 20% |
| N5 | N5_all_p50 | 1.051 | 1.047 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.205 | 1.181 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0003493 | 0.0003668 | yes | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.421 | 2.053 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.136 | 0.1421 | yes | dominated share within 2 pt |
| H4 | H4_land_same_big | 1 | 0 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 3.784 | 4.543 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1183514] vs rebuild [1183514]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 3.78 vs level-0-only 3.78 (rebuild 4.54 vs 4.54)