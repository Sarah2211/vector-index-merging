"""Write results/graphs/MANIFEST.md: every exported merged graph (graph_level0.csr) kept under results/raw.

  python -m scripts.graph_manifest

Graph files stay in their run folders (no copy, to save disk); the manifest lists path, size, sha256, dataset,
partition, method, run tag, M, efConstruction and entry point (from result.json / run.json). Large files are not
committed: copy them with scp (list in results/graphs/MANIFEST.md).
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def main():
    rows = []
    for g in sorted((ROOT / "results/raw").glob("*/*/*/*/graph_level0.csr")):
        rd = g.parent
        ds, pid, meth, tag = rd.relative_to(ROOT / "results/raw").parts
        if pid == "D6":  # repeated-merge rounds write and remove their graphs while running; listed by the D6 analysis
            continue
        info = {}
        for name in ("result.json", "run.json"):
            if (rd / name).exists():
                try:
                    info.update(json.load(open(rd / name)))
                except Exception:
                    pass
        lay = rd / "graph_level0.csr.layers"
        try:
            size = g.stat().st_size + (lay.stat().st_size if lay.exists() else 0)
            digest = sha256(g)
        except FileNotFoundError:  # removed while scanning
            continue
        rows.append((str(g.relative_to(ROOT)), size, digest, ds, pid, meth, tag, info.get("M", ""),
                     info.get("ef_construction", ""), info.get("entry_point_original_id", info.get("entry_point", ""))))
    out = ROOT / "results/graphs"
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "MANIFEST.md", "w") as f:
        f.write("# Exported merged graphs (MEASURED files on the node)\n\n")
        f.write("Format: CSR of level-0 lists (cpp/common/vim_common.h), upper layers in the .layers file next to it.\n")
        f.write("Size = csr + layers bytes. sha256 of the .csr file. Not committed (copy with scp).\n\n")
        f.write("| path | MiB | sha256 | dataset | partition | method | run tag | M | efC | entry point |\n")
        f.write("|---|---|---|---|---|---|---|---|---|---|\n")
        for r in rows:
            f.write(f"| {r[0]} | {r[1] / 2**20:.1f} | {r[2][:16]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | {r[8]} | {r[9]} |\n")
        f.write(f"\n{len(rows)} graphs, {sum(r[1] for r in rows) / 2**30:.2f} GiB in all.\n")
    print(len(rows), "graphs")


if __name__ == "__main__":
    main()
