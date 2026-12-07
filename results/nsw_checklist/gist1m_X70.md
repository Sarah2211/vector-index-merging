# NSW/HNSW checklist: gist1m X70

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/gist1m/X70/cm/efN200_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9778 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9778 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.088 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.914 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.072 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.284 | 0.266 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 4.754 | 6.284 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.5882 | 0.7647 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.872 | 0.8902 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.085 | 1.135 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.412 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62653, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62653, 'H2b_L1_small_nodes': 18692, 'H2b_L1_cross_share': 0.14137396233151833, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.17019534093666586, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.17616580310880828, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.0967741935483871, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18624, 'H2b_L1_cross_share': 0.29196864266178746, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1138, 'H2b_L2_cross_share': 0.30325230325230323, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 74, 'H2b_L3_cross_share': 0.3021978021978022, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.41 vs level-0-only 5.34 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/X70/rnsm/efN200_efL64_krev3_kplus20_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9775 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9775 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.086 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.86 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.076 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.296 | 0.266 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 5.101 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.5882 | 0.7647 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.872 | 0.8902 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.085 | 1.135 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.401 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62653, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62653, 'H2b_L1_small_nodes': 18692, 'H2b_L1_cross_share': 0.14137262850958265, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.1701650084930842, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.17616580310880828, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.0967741935483871, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18624, 'H2b_L1_cross_share': 0.29196864266178746, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1138, 'H2b_L2_cross_share': 0.30325230325230323, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 74, 'H2b_L3_cross_share': 0.3021978021978022, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.40 vs level-0-only 5.34 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/X70/rnsm_pa/efN200_efL64_krev3_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9738 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9738 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.079 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.983 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.073 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.295 | 0.266 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 4.725 | 6.284 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.5882 | 0.7647 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.872 | 0.8902 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.085 | 1.135 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.424 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62653, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62653, 'H2b_L1_small_nodes': 18692, 'H2b_L1_cross_share': 0.14137956042852548, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.1701650084930842, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.17616580310880828, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.0967741935483871, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18624, 'H2b_L1_cross_share': 0.29196864266178746, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1138, 'H2b_L2_cross_share': 0.30325230325230323, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 74, 'H2b_L3_cross_share': 0.3021978021978022, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.42 vs level-0-only 5.33 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/X70/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.979 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.979 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.086 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.74 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.078 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.369 | 0.266 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 7.143 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.7647 | 0.7647 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.8049 | 0.8902 | NO | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.085 | 1.135 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.232 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62653, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62653, 'H2b_L1_small_nodes': 18692, 'H2b_L1_cross_share': 0.13922936101143327, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.15718333290010658, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.19957173447537474, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.21621621621621623, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18624, 'H2b_L1_cross_share': 0.29196864266178746, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1138, 'H2b_L2_cross_share': 0.30325230325230323, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 74, 'H2b_L3_cross_share': 0.3021978021978022, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 1, 'H2b_L4_cross_share': 0.15384615384615385, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.23 vs level-0-only 5.30 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/X70/fgim/sample_rate0.3_s100_r0 (reference: results/raw/gist1m/_shared/fgim_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9645 | 0.8222 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9643 | 0.822 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.058 | 0.068 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.8 | 5.669 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.086 | 1.095 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.299 | 0.306 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 7.311 | 6.906 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0 | 0 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.873 | 1.886 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 4.872 | 4.737 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 4.87 vs level-0-only 4.87 (rebuild 4.74 vs 4.74)