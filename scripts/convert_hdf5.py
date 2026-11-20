"""Convert an ann-benchmarks HDF5 file (train/test/neighbors) to fvecs/ivecs."""
import argparse
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.io_utils import write_fvecs, write_ivecs  # noqa: E402


def main():
    p = argparse.ArgumentParser()
    p.add_argument("hdf5")
    p.add_argument("out_dir")
    p.add_argument("--base", required=True)
    p.add_argument("--query", required=True)
    p.add_argument("--gt", required=True)
    a = p.parse_args()
    try:
        import h5py
    except ImportError:
        raise SystemExit("h5py is required: pip install h5py")
    out = Path(a.out_dir)
    with h5py.File(a.hdf5, "r") as f:
        print("distance:", f.attrs.get("distance"))
        train = np.asarray(f["train"], dtype=np.float32)
        test = np.asarray(f["test"], dtype=np.float32)
        nbrs = np.asarray(f["neighbors"], dtype=np.int32)
    print(f"base {train.shape}, queries {test.shape}, neighbors {nbrs.shape}")
    write_fvecs(out / a.base, train)
    write_fvecs(out / a.query, test)
    write_ivecs(out / a.gt, nbrs)


if __name__ == "__main__":
    main()
