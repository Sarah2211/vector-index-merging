"""Phase 6, D6: repeated merges with deletions (SIFT).

Start: index on a random 500,000-vector stream prefix. Each round r = 1..R: delete 2 percent of the live vectors
(uniform), then merge a new 50,000-vector shard (next part of the stream). Methods: tomb, lucene, drnsm
(RNSM with the given params) and rebuild_live at checkpoint rounds. Every round: recall@10 vs live ground truth
at ef 20/40/80/160, QPS at recall 0.95 (interpolated), level-0 mean live out-degree, share of live nodes below
half of their first-seen degree, live reachability, merge cost (cumulative).

  python -m scripts.phase6_rounds --method tomb --params "efN=..,efL=..,krev=..,kplus=.." --lane 0 [--rounds 15]
Rows: results/processed/measurements.csv (method <m>, scenario "D6", round r), per-round JSON in
results/raw/sift1m/D6/<method>/round<r>/.
"""
import argparse, json, os, shutil, subprocess, time
from pathlib import Path
import numpy as np
from src import plan2
from src.io_utils import write_fbin, write_i64bin, read_i64mat
from src.graphmetrics import graph_metrics

ROOT = Path(__file__).resolve().parents[1]
DID = "sift1m"
EFS = "20,40,80,160"


def feasible_rounds(n, start, add, rounds):
    """Rounds that still get a full new shard: the plan was 15 x 50,000 new vectors on a 500,000 start,
    which needs 1.25M vectors; SIFT has 1M, so only (n - start) // add = 10 rounds are possible ()."""
    return min(rounds, (n - start) // add)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", required=True, choices=["tomb", "lucene", "drnsm", "drnsm_nr", "rebuild_live"])
    ap.add_argument("--add", type=int, default=50_000, help="new vectors per round (D6: 50,000; D6b: 33,333 so 15 rounds fit)")
    ap.add_argument("--scenario", default="D6", help="D6 (spec, 10 feasible rounds on SIFT) or D6b (15 rounds, smaller new shards)")
    ap.add_argument("--params", default="")
    ap.add_argument("--rounds", type=int, default=15)
    ap.add_argument("--checkpoints", default="1,5,10,15")
    ap.add_argument("--lane", type=int, default=0)
    a = ap.parse_args()
    base, q, gt, meta = plan2.load(DID)
    n = len(base)
    rng = np.random.default_rng(424242)
    stream = rng.permutation(n)
    start, add, dfrac = 500_000, a.add, 0.02
    fr = feasible_rounds(n, start, add, a.rounds)
    if fr < a.rounds:
        plan2.log(f"[D6/{a.method}] only {fr} rounds possible ({n} vectors, start {start}, {add} new per round); "
                  f"running {fr} instead of {a.rounds}")
        a.rounds = fr
    w = ROOT / "work" / DID / a.scenario; w.mkdir(parents=True, exist_ok=True)
    # deterministic per-round deletion sets shared by all methods
    plan_f = w / "plan.npz"
    lock = plan2.file_lock("d6init"); lock.__enter__()  # plan and initial index are shared by all methods
    if not plan_f.exists():
        prng = np.random.default_rng(777)
        present = list(stream[:start]); dels = []
        alive = set(present)
        for r in range(1, a.rounds + 1):
            live = np.array(sorted(alive))
            d = prng.choice(live, size=int(round(dfrac * len(live))), replace=False)
            dels.append(np.sort(d)); alive -= set(d.tolist())
            new = stream[start + (r - 1) * add: start + r * add]; alive |= set(new.tolist())
        np.savez(plan_f, *dels)
    z = np.load(plan_f); dels = [z[f"arr_{i}"] for i in range(a.rounds)]
    prefix = plan2.lane_prefix(a.lane)
    drv = str(ROOT / "build/cpp/vim_rnsm")
    # initial index (shared by all methods)
    init = w / "init.idx"
    if not init.exists():
        ids0 = np.sort(stream[:start]); write_fbin(w / "init.fbin", plan2._gather(base, ids0)); write_i64bin(w / "init_ids.i64bin", ids0)
        subprocess.run(prefix + [drv, "--mode", "build-shard", "--out", str(w), "--base", str(w / "init.fbin"), "--ids",
                                 str(w / "init_ids.i64bin"), "--M", "16", "--efc", "200", "--threads", str(plan2.THREADS),
                                 "--seed", "100", "--save", str(init)], check=True)
    lock.__exit__(None, None, None)
    cur = init
    cum_dead = np.zeros(0, dtype=np.int64)
    present = set(stream[:start].tolist())
    first_deg = {}
    cum_cost = 0.0
    cps = {int(x) for x in a.checkpoints.split(",")}
    pp = plan2.parse_params(a.params)
    for r in range(1, a.rounds + 1):
        cum_dead = np.union1d(cum_dead, dels[r - 1])
        new = np.sort(stream[start + (r - 1) * add: start + r * add])
        present |= set(new.tolist())
        alive = np.zeros(n, bool); alive[list(present)] = True; alive[cum_dead] = False
        rd = ROOT / "results/raw" / DID / a.scenario / a.method / f"round{r}"
        if rd.exists(): shutil.rmtree(rd)
        rd.mkdir(parents=True)
        gtl = plan2.exact_gt(base, q, 100, alive=alive)
        np.save(rd / "gt_live.npy", gtl)
        write_i64bin(rd / "deleted.i64bin", cum_dead)
        common = ["--out", str(rd), "--queries", str(plan2.pdir(DID) / "queries.fbin"), "--M", "16", "--efc", "200",
                  "--k", "10", "--efs", EFS, "--search-repeats", "3", "--search-warmup", "1000",
                  "--threads", str(plan2.THREADS), "--export-graph", "1", "--seed", "100"]
        if a.method == "rebuild_live":
            if r not in cps:
                continue
            live_ids = np.flatnonzero(alive).astype(np.int64)
            write_fbin(w / f"live_tmp_{a.method}.fbin", plan2._gather(base, live_ids)); write_i64bin(w / f"live_tmp_{a.method}.i64bin", live_ids)
            cmd = prefix + [drv, "--mode", "rebuild", "--base", str(w / f"live_tmp_{a.method}.fbin"), "--ids", str(w / f"live_tmp_{a.method}.i64bin")] + common
        else:
            write_fbin(w / f"new_{a.method}.fbin", plan2._gather(base, new)); write_i64bin(w / f"new_ids_{a.method}.i64bin", new)
            newidx = w / f"new_{a.method}.idx"
            subprocess.run(prefix + [drv, "--mode", "build-shard", "--out", str(rd), "--base", str(w / f"new_{a.method}.fbin"), "--ids",
                                     str(w / f"new_ids_{a.method}.i64bin"), "--M", "16", "--efc", "200", "--threads", str(plan2.THREADS),
                                     "--seed", str(100 + r), "--save", str(newidx)], check=True, stdout=subprocess.DEVNULL)
            os.replace(rd / "result.json", rd / "new_shard_build.json")
            out_idx = w / f"{a.method}_round{r}.idx"
            cmd = prefix + [drv, "--mode", "rnsm", "--shard0", str(cur), "--shard1", str(newidx), "--dim", "128",
                            "--deleted", str(rd / "deleted.i64bin"), "--save-merged", str(out_idx)] + common
            for k, v in pp.items():
                cmd += [f"--{k}", v]
            if a.method == "lucene":
                cmd += ["--pre", "lucene"]
            if a.method == "drnsm":
                cmd += ["--del-mode", "drnsm"]  # routes through dead nodes (route-deleted 1, the D4 ablation)
            if a.method == "drnsm_nr":
                cmd += ["--del-mode", "drnsm", "--route-deleted", "0"]  # D4 default
        t0 = time.time()
        with open(rd / "driver.log", "w") as f:
            subprocess.run(cmd, check=True, stdout=f, stderr=subprocess.STDOUT)
        res = json.loads((rd / "result.json").read_text())
        if a.method != "rebuild_live":
            if cur != init: os.remove(cur)
            cur = out_idx
            cum_cost += res["merge_seconds"] + res.get("pre_seconds", 0.0)
        # evaluation
        curve = []
        for e in res["search"]:
            ids = read_i64mat(rd / f"search_ef{e['ef']}.i64mat")
            rec = float(np.mean([len(set(x[x >= 0]) & set(y[:10])) / 10 for x, y in zip(ids, gtl)]))
            curve.append({"ef": e["ef"], "recall_at_10": rec, "qps": len(q) / float(np.median(e["elapsed_seconds"])),
                          "ndc_per_query": e["ndc_per_query"]})
            (rd / f"search_ef{e['ef']}.i64mat").unlink()
        gm = graph_metrics(rd / "graph_level0.csr", None, cum_dead[np.isin(cum_dead, list(present))], scc=False)
        # degree vs first-seen degree (level 0, live neighbours only)
        from src.io_utils import read_graph_csr
        G = read_graph_csr(rd / "graph_level0.csr")
        deg_live = np.zeros(n, dtype=np.int32)
        src = np.repeat(G["node_ids"].astype(np.int64), np.diff(G["offsets"]))
        dst = G["neighbors"].astype(np.int64)
        ok = alive[src] & alive[dst]
        np.add.at(deg_live, src[ok], 1)
        live_nodes = np.flatnonzero(alive & np.isin(np.arange(n), G["node_ids"]))
        for v in live_nodes:  # first-seen degree = live degree in the first round the node is present
            v = int(v)
            if v not in first_deg:
                first_deg[v] = int(deg_live[v])
        fd = np.array([first_deg.get(int(v), 0) for v in live_nodes])
        below = float(np.mean(deg_live[live_nodes] < 0.5 * np.maximum(fd, 1)))
        for f in rd.glob("graph_level0.csr*"):
            f.unlink()
        row = {"dataset": DID, "data_id": DID, "scenario": a.scenario, "method": a.method, "params": a.params, "seed": 100,
               "repeat": 0, "delete_pattern": "U2_per_round", "delete_rate": 2, "round": r,
               "merge_seconds": res.get("merge_seconds"), "pre_seconds": res.get("pre_seconds"),
               "full_build_seconds": res.get("build_seconds"), "merge_cpu_seconds": res.get("merge_cpu_seconds"),
               "distance_calls_merge": res.get("distance_calls_merge"), "cumulative_merge_seconds": cum_cost,
               "live_n": int(alive.sum()), "index_n": int(len(G["node_ids"])), "deleted_in_index": int(np.isin(cum_dead, G["node_ids"]).sum()),
               "recall_at_ef80": next(c["recall_at_10"] for c in curve if c["ef"] == 80),
               "qps_at_r95": plan2.interp_at(curve, 0.95, "qps"), "ndc_at_r95": plan2.interp_at(curve, 0.95, "ndc_per_query"),
               "live_mean_live_out_degree": float(deg_live[live_nodes].mean()), "live_share_below_half_first_degree": below,
               "stale_edge_share": gm.get("stale_edge_share"), "live_reach_dead_route": gm.get("reach_all_layers"),
               "live_reach_live_only": gm.get("live_reach_all_layers_live_only"), "route_deleted": res.get("route_deleted"),
               "target_nodes_dead_repaired": res.get("target_nodes_dead_repaired"), "phase_dead_repair_ndc": res.get("phase_dead_repair_ndc"), "run_dir": str(rd.relative_to(ROOT)),
               "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        (rd / "round.json").write_text(json.dumps({"row": row, "curve": curve, "graph": gm}, indent=2, default=float))
        with plan2.file_lock("csv"):
            plan2.upsert_rows(plan2.MEASUREMENTS, [row], plan2.KEY, plan2.BASE_FIELDS + [k for k in row if k not in plan2.BASE_FIELDS])
        plan2.log(f"[{a.scenario}/{a.method}/round{r}] recall@80 {row['recall_at_ef80']:.4f} deg {row['live_mean_live_out_degree']:.2f} "
                  f"below-half {below:.4f} reach {row['live_reach_dead_route']} ({time.time() - t0:.0f}s)")
    if cur != init and a.method != "rebuild_live":
        shutil.copy(cur, w / f"{a.method}_final.idx")


if __name__ == "__main__":
    main()
