# NSW/HNSW checklist: gist1m X99

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/gist1m/X99/cm/efN200_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9763 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9763 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.082 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.778 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.078 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.006 | 0.008 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.248 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9979 | 0.9959 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.334 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63041, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63041, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.005092819907441263, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.005600727810314437, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.003887269193391642, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 614, 'H2b_L1_cross_share': 0.011373389437179998, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 40, 'H2b_L2_cross_share': 0.012293262293262294, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 5, 'H2b_L3_cross_share': 0.011446886446886446, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 6.33 vs level-0-only 6.71 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/X99/rnsm/efN200_efL64_krev3_kplus20_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9763 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9763 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.08 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.776 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.079 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.008 | 0.008 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.259 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9979 | 0.9959 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.335 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63041, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63041, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.005091087636701101, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.005600727810314437, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.003887269193391642, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 614, 'H2b_L1_cross_share': 0.011373389437179998, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 40, 'H2b_L2_cross_share': 0.012293262293262294, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 5, 'H2b_L3_cross_share': 0.011446886446886446, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 6.33 vs level-0-only 6.71 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/X99/rnsm_pa/efN200_efL64_krev3_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9733 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9733 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.091 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.849 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.076 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.013 | 0.008 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.48 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9979 | 0.9959 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.294 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63041, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63041, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.005091087636701101, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.005600727810314437, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.003887269193391642, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 614, 'H2b_L1_cross_share': 0.011373389437179998, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 40, 'H2b_L2_cross_share': 0.012293262293262294, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 5, 'H2b_L3_cross_share': 0.011446886446886446, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 6.29 vs level-0-only 6.66 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/X99/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9764 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9764 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.079 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.76 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.079 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.01 | 0.008 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.264 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.9979 | 0.9959 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.335 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 63041, 3860, 247, 13, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.063, 0.0612, 0.064, 0.0526] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 63041, 'H2b_L1_small_nodes': 645, 'H2b_L1_cross_share': 0.0060171076326361, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3860, 'H2b_L2_small_nodes': 30, 'H2b_L2_cross_share': 0.0044902947111149, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 2, 'H2b_L3_cross_share': 0.007744433688286544, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 614, 'H2b_L1_cross_share': 0.011373389437179998, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 40, 'H2b_L2_cross_share': 0.012293262293262294, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 5, 'H2b_L3_cross_share': 0.011446886446886446, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 0, 'H2b_L4_cross_share': 0.0, 'H2b_L4_connects_shards': None}

H5: full-descent hops 6.33 vs level-0-only 6.72 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/X99/fgim/sample_rate0.3_s100_r0 (reference: results/raw/gist1m/_shared/fgim_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9429 | 0.8222 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9425 | 0.822 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.086 | 0.068 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.743 | 5.669 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.082 | 1.095 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.01 | 0.006 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.955 | 6.906 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.692 | 4.737 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.69 vs level-0-only 6.69 (rebuild 4.74 vs 4.74)