#!/usr/bin/env bash
# Downloads SIFT1M, GIST1M, GloVe-100 and DEEP into $DATA.
# Works on macOS (curl) and Linux (curl or wget). Re-running resumes partial downloads.
# Skip a dataset with SKIP="deep gist" ./download_data.sh
set -euo pipefail
DATA="${DATA:-datasets/raw}"
SKIP="${SKIP:-}"
mkdir -p "$DATA/sift1m" "$DATA/gist1m" "$DATA/glove100" "$DATA/deep"

fetch () {  # url out
  if command -v curl >/dev/null 2>&1; then curl -L --fail -C - -o "$2" "$1"
  else wget -c -O "$2" "$1"; fi
}
skip () { case " $SKIP " in *" $1 "*) echo "skip $1"; return 0;; esac; return 1; }

# SIFT1M (TEXMEX, about 160 MB)
if ! skip sift && [ ! -f "$DATA/sift1m/sift_base.fvecs" ]; then
  fetch ftp://ftp.irisa.fr/local/texmex/corpus/sift.tar.gz "$DATA/sift1m/sift.tar.gz"
  tar -xzf "$DATA/sift1m/sift.tar.gz" -C "$DATA/sift1m" --strip-components=1
fi
# GIST1M (TEXMEX, about 2.6 GB)
if ! skip gist && [ ! -f "$DATA/gist1m/gist_base.fvecs" ]; then
  fetch ftp://ftp.irisa.fr/local/texmex/corpus/gist.tar.gz "$DATA/gist1m/gist.tar.gz"
  tar -xzf "$DATA/gist1m/gist.tar.gz" -C "$DATA/gist1m" --strip-components=1
fi
# GloVe-100 angular (ann-benchmarks, about 0.5 GB)
if ! skip glove && [ ! -f "$DATA/glove100/glove-100-angular.hdf5" ]; then
  fetch http://ann-benchmarks.com/glove-100-angular.hdf5 "$DATA/glove100/glove-100-angular.hdf5"
fi
# DEEP (ann-benchmarks deep-image-96-angular, about 3.6 GB; only the first 1M rows are used)
if ! skip deep && [ ! -f "$DATA/deep/deep-image-96-angular.hdf5" ]; then
  fetch http://ann-benchmarks.com/deep-image-96-angular.hdf5 "$DATA/deep/deep-image-96-angular.hdf5"
fi
ls -lh "$DATA"/*/
