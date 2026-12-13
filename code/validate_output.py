"""Validate output.csv against the published contract. Read-only; never modifies the file.

Usage: python code/validate_output.py --output output.csv --requests dataset/marketing_requests.csv
Exit code 0 when every check passes.
"""
import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from agent.config import OUTPUT_HEADER  # noqa: E402

JSON_COLS = [c for c in OUTPUT_HEADER if c.endswith("_json")]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("output_path", nargs="?", help="output.csv path (same as --output)")
    ap.add_argument("--output", default="output.csv")
    ap.add_argument("--requests", default="dataset/marketing_requests.csv")
    a = ap.parse_args(argv)
    if a.output_path:
        a.output = a.output_path
    problems = []
    raw = Path(a.output).read_bytes()
    try:
        raw.decode("utf-8")
    except UnicodeDecodeError:
        problems.append("file is not valid UTF-8")
    if b"\r" in raw:
        problems.append("file contains CR characters (expected LF line endings)")
    with open(a.requests, encoding="utf-8", newline="") as fh:
        reqs = {r["case_id"]: r for r in csv.DictReader(fh)}
    with open(a.output, encoding="utf-8", newline="") as fh:
        rdr = csv.reader(fh)
        header = next(rdr)
        data = list(rdr)
    if header != OUTPUT_HEADER:
        problems.append("header mismatch: %s" % header)
    ids = [r[0] for r in data if r]
    if len(data) != len(reqs):
        problems.append("records %d != scored requests %d" % (len(data), len(reqs)))
    if len(set(ids)) != len(ids):
        problems.append("duplicate case_ids")
    if set(ids) != set(reqs):
        problems.append("case_id mismatch: missing %s, extra %s" % (sorted(set(reqs) - set(ids))[:10], sorted(set(ids) - set(reqs))[:10]))
    n_alloc_rows = 0
    for r in data:
        if len(r) != len(OUTPUT_HEADER):
            problems.append("%s: %d fields" % (r[0] if r else "?", len(r)))
            continue
        row = dict(zip(OUTPUT_HEADER, r))
        cid = row["case_id"]
        parsed = {}
        for k in JSON_COLS:
            cell = row[k]
            try:
                v = json.loads(cell)
            except ValueError:
                problems.append("%s %s: invalid JSON" % (cid, k))
                continue
            parsed[k] = v
            if not isinstance(v, list) or not all(isinstance(x, dict) for x in v):
                problems.append("%s %s: not an array of objects" % (cid, k))
            if "\n" in cell or cell != json.dumps(v, ensure_ascii=False, separators=(",", ":")):
                problems.append("%s %s: JSON not compact single-line" % (cid, k))
        try:
            unalloc = float(row["unallocated_budget_usd"])
        except ValueError:
            problems.append("%s: unallocated_budget_usd not numeric" % cid)
            continue
        if not row["rationale"].strip():
            problems.append("%s: empty rationale" % cid)
        allocs = parsed.get("allocations_json") or []
        if allocs:
            n_alloc_rows += 1
        try:
            total = sum(float(x["allocation_usd"]) for x in allocs)
        except (KeyError, TypeError, ValueError):
            problems.append("%s: allocation entries missing numeric allocation_usd" % cid)
            continue
        for x in allocs:
            if not x.get("ad_variant_id") or not isinstance(x.get("scope"), dict) or not x["scope"].get("scope_id"):
                problems.append("%s: allocation missing ad_variant_id or scope.scope_id" % cid)
        if cid in reqs:
            budget = float(reqs[cid]["budget_usd"])
            if abs(budget - total - unalloc) > 0.011:
                problems.append("%s: budget identity fails (%s - %s != %s)" % (cid, budget, total, unalloc))
            if total > budget + 1e-6:
                problems.append("%s: allocations exceed budget" % cid)
    print("records=%d unique_ids=%d rows_with_allocations=%d problems=%d" % (len(data), len(set(ids)), n_alloc_rows, len(problems)))
    for p in problems[:50]:
        print("  -", p)
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
