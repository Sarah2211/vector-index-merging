#!/usr/bin/env bash
# Reduced fill run (decision 12:20 UTC): only the runs the project plan needs.
# 1 Phase 5 new cells (GIST 6, DEEP 11, GloVe 10; graphs kept)   -> contribution 4 on 48 partitions x 4 datasets
# 2 Phase 3 on DEEP and GloVe                                     -> contribution 3a on 48 partitions x 4 datasets
# 3 D6 with drnsm_nr (D4 default, 10 rounds)                      -> repeated merges of the proposed method
# 4 Phase 6 SIFT BIG/SMALL at 30 and 50 percent                   -> deletion concentrated in one shard x shape
# 5 Phase 6 GIST K, B, U at 30 percent (8 settings)                           -> second (heavy) dataset for the deletion study
set -u
cd ~/vector-index-merging
source .venv/bin/activate 2>/dev/null || true
export PYTHONPATH=.
DL="2026-12-07T02:30:00Z"
echo "$(date -u +%T) start chain_needed"
python -m scripts.fill_jobs --no-regraph
python -m scripts.queue configs/jobs/q1_phase5.json --lanes 0,1 --deadline "$DL" >> logs/q_fill1.log 2>&1
echo "$(date -u +%T) Q1 rc=$?"
python -m scripts.queue configs/jobs/q3_phase3.json --lanes 0,1 --deadline "$DL" >> logs/q_fill3.log 2>&1
echo "$(date -u +%T) Q3 rc=$?"
SP=$(python -c "import json;print(json.load(open('results/phase2_selected_params.json'))['sift1m'])")
M="rebuild_live,tomb,tomb_hm,lucene,consolidate,drnsm,drnsm_nr,drnsm_bud"
SIFT_SET="R50:BIG30,S50:BIG30,S90:BIG30,R50:SMALL30,S50:SMALL30,S90:SMALL30,R50:BIG50,S50:BIG50,S90:BIG50,R50:SMALL50,S50:SMALL50,S90:SMALL50"
# D6 drnsm_nr on lane 0 while the SIFT deletion sets are made (lane 1 cores, NUMA node 1)
numactl --cpunodebind=0 --membind=0 python -m scripts.phase6_rounds --method drnsm_nr --params "$SP" --lane 0 > logs/d6_drnsm_nr.log 2>&1 &
P0=$!
numactl --cpunodebind=1 --membind=1 python -m scripts.phase6 jobs --dataset sift1m --settings "$SIFT_SET" --rnsm-params "$SP" \
  --methods "$M" --out configs/jobs/q4_phase6_sift.json >> logs/phase6_make_fill.log 2>&1
wait $P0
echo "$(date -u +%T) D6 drnsm_nr done"
python -m scripts.queue configs/jobs/q4_phase6_sift.json --lanes 0,1 --deadline "$DL" >> logs/q_fill4.log 2>&1
echo "$(date -u +%T) Q4 rc=$?"
GP=$(python -c "import json;print(json.load(open('results/phase2_selected_params.json'))['gist1m'])")
GIST_SET="R50:K30,S50:K30,S90:K30,S50:B30,S90:B30,R50:U30,S50:U30,S90:U30"
python -c "
from scripts.phase6 import jobs
jobs('gist1m', '$GIST_SET'.split(','), '$GP', '$M'.split(','), 'configs/jobs/q5_phase6_gist.json', keep_graph=False)" >> logs/phase6_make_fill.log 2>&1
python -m scripts.queue configs/jobs/q5_phase6_gist.json --lanes 0,1 --deadline "$DL" >> logs/q_fill5.log 2>&1
echo "$(date -u +%T) Q5 rc=$?"
echo "$(date -u +%T) CHAIN_NEEDED_DONE"
