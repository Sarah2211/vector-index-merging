#!/usr/bin/env bash
# After Phase 3: Phase 6 deletion sets (pinned to NUMA node 1, before any timed job), then one queue on both lanes
# with the Phase 4 ablation jobs followed by the Phase 6 SIFT baseline jobs (D1 run order).
set -u
cd ~/vector-index-merging
source .venv/bin/activate 2>/dev/null || true
export PYTHONPATH=.
until [ -f logs/chain_p3.log ] && grep -q "CHAIN_P3_DONE" logs/chain_p3.log; do sleep 60; done
echo "$(date -u +%T) phase3 done"
SP=$(python -c "import json;print(json.load(open('results/phase2_selected_params.json'))['sift1m'])")
SET="R50:K30,S50:K30,S50:B30,S90:K30,S90:B30,R50:K50,S50:K50,S50:B50,S90:K50,S90:B50,R50:U30,S50:U30,S90:U30,R50:U50,S50:U50,S90:U50"
numactl --cpunodebind=1 --membind=1 python -m scripts.phase6 jobs --dataset sift1m --settings "$SET" --rnsm-params "$SP" \
  --methods rebuild_live,tomb,tomb_hm,lucene,consolidate,drnsm --out configs/jobs/phase6_sift.json > logs/phase6_make_sift.log 2>&1
echo "$(date -u +%T) phase6 sets rc=$?"
python -m scripts.make_jobs phase4 --datasets sift1m,gist1m,glove100 --pids R50,S50 --out configs/jobs/phase4.json
python - <<'PY'
import json
a = json.load(open("configs/jobs/phase4.json")); b = json.load(open("configs/jobs/phase6_sift.json"))
json.dump(a + b, open("configs/jobs/phase4_6.json", "w"), indent=1)
print(len(a), "phase4 +", len(b), "phase6 jobs")
PY
python -m scripts.queue configs/jobs/phase4_6.json --lanes 0,1 > logs/q_phase4_6.log 2>&1
echo "$(date -u +%T) phase4_6 queue rc=$?"
echo CHAIN_P46_DONE
