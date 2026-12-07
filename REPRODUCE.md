# REPRODUCE.md

How to rerun every result in this repository. All commands run from the repository root on the node, inside the
virtual environment (`source .venv/bin/activate`, `export PYTHONPATH=.`). Long jobs run inside tmux.

## 1. Machine and versions

See ENV.md (Chameleon CHI@TACC, 2 x Xeon Gold 6240R, 2 NUMA nodes x 24 cores, 187 GiB RAM, Ubuntu 24.04.5,
gcc 13.3.0, cmake 3.28.3, Python 3.12.3, faiss-cpu 1.16.1, numpy 2.5.5).

Pinned upstream code (git submodules, never edited):
- third_party/HNSWMerger at 88f6b717
- third_party/pg-fast-merging at ac608609

Fixed settings for every method: M = 16, efConstruction = 200, 24 build/merge threads pinned to one NUMA node,
search with 1 thread, warm cache, median of 3 timed passes, ef in {10, 20, 40, 80, 120, 200, 300, 400},
k = 10, 10,000 queries. hnswlib seed 100 (101, 102 for repeats). Partition seeds per dataset in src/plan2.py
(DATASETS: 1101 to 1104).

Lanes (one job per lane at a time):
- lane 0: `numactl --physcpubind=0,2,...,46 --membind=0`
- lane 1: `numactl --physcpubind=1,3,...,47 --membind=1`

## 2. Setup and build

```
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && pip install h5py faiss-cpu
bash scripts/build_all.sh          # copies HNSW-Merger's hnswlib to build/patched, applies
                                   # patches/hnswlib/0001-threadlocal-counter.patch, builds vim_fgim,
                                   # vim_hnswmerger, vim_hnswmerger_orig, vim_rnsm
python -m unittest discover -s tests -v
```

## 3. Phase 0: counter patch check

```
python -m scripts.phase0_counter_check --n 200000 --dim 64 --threads 24 --out results/phase0
python -m scripts.phase0_counter_check --n 50000 --dim 64 --threads 1 --out results/phase0_t1
```

## 4. Phase 1: data and partitions

```
bash scripts/download_data.sh
tmux new -d -s data "bash scripts/data_queue.sh > logs/data_queue.log 2>&1"
# = for d in sift1m gist1m deep1m glove100:
#     python -m src.plan2 prepare --dataset $d; python -m src.plan2 partitions --dataset $d
```

Outputs: datasets/processed/<did>/ (base.fbin, queries.fbin, gt.npy, meta.json), datasets/partitions/<did>/<pid>/,
results/partitions_summary.csv.

## 5. Phase 2: validation grid (R50, random 50:50)

```
python -m scripts.queue configs/jobs/phase2_sift_a.json --lanes 0
python -m scripts.queue configs/jobs/phase2_gist_deep_a.json --lanes 1
python -m scripts.queue configs/jobs/phase2_glove_a.json --lanes 0
python -m scripts.phase2_select --datasets sift1m,deep1m,gist1m,glove100
```

Outputs: results/phase2_validation.csv, results/phase2_grid_<did>.csv, results/phase2_selected_params.json.

## 6. Phase 3: instrumented runs and mechanism analysis

```
python -m scripts.make_jobs phase3 --datasets sift1m,gist1m --out configs/jobs/phase3.json
python -m scripts.queue configs/jobs/phase3.json --lanes 0,1
python -m scripts.phase3_analysis --datasets sift1m,gist1m --method rnsm
python -m scripts.phase3_analysis --datasets sift1m,gist1m --method cm
```

(scripts/chain_p2_p3.sh runs sections 5 and 6 back to back.)

## 7. Phase 4 ablation and Phase 6 deletion baselines

```
python -m scripts.phase6 jobs --dataset sift1m --settings "<16 settings, see scripts/chain_p4_p6.sh>" \
   --rnsm-params "<sift1m selected params>" --methods rebuild_live,tomb,tomb_hm,lucene,consolidate,drnsm \
   --out configs/jobs/phase6_sift.json
python -m scripts.make_jobs phase4 --datasets sift1m,gist1m,glove100 --pids R50,S50 --out configs/jobs/phase4.json
python -m scripts.queue configs/jobs/phase4_6.json --lanes 0,1       # phase4.json + phase6_sift.json
python -m scripts.phase4_analysis
```

(scripts/chain_p4_p6.sh does all of this.)

Deletion runs are capped at 30 minutes wall time (from 05:59 UTC):
```
tmux new -d -s watchdog "bash scripts/watchdog_deletion.sh"      # kills vim_rnsm runs with --deleted after 1,800 s
```
DRNSM routing variants (added during Phase 6):
```
python -m scripts.phase6 jobs --dataset sift1m --settings "<16 settings>" --rnsm-params "<params>" \
   --methods drnsm_nr --out configs/jobs/phase6_nr.json         # --del-mode drnsm --route-deleted 0
python -m scripts.phase6 jobs ... --methods drnsm_bud --out configs/jobs/phase6_bud.json   # --route-deleted 3
python -m scripts.phase6_analysis --dataset sift1m                # summary, D5 gap check, failed runs, figures
python -m scripts.phase6_report_tables > results/phase6_tables.md
```
(scripts/chain_p5_p7b.sh runs the DRNSM variants, the extra sweeps, Phase 5 and D6 in one go.)

## 8. Phase 6 repeated merges (D6)

```
python -m scripts.phase6_rounds --method tomb --params "<sift1m selected params>" --lane 0
python -m scripts.phase6_rounds --method lucene --params "..." --lane 1
python -m scripts.phase6_rounds --method drnsm --params "..." --lane 0
python -m scripts.phase6_rounds --method rebuild_live --lane 1
python -m scripts.phase6_d6_analysis                              # per round, degree-decay rule, repair term
```

## 8b. Phase 5 comparison and extra sweeps

```
PA=$(cat results/phase4_frozen_pa.txt)
python -m scripts.make_jobs phase5 --datasets sift1m --pids R50,R70,R90,R99,S50,S70,S90,S99,X50,X70,X90,X99 \
  --pa "$PA" --keep-graph-pids R50,S50,S90 --out configs/jobs/phase5_sift.json
python -m scripts.make_jobs phase5 --datasets gist1m --pids R50,R90,S50,S90,X50,X90 \
  --pa "$PA" --keep-graph-pids S50 --out configs/jobs/phase5_gist.json
python -m scripts.queue configs/jobs/phase5_all_b.json --lanes 0,1   # DRNSM variants + extra sweeps + Phase 5
python -m scripts.phase5_analysis                 # summary, flags, cost-model check, heatmaps, curves
python -m scripts.phase5_report_tables            # results/phase5_tables.md
python -m scripts.phase5_extras                   # lambda sweep, CM matched quality, repeats, GIST efL, GloVe FGIM
python -m scripts.graph_manifest                  # results/graphs/MANIFEST.md (sha256 of kept graphs)
bash scripts/chain_post.sh                        # post-hoc: rnsm_pa with repair-min-small-share=0.3 ()
```

## 8c. Full grid and the reduced fill (after 12:20 UTC)

```
bash scripts/chain_needed.sh     # tmux; does all of the following, then prints CHAIN_NEEDED_DONE
#  python -m scripts.fill_jobs --no-regraph       # writes configs/jobs/q1_phase5.json (missing Phase 5 cells), q3_phase3.json
#  python -m scripts.queue configs/jobs/q1_phase5.json --lanes 0,1 --deadline 2026-12-07T02:30:00Z
#  python -m scripts.queue configs/jobs/q3_phase3.json --lanes 0,1 --deadline ...   # Phase 3 on DEEP and GloVe
#  python -m scripts.phase6_rounds --method drnsm_nr --params "<sift1m params>" --lane 0  # D6 with the D4 default
#  python -m scripts.phase6 jobs --dataset sift1m --settings "<BIG/SMALL 30/50>" ... --out configs/jobs/q4_phase6_sift.json
#  python -m scripts.queue configs/jobs/q4_phase6_sift.json ...; the same for configs/jobs/q5_phase6_gist.json
bash scripts/chain_tail.sh       # DEEP/GloVe rebuild graphs (q6_rebuild_graphs.json), Phase 7 on all kept graphs, Phase 7 live
python -m scripts.phase3_analysis --datasets sift1m,gist1m,deep1m,glove100 --method rnsm   # and --method cm
python -m scripts.phase3_report_tables > results/layer1/tables.md
python -m scripts.phase5_analysis && python -m scripts.phase5_report_tables
python -m scripts.phase6_analysis --dataset sift1m && python -m scripts.phase6_analysis --dataset gist1m
python -m scripts.phase6_d6_analysis                                # D6 decay, repair term per dataset
python -m scripts.phase6_report_tables > results/phase6_tables.md
python -m scripts.phase6_report_tables --dataset gist1m > results/phase6_tables_gist1m.md
```

Stop at once: `touch logs/STOP_QUEUE` (no new job starts; running jobs finish).

## 9. Phase 7 checklist

```
python -m scripts.phase7_checklist --dataset sift1m --pid S50 --rebuild <rebuild run dir> --runs <run dirs>
python -m scripts.phase7_all --cpus 92,93,94,95     # every partition with all graphs kept; skips those already checked
python -m scripts.phase7_live --dataset sift1m      # Phase 6 graphs, live nodes only
```

## Measured run time per phase (wall clock on the node, 2026-12-06 UTC; from logs/*.log)

Two lanes (one per NUMA node, 24 threads each) ran at once from Phase 2 on.

| phase | window (UTC) | runs (driver done / failed) | log |
|---|---|---|---|
| 0 setup, build, counter check | 01:17 to 01:28 | n/a | logs/setup.log, phase0_counter.log |
| 1 data and 48 partitions | 01:28 to 01:37 | 4 datasets, 48 partitions | logs/prep_sift.log, data_queue.log |
| 2 validation grids | 01:32 to 02:56 | 86 / 0 | logs/q_phase2_*.log |
| 3 instrumented runs | 02:56 to 04:11 | 48 / 0 | logs/q_phase3.log |
| 4 ablation + 6 deletion baselines (one queue) | 04:13 to 07:56 | 129 / 6 (Phase 4 alone 04:13 to 04:52) | logs/q_phase4_6.log |
| 6 DRNSM variants, Phase 2 extras, 5 comparison (one queue) | 07:57 to 10:34 | 191 / 0 (Phase 5 alone 09:20 to 10:34) | logs/q_phase5.log |
| 6 D6 repeated merges | 10:34 to 10:55 | 4 methods x 10 rounds (round 11 failed: data used up) | logs/d6_*.log |
| 7 checklist | 10:34 to 10:52 | 4 partitions | logs/phase7_*.log |
| post-hoc gated repair + R50 U30 rerun | 10:55 to 11:02 | 10 / 0 | logs/q_post.log |
| full fill, stopped for the reduced plan | 11:20 to 12:19 | 27 / 0 (212 not started) | logs/q_fill1.log |
| Phase 5 rest of the grid (GIST 6, DEEP 11, GloVe 10) | 12:19 to 14:17 | 126 / 0 | logs/q_fill1.log |
| Phase 3 DEEP and GloVe | 14:17 to 15:01 | 48 / 0 | logs/q_fill3.log |
| D6 drnsm_nr | 15:01 to 15:07 | 10 rounds | logs/d6_drnsm_nr.log |
| Phase 6 SIFT BIG/SMALL | 15:07 to 15:51 | 48 / 0 | logs/q_fill4.log |
| Phase 6 GIST K/B/U 30 | 15:51 to 17:02 | 64 / 0 | logs/q_fill5.log |
| DEEP/GloVe rebuild graphs, Phase 7 on all kept graphs | 17:03 to 17:42 | 4 / 0 builds; 21 partitions + 148 live graphs | logs/q_fill6.log, phase7_all_tail.log |

Total compute for Phases 0 to 5: about 9 hours 20 minutes of wall clock (01:17 to 10:34).
