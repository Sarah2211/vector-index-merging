#!/usr/bin/env bash
# Cases cut on 2026-12-06 (), in priority order, one queue at a time on both lanes.
# No job starts after DEADLINE (scripts/queue.py --deadline); touch logs/STOP_QUEUE to stop at once.
set -u
cd ~/vector-index-merging
source .venv/bin/activate 2>/dev/null || true
export PYTHONPATH=.
DL="2026-12-07T02:30:00Z"
DLE=$(date -u -d "$DL" +%s)
ok() { [ "$(date -u +%s)" -lt "$DLE" ] && [ ! -f logs/STOP_QUEUE ]; }
echo "$(date -u +%T) start chain_fill, deadline $DL"
python -m scripts.fill_jobs
echo "$(date -u +%T) Q1 phase5 fill"
python -m scripts.queue configs/jobs/q1_phase5.json --lanes 0,1 --deadline "$DL" >> logs/q_fill1.log 2>&1
echo "$(date -u +%T) Q1 rc=$?"
echo "$(date -u +%T) Q3 phase3 deep/glove"
python -m scripts.queue configs/jobs/q3_phase3.json --lanes 0,1 --deadline "$DL" >> logs/q_fill3.log 2>&1
echo "$(date -u +%T) Q3 rc=$?"
SP=$(python -c "import json;print(json.load(open('results/phase2_selected_params.json'))['sift1m'])")
N0="numactl --cpunodebind=0 --membind=0"; N1="numactl --cpunodebind=1 --membind=1"
if ok; then
  echo "$(date -u +%T) D6 drnsm_nr + D6b rebuild_live"
  $N0 python -m scripts.phase6_rounds --method drnsm_nr --params "$SP" --lane 0 > logs/d6_drnsm_nr.log 2>&1 &
  P0=$!; sleep 20
  $N1 python -m scripts.phase6_rounds --method rebuild_live --scenario D6b --add 33333 --lane 1 > logs/d6b_rebuild.log 2>&1
  wait $P0
fi
if ok; then
  echo "$(date -u +%T) D6b tomb + lucene"
  $N0 python -m scripts.phase6_rounds --method tomb --scenario D6b --add 33333 --params "$SP" --lane 0 > logs/d6b_tomb.log 2>&1 &
  P0=$!
  $N1 python -m scripts.phase6_rounds --method lucene --scenario D6b --add 33333 --params "$SP" --lane 1 > logs/d6b_lucene.log 2>&1
  wait $P0
fi
if ok; then
  echo "$(date -u +%T) D6b drnsm + drnsm_nr"
  $N0 python -m scripts.phase6_rounds --method drnsm --scenario D6b --add 33333 --params "$SP" --lane 0 > logs/d6b_drnsm.log 2>&1 &
  P0=$!
  $N1 python -m scripts.phase6_rounds --method drnsm_nr --scenario D6b --add 33333 --params "$SP" --lane 1 > logs/d6b_drnsm_nr.log 2>&1
  wait $P0
fi
echo "$(date -u +%T) D6 done"
M="rebuild_live,tomb,tomb_hm,lucene,consolidate,drnsm,drnsm_nr,drnsm_bud"
SIFT_SET="R50:BIG30,S50:BIG30,S90:BIG30,R50:SMALL30,S50:SMALL30,S90:SMALL30,R50:BIG50,S50:BIG50,S90:BIG50,R50:SMALL50,S50:SMALL50,S90:SMALL50,R50:K10,S50:K10,S90:K10,S50:B10,S90:B10,R50:U10,S50:U10,S90:U10,R50:BIG10,S50:BIG10,S90:BIG10,R50:SMALL10,S50:SMALL10,S90:SMALL10"
if ok; then
  echo "$(date -u +%T) Q4 phase6 sift rest: make sets"
  python -m scripts.phase6 jobs --dataset sift1m --settings "$SIFT_SET" --rnsm-params "$SP" --methods "$M" \
    --out configs/jobs/q4_phase6_sift.json >> logs/phase6_make_fill.log 2>&1
  python -m scripts.queue configs/jobs/q4_phase6_sift.json --lanes 0,1 --deadline "$DL" >> logs/q_fill4.log 2>&1
  echo "$(date -u +%T) Q4 rc=$?"
fi
GP=$(python -c "import json;print(json.load(open('results/phase2_selected_params.json'))['gist1m'])")
GIST_SET="R50:K30,S50:K30,S90:K30,R50:K50,S50:K50,S90:K50,S50:B30,S90:B30,S50:B50,S90:B50,R50:U30,S50:U30,S90:U30,R50:U50,S50:U50,S90:U50,R50:BIG30,S50:BIG30,S90:BIG30,R50:SMALL30,S50:SMALL30,S90:SMALL30,R50:BIG50,S50:BIG50,S90:BIG50,R50:SMALL50,S50:SMALL50,S90:SMALL50,R50:K10,S50:K10,S90:K10,S50:B10,S90:B10,R50:U10,S50:U10,S90:U10,R50:BIG10,S50:BIG10,S90:BIG10,R50:SMALL10,S50:SMALL10,S90:SMALL10"
if ok; then
  echo "$(date -u +%T) Q5 phase6 gist: make sets and jobs per group of settings (sets made just in time)"
  # make sets in groups of 3 settings so the queue starts early and deletion sets are not made for settings never run
  IFS=',' read -ra ALL <<< "$GIST_SET"
  i=0
  while [ $i -lt ${#ALL[@]} ] && ok; do
    GRP=$(IFS=,; echo "${ALL[*]:$i:3}")
    python - "$GRP" "$GP" "$M" <<'PY' >> logs/phase6_make_fill.log 2>&1
import sys
from scripts.phase6 import jobs
jobs("gist1m", sys.argv[1].split(","), sys.argv[2], sys.argv[3].split(","), "configs/jobs/q5_phase6_gist_grp.json", keep_graph=False)
PY
    python -m scripts.queue configs/jobs/q5_phase6_gist_grp.json --lanes 0,1 --deadline "$DL" >> logs/q_fill5.log 2>&1
    echo "$(date -u +%T) Q5 group $GRP rc=$?"
    i=$((i+3))
  done
fi
echo "$(date -u +%T) CHAIN_FILL_DONE"
