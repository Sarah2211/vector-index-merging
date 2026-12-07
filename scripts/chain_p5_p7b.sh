#!/usr/bin/env bash
# Restart of chain_p5_p7.sh at 08:0x UTC: same steps, no wait, with 16 drnsm_bud jobs and forced reruns
# of the drnsm_nr runs that used the binary without the live-entry fix at the front of the queue.
set -u
cd ~/vector-index-merging
source .venv/bin/activate 2>/dev/null || true
export PYTHONPATH=.
PA=$(cat results/phase4_frozen_pa.txt)
echo "$(date -u +%T) restart (chain_p5_p7b), frozen pa: $PA"
SP=$(python -c "import json;print(json.load(open('results/phase2_selected_params.json'))['sift1m'])")
SET="S50:B30,S50:B50,S90:B30,S90:B50,R50:K30,S50:K30,S90:K30,R50:K50,S50:K50,S90:K50,R50:U30,S50:U30,S90:U30,R50:U50,S50:U50,S90:U50"
python -m scripts.phase6 jobs --dataset sift1m --settings "$SET" --rnsm-params "$SP" --methods drnsm_bud \
  --out configs/jobs/phase6_bud.json
python - <<'PY'
import json
bud = json.load(open("configs/jobs/phase6_bud.json"))
nr = json.load(open("configs/jobs/phase6_nr.json"))
rerun = {("S50", "B", 30), ("S50", "B", 50), ("S90", "B", 30), ("S90", "B", 50), ("R50", "K", 30), ("S50", "K", 30),
         ("S90", "K", 30), ("R50", "K", 50), ("S50", "K", 50), ("S90", "K", 50), ("R50", "U", 30)}
nrf = [dict(j, force=True) for j in nr if (j["pid"], j["delete_pattern"], j["delete_rate"]) in rerun]
hm = json.load(open("configs/jobs/phase2_hm_sweep.json"))
a = json.load(open("configs/jobs/phase5_sift.json")); b = json.load(open("configs/jobs/phase5_gist.json"))
J = []
for i in range(max(len(a), len(b))):
    J += a[i:i + 1] + b[i:i + 1]
json.dump(bud + nrf + hm + J, open("configs/jobs/phase5_all_b.json", "w"), indent=1)
print(len(bud), "bud +", len(nrf), "nr reruns +", len(hm), "hm sweep +", len(J), "phase5 jobs")
PY
python -m scripts.queue configs/jobs/phase5_all_b.json --lanes 0,1 >> logs/q_phase5.log 2>&1
echo "$(date -u +%T) phase5 queue rc=$?"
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
