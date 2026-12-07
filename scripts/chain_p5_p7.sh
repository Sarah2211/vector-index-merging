#!/usr/bin/env bash
# After Phase 4/6: HNSW-Merger lambda sweep (R50) + Phase 5 (reduced) on both lanes, then D6 repeated merges
# (two methods per lane in turn), then Phase 7 checklists. The frozen rnsm-pa switches come from
# results/phase4_frozen_pa.txt (written by hand after the Phase 4 analysis).
set -u
cd ~/vector-index-merging
source .venv/bin/activate 2>/dev/null || true
export PYTHONPATH=.
until [ -f logs/chain_p46.log ] && grep -q "CHAIN_P46_DONE" logs/chain_p46.log && [ -f results/phase4_frozen_pa.txt ]; do sleep 60; done
PA=$(cat results/phase4_frozen_pa.txt)
echo "$(date -u +%T) start, frozen pa: $PA"
python -m scripts.make_jobs phase5 --datasets sift1m --pids R50,R70,R90,R99,S50,S70,S90,S99,X50,X70,X90,X99 \
  --pa "$PA" --keep-graph-pids R50,S50,S90 --out configs/jobs/phase5_sift.json
python -m scripts.make_jobs phase5 --datasets gist1m --pids R50,R90,S50,S90,X50,X90 \
  --pa "$PA" --keep-graph-pids S50 --out configs/jobs/phase5_gist.json
python - <<'PY'
import json
hm = json.load(open("configs/jobs/phase2_hm_sweep.json"))
a = json.load(open("configs/jobs/phase5_sift.json")); b = json.load(open("configs/jobs/phase5_gist.json"))
J = []
for i in range(max(len(a), len(b))):  # interleave so both lanes mix SIFT and GIST
    J += a[i:i + 1] + b[i:i + 1]
json.dump(hm + J, open("configs/jobs/phase5_all.json", "w"), indent=1)
print(len(hm), "hm sweep +", len(J), "phase5 jobs")
PY
python -m scripts.queue configs/jobs/phase5_all.json --lanes 0,1 > logs/q_phase5.log 2>&1
echo "$(date -u +%T) phase5 queue rc=$?"
SP=$(python -c "import json;print(json.load(open('results/phase2_selected_params.json'))['sift1m'])")
# each process pinned to its lane's NUMA node (its Python ground-truth step must not disturb the other lane);
# plan.npz and init.idx are created once under a file lock
N0="numactl --cpunodebind=0 --membind=0"; N1="numactl --cpunodebind=1 --membind=1"
$N0 python -m scripts.phase6_rounds --method tomb --params "$SP" --lane 0 > logs/d6_tomb.log 2>&1 &
P0=$!
sleep 30
$N1 python -m scripts.phase6_rounds --method lucene --params "$SP" --lane 1 > logs/d6_lucene.log 2>&1
wait $P0
echo "$(date -u +%T) d6 tomb/lucene done"
$N0 python -m scripts.phase6_rounds --method drnsm --params "$SP" --lane 0 > logs/d6_drnsm.log 2>&1 &
P0=$!
$N1 python -m scripts.phase6_rounds --method rebuild_live --lane 1 > logs/d6_rebuild.log 2>&1
wait $P0
echo "$(date -u +%T) d6 done"
echo CHAIN_P57_DONE
