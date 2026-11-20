"""Place downloaded vector files where configs/datasets.yaml expects them.

Archives from different sources use different file names (TEXMEX:
sift/sift_base.fvecs; SSG: names inside glove-100.tar.gz). This finds the
base / query / ground-truth files in an extracted directory by name, checks
their headers and sizes, and moves them to the configured paths.

Usage:
    python scripts/organize_dataset.py <dataset> <extracted_dir> [--dry-run]
    python scripts/organize_dataset.py glove /tmp/glove_extract
"""
import argparse
from pathlib import Path
import shutil
import struct
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]


def vecs_shape(path):
    """(rows, dim) of an fvecs/ivecs file, validating the size."""
    size = path.stat().st_size
    with path.open("rb") as f:
        head = f.read(4)
    if len(head) != 4:
        raise ValueError(f"{path} is empty")
    dim = struct.unpack("<i", head)[0]
    if dim <= 0 or dim > 100000:
        raise ValueError(f"{path}: implausible dimension {dim} (not an fvecs/ivecs file?)")
    row = 4 + 4 * dim
    if size % row:
        raise ValueError(f"{path}: size {size} is not a multiple of the row size {row} (truncated?)")
    return size // row, dim


def classify(files):
    """Pick base/query/groundtruth among *.fvecs / *.ivecs by name."""
    def has(p, *words):
        n = p.name.lower()
        return any(w in n for w in words)

    fvecs = [p for p in files if p.suffix == ".fvecs" and not has(p, "learn", "train_learn")]
    ivecs = [p for p in files if p.suffix == ".ivecs"]
    query = [p for p in fvecs if has(p, "query", "test")]
    base = [p for p in fvecs if has(p, "base")] or [p for p in fvecs if p not in query]
    gt = [p for p in ivecs if has(p, "groundtruth", "gt", "truth", "neighbor")] or ivecs
    found = {}
    for role, cands in (("base", base), ("queries", query), ("groundtruth", gt)):
        if len(cands) == 1:
            found[role] = cands[0]
        elif len(cands) > 1:
            # prefer the largest file for base, otherwise ambiguous
            if role == "base":
                found[role] = max(cands, key=lambda p: p.stat().st_size)
            else:
                raise SystemExit(f"Ambiguous {role} files: {[str(c) for c in cands]}. Move them by hand.")
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dataset")
    ap.add_argument("source_dir")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--copy", action="store_true", help="copy instead of move")
    a = ap.parse_args()

    cfg = yaml.safe_load((ROOT / "configs/datasets.yaml").read_text())["datasets"]
    if a.dataset not in cfg:
        raise SystemExit(f"Unknown dataset {a.dataset}")
    dcfg = cfg[a.dataset]
    files = [p for p in Path(a.source_dir).rglob("*") if p.is_file() and p.suffix in (".fvecs", ".ivecs")]
    if not files:
        raise SystemExit(f"No .fvecs/.ivecs files under {a.source_dir}")
    print("Found:")
    for p in sorted(files):
        n, d = vecs_shape(p)
        print(f"  {p}  ({n:,} x {d})")
    found = classify(files)
    for role in ("base", "queries"):
        if role not in found:
            raise SystemExit(f"Could not identify the {role} file; move it by hand to {dcfg[role]}")

    nb, db = vecs_shape(found["base"])
    nq, dq = vecs_shape(found["queries"])
    if db != dq:
        raise SystemExit(f"base dim {db} != query dim {dq}")
    if dcfg.get("expected_dim") and db != dcfg["expected_dim"]:
        raise SystemExit(f"expected dim {dcfg['expected_dim']}, found {db}")
    if "groundtruth" in found:
        ng, kg = vecs_shape(found["groundtruth"])
        if ng != nq:
            raise SystemExit(f"ground truth has {ng} rows but there are {nq} queries")
        print(f"ground truth: {ng:,} queries x top-{kg}")
    else:
        print("No ground-truth file found; `prepare` will compute exact ground truth.")

    for role, src in found.items():
        if not dcfg.get(role):
            continue
        dst = ROOT / dcfg[role]
        print(f"{'(dry run) ' if a.dry_run else ''}{role:12s} {src} -> {dst}")
        if not a.dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            (shutil.copy2 if a.copy else shutil.move)(str(src), str(dst))
    if not a.dry_run:
        print(f"Done. Next: python -m src.cli check-gt --dataset {a.dataset}   (if a ground-truth file exists)")
        print(f"      then: python -m src.cli prepare --dataset {a.dataset}")


if __name__ == "__main__":
    sys.exit(main())
