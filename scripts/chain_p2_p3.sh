#!/usr/bin/env bash
# Wait for the three Phase 2 queues, then: Phase 2 selection, unit tests, Phase 3 jobs on both lanes.
set -u
cd ~/vector-index-merging
source .venv/bin/activate 2>/dev/null || true
export PYTHONPATH=.
for f in logs/q_phase2_sift_a.log logs/q_phase2_gist_deep_a.log logs/q_phase2_glove_a.log logs/q_phase2_gist200.log; do
  until [ -f "$f" ] && grep -q "QUEUE DONE" "$f"; do sleep 60; done
done
echo "$(date -u +%T) phase2 queues done"
python -m scripts.phase2_select --datasets sift1m,deep1m,gist1m,glove100 > logs/phase2_select.log 2>&1
echo "$(date -u +%T) phase2_select rc=$?"
python -m unittest tests.test_phase7 > logs/test_phase7.log 2>&1
echo "$(date -u +%T) test_phase7 rc=$?"
python -m scripts.make_jobs phase3 --datasets sift1m,gist1m --out configs/jobs/phase3.json
python -m scripts.queue configs/jobs/phase3.json --lanes 0,1 > logs/q_phase3.log 2>&1
echo "$(date -u +%T) phase3 queue rc=$?"
echo CHAIN_P3_DONE
