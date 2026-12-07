#!/bin/bash
# reruns scripts.phase7_all (skips partitions already checked) every 15 min until chain_needed ends, then once more
cd ~/vector-index-merging && source .venv/bin/activate
i=2
while true; do
  done_flag=0; grep -q CHAIN_NEEDED_DONE logs/chain_needed.log && done_flag=1
  PYTHONPATH=. python -m scripts.phase7_all --datasets gist1m,deep1m,glove100,sift1m > logs/phase7_all_$i.log 2>&1
  i=$((i+1))
  [ $done_flag = 1 ] && break
  sleep 900
done
echo PHASE7_LOOP_DONE >> logs/phase7_all_$((i-1)).log
