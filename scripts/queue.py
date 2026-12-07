"""Run a list of plan2 jobs on one or two lanes (one job per lane at a time).
Usage: python -m scripts.queue jobs.json [--lanes 0,1] [--deadline 2026-12-07T02:30:00Z]
--deadline: no job STARTS after this UTC time (running jobs finish); jobs not started are logged as
"NOT STARTED (deadline)". A file logs/STOP_QUEUE has the same effect at once (manual stop).
jobs.json: list of {"dataset","pid","method","params","seed","repeat","extra":{...},"keep_graph":bool,...}.
A failed job is logged and the queue continues (failures listed at the end)."""
import argparse, calendar, json, queue, threading, traceback, time
from pathlib import Path
from src import plan2

STOP = Path(__file__).resolve().parents[1] / "logs" / "STOP_QUEUE"


def deadline_epoch(s):
    return calendar.timegm(time.strptime(s, "%Y-%m-%dT%H:%M:%SZ")) if s else None


def may_start(now, deadline, stop_file=STOP):
    return not stop_file.exists() and (deadline is None or now < deadline)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("jobs"); ap.add_argument("--lanes", default="0,1")
    ap.add_argument("--deadline", default="")
    a = ap.parse_args()
    dl = deadline_epoch(a.deadline); skipped = []
    jobs = json.load(open(a.jobs)); q = queue.Queue()
    for j in jobs: q.put(j)
    failed = []
    def worker(lane):
        while True:
            try: j = q.get_nowait()
            except queue.Empty: return
            if not may_start(time.time(), dl):
                skipped.append(j); continue
            try:
                plan2.run(j["dataset"], j["pid"], j["method"], j.get("params", ""), j.get("seed", 100),
                          j.get("repeat", 0), lane, extra=j.get("extra"), force=j.get("force", False),
                          keep_graph=j.get("keep_graph", False), delete_pattern=j.get("delete_pattern", ""),
                          delete_rate=j.get("delete_rate", ""), round_=j.get("round", ""),
                          tag_suffix=j.get("tag_suffix", ""), deleted=j.get("deleted"),
                          gt_override=plan2.load_gt_override(j) if j.get("gt_file") else None)
            except Exception as e:
                failed.append((j, str(e)[-500:])); plan2.log(f"FAILED {j}: {e}"); traceback.print_exc()
    ts = [threading.Thread(target=worker, args=(int(l),)) for l in a.lanes.split(",")]
    for t in ts: t.start(); time.sleep(2)
    for t in ts: t.join()
    plan2.log(f"QUEUE DONE: {len(jobs)} jobs, {len(failed)} failed, {len(skipped)} not started (deadline/stop)")
    for j in skipped: plan2.log(f"  NOT STARTED (deadline): {j.get('dataset')}/{j.get('pid')}/{j.get('method')} {j.get('tag_suffix', '')}")
    for j, e in failed: plan2.log(f"  failed: {j} -> {e}")

if __name__ == "__main__":
    main()
