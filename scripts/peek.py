"""Print key numbers of recent runs: python -m scripts.peek [glob under results/raw] [--n 20]"""
import glob, json, sys
from pathlib import Path
pat = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "results/raw/*/*/*/*"
rows = []
for d in glob.glob(pat):
    p = Path(d)
    if not (p / "result.json").exists():
        continue
    r = json.loads((p / "result.json").read_text())
    ev = json.loads((p / "eval.json").read_text())["curve"] if (p / "eval.json").exists() else []
    rec = {c["ef"]: round(c["recall_at_10"], 4) for c in ev}
    rows.append((p.stat().st_mtime, "/".join(p.parts[-4:]), r.get("merge_seconds", r.get("build_seconds")),
                 r.get("merge_cpu_seconds"), r.get("distance_calls_merge"), r.get("pivot_ratio"),
                 r.get("target_zero_cross_share"), rec.get(40), rec.get(80), rec.get(200)))
rows.sort()
n = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 25
print(f"{'run':60s} {'merge_s':>8s} {'cpu_s':>8s} {'ndc':>12s} {'piv':>6s} {'tz0':>6s} r@40 r@80 r@200")
for _, name, ms, cs, ndc, pv, tz, r40, r80, r200 in rows[-n:]:
    f = lambda x, w, p: (f"{x:{w}.{p}f}" if isinstance(x, (int, float)) else f"{str(x):>{w}s}")
    print(f"{name:60s} {f(ms,8,2)} {f(cs,8,1)} {str(ndc):>12s} {f(pv,6,3)} {f(tz,6,3)} {r40} {r80} {r200}")
