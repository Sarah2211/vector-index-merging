#!/usr/bin/env bash
# Full study on the experiment host: build, prepare, run every approved
# method/scenario on the datasets in $DATASETS (default: sift1m), then build
# the report. For the SIFT1M phase, scripts/run_sift1m.sh adds a pilot run.
#
# Recommended on the 2-socket Chameleon node (keeps threads and memory on one
# socket, so timings are not affected by cross-socket memory traffic):
#   VIM_THREADS=40 VIM_COMMAND_PREFIX="numactl --cpunodebind=0 --membind=0" scripts/run_full_experiment.sh
# VIM_THREADS / VIM_COMMAND_PREFIX override `threads` / `command_prefix` in
# configs/experiment.yaml and are recorded in every run.json.
# If `check-gt --dataset glove` reported L2 ground truth, also pass
#   PREPARE_ARGS_glove="--recompute-gt"
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
# Phase 1 runs SIFT1M only. Add GloVe later with: DATASETS="sift1m glove"
DATASETS=${DATASETS:-"sift1m"}
LOG="$ROOT/logs/full_run_$(date +%Y%m%d_%H%M%S).log"
mkdir -p "$ROOT/logs"
exec > >(tee -a "$LOG") 2>&1

echo "==> $(date -u) full experiment on: $DATASETS"
scripts/build_all.sh
python -m unittest discover -s tests

for ds in $DATASETS; do
  if [[ ! -f "datasets/processed/$ds/dataset.json" ]]; then
    # Per-dataset extra prepare flags, e.g. PREPARE_ARGS_glove="--recompute-gt"
    extra_var="PREPARE_ARGS_${ds//-/_}"
    python -m src.cli prepare --dataset "$ds" ${!extra_var:-}
  fi
  python -m src.cli validate --dataset "$ds"
  python -m src.cli run-all --dataset "$ds"
done

python -m src.cli report
python -m src.cli analyze
echo "==> $(date -u) done. Report: results/report/report.md  Log: $LOG"
