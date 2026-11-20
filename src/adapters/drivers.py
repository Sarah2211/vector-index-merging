"""Adapters: build the command line for each method's C++ driver.

Each driver writes result.json, search_ef<ef>.i64mat and graph_level0.csr in
original row-ID space (see cpp/common/vim_common.h), so adapters only have to
pass the right files and parameters.
"""
from pathlib import Path
import os
import shlex
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BUILD_DIR = ROOT / "build/cpp"


def driver_path(name):
    p = BUILD_DIR / name
    if not p.exists():
        raise FileNotFoundError(f"Driver {p} not found. Build it first: scripts/build_all.sh")
    return p


def resolve_threads(threads):
    if threads and int(threads) > 0:
        return int(threads)
    try:
        return len(os.sched_getaffinity(0))
    except AttributeError:  # pragma: no cover (non-Linux)
        return os.cpu_count() or 1


def build_command(method_cfg, exp_cfg, files, out_dir):
    """files: dict with base / base0 / base1 / ids0 / ids1 / queries paths."""
    mode = method_cfg["mode"]
    s = exp_cfg["search"]
    args = [
        str(driver_path(method_cfg["driver"])),
        "--mode", mode,
        "--out", str(out_dir),
        "--metric", "l2",
        "--queries", str(files["queries"]),
        "--M", str(exp_cfg["hnsw"]["M"]),
        "--efc", str(exp_cfg["hnsw"]["ef_construction"]),
        "--k", str(s["k"]),
        "--efs", ",".join(str(e) for e in s["efs"]),
        "--search-repeats", str(s["repeats"]),
        "--search-warmup", str(s["warmup_queries"]),
        "--threads", str(resolve_threads(os.environ.get("VIM_THREADS") or exp_cfg.get("threads", 0))),
        "--export-graph", "1",
    ]
    if mode in ("merge", "insert"):
        args += ["--base0", str(files["base0"]), "--ids0", str(files["ids0"]),
                 "--base1", str(files["base1"]), "--ids1", str(files["ids1"])]
    else:
        args += ["--base", str(files["base"])]
    if method_cfg["driver"] == "vim_fgim" and mode == "merge":
        args += ["--fgim-sample-rate", str(exp_cfg["fgim"]["sample_rate"])]
    if method_cfg["driver"] == "vim_hnswmerger":
        hm = exp_cfg["hnsw_merger"]
        args += ["--seed", str(hm["seed"])]
        if mode == "merge":
            args += ["--lambda", str(hm["lambda"]), "--alpha", str(hm["alpha"])]
    # Environment overrides (recorded in run.json): VIM_THREADS, VIM_COMMAND_PREFIX.
    prefix = shlex.split(os.environ.get("VIM_COMMAND_PREFIX") or exp_cfg.get("command_prefix") or "")
    return prefix + args


def run_command(cmd, log_path):
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("w") as log:
        log.write("$ " + " ".join(shlex.quote(c) for c in cmd) + "\n\n")
        log.flush()
        proc = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, text=True)
    if proc.returncode != 0:
        tail = log_path.read_text()[-3000:]
        raise RuntimeError(f"Driver failed with exit code {proc.returncode}. Log: {log_path}\n{tail}")
