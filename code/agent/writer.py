"""output.csv writer: exact header, compact single-line JSON, UTF-8, LF line endings."""
import csv
import json

from .config import OUTPUT_HEADER


def _compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def _num(x):
    if isinstance(x, float) and x.is_integer():
        return int(x)
    return x


def empty_plan(req, reason):
    """Fallback plan: nothing funded, the whole budget unallocated."""
    return {
        "allocations": [],
        "unallocated_budget_usd": req["budget_usd"] or 0,
        "decision_metrics": [],
        "creative_recommendations": [],
        "comparisons": [],
        "evidence_refs": [{"source_id": req["case_id"], "detail": "Request budget %s; no verified plan produced." % req["budget_usd"]}],
        "rationale": "No plan passed verification (%s), so the full budget stays unallocated pending review." % reason,
    }


def plan_for_output(req, trace):
    """The plan to write for a case: the agent's plan only if the loop accepted it with no verifier errors.

    Any other ending (EXHAUSTED, a rejected plan, missing plan) falls back to empty_plan, so a plan
    the verifier rejected is never written to the CSV.
    """
    plan = trace.get("plan")
    if trace.get("final_state") == "ACCEPT" and not trace.get("final_errors") and isinstance(plan, dict):
        return plan
    errs = trace.get("final_errors") or []
    reason = "loop ended %s%s" % (trace.get("final_state") or "without a result",
                                  "; last verifier errors: %s" % "; ".join(errs[:3]) if errs else "")
    return empty_plan(req, reason)


def plan_to_row(case_id, plan):
    def arr(k):
        v = plan.get(k)
        return v if isinstance(v, list) else []
    return [
        case_id,
        _compact(arr("allocations")),
        _compact(_num(plan.get("unallocated_budget_usd"))),
        _compact(arr("decision_metrics")),
        _compact(arr("creative_recommendations")),
        _compact(arr("comparisons")),
        _compact(arr("evidence_refs")),
        " ".join(str(plan.get("rationale") or "").split()),
    ]


def write_csv(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(OUTPUT_HEADER)
        for r in rows:
            w.writerow(r)
