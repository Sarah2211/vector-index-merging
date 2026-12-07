#!/usr/bin/env bash
# Phase 1 data preparation, pinned to NUMA node 1 so node 0 stays free for timed runs.
cd "$(dirname "$0")/.." && source .venv/bin/activate
export OMP_NUM_THREADS=48
P="numactl --cpunodebind=1 --membind=1"
for d in ${DATASETS:-sift1m gist1m deep1m glove100}; do
  [ -f datasets/processed/$d/gt.npy ] || $P python -m src.plan2 prepare --dataset $d || echo "FAILED prepare $d"
  $P python -m src.plan2 partitions --dataset $d || echo "FAILED partitions $d"
done
echo DATA_QUEUE_DONE
