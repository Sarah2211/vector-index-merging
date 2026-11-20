"""Turn measured results into tables, plots and a factual analysis report.

Reads results/processed/measurements.csv, search_curves.csv and the partition
diagnostics. Writes results/report/ (report.md, derived CSVs, PNG figures).

Every sentence in the generated report is computed from the measured numbers.
Interpretation beyond that (why an effect happens) is left for the author;
the report only flags patterns and their size.
"""
from pathlib import Path
import json

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / "results/report"

METHOD_ORDER = ["fgim", "hnsw_merger", "full_rebuild", "incremental_insertion", "hnswlib_rebuild"]
METHOD_LABEL = {
    "fgim": "FGIM",
    "hnsw_merger": "HNSW-Merger",
    "full_rebuild": "Full rebuild",
    "incremental_insertion": "Incremental insertion",
    "hnswlib_rebuild": "hnswlib rebuild (control)",
}
# Fixed categorical slots (validated reference palette, light mode): colour
# follows the method, never its rank. Markers give a second, non-colour cue.
METHOD_COLOR = {
    "fgim": "#2a78d6",
    "hnsw_merger": "#eb6834",
    "full_rebuild": "#1baf7a",
    "incremental_insertion": "#eda100",
    "hnswlib_rebuild": "#e87ba4",
}
METHOD_MARKER = {"fgim": "o", "hnsw_merger": "s", "full_rebuild": "^", "incremental_insertion": "D",
                 "hnswlib_rebuild": "v"}
SCENARIO_LABEL = {"A": "A: 50:50 separated", "B": "B: 90:10 random", "C": "C: 90:10 separated"}
INK, INK2, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"
SMALL = 0.005  # recall differences below this are flagged as small


def _fmt(v, nd=4, pct=False):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return "N/A"
    if pct:
        return f"{100 * v:.2f}%"
    if isinstance(v, (int, np.integer)):
        return f"{v:,}"
    if abs(v) >= 1000:
        return f"{v:,.0f}"
    return f"{v:.{nd}f}"


def _md_table(df, cols, headers=None):
    headers = headers or cols
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        cells = []
        for c in cols:
            v = r[c]
            if c == "method":
                v = METHOD_LABEL.get(v, v)
            elif isinstance(v, (float, np.floating)):
                v = _fmt(float(v))
            elif v is None or (isinstance(v, float) and np.isnan(v)):
                v = "N/A"
            cells.append(str(v))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def _sort(df):
    d = df.copy()
    d["_m"] = d["method"].map({m: i for i, m in enumerate(METHOD_ORDER)})
    return d.sort_values(["data_id", "scenario", "_m"]).drop(columns="_m")


# ------------------------------------------------------------- derivations
def qps_at_recall(curve, target):
    """Interpolated QPS where the recall/QPS curve crosses `target` (None if never)."""
    c = curve.sort_values("recall_at_10")
    r, q = c["recall_at_10"].to_numpy(), c["qps"].to_numpy()
    if len(r) == 0 or r.max() < target:
        return None
    if r.min() >= target:
        return float(q[np.argmax(r >= target)] if len(q) else None)
    i = np.searchsorted(r, target)
    r0, r1, q0, q1 = r[i - 1], r[i], q[i - 1], q[i]
    if r1 == r0:
        return float(q1)
    return float(q0 + (q1 - q0) * (target - r0) / (r1 - r0))


def derive(meas, curves, targets=(0.9, 0.95, 0.99)):
    rows = []
    for (did, sid), g in meas.groupby(["data_id", "scenario"]):
        reb = g[g.method == "full_rebuild"]
        reb = reb.iloc[0] if len(reb) else None
        ctrl = g[g.method == "hnswlib_rebuild"]
        ctrl = ctrl.iloc[0] if len(ctrl) else None
        for _, r in g.iterrows():
            ref = ctrl if (r.method == "hnsw_merger" and ctrl is not None) else reb
            d = {"data_id": did, "scenario": sid, "method": r.method,
                 "reference": "hnswlib_rebuild" if ref is ctrl and ctrl is not None and r.method == "hnsw_merger"
                 else "full_rebuild"}
            if reb is not None:
                d["recall_gap_vs_full_rebuild"] = r.recall_at_10 - reb.recall_at_10
                d["qps_ratio_vs_full_rebuild"] = r.qps / reb.qps if reb.qps else None
                d["cross_edge_ratio_vs_full_rebuild"] = (r.cross_shard_edge_ratio / reb.cross_shard_edge_ratio
                                                         if reb.cross_shard_edge_ratio else None)
                # Timing speedups use the same-implementation rebuild as reference.
                fr = ref.full_rebuild_seconds if ref is not None else reb.full_rebuild_seconds
                stage = r.merge_seconds if pd.notna(r.merge_seconds) else r.insertion_seconds
                d["stage_speedup_vs_full_rebuild"] = fr / stage if pd.notna(stage) and stage else None
                d["end_to_end_speedup_vs_full_rebuild"] = (fr / r.end_to_end_seconds
                                                           if pd.notna(r.end_to_end_seconds) and r.end_to_end_seconds
                                                           else None)
            if ref is not None:
                d["recall_gap_vs_reference"] = r.recall_at_10 - ref.recall_at_10
                d["shard1_query_recall_gap_vs_reference"] = (
                    r.recall_at_10_q_shard1 - ref.recall_at_10_q_shard1
                    if pd.notna(r.get("recall_at_10_q_shard1")) and pd.notna(ref.get("recall_at_10_q_shard1"))
                    else None)
            c = curves[(curves.data_id == did) & (curves.scenario == sid) & (curves.method == r.method)]
            for t in targets:
                d[f"qps_at_recall_{t}"] = qps_at_recall(c, t)
            rows.append(d)
    return pd.DataFrame(rows)


def effects(meas, der):
    """Imbalance effect (C - A) and separation effect (C - B) per method."""
    m = meas.merge(der, on=["data_id", "scenario", "method"], how="left")
    metrics = ["recall_at_10", "recall_at_10_q_shard1", "recall_gap_vs_full_rebuild",
               "cross_shard_edge_ratio", "cross_edge_ratio_vs_full_rebuild",
               "shard1_avg_cross_degree", "merge_seconds", "insertion_seconds"]
    rows = []
    for (did, method), g in m.groupby(["data_id", "method"]):
        by = {r.scenario: r for _, r in g.iterrows()}
        if "C" not in by:
            continue
        for metric in metrics:
            row = {"data_id": did, "method": method, "metric": metric,
                   "A": by["A"][metric] if "A" in by else None,
                   "B": by["B"][metric] if "B" in by else None,
                   "C": by["C"][metric]}
            row["imbalance_effect_C_minus_A"] = (row["C"] - row["A"]) if _num(row["A"]) and _num(row["C"]) else None
            row["separation_effect_C_minus_B"] = (row["C"] - row["B"]) if _num(row["B"]) and _num(row["C"]) else None
            rows.append(row)
    return pd.DataFrame(rows)


def _num(v):
    return v is not None and not (isinstance(v, float) and np.isnan(v))


# ------------------------------------------------------------------ plots
def _style(ax, title, xlabel, ylabel):
    ax.set_facecolor(SURFACE)
    ax.set_title(title, color=INK, fontsize=11, loc="left")
    ax.set_xlabel(xlabel, color=INK2, fontsize=9)
    ax.set_ylabel(ylabel, color=INK2, fontsize=9)
    ax.tick_params(colors=INK2, labelsize=8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.grid(True, color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)


def plot_curves(curves, did, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    scen = sorted(curves[curves.data_id == did].scenario.unique())
    fig, axes = plt.subplots(1, len(scen), figsize=(4.6 * len(scen), 3.8), squeeze=False, facecolor=SURFACE)
    for ax, sid in zip(axes[0], scen):
        c = curves[(curves.data_id == did) & (curves.scenario == sid)]
        for m in METHOD_ORDER:
            cm = c[c.method == m].sort_values("ef")
            if cm.empty:
                continue
            ax.plot(cm.recall_at_10, cm.qps, color=METHOD_COLOR[m], marker=METHOD_MARKER[m], markersize=4.5,
                    linewidth=1.6, label=METHOD_LABEL[m])
        ax.set_yscale("log")
        _style(ax, SCENARIO_LABEL.get(sid, sid), "Recall@10", "QPS (1 thread, log scale)")
    handles, labels = axes[0][-1].get_legend_handles_labels()
    for ax in axes[0]:
        h, l = ax.get_legend_handles_labels()
        if len(l) > len(labels):
            handles, labels = h, l
    fig.legend(handles, labels, loc="lower center", ncol=len(labels), frameon=False, fontsize=8)
    fig.suptitle(f"{did}: recall vs. throughput (curves over search ef)", x=0.01, ha="left", color=INK, fontsize=12)
    fig.tight_layout(rect=(0, 0.08, 1, 0.94))
    path = out / f"recall_qps_{did}.png"
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)
    return path


def plot_bars(meas, did, column, ylabel, title, out, fname, methods=None, fmt="{:.3f}"):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    d = meas[meas.data_id == did]
    methods = [m for m in (methods or METHOD_ORDER) if m in set(d.method) and d[d.method == m][column].notna().any()]
    if not methods:
        return None
    scen = sorted(d.scenario.unique())
    present = {sc: [m for m in methods if not d[(d.scenario == sc) & (d.method == m)][column].dropna().empty]
               for sc in scen}
    slots = max(1, max(len(v) for v in present.values()))
    fig, ax = plt.subplots(figsize=(2.4 + 0.55 * sum(len(v) for v in present.values()) + 0.6 * len(scen), 3.6),
                           facecolor=SURFACE)
    width = 0.8 / slots
    x = np.arange(len(scen))
    seen = set()
    for xi, sc in enumerate(scen):
        ms = present[sc]
        for i, m in enumerate(ms):
            v = float(d[(d.scenario == sc) & (d.method == m)][column].iloc[0])
            pos = xi - width * len(ms) / 2 + width * (i + 0.5)
            ax.bar(pos, v, width=width * 0.92, color=METHOD_COLOR[m],
                   label=None if m in seen else METHOD_LABEL[m], edgecolor=SURFACE, linewidth=1)
            seen.add(m)
    ax.set_xticks(x, [SCENARIO_LABEL.get(s, s) for s in scen])
    _style(ax, f"{did}: {title}", "", ylabel)
    ax.grid(False, axis="x")
    for xi, sc in enumerate(scen):
        if not present[sc]:
            ax.text(xi, 0.02, "no data for this scenario", transform=ax.get_xaxis_transform(),
                    ha="center", va="bottom", fontsize=8, color=INK2)
    handles, labels = ax.get_legend_handles_labels()
    order = sorted(range(len(labels)), key=lambda i: [METHOD_LABEL[m] for m in METHOD_ORDER].index(labels[i]))
    ax.legend([handles[i] for i in order], [labels[i] for i in order], frameon=False, fontsize=8,
              loc="upper left", bbox_to_anchor=(1.0, 1.0))
    fig.tight_layout()
    path = out / fname
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)
    return path


# ------------------------------------------------------------------ report
def _partition_table(dids):
    rows = []
    for did in dids:
        for sid in ("A", "B", "C"):
            p = ROOT / "datasets/partitions" / did / sid / "partition.json"
            if not p.exists():
                continue
            m = json.loads(p.read_text())
            s = m.get("separation") or {}
            rows.append({
                "data_id": did, "scenario": sid, "sizes": f"{m['shard_sizes'][0]:,} / {m['shard_sizes'][1]:,}",
                "s0_cross_nn": s.get("shard0_cross_neighbor_fraction"),
                "s0_random": s.get("shard0_cross_neighbor_fraction_random_expectation"),
                "s1_cross_nn": s.get("shard1_cross_neighbor_fraction"),
                "s1_random": s.get("shard1_cross_neighbor_fraction_random_expectation"),
                "s1_mixing_ratio": s.get("shard1_mixing_ratio"),
                "sep_index": s.get("separation_index"),
                "q_home_s1": s.get("queries_home_shard1"),
                "q_mixed": s.get("queries_mixed"),
            })
    return pd.DataFrame(rows)


def _sentences(meas, der, eff, did):
    out = []
    d = meas[meas.data_id == did]
    dd = der[der.data_id == did]
    for sid in sorted(d.scenario.unique()):
        g = dd[dd.scenario == sid]
        for _, r in g.iterrows():
            if r.method in ("full_rebuild", "hnswlib_rebuild"):
                continue
            mr = d[(d.scenario == sid) & (d.method == r.method)].iloc[0]
            gap = r.get("recall_gap_vs_reference")
            ref = METHOD_LABEL[r.reference]
            if _num(gap):
                size = "a small difference" if abs(gap) < SMALL else ("higher" if gap > 0 else "lower")
                out.append(f"- Scenario {sid}, {METHOD_LABEL[r.method]}: Recall@10 {_fmt(mr.recall_at_10)} vs "
                           f"{ref} {_fmt(mr.recall_at_10 - gap)} at ef={int(mr.headline_ef)} "
                           f"(gap {gap:+.4f}, {size}).")
            stage = mr.merge_seconds if _num(mr.merge_seconds) else mr.insertion_seconds
            if _num(stage) and _num(r.get("stage_speedup_vs_full_rebuild")):
                what = "merge" if _num(mr.merge_seconds) else "insertion"
                out.append(f"  - {what} took {stage:.2f}s, {r.stage_speedup_vs_full_rebuild:.2f}x faster than "
                           f"{ref}; including shard builds the pipeline took {mr.end_to_end_seconds:.2f}s "
                           f"({r.end_to_end_speedup_vs_full_rebuild:.2f}x the reference rebuild speed).")
            if _num(mr.get("recall_at_10_q_shard1")) and _num(r.get("shard1_query_recall_gap_vs_reference")):
                out.append(f"  - queries whose true neighbours are all in shard 1 "
                           f"(n={int(mr.num_queries_shard1)}): Recall@10 {_fmt(mr.recall_at_10_q_shard1)} "
                           f"(gap vs {ref} {r.shard1_query_recall_gap_vs_reference:+.4f}).")
            if _num(r.get("cross_edge_ratio_vs_full_rebuild")):
                out.append(f"  - cross-shard edge ratio {_fmt(mr.cross_shard_edge_ratio)} = "
                           f"{r.cross_edge_ratio_vs_full_rebuild:.2f}x the full rebuild's ratio under the same labels.")
    e = eff[eff.data_id == did]
    for method in METHOD_ORDER:
        em = e[e.method == method]
        if em.empty:
            continue
        for metric, label in (("recall_gap_vs_full_rebuild", "recall gap vs full rebuild"),
                              ("cross_edge_ratio_vs_full_rebuild", "cross-edge ratio relative to rebuild"),
                              ("recall_at_10_q_shard1", "Recall@10 of shard-1 queries")):
            if method == "full_rebuild" and metric != "recall_at_10_q_shard1":
                continue  # identically zero by construction
            r = em[em.metric == metric]
            if r.empty:
                continue
            r = r.iloc[0]
            parts = []
            if _num(r.imbalance_effect_C_minus_A):
                parts.append(f"imbalance (C-A) {r.imbalance_effect_C_minus_A:+.4f}")
            if _num(r.separation_effect_C_minus_B):
                parts.append(f"separation (C-B) {r.separation_effect_C_minus_B:+.4f}")
            if parts:
                out.append(f"- {METHOD_LABEL[method]}, {label}: " + "; ".join(parts) + ".")
    return out


def _validity_flags(meas):
    flags = []
    hosts = set()
    for rd in meas.run_dir.dropna().unique():
        p = ROOT / rd / "run.json"
        if p.exists():
            env = json.loads(p.read_text()).get("environment", {})
            hosts.add((env.get("hostname"), env.get("cpu_model")))
    if len(hosts) > 1:
        flags.append(f"Runs come from {len(hosts)} different hosts/CPUs: {sorted(map(str, hosts))}. "
                     "Do not compare timings across hosts.")
    if meas.build_threads.nunique() > 1:
        flags.append(f"Build thread counts differ across runs: {sorted(meas.build_threads.unique())}.")
    if (meas.recall_at_10 > 0.995).mean() > 0.5:
        flags.append("Most methods exceed Recall@10 = 0.995 at the headline ef (ceiling effect): compare "
                     "QPS at fixed recall and the lower-ef points of the curves instead.")
    if meas.data_id.str.startswith("synthetic").any() or meas.data_id.str.contains("_n").any():
        flags.append("Some rows come from synthetic or truncated (--limit) data. They validate the pipeline "
                     "only and must not be reported as research results.")
    return flags


STATIC_THREATS = """\
- **Single run per configuration.** Graph construction is multi-threaded and
  therefore non-deterministic; recall differences below ~0.5 percentage points
  may be run-to-run noise. Repeat runs (`run --force`) to estimate variance
  before drawing conclusions from small gaps.
- **Two HNSW implementations.** FGIM, full rebuild and incremental insertion use
  the FGIM library's HNSW; HNSW-Merger uses its modified hnswlib. Absolute QPS and
  build times therefore differ partly because of implementation. HNSW-Merger is
  compared to the `hnswlib_rebuild` control for quality; cross-method timing
  comparisons should be stated with this caveat.
- **Instrumented hnswlib.** The upstream HNSW-Merger hnswlib wraps every distance
  call with an atomic counter, which adds overhead to its builds/merges (and to the
  hnswlib control equally). Left unmodified to keep the upstream algorithm intact.
- **Patched FGIM.** Three defects in the pinned FGIM commit were fixed
  (`patches/pg-fast-merging/`). Without the fixes the merge either throws or
  produces an empty graph, so no unpatched FGIM numbers exist to compare against.
- **Operational definition of separation.** "Strongly separated" shards come
  from a 2-means projection split. The measured cross-neighbour shares and
  separation index (partition table) are the evidence of separation, not the
  partitioning method itself.
- **Insertion order and point 0.** Incremental insertion builds shard 0 first
  and then inserts shard 1 in parallel batches; full rebuild inserts in original
  row order. Both follow the upstream HNSW routine.
- **Cosine via normalisation.** GloVe is L2-normalised so every method runs with
  L2 (ranking-equivalent to cosine for unit vectors).
- **End-to-end time sums shard builds sequentially.** In a distributed system
  the shard builds would typically run in parallel on different nodes.
"""


def build_report(include_synthetic=False, data_ids=None, out_dir=None):
    meas_path = ROOT / "results/processed/measurements.csv"
    curves_path = ROOT / "results/processed/search_curves.csv"
    if not meas_path.exists():
        raise SystemExit("No measurements yet. Run experiments first.")
    meas = pd.read_csv(meas_path)
    curves = pd.read_csv(curves_path)
    if data_ids:
        meas = meas[meas.data_id.isin(data_ids)]
        curves = curves[curves.data_id.isin(data_ids)]
    elif not include_synthetic:
        # Default: full research datasets only (no synthetic data, no --limit pilots).
        keep = ~meas.data_id.str.startswith("synthetic") & ~meas.data_id.str.contains(r"_n\d+$", regex=True)
        meas = meas[keep]
        curves = curves[curves.data_id.isin(meas.data_id.unique())]
    if meas.empty:
        raise SystemExit("No matching measurements. Synthetic and --limit pilot data are excluded by default; "
                         "use --data-ids <id> or --include-synthetic.")
    meas = _sort(meas)
    OUT = Path(out_dir) if out_dir else DEFAULT_OUT
    if not OUT.is_absolute():
        OUT = ROOT / OUT
    OUT.mkdir(parents=True, exist_ok=True)
    fig_dir = OUT / "figures"
    fig_dir.mkdir(exist_ok=True)

    der = derive(meas, curves)
    eff = effects(meas, der)
    der.to_csv(OUT / "derived_comparisons.csv", index=False)
    eff.to_csv(OUT / "scenario_effects.csv", index=False)
    meas.to_csv(OUT / "measurements_snapshot.csv", index=False)

    dids = list(dict.fromkeys(meas.data_id))
    lines = ["# Shard heterogeneity in graph-based index merging: results", ""]
    lines += ["Generated by `python -m src.cli analyze` from `results/processed/`. All numbers are measured; "
              "nothing in this file is estimated.", ""]

    exp_rows = meas[["data_id", "M", "ef_construction", "build_threads", "headline_ef"]].drop_duplicates()
    lines += ["## 1. Setup", "", _md_table(exp_rows, list(exp_rows.columns)), ""]
    env_seen = set()
    for rd in meas.run_dir.dropna().unique():
        p = ROOT / rd / "run.json"
        if p.exists():
            env = json.loads(p.read_text()).get("environment", {})
            key = (env.get("hostname"), env.get("cpu_model"))
            if key not in env_seen:
                env_seen.add(key)
                lines.append(f"- Host `{env.get('hostname')}`: {env.get('cpu_model')}, {env.get('cpus_available')} "
                             f"CPUs available, {env.get('mem_total_gib')} GiB RAM, repo commit "
                             f"`{(env.get('repo_commit') or 'unknown')[:10]}`"
                             f"{' (dirty working tree)' if env.get('repo_dirty') else ''}.")
    lines += ["- QPS: single-threaded search, median of the timed passes. Recall@10 against exact ground truth.",
              "- Time columns are N/A where the stage does not apply to a method.", ""]

    pt = _partition_table(dids)
    if not pt.empty:
        lines += ["## 2. Measured shard separation", "",
                  "Cross-NN = share of a point's exact 10 nearest neighbours that lie in the other shard "
                  "(sampled), next to the value expected under a random split. Mixing ratio = observed / "
                  "random (1 = random, 0 = fully separated). Separation index = centroid distance / mean RMS "
                  "radius. Query homes come from the exact ground truth.", "",
                  _md_table(pt, list(pt.columns),
                            ["data", "scen.", "sizes", "s0 cross-NN", "s0 random", "s1 cross-NN", "s1 random",
                             "s1 mixing", "sep. index", "queries in s1", "mixed queries"]), ""]

    lines += ["## 3. Results by dataset", ""]
    show = ["scenario", "method", "shard0_build_seconds", "shard1_build_seconds", "merge_seconds",
            "insertion_seconds", "full_rebuild_seconds", "recall_at_10", "qps",
            "recall_at_10_q_shard1", "cross_shard_edge_ratio", "average_cross_shard_degree",
            "reachable_fraction"]
    head = ["scen.", "method", "shard0 build s", "shard1 build s", "merge s", "insert s", "rebuild s",
            "R@10", "QPS", "R@10 shard-1 q", "cross-edge ratio", "avg cross deg", "reachable"]
    for did in dids:
        d = meas[meas.data_id == did]
        lines += [f"### {did}", "", _md_table(d, show, head), ""]
        dd = der[der.data_id == did]
        cols = ["scenario", "method", "recall_gap_vs_reference", "stage_speedup_vs_full_rebuild",
                "end_to_end_speedup_vs_full_rebuild", "cross_edge_ratio_vs_full_rebuild",
                "qps_at_recall_0.9", "qps_at_recall_0.95"]
        lines += [_md_table(dd, cols, ["scen.", "method", "R@10 gap vs ref", "stage speedup", "end-to-end speedup",
                                       "cross-edge vs rebuild", "QPS@R0.90", "QPS@R0.95"]), "",
                  "Reference for HNSW-Merger is the hnswlib rebuild control (same HNSW implementation); for the "
                  "other methods it is the FGIM-library full rebuild. Recall gaps and speedups use that reference; "
                  "the cross-edge column always uses the FGIM-library full rebuild under the same shard labels.", ""]
        figs = [plot_curves(curves, did, fig_dir),
                plot_bars(meas, did, "recall_at_10", "Recall@10", f"Recall@10 at ef={int(d.headline_ef.iloc[0])}",
                          fig_dir, f"recall_{did}.png"),
                plot_bars(meas, did, "recall_at_10_q_shard1", "Recall@10",
                          "Recall@10 for queries whose neighbours are all in shard 1", fig_dir,
                          f"recall_shard1_queries_{did}.png"),
                plot_bars(meas, did, "cross_shard_edge_ratio", "share of level-0 edges",
                          "cross-shard edge ratio", fig_dir, f"cross_edge_ratio_{did}.png"),
                plot_bars(meas, did, "merge_seconds", "seconds", "merge time", fig_dir, f"merge_time_{did}.png",
                          methods=["fgim", "hnsw_merger"]),
                plot_bars(meas, did, "end_to_end_seconds", "seconds",
                          "end-to-end time (shard builds + merge/insert, or rebuild)", fig_dir,
                          f"end_to_end_{did}.png")]
        for f in figs:
            if f is not None:
                lines += [f"![{f.stem}](figures/{f.name})", ""]
        lines += ["#### Measured comparisons", ""] + _sentences(meas, der, eff, did) + [""]

    lines += ["## 4. How to read the scenario effects", "",
              "- **Imbalance effect** = value in C (90:10 separated) minus value in A (50:50 separated): "
              "size imbalance with separation held fixed.",
              "- **Separation effect** = value in C minus value in B (90:10 random): separation with "
              "imbalance held fixed.",
              "- Full table: `scenario_effects.csv`. Per-method comparisons against the rebuild: "
              "`derived_comparisons.csv`.", ""]

    lines += ["## 5. Threats to validity", ""]
    flags = _validity_flags(meas)
    if flags:
        lines += ["Detected in this result set:", ""] + [f"- **{f}**" for f in flags] + [""]
    lines += [STATIC_THREATS, ""]

    lines += ["## 6. Reproducibility", "",
              "Each run directory under `results/raw/` holds `run.json` (command, configs, dataset checksums, "
              "host, compiler and submodule commits), `driver.log`, `result.json` and per-scenario "
              "`connectivity_<S>.json`. Partitions (with seeds and separation diagnostics) are under "
              "`datasets/partitions/`.", ""]

    path = OUT / "report.md"
    path.write_text("\n".join(lines))
    return path
