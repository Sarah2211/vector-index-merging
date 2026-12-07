#!/usr/bin/env bash
# After chain_needed: graphs of the DEEP and GloVe rebuilds (Phase 7 reference; repeat 1, the repeat-0 rows stay
# the main rows), then Phase 7 on every partition whose graphs are all kept, then Phase 7 live on the Phase 6 graphs.
set -u
cd ~/vector-index-merging
source .venv/bin/activate 2>/dev/null || true
export PYTHONPATH=.
until grep -q CHAIN_NEEDED_DONE logs/chain_needed.log; do sleep 120; done
echo "$(date -u +%T) start chain_tail"
python - <<'PY'
import json
J = [dict(dataset=d, pid="R50", method=m, params="", repeat=1, keep_graph=True)
     for d in ("deep1m", "glove100") for m in ("hnswlib_rebuild", "fgim_rebuild")]
json.dump(J, open("configs/jobs/q6_rebuild_graphs.json", "w"), indent=1)
PY
python -m scripts.queue configs/jobs/q6_rebuild_graphs.json --lanes 0,1 --deadline 2026-12-07T03:30:00Z >> logs/q_fill6.log 2>&1
echo "$(date -u +%T) Q6 rc=$?"
python -m scripts.phase7_all --cpus 0,1,2,3,4,5,6,7 --datasets gist1m,deep1m,glove100,sift1m > logs/phase7_all_tail.log 2>&1
echo "$(date -u +%T) phase7_all rc=$?"
taskset -c 8-15 python -m scripts.phase7_live --dataset sift1m > logs/phase7_live_sift_tail.log 2>&1
echo "$(date -u +%T) phase7_live rc=$?"
echo "$(date -u +%T) CHAIN_TAIL_DONE"
