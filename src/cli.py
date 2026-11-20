from pathlib import Path
import argparse
import json
import yaml
import numpy as np
from .io_utils import load_matrix
from .partitions import SCENARIOS, make_partition, save_partition
from .groundtruth import exact_topk
from .evaluation import recall_at_k, build_shard_lookup, connectivity_metrics
from .runner import METHODS, validate_method_scope, require_adapter_configuration

ROOT = Path(__file__).resolve().parents[1]

def load_dataset_config(name):
    cfg = yaml.safe_load((ROOT / "configs/datasets.yaml").read_text())["datasets"]
    if name not in cfg:
        raise ValueError(f"Unknown dataset {name}. Available: {', '.join(cfg)}")
    return cfg[name]

def cmd_prepare(args):
    cfg = load_dataset_config(args.dataset)
    base_path = ROOT / cfg["base"]
    base = load_matrix(base_path)
    if args.limit:
        base = base[:args.limit]
    if cfg.get("expected_dim") and base.shape[1] != cfg["expected_dim"]:
        raise ValueError(f"{args.dataset}: expected dim {cfg['expected_dim']}, got {base.shape[1]}")
    for sid in ("A", "B", "C"):
        s0, s1, meta = make_partition(base, sid)
        if args.limit:
            meta["smoke_test_limit"] = args.limit
        out = ROOT / "datasets/partitions" / args.dataset / sid
        save_partition(out, s0, s1, meta)
        print(f"{args.dataset} scenario {sid}: {len(s0)} / {len(s1)} -> {out}")

def cmd_groundtruth(args):
    cfg = load_dataset_config(args.dataset)
    base = load_matrix(ROOT / cfg["base"])
    queries = load_matrix(ROOT / cfg["queries"])
    gt = exact_topk(base, queries, k=args.k, metric=cfg["metric"], block_size=args.block_size)
    out = ROOT / "datasets/processed" / args.dataset / f"groundtruth_top{args.k}.npy"
    out.parent.mkdir(parents=True, exist_ok=True)
    np.save(out, gt)
    print(f"Saved exact ground truth: {out} shape={gt.shape}")

def cmd_validate(args):
    cfg = load_dataset_config(args.dataset)
    base = load_matrix(ROOT / cfg["base"])
    queries = load_matrix(ROOT / cfg["queries"])
    print(f"base shape={base.shape}, dtype={base.dtype}")
    print(f"queries shape={queries.shape}, dtype={queries.dtype}")
    print(f"metric={cfg['metric']}")
    if cfg.get("expected_dim") and base.shape[1] != cfg["expected_dim"]:
        raise ValueError("Base dimension mismatch")
    if base.shape[1] != queries.shape[1]:
        raise ValueError("Base/query dimensions differ")
    if cfg.get("groundtruth") and (ROOT / cfg["groundtruth"]).exists():
        gt = load_matrix(ROOT / cfg["groundtruth"])
        print(f"groundtruth shape={gt.shape}")
        if len(gt) != len(queries):
            raise ValueError("Ground-truth query count does not match query matrix")
    else:
        print("Ground truth file not found; generate exact ground truth with the groundtruth command.")
    for sid in ("A", "B", "C"):
        p = ROOT / "datasets/partitions" / args.dataset / sid
        if not (p / "partition.json").exists():
            print(f"partition {sid}: not prepared")
            continue
        m = json.loads((p / "partition.json").read_text())
        print(f"partition {sid}: sizes={m['shard_sizes']} ratio={m['ratio_actual']} seed={m['seed']}")

def cmd_run(args):
    validate_method_scope(args.scenario, args.method)
    require_adapter_configuration(ROOT / "configs/methods.yaml", args.method)

def cmd_report(args):
    import pandas as pd
    df = pd.read_csv(ROOT / args.input)
    with pd.option_context("display.max_columns", None, "display.width", 180):
        print(df.to_string(index=False))

def main():
    p = argparse.ArgumentParser(prog="vector-index-merging")
    sub = p.add_subparsers(dest="command", required=True)

    prep = sub.add_parser("prepare", help="Create deterministic A/B/C shard partitions")
    prep.add_argument("--dataset", required=True, choices=["sift1m", "glove"])
    prep.add_argument("--limit", type=int, default=0, help="Optional smoke-test row limit")
    prep.set_defaults(func=cmd_prepare)

    gt = sub.add_parser("groundtruth", help="Generate exact top-k ground truth")
    gt.add_argument("--dataset", required=True, choices=["sift1m", "glove"])
    gt.add_argument("--k", type=int, default=100)
    gt.add_argument("--block-size", type=int, default=20000)
    gt.set_defaults(func=cmd_groundtruth)

    val = sub.add_parser("validate", help="Validate dataset files and prepared partitions")
    val.add_argument("--dataset", required=True, choices=["sift1m", "glove"])
    val.set_defaults(func=cmd_validate)

    run = sub.add_parser("run", help="Run a configured algorithm adapter (currently fail-fast)")
    run.add_argument("--dataset", required=True, choices=["sift1m", "glove"])
    run.add_argument("--scenario", required=True, choices=["A", "B", "C"])
    run.add_argument("--method", required=True, choices=["fgim", "hnsw_merger", "full_rebuild", "incremental_insertion"])
    run.set_defaults(func=cmd_run)

    report = sub.add_parser("report", help="Print the processed measurement CSV")
    report.add_argument("--input", default="results/processed/measurements.csv")
    report.set_defaults(func=cmd_report)

    args = p.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
