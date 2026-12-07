#!/usr/bin/env bash
# Phase 7 checklists on the graphs kept by Phase 5 (SIFT R50, S50, S90; GIST S50). Starts when the Phase 5 queue
# has finished (chain57 log). Each checklist is a single-threaded Python process pinned to one spare hyperthread
# (92 to 95) so the D6 runs on the two lanes are disturbed as little as possible.
set -u
cd ~/vector-index-merging
source .venv/bin/activate 2>/dev/null || true
export PYTHONPATH=.
until [ -f logs/chain_p57.log ] && grep -q "phase5 queue rc" logs/chain_p57.log; do sleep 60; done
echo "$(date -u +%T) phase5 done, starting checklists"
PA=$(cat results/phase4_frozen_pa.txt)
run() {  # dataset pid cpu
  local ds=$1 pid=$2 cpu=$3
  local SP; SP=$(python -c "import json;print(json.load(open('results/phase2_selected_params.json'))['$ds'])")
  local EFN; EFN=$(echo "$SP" | sed 's/.*efN=\([0-9]*\).*/\1/')
  local tag; tag=$(python -c "print('$SP'.replace('=','').replace(',','_'))")
  local patag; patag=$(python -c "print(('$SP'+','+'$PA').replace('=','').replace(',','_'))")
  local R=results/raw/$ds
  local runs="$R/$pid/cm/efN${EFN}_s100_r0,$R/$pid/rnsm/${tag}_s100_r0,$R/$pid/rnsm_pa/${patag}_s100_r0,$R/$pid/hnsw_merger/lambda4_alpha1.05_s100_r0,$R/$pid/fgim/sample_rate0.3_s100_r0"
  taskset -c "$cpu" python -m scripts.phase7_checklist --dataset "$ds" --pid "$pid" --rebuild "$R/_shared/hnswlib_rebuild/default_s100_r0" \
     --fgim-rebuild "$R/_shared/fgim_rebuild/default_s100_r0" --runs "$runs" > "logs/phase7_${ds}_${pid}.log" 2>&1
  echo "$(date -u +%T) phase7 $ds $pid rc=$?"
}
run sift1m S50 95 &
run sift1m R50 94 &
run sift1m S90 93 &
run gist1m S50 92 &
wait
echo CHAIN_P7_DONE
