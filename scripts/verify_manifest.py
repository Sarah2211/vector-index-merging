"""Phase 7 step 1: recompute the sha256 of every graph listed in results/graphs/MANIFEST.md and compare.

  python -m scripts.verify_manifest [--only sift1m/R50,gist1m/S50]

Prints one line per graph (OK / MISMATCH / MISSING) and writes results/graphs/VERIFY.md.
"""
import argparse
from pathlib import Path

from scripts.graph_manifest import ROOT, sha256


def rows(manifest):
    for line in Path(manifest).read_text().splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 10 and c[0].endswith(".csr"):
            yield c[0], c[2], f"{c[3]}/{c[4]}"


def check(manifest, only=None, root=ROOT):
    out = []
    for path, short, key in rows(manifest):
        if only and key not in only:
            continue
        p = root / path
        if not p.exists():
            out.append((path, "MISSING"))
            continue
        out.append((path, "OK" if sha256(p).startswith(short) else "MISMATCH"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    only = set(x for x in a.only.split(",") if x) or None
    res = check(ROOT / "results/graphs/MANIFEST.md", only)
    with open(ROOT / "results/graphs/VERIFY.md", "w") as f:
        f.write("# sha256 check of kept graphs against MANIFEST.md (first 16 hex digits)\n\n| path | status |\n|---|---|\n")
        for p, s in res:
            f.write(f"| {p} | {s} |\n")
            print(s, p)
        bad = sum(s != "OK" for _, s in res)
        f.write(f"\n{len(res)} graphs checked, {bad} not OK.\n")
    print(len(res), "checked,", bad, "not OK")


if __name__ == "__main__":
    main()
