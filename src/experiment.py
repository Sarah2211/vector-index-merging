"""Run one (dataset, scenario, method) experiment end to end.

1. materialise the scenario's shard files (vectors in shard order + original IDs)
2. invoke the method's C++ driver (timings are measured inside the driver)
3. evaluate every method identically: Recall@10 and QPS per ef, recall per
   query group, cross-shard connectivity of the level-0 graph
4. upsert rows into results/processed/measurements.csv and search_curves.csv

Partition-independent methods (full_rebuild, hnswlib_rebuild) are built once
per dataset under results/raw/<data_id>/_shared/<method>/ and evaluated under
each scenario's shard labels.
"""
from pathlib import Path
import json
import os
import platform
import shutil
import socket
import subprocess
import sys
import time

import numpy as np
import yaml

from .adapters.drivers import build_command, resolve_threads, run_command
from .datasets import load_processed, processed_dir
from .evaluation import build_shard_lookup, graph_connectivity, grouped_recall, per_query_recall
from .io_utils import read_fbin, read_graph_csr, read_i64mat, write_fbin, write_i64bin
from .runner import METHODS, method_config, upsert_rows, validate_method_scope

ROOT = Path(__file__).resolve().parents[1]
MEASUREMENTS = ROOT / "results/processed/measurements.csv"
CURVES = ROOT / "results/processed/search_curves.csv"

MEASUREMENT_FIELDS = [
    "dataset", "data_id", "scenario", "method", "role", "metric", "driver_metric",
    "num_vectors", "dim", "num_queries", "shard0_size", "shard1_size",
    "M", "ef_construction", "build_threads", "headline_ef",
    "shard0_build_seconds", "shard1_build_seconds", "merge_seconds",
    "full_rebuild_seconds", "insertion_seconds", "end_to_end_seconds",
    "recall_at_10", "qps",
    "recall_at_10_q_shard0", "recall_at_10_q_shard1", "recall_at_10_q_mixed",
    "num_queries_shard0", "num_queries_shard1", "num_queries_mixed",
    "cross_shard_edge_ratio", "average_cross_shard_degree",
    "shard0_avg_cross_degree", "shard1_avg_cross_degree",
    "shard0_frac_nodes_with_cross_edge", "shard1_frac_nodes_with_cross_edge",
    "average_out_degree", "zero_in_degree_nodes", "zero_out_degree_nodes",
    "reachable_fraction", "unreachable_nodes", "shard0_reachable_fraction", "shard1_reachable_fraction",
    "upper_layer_edges",
    "peak_rss_mib", "distance_calls_merge", "run_dir", "timestamp", "notes",
]
CURVE_FIELDS = [
    "dataset", "data_id", "scenario", "method", "ef", "recall_at_10", "qps",
    "median_search_seconds", "recall_at_10_q_shard0", "recall_at_10_q_shard1", "recall_at_10_q_mixed",
]


def load_yaml(rel):
    return yaml.safe_load((ROOT / rel).read_text())


def partition_dir(did, scenario):
    return ROOT / "datasets/partitions" / did / scenario


def load_partition(did, scenario):
    p = partition_dir(did, scenario)
    if not (p / "partition.json").exists():
        raise FileNotFoundError(f"Partition {did}/{scenario} not prepared. Run the prepare command first.")
    return np.load(p / "shard0.npy"), np.load(p / "shard1.npy"), json.loads((p / "partition.json").read_text())


# ------------------------------------------------------------- environment
def _git(*args, cwd=ROOT):
    try:
        return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True,
                              timeout=20).stdout.strip() or None
    except Exception:
        return None


def environment_info():
    cpu = None
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                cpu = line.split(":", 1)[1].strip()
                break
    except OSError:
        pass
    mem_gib = None
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemTotal"):
                mem_gib = round(int(line.split()[1]) / 1024 / 1024, 1)
    except OSError:
        pass
    build_info = ROOT / "build/BUILD_INFO.txt"
    return {
        "hostname": socket.gethostname(),
        "platform": platform.platform(),
        "cpu_model": cpu,
        "logical_cpus": os.cpu_count(),
        "cpus_available": resolve_threads(0),
        "mem_total_gib": mem_gib,
        "python": sys.version.split()[0],
        "numpy": np.__version__,
        "repo_commit": _git("rev-parse", "HEAD"),
        "repo_dirty": bool(_git("status", "--porcelain")),
        "fgim_commit": _git("rev-parse", "HEAD", cwd=ROOT / "third_party/pg-fast-merging"),
        "hnswmerger_commit": _git("rev-parse", "HEAD", cwd=ROOT / "third_party/HNSWMerger"),
        "build_info": build_info.read_text() if build_info.exists() else None,
        "env_overrides": {k: v for k, v in os.environ.items() if k.startswith(("OMP_", "GOMP_", "KMP_", "VIM_"))},
    }


# ---------------------------------------------------------- shard files
def materialize_shards(did, scenario, log=print):
    """Write shard vectors in shard order plus their original IDs (cached)."""
    out = ROOT / "work" / did / scenario
    files = {
        "base0": out / "shard0.fbin", "base1": out / "shard1.fbin",
        "ids0": out / "ids0.i64bin", "ids1": out / "ids1.i64bin",
        "queries": processed_dir(did) / "queries.fbin",
    }
    s0, s1, meta = load_partition(did, scenario)
    stamp = out / "source.json"
    want = {"partition_seed": meta["seed"], "sizes": meta["shard_sizes"],
            "base_mtime": (processed_dir(did) / "base.fbin").stat().st_mtime}
    if stamp.exists() and json.loads(stamp.read_text()) == want and all(Path(f).exists() for f in files.values()):
        return files
    out.mkdir(parents=True, exist_ok=True)
    base = read_fbin(processed_dir(did) / "base.fbin", mmap=True)
    log(f"[{did}/{scenario}] writing shard files ({len(s0)} + {len(s1)} vectors)")
    write_fbin(files["base0"], _gather(base, s0))
    write_fbin(files["base1"], _gather(base, s1))
    write_i64bin(files["ids0"], s0)
    write_i64bin(files["ids1"], s1)
    stamp.write_text(json.dumps(want))
    return files


def _gather(base, ids, chunk=200_000):
    out = np.empty((len(ids), base.shape[1]), dtype=np.float32)
    for s in range(0, len(ids), chunk):
        out[s:s + chunk] = base[ids[s:s + chunk]]
    return out


# ------------------------------------------------------------- evaluation
def _search_metrics(run_dir, result, gt, k, shard_lookup):
    curves = []
    nq = result["num_queries"]
    for entry in result["search"]:
        ef = entry["ef"]
        ids = read_i64mat(Path(run_dir) / f"search_ef{ef}.i64mat")
        if ids.shape[0] != len(gt):
            raise ValueError(f"{run_dir}: driver returned {ids.shape[0]} result rows, expected {len(gt)}")
        med = float(np.median(entry["elapsed_seconds"]))
        row = {
            "ef": ef,
            "recall_at_10": float(per_query_recall(ids, gt, k).mean()),
            "qps": nq / med if med > 0 else None,
            "median_search_seconds": med,
        }
        if shard_lookup is not None:
            g = grouped_recall(ids, gt, shard_lookup, k)
            row.update({f"recall_at_10_q_{x}": g[f"recall_at_{k}_q_{x}"] for x in ("shard0", "shard1", "mixed")})
            row.update({f"num_queries_{x}": g[f"num_queries_{x}"] for x in ("shard0", "shard1", "mixed")})
        curves.append(row)
    return curves


def _end_to_end(result):
    parts = [result.get(k) for k in ("shard0_build_seconds", "shard1_build_seconds",
                                      "merge_seconds", "insertion_seconds", "full_build_seconds")]
    vals = [p for p in parts if p is not None]
    return float(sum(vals)) if vals else None


def _scenarios_for(method):
    return [s for s, ms in METHODS.items() if method in ms]


def run_experiment(dataset, scenario, method, limit=0, force=False, log=print, _refresh_siblings=True):
    from .datasets import data_id as make_did

    validate_method_scope(scenario, method)
    mcfg = method_config(ROOT / "configs/methods.yaml", method)
    exp = load_yaml("configs/experiment.yaml")
    did = make_did(dataset, limit)
    base, queries, gt, dmeta = load_processed(did, mmap=True)
    k = exp["search"]["k"]
    shared = not mcfg.get("partition_dependent", True)
    run_dir = ROOT / "results/raw" / did / ("_shared" if shared else scenario) / method
    result_path = run_dir / "result.json"

    ran_driver = False
    if force or not result_path.exists():
        ran_driver = True
        if run_dir.exists():
            shutil.rmtree(run_dir)
        run_dir.mkdir(parents=True)
        if shared:
            files = {"base": processed_dir(did) / "base.fbin", "queries": processed_dir(did) / "queries.fbin"}
        else:
            files = materialize_shards(did, scenario, log=log)
        cmd = build_command(mcfg, exp, files, run_dir)
        env = environment_info()
        (run_dir / "run.json").write_text(json.dumps({
            "dataset": dataset, "data_id": did, "scenario": None if shared else scenario,
            "method": method, "command": cmd, "experiment_config": exp, "method_config": mcfg,
            "dataset_meta": dmeta, "environment": env,
            "started_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }, indent=2, default=str))
        log(f"[{did}/{scenario}/{method}] running {mcfg['driver']} --mode {mcfg['mode']}")
        t0 = time.time()
        run_command(cmd, run_dir / "driver.log")
        log(f"[{did}/{scenario}/{method}] driver finished in {time.time() - t0:.1f}s")
        _compute_graph_metrics(run_dir, did, method, shared, scenario, exp, log)
    else:
        log(f"[{did}/{scenario}/{method}] reusing {result_path.relative_to(ROOT)}")
        if not (run_dir / f"connectivity_{scenario}.json").exists():
            _compute_graph_metrics(run_dir, did, method, shared, scenario, exp, log)

    result = json.loads(result_path.read_text())
    s0, s1, pmeta = load_partition(did, scenario)
    lookup = build_shard_lookup(len(base), s0, s1)
    curves = _search_metrics(run_dir, result, gt, k, lookup)
    conn = json.loads((run_dir / f"connectivity_{scenario}.json").read_text())
    head = next((c for c in curves if c["ef"] == exp["search"]["headline_ef"]), curves[-1])

    row = {
        "dataset": dataset, "data_id": did, "scenario": scenario, "method": method,
        "role": mcfg.get("role"), "metric": dmeta["metric"], "driver_metric": dmeta["driver_metric"],
        "num_vectors": dmeta["num_vectors"], "dim": dmeta["dim"], "num_queries": dmeta["num_queries"],
        "shard0_size": len(s0), "shard1_size": len(s1),
        "M": result["M"], "ef_construction": result["ef_construction"],
        "build_threads": result["build_threads"], "headline_ef": head["ef"],
        "shard0_build_seconds": result.get("shard0_build_seconds"),
        "shard1_build_seconds": result.get("shard1_build_seconds"),
        "merge_seconds": result.get("merge_seconds"),
        "full_rebuild_seconds": result.get("full_build_seconds"),
        "insertion_seconds": result.get("insertion_seconds"),
        "end_to_end_seconds": _end_to_end(result),
        "recall_at_10": head["recall_at_10"], "qps": head["qps"],
        "peak_rss_mib": result.get("peak_rss_mib"),
        "distance_calls_merge": result.get("distance_calls_merge"),
        "run_dir": str(run_dir.relative_to(ROOT)),
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "notes": ("shared build reused across scenarios; connectivity uses this scenario's shard labels"
                  if shared else ""),
    }
    for x in ("shard0", "shard1", "mixed"):
        row[f"recall_at_10_q_{x}"] = head.get(f"recall_at_10_q_{x}")
        row[f"num_queries_{x}"] = head.get(f"num_queries_{x}")
    for key in MEASUREMENT_FIELDS:
        if key in conn and key not in ("timestamp",):
            row[key] = conn[key]

    upsert_rows(MEASUREMENTS, [row], ["data_id", "scenario", "method"], MEASUREMENT_FIELDS)
    curve_rows = [{"dataset": dataset, "data_id": did, "scenario": scenario, "method": method, **c} for c in curves]
    upsert_rows(CURVES, curve_rows, ["data_id", "scenario", "method", "ef"], CURVE_FIELDS)
    log(f"[{did}/{scenario}/{method}] Recall@10={row['recall_at_10']:.4f} QPS={row['qps']:.0f} "
        f"(ef={head['ef']}) cross-shard edge ratio={row.get('cross_shard_edge_ratio')}")
    if shared and ran_driver and _refresh_siblings:
        # A new shared build replaces the old one: re-emit the rows of the other
        # scenarios so every row refers to the same build.
        for sid in _scenarios_for(method):
            if sid != scenario and (run_dir / f"connectivity_{sid}.json").exists():
                run_experiment(dataset, sid, method, limit=limit, force=False, log=log, _refresh_siblings=False)
    return row


def _compute_graph_metrics(run_dir, did, method, shared, scenario, exp, log):
    graph_path = run_dir / "graph_level0.csr"
    if not graph_path.exists():
        raise FileNotFoundError(f"{graph_path} missing; rerun with --force to regenerate the graph export")
    graph = read_graph_csr(graph_path)
    targets = [s for s in _scenarios_for(method) if (partition_dir(did, s) / "partition.json").exists()] \
        if shared else [scenario]
    for sid in targets:
        s0, s1, _ = load_partition(did, sid)
        lookup = build_shard_lookup(len(graph["node_ids"]), s0, s1)
        t0 = time.time()
        conn = graph_connectivity(graph, lookup)
        conn["scenario"] = sid
        (run_dir / f"connectivity_{sid}.json").write_text(json.dumps(conn, indent=2))
        log(f"[{did}/{sid}/{method}] connectivity computed in {time.time() - t0:.1f}s")
    if not exp["outputs"].get("keep_graphs", False):
        graph_path.unlink()
