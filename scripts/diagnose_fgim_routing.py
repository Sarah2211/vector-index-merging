"""Diagnose the FGIM recall loss on equal-sized separated shards (scenario A).

Three experiments per scenario, each on the real FGIM code via vim_fgim:

1. ROUTING TEST: every merged graph is searched twice, (a) the normal way,
   descending the upper layers from the entry point, and (b) on level 0 only,
   starting from L random nodes (no upper layers). If (b) recovers the lost
   recall, the base graph is fine and the loss comes from routing through the
   upper layers that FGIM rebuilds during the merge.
2. ORDER TEST: FGIM is run with the shards in normal order [shard0, shard1]
   and swapped [shard1, shard0]. If the loss moves to the other shard's
   queries, it is caused by merge order, not by the data in shard 1.
3. ENTRY POINT: reports which shard the global entry point lies in.

A full rebuild (same HNSW library) is searched both ways as a control.

Usage (on the node, venv active, after run_sift1m.sh):
    python scripts/diagnose_fgim_routing.py --dataset sift1m --scenarios A,C
Output: printed tables + results/diagnostics/fgim_routing_<data_id>.md
"""
import argparse
import json
from pathlib import Path
import shlex
import subprocess
import sys
import time

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.adapters.drivers import driver_path, resolve_threads  # noqa: E402
from src.datasets import data_id as make_did, load_processed, processed_dir  # noqa: E402
from src.evaluation import build_shard_lookup, per_query_recall, query_home_groups  # noqa: E402
from src.experiment import load_partition, materialize_shards  # noqa: E402
from src.io_utils import read_i64mat  # noqa: E402

import os  # noqa: E402


def run_driver(args, log_path):
    exp = yaml.safe_load((ROOT / "configs/experiment.yaml").read_text())
    prefix = shlex.split(os.environ.get("VIM_COMMAND_PREFIX") or exp.get("command_prefix") or "")
    cmd = prefix + [str(driver_path("vim_fgim"))] + [str(a) for a in args]
    with open(log_path, "w") as log:
        log.write("$ " + " ".join(cmd) + "\n")
        log.flush()
        p = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT)
    if p.returncode:
        raise SystemExit(f"vim_fgim failed, see {log_path}")


def evaluate(out_dir, gt, lookup, efs, k=10):
    groups, _ = query_home_groups(gt, lookup, k)
    rows = {}
    for mode, prefix in (("hierarchical", "search_ef"), ("random_entry", "search_random_ef")):
        for ef in efs:
            ids = read_i64mat(out_dir / f"{prefix}{ef}.i64mat")
            r = per_query_recall(ids, gt, k)
            row = {"all": float(r.mean())}
            for g in ("shard0", "shard1", "mixed"):
                m = groups == g
                row[g] = float(r[m].mean()) if m.any() else None
            rows[(mode, ef)] = row
    return rows


def fmt(v):
    return "n/a" if v is None else f"{v:.4f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="sift1m")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--scenarios", default="A,C")
    ap.add_argument("--efs", default="100,400")
    a = ap.parse_args()

    exp = yaml.safe_load((ROOT / "configs/experiment.yaml").read_text())
    did = make_did(a.dataset, a.limit)
    base, queries, gt, _ = load_processed(did, mmap=True)
    efs = [int(e) for e in a.efs.split(",")]
    threads = resolve_threads(os.environ.get("VIM_THREADS") or exp.get("threads", 0))
    common = ["--metric", "l2", "--queries", processed_dir(did) / "queries.fbin",
              "--M", exp["hnsw"]["M"], "--efc", exp["hnsw"]["ef_construction"], "--k", 10,
              "--efs", a.efs, "--search-repeats", 1, "--search-warmup", 0, "--threads", threads,
              "--export-graph", 0, "--search-entry", "both"]
    out_root = ROOT / "results/diagnostics" / did
    out_root.mkdir(parents=True, exist_ok=True)

    # Control: full rebuild, searched both ways (partition independent, built once).
    reb_dir = out_root / "full_rebuild"
    if not (reb_dir / "result.json").exists():
        reb_dir.mkdir(parents=True, exist_ok=True)
        print(f"[{did}] control: full rebuild ...", flush=True)
        t0 = time.time()
        run_driver(["--mode", "rebuild", "--base", processed_dir(did) / "base.fbin", "--out", reb_dir] + common,
                   reb_dir / "driver.log")
        print(f"    done in {time.time() - t0:.0f}s", flush=True)

    report = [f"# FGIM routing diagnostics: {did}", "",
              f"Recall@10 by query group. `hierarchical` = normal search through the upper layers; "
              f"`random_entry` = level-0 search from L random start nodes (no upper layers). "
              f"Shards in merge order are listed as first + second. efs = {a.efs}.", ""]

    for sid in a.scenarios.split(","):
        s0, s1, _ = load_partition(did, sid)
        lookup = build_shard_lookup(len(base), s0, s1)
        files = materialize_shards(did, sid)
        variants = {
            "fgim_normal_order": (files["base0"], files["ids0"], files["base1"], files["ids1"]),
            "fgim_swapped_order": (files["base1"], files["ids1"], files["base0"], files["ids0"]),
        }
        results = {}
        for name, (b0, i0, b1, i1) in variants.items():
            out = out_root / sid / name
            out.mkdir(parents=True, exist_ok=True)
            print(f"[{did}/{sid}] {name} ...", flush=True)
            t0 = time.time()
            run_driver(["--mode", "merge", "--base0", b0, "--ids0", i0, "--base1", b1, "--ids1", i1,
                        "--out", out] + common, out / "driver.log")
            print(f"    done in {time.time() - t0:.0f}s", flush=True)
            results[name] = out
        results["full_rebuild (control)"] = reb_dir

        nq = {g: int((query_home_groups(gt, lookup, 10)[0] == g).sum()) for g in ("shard0", "shard1", "mixed")}
        lines = [f"## Scenario {sid}", "",
                 f"Queries homed in shard 0: {nq['shard0']}, shard 1: {nq['shard1']}, mixed: {nq['mixed']}.", "",
                 "| run | entry point in | search | ef | all | shard-0 queries | shard-1 queries | mixed |",
                 "|---|---|---|---|---|---|---|---|"]
        for name, out in results.items():
            res = json.loads((out / "result.json").read_text())
            entry = res["entry_point_original_id"]
            entry_shard = f"shard{int(lookup[entry])}"
            rows = evaluate(out, gt, lookup, efs)
            for (mode, ef), row in rows.items():
                lines.append(f"| {name} | {entry_shard} | {mode} | {ef} | {fmt(row['all'])} | "
                             f"{fmt(row['shard0'])} | {fmt(row['shard1'])} | {fmt(row['mixed'])} |")
        lines.append("")
        print("\n".join(lines), flush=True)
        report += lines

    report += ["## How to read this", "",
               "- `random_entry` much better than `hierarchical` for FGIM, while similar for the rebuild: "
               "the merged base graph is fine and the loss comes from upper-layer routing.",
               "- Both search modes equally low: the base graph itself is missing the needed edges.",
               "- Loss moves to shard-0 queries in the swapped run: merge order causes it, not the data.",
               "- Loss stays on the same data in both orders: it is a property of that half of the data.",
               ""]
    path = ROOT / "results/diagnostics" / f"fgim_routing_{did}.md"
    path.write_text("\n".join(report))
    print(f"\nWritten: {path}")


if __name__ == "__main__":
    main()
