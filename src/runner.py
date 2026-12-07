"""Approved method/scenario scope and CSV helpers."""
from pathlib import Path
import csv
import os

import yaml

# Research scope. hnswlib_rebuild is a supplementary reference control for
# HNSW-Merger (same HNSW implementation), not an additional compared method.
METHODS = {
    "A": ["fgim", "full_rebuild", "incremental_insertion"],
    "B": ["fgim", "full_rebuild", "incremental_insertion"],
    "C": ["hnsw_merger", "fgim", "full_rebuild", "incremental_insertion", "hnswlib_rebuild"],
}
ALL_METHODS = ["fgim", "hnsw_merger", "full_rebuild", "incremental_insertion", "hnswlib_rebuild"]


def validate_method_scope(scenario_id, method):
    if scenario_id not in METHODS:
        raise ValueError(f"Unknown scenario: {scenario_id}")
    if method not in METHODS[scenario_id]:
        raise ValueError(f"{method} is not in the approved method scope for scenario {scenario_id}")


def method_config(methods_yaml, method):
    cfg = yaml.safe_load(Path(methods_yaml).read_text())["methods"]
    if method not in cfg:
        raise ValueError(f"{method} missing from {methods_yaml}")
    m = cfg[method]
    if not m.get("enabled", False):
        raise RuntimeError(f"Method {method} is disabled in {methods_yaml}")
    return m


def upsert_rows(path, rows, key_fields, fieldnames):
    """Write rows into a CSV, replacing existing rows with the same key."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    existing = []
    if path.exists():
        with path.open(newline="") as f:
            existing = list(csv.DictReader(f))
    new_keys = {tuple(str(r.get(k, "")) for k in key_fields) for r in rows}
    kept = [r for r in existing if tuple(str(r.get(k, "")) for k in key_fields) not in new_keys]
    all_fields = list(fieldnames)
    for r in kept:
        for k in r:
            if k not in all_fields:
                all_fields.append(k)
    tmp = path.with_name(path.name + f".tmp{os.getpid()}")  # write then rename: a killed writer never truncates
    with tmp.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=all_fields, extrasaction="ignore")
        w.writeheader()
        for r in kept + list(rows):
            w.writerow({k: ("" if r.get(k) is None else r.get(k)) for k in all_fields})
    os.replace(tmp, path)
