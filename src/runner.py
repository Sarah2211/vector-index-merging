from pathlib import Path
import csv
import yaml

METHODS = {
    "A": ["fgim", "full_rebuild", "incremental_insertion"],
    "B": ["fgim", "full_rebuild", "incremental_insertion"],
    "C": ["hnsw_merger", "fgim", "full_rebuild", "incremental_insertion"],
}

def validate_method_scope(scenario_id, method):
    if scenario_id not in METHODS:
        raise ValueError(f"Unknown scenario: {scenario_id}")
    if method not in METHODS[scenario_id]:
        raise ValueError(f"{method} is not in the approved method scope for scenario {scenario_id}")

def require_adapter_configuration(methods_yaml, method):
    cfg = yaml.safe_load(Path(methods_yaml).read_text())["methods"][method]
    if not cfg.get("enabled", False):
        raise RuntimeError(f"Method {method} is disabled in {methods_yaml}")
    raise NotImplementedError(
        f"{method} is in the research plan, but its end-to-end adapter is not "
        "enabled yet. Verify the repository-specific graph build/search/export "
        "commands before running timed experiments. See src/adapters/README.md."
    )

def append_measurement(path, row):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    fields = [
        "dataset", "scenario", "method", "metric",
        "shard0_size", "shard1_size",
        "shard0_build_seconds", "shard1_build_seconds",
        "merge_seconds", "full_rebuild_seconds", "insertion_seconds",
        "recall_at_10", "qps", "cross_shard_edge_ratio",
        "average_cross_shard_degree", "notes"
    ]
    with path.open("a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        if not exists:
            writer.writeheader()
        writer.writerow(row)
