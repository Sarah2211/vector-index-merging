#!/usr/bin/env bash
# After D6 (CHAIN_P57_DONE in logs/chain_p57.log): (1) post-hoc check of the target-repair gate ():
# frozen rnsm_pa + repair-min-small-share=0.3 on partitions with small share < 0.3; (2) single forced rerun of
# SIFT R50 U30 drnsm_nr (). Same queue, same two lanes as Phase 5.
set -u
cd ~/vector-index-merging
source .venv/bin/activate 2>/dev/null || true
export PYTHONPATH=.
until grep -q CHAIN_P57_DONE logs/chain_p57.log 2>/dev/null; do sleep 60; done
echo "$(date -u +%T) D6 done, starting post jobs"
python - <<'PY'
import json
PA = open("results/phase4_frozen_pa.txt").read().strip()
sel = json.load(open("results/phase2_selected_params.json"))
J = []
for ds, pids in (("sift1m", ["R90", "R99", "S90", "S99", "X90", "X99"]), ("gist1m", ["R90", "S90", "X90"])):
    for p in pids:
        J.append({"dataset": ds, "pid": p, "method": "rnsm_pa", "params": sel[ds] + "," + PA + ",repair-min-small-share=0.3",
                  "keep_graph": False})
nr = json.load(open("configs/jobs/phase6_nr.json"))
J += [dict(j, force=True) for j in nr if (j["pid"], j["delete_pattern"], j["delete_rate"]) == ("R50", "U", 30)]
json.dump(J, open("configs/jobs/post_gate.json", "w"), indent=1)
print(len(J), "post jobs")
PY
python -m scripts.queue configs/jobs/post_gate.json --lanes 0,1 >> logs/q_post.log 2>&1
echo "$(date -u +%T) post queue rc=$?"
echo CHAIN_POST_DONE
