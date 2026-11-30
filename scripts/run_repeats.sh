#!/usr/bin/env bash
# Repeat the full SIFT1M study to measure run-to-run variation.
#
# Each repeat runs every approved method x scenario again (--force) and keeps
# a copy of its measurements in results/repeats/run<i>/. The existing results
# in results/processed/ are kept as run1 if results/repeats/run1 does not exist.
# Then scripts/aggregate_repeats.py writes mean +- std tables.
#
# Usage (node, venv active, after run_sift1m.sh):
#   REPEATS=2 VIM_THREADS=40 scripts/run_repeats.sh
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
N="${REPEATS:-2}"
DATASET="${DATASET:-sift1m}"
PY="${PYTHON:-python}"
mkdir -p results/repeats logs

host_info() { echo "host=$(hostname) cpu=$(lscpu | sed -n 's/^Model name:[[:space:]]*//p' | head -1) date=$(date -u +%FT%TZ) commit=$(git rev-parse --short HEAD 2>/dev/null)"; }

if [[ ! -d results/repeats/run1 && -f results/processed/measurements.csv ]]; then
  mkdir -p results/repeats/run1
  cp results/processed/measurements.csv results/processed/search_curves.csv results/repeats/run1/
  echo "host=unknown (results that existed before run_repeats.sh)" > results/repeats/run1/HOST.txt
  echo "==> kept existing results as results/repeats/run1"
fi

start=$(ls -d results/repeats/run* 2>/dev/null | sed 's/.*run//' | sort -n | tail -1)
start=$(( ${start:-0} + 1 ))
for (( i=start; i<start+N; i++ )); do
  echo "==> [$(date -u +%H:%M:%S)] repeat run$i"
  $PY -m src.cli run-all --dataset "$DATASET" --force 2>&1 | tee "logs/repeat_run$i.log"
  mkdir -p "results/repeats/run$i"
  cp results/processed/measurements.csv results/processed/search_curves.csv "results/repeats/run$i/"
  host_info > "results/repeats/run$i/HOST.txt"
done
$PY scripts/aggregate_repeats.py --data-id "$DATASET"
