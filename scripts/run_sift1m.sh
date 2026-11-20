#!/usr/bin/env bash
# Phase 1 of the study: the complete experiment on SIFT1M only.
#
#   1. build the drivers and run the test suite
#   2. download SIFT1M (skipped if already present)
#   3. confirm the supplied ground truth is exact L2
#   4. prepare: processed copy, A/B/C partitions, measured separation
#   5. pilot run on a slice (first SLICE vectors; separate data_id, never mixed
#      into the full results) to catch problems in minutes, not hours
#   6. full run: every approved method x scenario on all 1,000,000 vectors
#   7. report: results/report/report.md (+ figures, derived CSVs)
#
# Recommended on the 2-socket Chameleon node:
#   VIM_THREADS=40 VIM_COMMAND_PREFIX="numactl --cpunodebind=0 --membind=0" scripts/run_sift1m.sh
#
# Options (environment variables):
#   SLICE=100000   size of the pilot slice; SLICE=0 skips the pilot
#   SKIP_FULL=1    stop after the pilot (inspect it, then rerun without SKIP_FULL)
#   FORCE=1        re-run experiments that already have results
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
SLICE="${SLICE:-100000}"
FORCE_FLAG=""; [[ "${FORCE:-0}" == "1" ]] && FORCE_FLAG="--force"
PY="${PYTHON:-python}"
mkdir -p logs
LOG="$ROOT/logs/sift1m_$(date +%Y%m%d_%H%M%S).log"
exec > >(tee -a "$LOG") 2>&1

step() { echo; echo "==> [$(date -u +%H:%M:%S)] $*"; }

step "1/7 build + tests"
scripts/build_all.sh
$PY -m unittest discover -s tests

step "2/7 dataset files"
if [[ ! -f datasets/raw/sift1m/sift_base.fvecs ]]; then
  scripts/download_datasets.sh sift1m
else
  echo "    datasets/raw/sift1m already present"
fi

step "3/7 ground-truth metric check"
$PY -m src.cli check-gt --dataset sift1m

step "4/7 prepare"
if [[ ! -f datasets/processed/sift1m/dataset.json ]]; then
  $PY -m src.cli prepare --dataset sift1m
fi
$PY -m src.cli validate --dataset sift1m

if [[ "$SLICE" != "0" ]]; then
  step "5/7 pilot on the first $SLICE vectors (data_id sift1m_n$SLICE)"
  if [[ ! -f "datasets/processed/sift1m_n$SLICE/dataset.json" ]]; then
    $PY -m src.cli prepare --dataset sift1m --limit "$SLICE"
  fi
  $PY -m src.cli run-all --dataset sift1m --limit "$SLICE" $FORCE_FLAG
  $PY -m src.cli analyze --data-ids "sift1m_n$SLICE" --out "results/report_pilot_n$SLICE"
  echo "    pilot report: results/report_pilot_n$SLICE/report.md"
else
  step "5/7 pilot skipped (SLICE=0)"
fi

if [[ "${SKIP_FULL:-0}" == "1" ]]; then
  echo; echo "SKIP_FULL=1: stopping after the pilot. Log: $LOG"
  exit 0
fi

step "6/7 full SIFT1M run"
$PY -m src.cli run-all --dataset sift1m $FORCE_FLAG

step "7/7 report"
$PY -m src.cli report
$PY -m src.cli analyze --data-ids sift1m
echo; echo "Done. Report: results/report/report.md   Log: $LOG"
