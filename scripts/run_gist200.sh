#!/usr/bin/env bash
# GIST RNSM grid at efN=200 (CM reference for GIST selected efN=200), lane 1 after the GIST/DEEP queue.
cd ~/vector-index-merging && source .venv/bin/activate && export PYTHONPATH=.
until grep -q "QUEUE DONE" logs/q_phase2_gist_deep_a.log; do sleep 30; done
python -m scripts.queue configs/jobs/phase2_gist200.json --lanes 1 > logs/q_phase2_gist200.log 2>&1
