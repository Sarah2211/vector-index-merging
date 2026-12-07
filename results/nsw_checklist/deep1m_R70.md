# NSW/HNSW checklist: deep1m R70

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/deep1m/R70/cm/efN128_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.23 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.387 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.092 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.316 | 0.328 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.8028 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.7917 | 0.6667 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 7.026 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62656, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62656, 'H2b_L1_small_nodes': 18694, 'H2b_L1_cross_share': 0.2520206362854686, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.27207309184993533, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.30569758948137327, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.12121212121212122, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18843, 'H2b_L1_cross_share': 0.419543204630861, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1132, 'H2b_L2_cross_share': 0.41367763904653804, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 72, 'H2b_L3_cross_share': 0.4203523912261776, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.03 vs level-0-only 6.26 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/R70/rnsm/efN128_efL64_krev5_kplus20_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.22 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.333 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.101 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.341 | 0.328 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.8698 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.7917 | 0.6667 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 7.016 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62656, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62656, 'H2b_L1_small_nodes': 18694, 'H2b_L1_cross_share': 0.2520209573010677, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.27207309184993533, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.30569758948137327, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.12121212121212122, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18843, 'H2b_L1_cross_share': 0.419543204630861, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1132, 'H2b_L2_cross_share': 0.41367763904653804, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 72, 'H2b_L3_cross_share': 0.4203523912261776, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.02 vs level-0-only 6.26 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/R70/rnsm_pa/efN128_efL64_krev5_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.2155 | 0.225 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.343 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.097 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.3395 | 0.328 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.834 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.7917 | 0.6667 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 7.013 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62656, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62656, 'H2b_L1_small_nodes': 18694, 'H2b_L1_cross_share': 0.25201600721347134, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.272095091776502, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.30569758948137327, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.12121212121212122, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18843, 'H2b_L1_cross_share': 0.419543204630861, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1132, 'H2b_L2_cross_share': 0.41367763904653804, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 72, 'H2b_L3_cross_share': 0.4203523912261776, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 7.01 vs level-0-only 6.31 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/R70/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/deep1m/_shared/hnswlib_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 1 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 1 | 1 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.204 | 0.225 | NO | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.27 | 6.325 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.11 | 1.104 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.362 | 0.328 | NO | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 1.019 | 1.087 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 0.6528 | 0.6667 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.934 | 6.788 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62656, 3904, 259, 10, 1] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0627, 0.0623, 0.0663, 0.0386] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62656, 'H2b_L1_small_nodes': 18694, 'H2b_L1_cross_share': 0.11151775496513273, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3904, 'H2b_L2_small_nodes': 1171, 'H2b_L2_cross_share': 0.13637670327143103, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 259, 'H2b_L3_small_nodes': 76, 'H2b_L3_cross_share': 0.18783783783783783, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 10, 'H2b_L4_small_nodes': 2, 'H2b_L4_cross_share': 0.21621621621621623, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 18843, 'H2b_L1_cross_share': 0.419543204630861, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1132, 'H2b_L2_cross_share': 0.41367763904653804, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 72, 'H2b_L3_cross_share': 0.4203523912261776, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.5384615384615384, 'H2b_L4_connects_shards': True}

H5: full-descent hops 6.93 vs level-0-only 6.11 (rebuild 6.79 vs 6.36)

## results/raw/deep1m/R70/fgim/sample_rate0.3_s100_r0 (reference: results/raw/deep1m/_shared/fgim_rebuild/default_s100_r1)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 1 | 0.9988 | yes | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9999 | 0.9988 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.1795 | 0.2085 | NO | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 6.253 | 6.241 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.141 | 1.131 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.324 | 0.3225 | yes | wrong-shard share within 1 pt |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 0.7334 | 0.5837 | yes | in-degree skew close (20% + 0.2) |
| H4 | H4_land_same_big | 1 | 1 | yes | big-group landing same-shard within 2 pt |
| H5 | R_hops_full_mean | 6.197 | 6.448 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.20 vs level-0-only 6.20 (rebuild 6.45 vs 6.45)