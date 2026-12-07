#!/usr/bin/env bash
# Build the experiment drivers (vim_fgim, vim_hnswmerger).
#
#   1. copies third_party/pg-fast-merging to build/patched/pg-fast-merging
#   2. applies patches/pg-fast-merging/*.patch to that copy (submodule untouched)
#   3. builds cpp/ with CMake into build/cpp
#
# Usage: scripts/build_all.sh [--no-native] [--jobs N]
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NATIVE=ON
JOBS="$(nproc 2>/dev/null || sysctl -n hw.ncpu 2>/dev/null || echo 4)"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --no-native) NATIVE=OFF; shift ;;
    --jobs) JOBS="$2"; shift 2 ;;
    *) echo "Unknown option $1" >&2; exit 1 ;;
  esac
done

FGIM_SRC="$ROOT/third_party/pg-fast-merging"
HNSWM_SRC="$ROOT/third_party/HNSWMerger/HNSW-Merger"
for f in "$FGIM_SRC/src/fgim.cpp" "$HNSWM_SRC/extension.h"; do
  if [[ ! -f "$f" ]]; then
    echo "Missing $f. Run: git submodule update --init --recursive" >&2
    exit 1
  fi
done

PATCHED="$ROOT/build/patched/pg-fast-merging"
echo "==> Preparing patched FGIM copy in $PATCHED"
rm -rf "$PATCHED"
mkdir -p "$PATCHED"
# Copy sources only (no .git, no previous build directory).
( cd "$FGIM_SRC" && tar --exclude=.git --exclude=build -cf - . ) | ( cd "$PATCHED" && tar -xf - )
for p in "$ROOT"/patches/pg-fast-merging/*.patch; do
  echo "    applying $(basename "$p")"
  patch -s -p1 -d "$PATCHED" < "$p"
done

# One timing copy of hnswlib (HNSW-Merger's headers) for every hnswlib method:
# the global atomic distance counter is replaced by thread-local counters.
HNSWLIB_PATCHED="$ROOT/build/patched/hnswlib"
echo "==> Preparing patched hnswlib copy in $HNSWLIB_PATCHED"
rm -rf "$HNSWLIB_PATCHED"
mkdir -p "$HNSWLIB_PATCHED"
cp "$HNSWM_SRC"/*.h "$HNSWM_SRC"/*.hpp "$HNSWLIB_PATCHED"/ 2>/dev/null || cp "$HNSWM_SRC"/*.h "$HNSWLIB_PATCHED"/
for p in "$ROOT"/patches/hnswlib/*.patch; do
  echo "    applying $(basename "$p")"
  patch -s -p1 -d "$HNSWLIB_PATCHED" < "$p"
done

echo "==> Configuring cpp/ (native=$NATIVE)"
cmake -S "$ROOT/cpp" -B "$ROOT/build/cpp" \
  -DCMAKE_BUILD_TYPE=Release \
  -DFGIM_SOURCE_DIR="$PATCHED" \
  -DHNSWMERGER_DIR="$HNSWLIB_PATCHED" \
  -DHNSWMERGER_ORIG_DIR="$HNSWM_SRC" \
  -DVIM_NATIVE="$NATIVE"

echo "==> Building with $JOBS jobs"
cmake --build "$ROOT/build/cpp" -j "$JOBS"

echo "==> Built:"
ls -l "$ROOT/build/cpp/vim_fgim" "$ROOT/build/cpp/vim_hnswmerger" "$ROOT/build/cpp/vim_hnswmerger_orig" "$ROOT/build/cpp/vim_rnsm"

# Record toolchain info for reproducibility.
{
  echo "date: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "compiler: $(${CXX:-g++} --version | head -n1)"
  echo "cmake: $(cmake --version | head -n1)"
  echo "native: $NATIVE"
  echo "fgim_submodule_commit: $(git -C "$FGIM_SRC" rev-parse HEAD 2>/dev/null || echo unknown)"
  echo "hnswmerger_submodule_commit: $(git -C "$ROOT/third_party/HNSWMerger" rev-parse HEAD 2>/dev/null || echo unknown)"
  echo "patches:"; for p in "$ROOT"/patches/pg-fast-merging/*.patch "$ROOT"/patches/hnswlib/*.patch; do echo "  - $(basename "$p") sha256=$( (sha256sum "$p" 2>/dev/null || shasum -a 256 "$p") | cut -d' ' -f1)"; done
} > "$ROOT/build/BUILD_INFO.txt"
echo "==> Wrote build/BUILD_INFO.txt"
