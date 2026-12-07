#!/usr/bin/env bash
# Kill any vim_rnsm deletion run (command line contains --deleted) older than CAP seconds of wall time.
# The queue then records the job as FAILED (signal 9); reports list it as "did not finish within the cap".
# Rule fixed before any job reached the cap.
CAP=${CAP:-1800}
cd ~/vector-index-merging
while true; do
  ps -eo pid=,etimes=,args= | grep "vim_rnsm" | grep -- "--deleted" | grep -v grep | while read -r pid et args; do
    if [ "$et" -gt "$CAP" ]; then
      out=$(echo "$args" | grep -o -- "--out [^ ]*" | cut -d" " -f2)
      echo "$(date -u +%T) KILL pid $pid after ${et}s (cap ${CAP}s): $out" >> logs/watchdog.log
      kill -9 "$pid"
    fi
  done
  sleep 20
done
