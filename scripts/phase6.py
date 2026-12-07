"""Phase 6: deletion sets, live ground truth, job lists.

  python -m scripts.phase6 make --dataset sift1m --pid S50 --pattern K --rate 30
  python -m scripts.phase6 jobs --dataset sift1m --settings S50:K30,S50:B30,... --rnsm-params "..." --out configs/jobs/x.json

Files: datasets/deletions/<did>/<pid>/<pat><rate>/deleted.i64bin, gt_live.npy, info.json;
       work/<did>/del/<pid>_<pat><rate>/live.fbin, live_ids.i64bin (for REBUILD_LIVE).
Patterns: U uniform over all vectors; BIG / SMALL only from that shard; K whole k-means clusters (256 on the
union, faiss k-means on a 200k sample, random cluster order) until the rate; B (S partitions only) points with
the smallest |projection - threshold| first. Rate = percent of ALL vectors. Settings where the deletions would
be 90 percent or more of the chosen shard are skipped (reported as such).
"""
import argparse, json, time
from pathlib import Path
import numpy as np
from src import plan2
from src.io_utils import write_fbin, write_i64bin, read_i64bin

ROOT = Path(__file__).resolve().parents[1]


def ddir(did, pid, pat, rate):
    return ROOT / "datasets/deletions" / did / pid / f"{pat}{rate}"


def make(did, pid, pat, rate):
    out = ddir(did, pid, pat, rate)
    if (out / "info.json").exists():
        return json.loads((out / "info.json").read_text())
    base, q, gt, meta = plan2.load(did)
    big, small, pj = plan2.load_partition(did, pid)
    n = len(base); m = int(round(n * rate / 100))
    seed = plan2.DATASETS[did]["seed"] * 100 + rate + ord(pat[0])
    rng = np.random.default_rng(seed)
    if pat == "U":
        dele = rng.choice(n, size=m, replace=False)
    elif pat in ("BIG", "SMALL"):
        pool = big if pat == "BIG" else small
        if m >= 0.9 * len(pool):
            return {"skipped": f"{pat}{rate}: {m} deletions >= 90 percent of the {pat} shard ({len(pool)})"}
        dele = rng.choice(pool, size=m, replace=False)
    elif pat == "K":
        import faiss
        cf = ROOT / "datasets/deletions" / did / "kmeans256_assign.npy"
        if cf.exists():
            assign = np.load(cf)
        else:
            sidx = np.sort(np.random.default_rng(plan2.DATASETS[did]["seed"]).choice(n, 200_000, replace=False))
            km = faiss.Kmeans(base.shape[1], 256, niter=20, seed=plan2.DATASETS[did]["seed"], verbose=False)
            km.train(np.ascontiguousarray(plan2._gather(base, sidx)))
            assign = np.empty(n, dtype=np.int32)
            for a in range(0, n, 200_000):
                _, I = km.index.search(np.ascontiguousarray(base[a:a + 200_000], dtype=np.float32), 1)
                assign[a:a + 200_000] = I[:, 0]
            cf.parent.mkdir(parents=True, exist_ok=True); np.save(cf, assign)
        order = rng.permutation(256); chosen = []; cnt = 0
        sizes = np.bincount(assign, minlength=256)
        for c in order:
            if cnt >= m: break
            chosen.append(int(c)); cnt += int(sizes[c])
        dele = np.flatnonzero(np.isin(assign, chosen))
    elif pat == "B":
        if not pid.startswith("S"):
            return {"skipped": "B only on separated partitions"}
        proj = plan2.s_projection(base, plan2.DATASETS[did]["seed"])
        thr = pj["projection_threshold"]
        dele = np.argsort(np.abs(proj - thr), kind="stable")[:m]
    else:
        raise ValueError(pat)
    dele = np.sort(dele.astype(np.int64))
    alive = np.ones(n, bool); alive[dele] = False
    t0 = time.time(); gtl = plan2.exact_gt(base, q, 100, alive=alive); gt_s = time.time() - t0
    out.mkdir(parents=True, exist_ok=True)
    write_i64bin(out / "deleted.i64bin", dele)
    np.save(out / "gt_live.npy", gtl)
    lookup = np.zeros(n, np.int8); lookup[small] = 1
    g = plan2.query_groups(gtl, lookup)
    info = {"dataset": did, "pid": pid, "pattern": pat, "rate": rate, "seed": seed, "deleted": int(len(dele)),
            "deleted_from_big": int((lookup[dele] == 0).sum()), "deleted_from_small": int((lookup[dele] == 1).sum()),
            "live": int(alive.sum()), "gt_live_seconds": gt_s,
            "query_groups_live": {x: int((g == x).sum()) for x in ("small", "big", "mixed")}}
    (out / "info.json").write_text(json.dumps(info, indent=2))
    w = ROOT / "work" / did / "del" / f"{pid}_{pat}{rate}"; w.mkdir(parents=True, exist_ok=True)
    live_ids = np.flatnonzero(alive).astype(np.int64)
    write_fbin(w / "live.fbin", plan2._gather(base, live_ids)); write_i64bin(w / "live_ids.i64bin", live_ids)
    plan2.log(f"[{did}/{pid}/{pat}{rate}] deleted {len(dele)} (big {info['deleted_from_big']}, small {info['deleted_from_small']})")
    return info


def jobs(did, settings, rnsm_params, methods, out, keep_graph=True):
    J = []
    for st in settings:
        pid, pr = st.split(":")
        pat = pr.rstrip("0123456789"); rate = int(pr[len(pat):])
        info = make(did, pid, pat, rate)
        if "skipped" in info:
            plan2.log(f"skip {did}/{pid}/{pr}: {info['skipped']}"); continue
        rel = lambda p: str(p.relative_to(ROOT))
        dd = ddir(did, pid, pat, rate); w = ROOT / "work" / did / "del" / f"{pid}_{pat}{rate}"
        common = dict(dataset=did, pid=pid, delete_pattern=pat, delete_rate=rate, gt_file=rel(dd / "gt_live.npy"),
                      deleted=rel(dd / "deleted.i64bin"), tag_suffix=f"_{pat}{rate}", keep_graph=keep_graph)
        for mth in methods:
            if mth == "rebuild_live":
                J.append(dict(common, method="rebuild_live", params="",
                              extra={"base": rel(w / "live.fbin"), "ids": rel(w / "live_ids.i64bin")}))
            elif mth == "tomb":
                J.append(dict(common, method="tomb", params=rnsm_params))
            elif mth == "tomb_hm":
                J.append(dict(common, method="tomb_hm", params="lambda=4,alpha=1.05"))
            elif mth == "lucene":
                J.append(dict(common, method="lucene", params=rnsm_params, extra={"pre": "lucene"}))
            elif mth == "consolidate":
                J.append(dict(common, method="consolidate", params=rnsm_params, extra={"pre": "consolidate"}))
            elif mth == "drnsm":
                J.append(dict(common, method="drnsm", params=rnsm_params, extra={"del-mode": "drnsm"}))
            elif mth == "drnsm_nr":  # default: merge searches do not route through deleted nodes
                J.append(dict(common, method="drnsm_nr", params=rnsm_params,
                              extra={"del-mode": "drnsm", "route-deleted": "0"}))
            elif mth == "drnsm_bud":  # budgeted routing: at most 8 x ef dead expansions per merge search
                J.append(dict(common, method="drnsm_bud", params=rnsm_params,
                              extra={"del-mode": "drnsm", "route-deleted": "3"}))
    Path(out).write_text(json.dumps(J, indent=1))
    plan2.log(f"wrote {len(J)} jobs to {out}")


def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("make"); a.add_argument("--dataset"); a.add_argument("--pid"); a.add_argument("--pattern"); a.add_argument("--rate", type=int)
    b = sub.add_parser("jobs"); b.add_argument("--dataset"); b.add_argument("--settings"); b.add_argument("--rnsm-params")
    b.add_argument("--methods", default="rebuild_live,tomb,tomb_hm,lucene,consolidate"); b.add_argument("--out")
    x = ap.parse_args()
    if x.cmd == "make":
        print(make(x.dataset, x.pid, x.pattern, x.rate))
    else:
        jobs(x.dataset, x.settings.split(","), x.rnsm_params, x.methods.split(","), x.out)


if __name__ == "__main__":
    main()
