"""Per-case agent loop: tool use by the agent model (config.AGENT_MODEL) with closed-loop verification.

State machine per case:
  RETRIEVE/ANALYZE (tool calls) -> DRAFT (submit_plan) -> VERIFY
    -> errors: REVISE (errors returned as an is_error tool_result) -> VERIFY ...
    -> warnings only, first time: returned once as advice -> agent revises or resubmits
    -> clean (or warnings already shown): ACCEPT
  Turn/verification budget exhausted -> EXHAUSTED (the last submitted plan and its
  violations stay in the trace for review; writer.plan_for_output writes an empty
  allocation with the whole budget unallocated for any case that did not end ACCEPT
  with no verifier errors, so a rejected plan never reaches the CSV).

The message history is append-only (thinking blocks are passed back unchanged).
"""
import csv
import json
import time
import traceback

from . import config, llm, verifier
from .data import CaseView
from .tools import SUBMIT_TOOL, TOOL_DEFS, ToolError, Toolbox
from .writer import empty_plan

_SYSTEM_CACHE = {}


def _example_block(data_dir, case_ids=("case_01", "case_636")):
    reqs = {}
    with open(data_dir / "sample_marketing_requests.csv", encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            reqs[r["case_id"]] = r
    outs = {}
    with open(data_dir / "sample_output.csv", encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            outs[r["case_id"]] = r
    parts = []
    for cid in case_ids:
        if cid not in reqs or cid not in outs:
            continue
        q = reqs[cid]
        o = outs[cid]
        plan = {
            "allocations": json.loads(o["allocations_json"]),
            "unallocated_budget_usd": json.loads(o["unallocated_budget_usd"]),
            "decision_metrics": json.loads(o["decision_metrics_json"]),
            "creative_recommendations": json.loads(o["creative_recommendations_json"]),
            "comparisons": json.loads(o["comparisons_json"]),
            "evidence_refs": json.loads(o["evidence_refs_json"]),
            "rationale": o["rationale"],
        }
        parts.append("## Example %s\nRequest: %s\nsubmit_plan input: %s" % (
            cid, json.dumps(q, ensure_ascii=False, separators=(",", ":")),
            json.dumps(plan, ensure_ascii=False, separators=(",", ":"))))
    return "\n\n".join(parts)


EXAMPLE_CASES = ("case_01", "case_636")


def system_prompt(data_dir):
    key = str(data_dir)
    if key not in _SYSTEM_CACHE:
        text = (config.PROMPTS_DIR / "system.md").read_text(encoding="utf-8")
        _SYSTEM_CACHE[key] = text.replace("{{EXAMPLES}}", _example_block(data_dir, EXAMPLE_CASES))
    return _SYSTEM_CACHE[key]


def _request_message(req):
    fields = ["case_id", "campaign_id", "question", "as_of", "decision_deadline", "budget_usd", "objective",
              "success_event", "outcome_value_usd", "incentive_cost_usd", "secondary_metric", "secondary_operator",
              "secondary_limit_pct"]
    body = {k: req.get(k) for k in fields}
    return ("New client request (evidence cutoff as_of=%s). Retrieve the evidence with your tools, decide the plan, "
            "and finish by calling submit_plan.\n%s" % (req["as_of"], json.dumps(body, ensure_ascii=False, indent=1)))


def _blocks_to_dicts(content):
    out = []
    for b in content:
        if hasattr(b, "model_dump"):
            out.append(b.model_dump(mode="json", exclude_none=True))
        else:
            out.append(b)
    return out


def run_case(store, req, trace_path=None):
    """Run the agent on one request. Returns a result dict with the plan and trace."""
    view = CaseView(store, req)
    tb = Toolbox(store, view)
    system = [{"type": "text", "text": system_prompt(store.data_dir), "cache_control": {"type": "ephemeral"}}]
    messages = [{"role": "user", "content": _request_message(req)}]
    trace = {"case_id": req["case_id"], "model": config.AGENT_MODEL, "effort": config.AGENT_EFFORT,
             "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "events": []}
    state = "RETRIEVE"
    plan = None
    accepted = False
    verify_rounds = 0
    nudges = 0
    shown_warnings = set()
    last_errors, last_warnings = [], []
    turns = 0
    clean_verified = False   # last verification had zero errors (warnings were shown)
    try:
        while turns < config.MAX_TURNS:
            turns += 1
            resp = None
            for attempt in range(1 + config.REFUSAL_RETRIES):
                resp = llm.create("agent", config.AGENT_MODEL, case_id=req["case_id"],
                                  max_tokens=config.AGENT_MAX_TOKENS,
                                  thinking={"type": "adaptive"},
                                  output_config={"effort": config.AGENT_EFFORT},
                                  cache_control={"type": "ephemeral"},
                                  system=system, tools=TOOL_DEFS, messages=messages)
                if resp.stop_reason != "refusal":
                    break
                # A refused turn is discarded (not appended) and the same request is retried.
                trace["events"].append({"turn": turns, "note": "refusal; retrying (attempt %d)" % (attempt + 1),
                                        "details": str(getattr(resp, "stop_details", None))[:300]})
            messages.append({"role": "assistant", "content": resp.content})
            texts = [b.text for b in resp.content if getattr(b, "type", "") == "text" and b.text.strip()]
            calls = [b for b in resp.content if getattr(b, "type", "") == "tool_use"]
            trace["events"].append({"turn": turns, "state": state, "stop_reason": resp.stop_reason,
                                    "text": texts, "tool_calls": [{"id": c.id, "name": c.name, "input": c.input} for c in calls],
                                    "usage": resp.usage.model_dump() if getattr(resp, "usage", None) else None})
            if resp.stop_reason == "refusal":
                trace["events"].append({"turn": turns, "note": "refusal", "details": str(getattr(resp, "stop_details", None))})
                break
            if not calls:
                if clean_verified and plan is not None:
                    # The agent chose not to change a plan that already passed verification with
                    # warnings only: the warnings are treated as acknowledged and the plan is accepted.
                    state = "ACCEPT"
                    accepted = True
                    trace["events"].append({"turn": turns, "note": "accepted: warnings acknowledged without resubmission"})
                    break
                if nudges >= config.MAX_NUDGES:
                    break
                nudges += 1
                messages.append({"role": "user", "content": "Continue: use the tools as needed and finish by calling submit_plan."})
                continue
            results = []
            for c in calls:
                if c.name == SUBMIT_TOOL:
                    state = "VERIFY"
                    verify_rounds += 1
                    plan = dict(c.input or {})
                    errs, warns = verifier.verify(view, plan)
                    # Evidence coverage (not a decision rule): eligible case scopes whose performance was never
                    # retrieved. The agent decides whether they matter; it must look before ruling them out.
                    unseen = sorted(s["scope_id"] for s in view.case_scopes()
                                    if s["eligible"] == 1 and s["scope_id"] not in tb.perf_scopes)
                    if unseen:
                        warns = warns + ["eligible case scopes never examined with get_scope_performance: %s; retrieve "
                                         "them and record them in decision_metrics before ruling them in or out" % unseen]
                    last_errors, last_warnings = errs, warns
                    clean_verified = not errs
                    new_warns = [w for w in warns if w not in shown_warnings]
                    rec = {"turn": turns, "state": "VERIFY", "round": verify_rounds, "errors": errs, "warnings": warns}
                    trace["events"].append(rec)
                    if errs:
                        state = "REVISE"
                        msg = ("Verification failed (round %d). Fix every error and call submit_plan again.\nERRORS:\n- %s%s" %
                               (verify_rounds, "\n- ".join(errs),
                                ("\nWARNINGS:\n- " + "\n- ".join(warns)) if warns else ""))
                        results.append({"type": "tool_result", "tool_use_id": c.id, "content": msg, "is_error": True})
                    elif new_warns and verify_rounds < config.MAX_VERIFY_ROUNDS:
                        shown_warnings.update(warns)
                        state = "REVISE"
                        msg = ("No errors, but the plan is NOT accepted yet. Review these warnings once, then call submit_plan "
                               "again: revised, or unchanged if the warnings are intended.\nWARNINGS:\n- %s" % "\n- ".join(new_warns))
                        results.append({"type": "tool_result", "tool_use_id": c.id, "content": msg})
                    else:
                        state = "ACCEPT"
                        accepted = True
                        results.append({"type": "tool_result", "tool_use_id": c.id, "content": "Plan accepted."})
                else:
                    try:
                        out = tb.run(c.name, c.input)
                        results.append({"type": "tool_result", "tool_use_id": c.id, "content": out})
                    except ToolError as exc:
                        results.append({"type": "tool_result", "tool_use_id": c.id, "content": "Error: %s" % exc, "is_error": True})
                    except Exception as exc:  # tool bug: report to the model, keep going
                        results.append({"type": "tool_result", "tool_use_id": c.id,
                                        "content": "Error: %s: %s" % (type(exc).__name__, exc), "is_error": True})
                        trace["events"].append({"turn": turns, "tool_exception": traceback.format_exc()})
                    if state == "RETRIEVE" and c.name not in ("get_brief", "list_case_scopes", "list_campaign_ads"):
                        state = "ANALYZE"
            messages.append({"role": "user", "content": results})
            if accepted:
                break
            if verify_rounds >= config.MAX_VERIFY_ROUNDS and last_errors:
                break
    except Exception as exc:
        fatal = exc
        trace["events"].append({"fatal": "%s: %s" % (type(exc).__name__, exc), "traceback": traceback.format_exc()})
    else:
        fatal = None

    if accepted:
        final_state = "ACCEPT"
    else:
        final_state = "EXHAUSTED"
        if plan is None:
            plan = empty_plan(req, "no plan submitted")
    trace.update({
        "final_state": final_state,
        "turns": turns,
        "verify_rounds": verify_rounds,
        "final_errors": last_errors if not accepted else [],
        "final_warnings": last_warnings,
        "retrieved_ids": sorted(tb.retrieved),
        "plan": plan,
        "finished": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "messages": [{"role": m["role"], "content": _blocks_to_dicts(m["content"]) if isinstance(m["content"], list) else m["content"]}
                     for m in messages],
    })
    if trace_path:
        trace_path.parent.mkdir(parents=True, exist_ok=True)
        # An infrastructure failure (API/network) before acceptance is not a result:
        # keep its trace aside and raise so the case is rerun on the next invocation.
        target = trace_path if (fatal is None or accepted) else trace_path.with_name(trace_path.stem + ".failed.json")
        tmp = target.with_suffix(".tmp")
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(trace, fh, ensure_ascii=False, indent=1, default=str)
        tmp.replace(target)
    if fatal is not None and not accepted:
        raise RuntimeError("case %s failed: %s" % (req["case_id"], fatal))
    return trace
