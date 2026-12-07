# NSW/HNSW checklist: deep1m X70

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/deep1m/X70/cm/efN128_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.226 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.303 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.099 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.254 | 0.2505 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.027 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.6667 | 0.7917 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.8961 | 0.8961 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.153 | 1.158 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.051 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62654, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62654, 'H2b_L1_small_nodes': 18692, 'H2b_L1_cross_share': 0.18805119504142873, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.2185027995297587, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.2875089734386217, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.15151515151515152, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 19007, 'H2b_L1_cross_share': 0.27617633912558837, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1185, 'H2b_L2_cross_share': 0.2880060537268256, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 72, 'H2b_L3_cross_share': 0.3175116864437253, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 5, 'H2b_L4_cross_share': 0.5128205128205128, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.05 vs level-0-only 5.93 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X70/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.219 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.338 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.101 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.26 | 0.2505 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.9782 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.6667 | 0.7917 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.8961 | 0.8961 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.153 | 1.158 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.022 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62654, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62654, 'H2b_L1_small_nodes': 18692, 'H2b_L1_cross_share': 0.18804839497657844, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.2185027995297587, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.2875089734386217, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.15151515151515152, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 19007, 'H2b_L1_cross_share': 0.27617633912558837, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1185, 'H2b_L2_cross_share': 0.2880060537268256, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 72, 'H2b_L3_cross_share': 0.3175116864437253, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 5, 'H2b_L4_cross_share': 0.5128205128205128, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.02 vs level-0-only 5.96 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X70/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.219 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.398 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.102 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.2505 | 0.2505 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.964 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.6667 | 0.7917 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.8961 | 0.8961 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.153 | 1.158 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.026 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62654, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62654, 'H2b_L1_small_nodes': 18692, 'H2b_L1_cross_share': 0.18804897478724983, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.2184872275136492, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.2875089734386217, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.15151515151515152, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 19007, 'H2b_L1_cross_share': 0.27617633912558837, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1185, 'H2b_L2_cross_share': 0.2880060537268256, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 72, 'H2b_L3_cross_share': 0.3175116864437253, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 5, 'H2b_L4_cross_share': 0.5128205128205128, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.03 vs level-0-only 5.95 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X70/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.203 | 0.225 | NO | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.256 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.115 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.3015 | 0.2505 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.614 | 1.087 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.75 | 0.7917 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.8406 | 0.8961 | NO | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.151 | 1.158 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.851 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62654, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62654, 'H2b_L1_small_nodes': 18692, 'H2b_L1_cross_share': 0.09522922374019252, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.12016808320498926, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.1725067385444744, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.21621621621621623, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 19007, 'H2b_L1_cross_share': 0.27617633912558837, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1185, 'H2b_L2_cross_share': 0.2880060537268256, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 72, 'H2b_L3_cross_share': 0.3175116864437253, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 5, 'H2b_L4_cross_share': 0.5128205128205128, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.85 vs level-0-only 5.87 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/X70/fgim/sample_rate0.3_s100_r0 (reference: results/raw/deep1m/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9988 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 0.9988 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.193 | 0.2085 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.243 | 6.241 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.118 | 1.131 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.2655 | 0.276 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.6051 | 0.5837 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0 | 0 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 2.548 | 2.65 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.378 | 6.448 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.38 vs level-0-only 6.38 (rebuild 6.45 vs 6.45)