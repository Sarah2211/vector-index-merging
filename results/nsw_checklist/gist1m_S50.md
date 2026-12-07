# NSW/HNSW checklist: gist1m S50

Margins are working thresholds, not standards from a paper. MEASURED on this node.


## results/raw/gist1m/S50/cm/efN200_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9739 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9739 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.091 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.865 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.076 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.149 | 0.164 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 1243 | 1665 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01797 | 0.02409 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.223 | 1.216 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.328 | 6.289 | yes | L within 20% |
| N5 | N5_all_p50 | 1.05 | 1.05 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.208 | 1.203 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0004591 | 0.001054 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 5.065 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1713 | 0.2445 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.991 | 0.9887 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9277 | 0.9277 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.121 | 1.122 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.781 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62907, 3908, 270, 12] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62907, 'H2b_L1_small_nodes': 31454, 'H2b_L1_cross_share': 0.06968183362854707, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.09442381603804312, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.12582781456953643, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.16666666666666666, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 31366, 'H2b_L1_cross_share': 0.1124891410505718, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1922, 'H2b_L2_cross_share': 0.14307914307914307, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 127, 'H2b_L3_cross_share': 0.25274725274725274, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 4, 'H2b_L4_cross_share': 0.46153846153846156, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.78 vs level-0-only 4.63 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/S50/rnsm/efN200_efL64_krev3_kplus20_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9729 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9729 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.084 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.866 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.075 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.155 | 0.164 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 1282 | 1665 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01821 | 0.02409 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.224 | 1.216 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.373 | 6.289 | yes | L within 20% |
| N5 | N5_all_p50 | 1.049 | 1.05 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.207 | 1.203 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.000613 | 0.001054 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 5.281 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1689 | 0.2445 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.991 | 0.9887 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9277 | 0.9277 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.121 | 1.122 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.761 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62907, 3908, 270, 12] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62907, 'H2b_L1_small_nodes': 31454, 'H2b_L1_cross_share': 0.06968359981622742, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.09442381603804312, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.12582781456953643, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.16666666666666666, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 31366, 'H2b_L1_cross_share': 0.1124891410505718, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1922, 'H2b_L2_cross_share': 0.14307914307914307, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 127, 'H2b_L3_cross_share': 0.25274725274725274, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 4, 'H2b_L4_cross_share': 0.46153846153846156, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.76 vs level-0-only 4.68 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/S50/rnsm_pa/efN200_efL64_krev3_kplus20_efl-ruleperfollower_efl-q0.99_auto-params1_target-repair1_skip-expansion1_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9724 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9724 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.081 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.852 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.077 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.151 | 0.164 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 1130 | 1665 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01624 | 0.02409 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.223 | 1.216 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.337 | 6.289 | yes | L within 20% |
| N5 | N5_all_p50 | 1.05 | 1.05 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.214 | 1.203 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0005575 | 0.001054 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 5.24 | 6.284 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1427 | 0.2445 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.991 | 0.9887 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9277 | 0.9277 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.121 | 1.122 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.772 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62907, 3908, 270, 12] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62907, 'H2b_L1_small_nodes': 31454, 'H2b_L1_cross_share': 0.06968183362854707, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.09442381603804312, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.12582781456953643, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.16666666666666666, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 31366, 'H2b_L1_cross_share': 0.1124891410505718, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1922, 'H2b_L2_cross_share': 0.14307914307914307, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 127, 'H2b_L3_cross_share': 0.25274725274725274, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 4, 'H2b_L4_cross_share': 0.46153846153846156, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.77 vs level-0-only 4.60 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/S50/hnsw_merger/lambda4_alpha1.05_s100_r0 (reference: results/raw/gist1m/_shared/hnswlib_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9861 | 0.9763 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9861 | 0.9763 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.09 | 0.083 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.502 | 5.824 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.077 | 1.079 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.193 | 0.164 | NO | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 2853 | 1665 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.05263 | 0.02409 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.263 | 1.216 | yes | L / L_rand < 2 |
| N4 | N4_L | 5.987 | 6.289 | yes | L within 20% |
| N5 | N5_all_p50 | 1.055 | 1.05 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.249 | 1.203 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.006059 | 0.001054 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 66.02 | 6.284 | NO | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.3493 | 0.2445 | NO | dominated share within 2 pt |
| H4 | H4_land_same_small | 0.982 | 0.9887 | yes | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 0.9234 | 0.9277 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 1.125 | 1.122 | yes | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 5.727 | 5.862 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000, 62907, 3908, 270, 12] vs rebuild [1000000, 63002, 3873, 247, 13, 1]; ratios merged [0.0629, 0.0621, 0.0691, 0.0444] (1/M = 0.0625)

H2b merged: {'H2b_L1_nodes': 62907, 'H2b_L1_small_nodes': 31454, 'H2b_L1_cross_share': 0.17249272498164248, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3908, 'H2b_L2_small_nodes': 1954, 'H2b_L2_cross_share': 0.2061235106145805, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 270, 'H2b_L3_small_nodes': 135, 'H2b_L3_cross_share': 0.28122605363984676, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 12, 'H2b_L4_small_nodes': 6, 'H2b_L4_cross_share': 0.4444444444444444, 'H2b_L4_connects_shards': True}

H2b rebuild: {'H2b_L1_nodes': 63002, 'H2b_L1_small_nodes': 31366, 'H2b_L1_cross_share': 0.1124891410505718, 'H2b_L1_connects_shards': True, 'H2b_L2_nodes': 3873, 'H2b_L2_small_nodes': 1922, 'H2b_L2_cross_share': 0.14307914307914307, 'H2b_L2_connects_shards': True, 'H2b_L3_nodes': 247, 'H2b_L3_small_nodes': 127, 'H2b_L3_cross_share': 0.25274725274725274, 'H2b_L3_connects_shards': True, 'H2b_L4_nodes': 13, 'H2b_L4_small_nodes': 4, 'H2b_L4_cross_share': 0.46153846153846156, 'H2b_L4_connects_shards': True}

H5: full-descent hops 5.73 vs level-0-only 4.50 (rebuild 5.86 vs 4.93)

## results/raw/gist1m/S50/fgim/sample_rate0.3_s100_r0 (reference: results/raw/gist1m/_shared/fgim_rebuild/default_s100_r0)

| criterion | metric | merged | rebuild | holds | rule |
|---|---|---|---|---|---|
| N1 | N1_reach_level0 | 0.9538 | 0.8222 | NO | reach >= 99.5% and within 0.5 pt of rebuild |
| N1 | N1_largest_scc_share | 0.9534 | 0.822 | yes | SCC share within 1 pt |
| N2 | R_succ_rand_mean | 0.072 | 0.068 | yes | random-start success within 2 pt |
| N2 | R_hops_rand_mean | 5.748 | 5.669 | yes | hops within 20% |
| N2 | R_ratio_rand_p50 | 1.081 | 1.095 | yes | median final dist ratio within 5% |
| N2 | R_wrong_rand_mean | 0.148 | 0.187 | yes | wrong-shard share within 1 pt |
| N3 | N3_C_over_rand | 982.6 | 1475 | yes | C / C_rand > 10 |
| N3 | N3_C | 0.01081 | 0.01873 | NO | C within 20% |
| N4 | N4_L_over_rand | 1.144 | 1.285 | yes | L / L_rand < 2 |
| N4 | N4_L | 6.588 | 6.984 | yes | L within 20% |
| N5 | N5_all_p50 | 1.046 | 1.04 | yes | p50 within 20% |
| N5 | N5_all_p95 | 1.2 | 1.155 | yes | p95 within 20% |
| N5 | N5_cross_long_share | 0.0006237 | 0.001236 | NO | cross long-link share within 20% |
| N6 | N6_max_out_degree | 32 | 32 | yes | out-degree <= 2M |
| N6 | N6_in_degree_skew | 6.394 | 6.906 | yes | in-degree skew close (20% + 0.2) |
| H3 | H3_dominated_level0 | 0.1983 | 0.2284 | yes | dominated share within 2 pt |
| H4 | H4_land_same_small | 0 | 1 | NO | small-group landing same-shard within 2 pt |
| H4 | H4_land_same_big | 1 | 0 | yes | big-group landing same-shard within 2 pt |
| H4 | H4_land_ratio_p50_small | 2.519 | 1.805 | NO | small-group landing ratio within 10% |
| H5 | R_hops_full_mean | 6.555 | 4.737 | yes | full-descent hops (compare with level-0-only) |

H1 layer sizes merged [1000000] vs rebuild [1000000]; ratios merged [] (1/M = 0.0625)

H2b merged: {}

H2b rebuild: {}

H5: full-descent hops 6.55 vs level-0-only 6.55 (rebuild 4.74 vs 4.74)