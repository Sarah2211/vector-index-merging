#!/usr/bin/env bash
# Download the study datasets into datasets/raw/ in the layout that
# configs/datasets.yaml expects. Run on the experiment host (Chameleon).
#
#   sift1m      TEXMEX ANN_SIFT1M  ftp://ftp.irisa.fr/local/texmex/corpus/sift.tar.gz (161 MB)
#               fvecs/ivecs, 1,000,000 x 128 base, 10,000 queries, exact L2 top-100 ground truth
#   glove       SSG GloVe-100      http://downloads.zjulearning.org.cn/data/glove-100.tar.gz (424 MB)
#               1,183,514 x 100 base, 10,000 queries (the copy FGIM's README points to)
#   glove-annb  alternative GloVe source: ann-benchmarks glove-100-angular.hdf5
#               (same vectors, exact *angular* ground truth); needs h5py
#
# Usage: scripts/download_datasets.sh [sift1m] [glove | glove-annb]   (default: sift1m)
#
# If the host cannot reach a server, download the archive elsewhere and copy
# it to datasets/raw/_downloads/ (same file name); the script then skips the
# download and continues from the local archive.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DL="$ROOT/datasets/raw/_downloads"
mkdir -p "$DL"
TARGETS=("$@"); [[ ${#TARGETS[@]} -eq 0 ]] && TARGETS=(sift1m)
PY="${PYTHON:-python3}"

fetch() {  # fetch <url> <file>
  local url="$1" out="$DL/$2"
  if [[ -s "$out" ]]; then
    echo "    using existing $out"
    return
  fi
  echo "    downloading $url"
  if command -v wget >/dev/null; then
    wget --tries=3 --progress=dot:giga -O "$out.part" "$url"
  else
    curl -fL --retry 3 -o "$out.part" "$url"
  fi
  mv "$out.part" "$out"
}

extract_and_organize() {  # extract_and_organize <archive> <dataset>
  local tmp
  tmp="$(mktemp -d "$DL/extract_XXXX")"
  tar -xzf "$DL/$1" -C "$tmp"
  "$PY" "$ROOT/scripts/organize_dataset.py" "$2" "$tmp"
  rm -rf "$tmp"
}

for t in "${TARGETS[@]}"; do
  echo "==> $t"
  case "$t" in
    sift1m)
      if [[ ! -f "$ROOT/datasets/raw/sift1m/sift_base.fvecs" ]]; then
        fetch ftp://ftp.irisa.fr/local/texmex/corpus/sift.tar.gz sift.tar.gz
        extract_and_organize sift.tar.gz sift1m
      fi
      ( cd "$ROOT/datasets/raw/sift1m" && sha256sum ./*.fvecs ./*.ivecs > SHA256SUMS )
      ;;
    glove)
      if [[ ! -f "$ROOT/datasets/raw/glove/glove_base_100d.fvecs" ]]; then
        fetch http://downloads.zjulearning.org.cn/data/glove-100.tar.gz glove-100.tar.gz
        extract_and_organize glove-100.tar.gz glove
      fi
      ( cd "$ROOT/datasets/raw/glove" && sha256sum ./*vecs > SHA256SUMS )
      ;;
    glove-annb)
      if [[ ! -f "$ROOT/datasets/raw/glove/glove_base_100d.fvecs" ]]; then
        fetch http://ann-benchmarks.com/glove-100-angular.hdf5 glove-100-angular.hdf5
        mkdir -p "$ROOT/datasets/raw/glove"
        "$PY" "$ROOT/scripts/convert_hdf5.py" "$DL/glove-100-angular.hdf5" "$ROOT/datasets/raw/glove" \
          --base glove_base_100d.fvecs --query glove_query_100d.fvecs --gt glove_groundtruth.ivecs
      fi
      ( cd "$ROOT/datasets/raw/glove" && sha256sum ./*vecs > SHA256SUMS )
      ;;
    *) echo "Unknown dataset $t (use sift1m, glove or glove-annb)" >&2; exit 1 ;;
  esac
done
echo "==> Done. Archives stay in datasets/raw/_downloads/ (delete them to save space)."
echo "    Next: python -m src.cli check-gt --dataset <name>, then python -m src.cli prepare --dataset <name>"
