"""Run the campaign-allocation agent over a request file and write output.csv.

Usage:
  python code/main.py --requests dataset/marketing_requests.csv --out output.csv --run-id final

Requires ANTHROPIC_API_KEY in the environment. Finished cases are checkpointed under
code/runs/<run-id>/cases/, so an interrupted run resumes without repeating work.
"""
import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from agent import config, telemetry  # noqa: E402
from agent.data import DataStore, load_requests, normalize_request  # noqa: E402
from agent.envfile import load_dotenv  # noqa: E402
from agent.loop import run_case  # noqa: E402
from agent.writer import plan_for_output, plan_to_row, write_csv  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--requests", default=str(config.DEFAULT_DATA_DIR / "marketing_requests.csv"))
    ap.add_argument("--data-dir", default=str(config.DEFAULT_DATA_DIR))
    ap.add_argument("--out", default=str(config.CODE_DIR.parent / "output.csv"))
    ap.add_argument("--run-id", default="final")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--cases", default="", help="comma-separated case_ids to run (default: all)")
    ap.add_argument("--limit", type=int, default=0, help="only the first N requests (debugging)")
    ap.add_argument("--rerun", action="store_true", help="ignore checkpoints and rerun selected cases")
    args = ap.parse_args(argv)
    load_dotenv(config.CODE_DIR / ".env", config.CODE_DIR.parent / ".env", Path.cwd() / ".env")

    data_dir = Path(args.data_dir).resolve()
    store = DataStore(data_dir)
    reqs = [normalize_request(r) for r in load_requests(args.requests)]
    if args.cases:
        wanted = set(c.strip() for c in args.cases.split(",") if c.strip())
        reqs = [r for r in reqs if r["case_id"] in wanted]
    if args.limit:
        reqs = reqs[: args.limit]

    run_dir = config.RUNS_DIR / args.run_id
    cases_dir = run_dir / "cases"
    cases_dir.mkdir(parents=True, exist_ok=True)
    telemetry.set_path(run_dir / "usage.jsonl")
    meta = {"run_id": args.run_id, "requests_file": str(args.requests), "n_requests": len(reqs),
            "agent_model": config.AGENT_MODEL, "agent_effort": config.AGENT_EFFORT,
            "vision_model": config.VISION_MODEL, "judge_model": config.JUDGE_MODEL,
            "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    with open(run_dir / "run_meta.json", "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=1)

    todo = [r for r in reqs if args.rerun or not (cases_dir / ("%s.json" % r["case_id"])).exists()]
    print("requests=%d to_run=%d workers=%d run=%s" % (len(reqs), len(todo), args.workers, run_dir), flush=True)
    t0 = time.time()
    done = 0
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futs = {pool.submit(run_case, store, r, cases_dir / ("%s.json" % r["case_id"])): r["case_id"] for r in todo}
        for fut in as_completed(futs):
            cid = futs[fut]
            done += 1
            try:
                tr = fut.result()
                print("[%d/%d] %s %s turns=%s verify=%s errors=%d (%.0fs)" % (
                    done, len(todo), cid, tr["final_state"], tr["turns"], tr["verify_rounds"],
                    len(tr.get("final_errors") or []), time.time() - t0), flush=True)
            except Exception as exc:  # recorded; the case is rerun on the next invocation
                print("[%d/%d] %s FAILED %s: %s" % (done, len(todo), cid, type(exc).__name__, exc), flush=True)

    rows, missing = [], []
    for r in reqs:
        p = cases_dir / ("%s.json" % r["case_id"])
        if not p.exists():
            missing.append(r["case_id"])
            continue
        with open(p, encoding="utf-8") as fh:
            tr = json.load(fh)
        rows.append(plan_to_row(r["case_id"], plan_for_output(r, tr)))
    if missing:
        print("NOT WRITING %s: %d cases have no result yet (rerun to resume): %s" % (args.out, len(missing), missing[:20]))
        return 1
    out = Path(args.out)
    if (args.cases or args.limit) and out.resolve() == (config.CODE_DIR.parent / "output.csv").resolve():
        # A subset run must never replace the full submission file.
        out = run_dir / "subset_output.csv"
        print("subset run: writing %s instead of %s" % (out, args.out))
    write_csv(out, rows)
    args.out = str(out)
    print("wrote %s with %d rows" % (args.out, len(rows)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
