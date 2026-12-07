# NSW/HNSW checklist: deep1m S70

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/deep1m/S70/cm/efN128_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.215 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.391 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.101 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0835 | 0.135 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 2.205 | 1.087 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9873 | 0.9894 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9845 | 0.9689 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.18 | 1.18 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.165 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62652, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62652, 'H2b_L1_small_nodes': 18692, 'H2b_L1_cross_share': 0.07528853606617064, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.12129385209839703, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.2041172365666434, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.2, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18942, 'H2b_L1_cross_share': 0.07624035007366778, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1153, 'H2b_L2_cross_share': 0.12277714718123345, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 67, 'H2b_L3_cross_share': 0.209277238403452, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 5, 'H2b_L4_cross_share': 0.5128205128205128, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.17 vs level-0-only 6.85 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S70/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.21 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.375 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.108 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.0875 | 0.135 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.695 | 1.087 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9873 | 0.9894 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9845 | 0.9689 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.18 | 1.18 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.176 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62652, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62652, 'H2b_L1_small_nodes': 18692, 'H2b_L1_cross_share': 0.07529171841355217, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.12130833970925785, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.2041172365666434, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.2, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18942, 'H2b_L1_cross_share': 0.07624035007366778, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1153, 'H2b_L2_cross_share': 0.12277714718123345, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 67, 'H2b_L3_cross_share': 0.209277238403452, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 5, 'H2b_L4_cross_share': 0.5128205128205128, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.18 vs level-0-only 6.88 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S70/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.202 | 0.225 | NO | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.406 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.11 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.074 | 0.135 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.805 | 1.087 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9873 | 0.9894 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9845 | 0.9689 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.18 | 1.18 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.154 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62652, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62652, 'H2b_L1_small_nodes': 18692, 'H2b_L1_cross_share': 0.07529291934289573, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.12131066011209089, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.2041172365666434, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.2, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18942, 'H2b_L1_cross_share': 0.07624035007366778, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1153, 'H2b_L2_cross_share': 0.12277714718123345, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 67, 'H2b_L3_cross_share': 0.209277238403452, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 5, 'H2b_L4_cross_share': 0.5128205128205128, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.15 vs level-0-only 6.90 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S70/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.213 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.3 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.106 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.121 | 0.135 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 41.78 | 1.087 | NO | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0.9873 | 0.9894 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9689 | 0.9689 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.173 | 1.18 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 7.259 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62652, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62652, 'H2b_L1_small_nodes': 18692, 'H2b_L1_cross_share': 0.05281329909099675, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.08251477174363027, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.15632260205774975, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.21621621621621623, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18942, 'H2b_L1_cross_share': 0.07624035007366778, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1153, 'H2b_L2_cross_share': 0.12277714718123345, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 67, 'H2b_L3_cross_share': 0.209277238403452, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 5, 'H2b_L4_cross_share': 0.5128205128205128, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.26 vs level-0-only 6.53 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/S70/fgim/sample_rate0.3_s100_r0 (reference: results/raw/deep1m/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9988 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9988 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.217 | 0.2085 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.311 | 6.241 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.107 | 1.131 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.127 | 0.163 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.4183 | 0.5837 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_small | 0 | 0 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 2.347 | 2.407 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.592 | 6.448 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.59 vs level-0-only 6.59 (rebuild 6.45 vs 6.45)