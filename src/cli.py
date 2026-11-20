"""Command-line entry point: python -m src.cli <command> ...

Typical workflow (see README):
    scripts/build_all.sh
    python -m src.cli prepare  --dataset sift1m
    python -m src.cli run-all  --dataset sift1m
    python -m src.cli analyze
"""
from pathlib import Path
import argparse
import json
import time

import numpy as np
import yaml

from .datasets import data_id, load_dataset_config, load_processed, make_synthetic, prepare_dataset, processed_dir
from .groundtruth import exact_topk
from .partitions import SCENARIOS, make_partition, save_partition, separation_diagnostics
from .runner import ALL_METHODS, METHODS

SHARED_METHODS = {"full_rebuild", "hnswlib_rebuild"}

ROOT = Path(__file__).resolve().parents[1]
DATASETS = list(yaml.safe_load((ROOT / "configs/datasets.yaml").read_text())["datasets"])


def _exp_cfg():
    return yaml.safe_load((ROOT / "configs/experiment.yaml").read_text())


def cmd_make_synthetic(args):
    out = make_synthetic(args.name, n=args.n, dim=args.dim, num_queries=args.queries,
                         metric=load_dataset_config(args.name)["metric"], seed=args.seed)
    print(f"Wrote synthetic smoke-test data to {out}")


def cmd_prepare(args):
    exp = _exp_cfg()
    did, meta = prepare_dataset(args.dataset, limit=args.limit, gt_k=exp["groundtruth"]["k"],
                                check_queries=exp["groundtruth"]["check_queries"],
                                recompute_gt=args.recompute_gt)
    base, queries, gt, _ = load_processed(did, mmap=True)
    for sid in args.scenarios.split(","):
        t0 = time.time()
        s0, s1, pmeta = make_partition(base, sid)
        pmeta["data_id"] = did
        if args.limit:
            pmeta["smoke_test_limit"] = args.limit
        if not args.skip_separation:
            print(f"[{did}] measuring separation for scenario {sid}")
            sep = exp["separation"]
            pmeta["separation"] = separation_diagnostics(
                base, s0, s1, groundtruth=gt, sample_per_shard=sep["sample_per_shard"], k=sep["k"],
                seed=pmeta["seed"], log=print)
        out = ROOT / "datasets/partitions" / did / sid
        save_partition(out, s0, s1, pmeta)
        print(f"[{did}] scenario {sid}: {len(s0)} / {len(s1)} -> {out.relative_to(ROOT)} "
              f"({time.time() - t0:.1f}s)")


def cmd_groundtruth(args):
    did = data_id(args.dataset, args.limit)
    base, queries, _, meta = load_processed(did, mmap=True)
    gt = exact_topk(base, queries, k=args.k, metric="l2", block_size=args.block_size)
    out = processed_dir(did) / "groundtruth.npy"
    np.save(out, gt)
    meta["groundtruth_source"] = "computed_exact_l2_on_processed_vectors"
    meta["groundtruth_k"] = args.k
    (processed_dir(did) / "dataset.json").write_text(json.dumps(meta, indent=2))
    print(f"Saved exact ground truth: {out} shape={gt.shape}")


def cmd_check_gt(args):
    """Report which metric a supplied ground-truth file corresponds to (writes nothing)."""
    from .datasets import check_groundtruth_metric
    from .io_utils import load_matrix
    cfg = load_dataset_config(args.dataset)
    if not cfg.get("groundtruth"):
        raise SystemExit(f"{args.dataset} has no ground-truth file configured")
    base = load_matrix(ROOT / cfg["base"])
    queries = load_matrix(ROOT / cfg["queries"])
    gt = load_matrix(ROOT / cfg["groundtruth"]).astype(np.int64)
    print(f"base {base.shape}, queries {queries.shape}, ground truth {gt.shape}")
    if len(gt) != len(queries) or gt.max() >= len(base):
        raise SystemExit("Ground truth does not fit these base/query files (row count or ID range)")
    r = check_groundtruth_metric(base, queries, gt, args.queries)
    print(f"top-10 agreement on {r['checked_queries']} queries: l2={r['l2']:.4f}  cosine={r['cosine']:.4f}")
    print(f"configured metric for {args.dataset}: {cfg['metric']}")
    best = max(("l2", "cosine"), key=lambda m: r[m])
    if r[best] >= 0.98:
        print(f"-> the file is exact {best} ground truth.")
    else:
        print("-> the file matches neither metric well; use prepare --recompute-gt.")


def cmd_validate(args):
    did = data_id(args.dataset, args.limit)
    base, queries, gt, meta = load_processed(did, mmap=True)
    print(f"[{did}] base={base.shape} queries={queries.shape} groundtruth={gt.shape}")
    print(f"  metric={meta['metric']} (drivers use {meta['driver_metric']}, normalized={meta['normalized']})")
    print(f"  ground truth: {meta['groundtruth_source']} check={meta.get('groundtruth_check')}")
    if len(gt) != len(queries):
        raise ValueError("Ground-truth query count does not match query matrix")
    for sid in SCENARIOS:
        p = ROOT / "datasets/partitions" / did / sid
        if not (p / "partition.json").exists():
            print(f"  partition {sid}: not prepared")
            continue
        m = json.loads((p / "partition.json").read_text())
        s0, s1 = np.load(p / "shard0.npy"), np.load(p / "shard1.npy")
        ok = len(np.union1d(s0, s1)) == len(base) and not np.intersect1d(s0, s1).size
        line = f"  partition {sid}: sizes={m['shard_sizes']} seed={m['seed']} coverage_ok={ok}"
        sep = m.get("separation")
        if sep:
            line += (f" | cross-neighbour share s0={sep['shard0_cross_neighbor_fraction']:.4f}"
                     f" (rand {sep['shard0_cross_neighbor_fraction_random_expectation']:.4f})"
                     f" s1={sep['shard1_cross_neighbor_fraction']:.4f}"
                     f" (rand {sep['shard1_cross_neighbor_fraction_random_expectation']:.4f})")
        print(line)


def cmd_run(args):
    from .experiment import run_experiment
    run_experiment(args.dataset, args.scenario, args.method, limit=args.limit, force=args.force)


def cmd_run_all(args):
    from .experiment import run_experiment
    scenarios = args.scenarios.split(",")
    methods = args.methods.split(",") if args.methods else ALL_METHODS
    failures = []
    forced_shared = set()
    for sid in scenarios:
        for m in methods:
            if m not in METHODS[sid]:
                continue
            if m == "hnswlib_rebuild" and args.skip_controls:
                continue
            # Partition-independent builds (full_rebuild, hnswlib_rebuild) are
            # forced at most once per invocation and reused by later scenarios.
            force = args.force and not (m in SHARED_METHODS and m in forced_shared)
            if force and m in SHARED_METHODS:
                forced_shared.add(m)
            try:
                run_experiment(args.dataset, sid, m, limit=args.limit, force=force)
            except Exception as ex:  # keep going, report at the end
                failures.append((sid, m, str(ex).splitlines()[0]))
                print(f"!! {args.dataset}/{sid}/{m} failed: {ex}")
                if args.stop_on_error:
                    raise
    if failures:
        print("\nFailed runs:")
        for f in failures:
            print("  ", *f)
        raise SystemExit(1)


def cmd_report(args):
    import pandas as pd
    path = ROOT / args.input
    if not path.exists():
        raise SystemExit(f"{path} does not exist yet; run experiments first")
    df = pd.read_csv(path)
    cols = ["data_id", "scenario", "method", "shard0_build_seconds", "shard1_build_seconds",
            "merge_seconds", "full_rebuild_seconds", "insertion_seconds", "recall_at_10", "qps",
            "recall_at_10_q_shard1", "cross_shard_edge_ratio", "average_cross_shard_degree"]
    cols = [c for c in cols if c in df.columns]
    with pd.option_context("display.max_columns", None, "display.width", 220, "display.float_format", "{:.4f}".format):
        print(df[cols].sort_values(["data_id", "scenario", "method"]).to_string(index=False, na_rep="N/A"))


def cmd_analyze(args):
    from .analysis import build_report
    out = build_report(include_synthetic=args.include_synthetic, data_ids=args.data_ids, out_dir=args.out)
    print(f"Report written to {out}")


def main():
    p = argparse.ArgumentParser(prog="vector-index-merging")
    sub = p.add_subparsers(dest="command", required=True)

    s = sub.add_parser("make-synthetic", help="Generate clustered synthetic smoke-test data")
    s.add_argument("--name", default="synthetic", choices=[d for d in DATASETS if d.startswith("synthetic")])
    s.add_argument("--n", type=int, default=50000)
    s.add_argument("--dim", type=int, default=64)
    s.add_argument("--queries", type=int, default=1000)
    s.add_argument("--seed", type=int, default=7)
    s.set_defaults(func=cmd_make_synthetic)

    prep = sub.add_parser("prepare", help="Process vectors, ground truth, A/B/C partitions and separation diagnostics")
    prep.add_argument("--dataset", required=True, choices=DATASETS)
    prep.add_argument("--limit", type=int, default=0, help="Use only the first N base vectors (smoke test)")
    prep.add_argument("--scenarios", default="A,B,C")
    prep.add_argument("--recompute-gt", action="store_true", help="Ignore the supplied ground-truth file")
    prep.add_argument("--skip-separation", action="store_true")
    prep.set_defaults(func=cmd_prepare)

    gt = sub.add_parser("groundtruth", help="Regenerate exact top-k ground truth for a prepared dataset")
    gt.add_argument("--dataset", required=True, choices=DATASETS)
    gt.add_argument("--limit", type=int, default=0)
    gt.add_argument("--k", type=int, default=100)
    gt.add_argument("--block-size", type=int, default=20000)
    gt.set_defaults(func=cmd_groundtruth)

    cg = sub.add_parser("check-gt", help="Detect whether a supplied ground-truth file is L2 or cosine")
    cg.add_argument("--dataset", required=True, choices=DATASETS)
    cg.add_argument("--queries", type=int, default=100)
    cg.set_defaults(func=cmd_check_gt)

    val = sub.add_parser("validate", help="Validate a prepared dataset and its partitions")
    val.add_argument("--dataset", required=True, choices=DATASETS)
    val.add_argument("--limit", type=int, default=0)
    val.set_defaults(func=cmd_validate)

    run = sub.add_parser("run", help="Run one method on one scenario")
    run.add_argument("--dataset", required=True, choices=DATASETS)
    run.add_argument("--scenario", required=True, choices=["A", "B", "C"])
    run.add_argument("--method", required=True, choices=ALL_METHODS)
    run.add_argument("--limit", type=int, default=0)
    run.add_argument("--force", action="store_true", help="Re-run even if results exist")
    run.set_defaults(func=cmd_run)

    ra = sub.add_parser("run-all", help="Run every approved method for the given scenarios")
    ra.add_argument("--dataset", required=True, choices=DATASETS)
    ra.add_argument("--limit", type=int, default=0)
    ra.add_argument("--scenarios", default="A,B,C")
    ra.add_argument("--methods", default="", help="Comma-separated subset (default: all in scope)")
    ra.add_argument("--skip-controls", action="store_true", help="Skip the hnswlib_rebuild reference control")
    ra.add_argument("--force", action="store_true")
    ra.add_argument("--stop-on-error", action="store_true")
    ra.set_defaults(func=cmd_run_all)

    report = sub.add_parser("report", help="Print the measurement table")
    report.add_argument("--input", default="results/processed/measurements.csv")
    report.set_defaults(func=cmd_report)

    an = sub.add_parser("analyze", help="Build tables, plots and the analysis report")
    an.add_argument("--include-synthetic", action="store_true",
                    help="Also include synthetic and --limit pilot data (excluded by default)")
    an.add_argument("--out", default=None, help="Output directory (default results/report)")
    an.add_argument("--data-ids", nargs="*", default=None, help="Restrict to these data_ids")
    an.set_defaults(func=cmd_analyze)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
