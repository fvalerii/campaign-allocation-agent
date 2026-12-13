"""Evaluator for the campaign-allocation agent.

Reviews every scored case from evidence retrieval to the recommendation and writes
evaluation/evaluation.md (one verdict per case_id) and evaluation/usage_report.md
(token and cost report for the run).

Usage:
  python code/evaluation/main.py --run-id final --output output.csv --requests dataset/marketing_requests.csv
  python code/evaluation/main.py --run-id sample --output code/runs/sample_output.csv \
      --requests dataset/sample_marketing_requests.csv --compare dataset/sample_output.csv

Checks per case (deterministic, independent re-run of the shared verifier plus trace analysis):
  Evidence  - brief, case scopes, scope performance, ad limits (and A/B tests when the case has any) were
              retrieved; every cited source id exists, belongs to this case/campaign, was visible at as_of
              and was actually returned to the agent by a tool.
  Reasoning - decision metrics recompute from the visible records; comparison ids/arms are real; a single
              element is credited only from isolated tests; test cost / budget / deadline fields are present
              and consistent when the request prices a test; creative timestamps fall inside the clip and
              quoted copy exists.
  Decision  - eligibility, scope caps, ad limits, budget identity, secondary limit for funded placements,
              and an independent objective-fit check (is a better eligible, limit-passing, confirmed option
              left unfunded while budget stays unallocated?).
  Judge     - optional LLM rubric (Haiku 5.5): does the plan answer the specific question and do creative
              and test claims follow from the evidence?
"""
import argparse
import csv
import json
import re
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from agent import calc, config, llm, telemetry, verifier  # noqa: E402
from agent.creatives import CACHE_PATH  # noqa: E402
from agent.data import CaseView, DataStore, load_requests, normalize_request  # noqa: E402
from agent.envfile import load_dotenv  # noqa: E402

PRICE_RE = re.compile(r"(per arm|each arm|for each arm|one-time|fee|\$\s?\d+[^.]*\barms?\b)", re.I)
DATE_RE = re.compile(r"(result|read|readout|decision|use the result|in time|before|by)\b[^.]*\b(20\d\d-\d\d-\d\d|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", re.I)
TS_RE = re.compile(r"(\d{1,2}):(\d{2}(?:\.\d+)?)")


def _plan_from_row(row):
    def j(k):
        try:
            return json.loads(row[k])
        except (ValueError, KeyError, TypeError):
            return None
    try:
        unalloc = json.loads(row["unallocated_budget_usd"])
    except (ValueError, KeyError):
        unalloc = None
    return {"allocations": j("allocations_json"), "unallocated_budget_usd": unalloc,
            "decision_metrics": j("decision_metrics_json"), "creative_recommendations": j("creative_recommendations_json"),
            "comparisons": j("comparisons_json"), "evidence_refs": j("evidence_refs_json"), "rationale": row.get("rationale")}


def _tool_calls(trace):
    calls = []
    for e in trace.get("events", []):
        for c in e.get("tool_calls", []) or []:
            calls.append((e.get("turn"), c["name"], c.get("input") or {}))
    return calls


def _creative_cache():
    if CACHE_PATH.exists():
        with open(CACHE_PATH, encoding="utf-8") as fh:
            return json.load(fh).get("entries", {})
    return {}


LQ, RQ = chr(0x201C), chr(0x201D)
LSQ, RSQ = chr(0x2018), chr(0x2019)
# Single-quoted span: opening quote not preceded by a letter/digit, closing quote not followed by one
# (so apostrophes such as "We've" do not end the span).
SQ_RE = re.compile("(?<![A-Za-z0-9])['" + LSQ + "].*?['" + RSQ + "](?![A-Za-z0-9])")


def _quoted_spans(text):
    """Quoted passages in text, pairing quotes in order (never a closing quote with the next opening one)."""
    text = text or ""
    spans = []
    parts = text.split('"')
    spans += [p for i, p in enumerate(parts) if i % 2 == 1 and i < len(parts) - 1]
    spans += re.findall(LQ + "([^" + LQ + RQ + "]*)" + RQ, text)
    return spans


def _strip_quotes(text):
    """Text with every quoted passage removed (quoted on-screen text such as '11:10' is not a timestamp)."""
    text = re.sub(LQ + "[^" + LQ + RQ + "]*" + RQ, " ", text or "")
    parts = text.split('"')
    text = " ".join(p for i, p in enumerate(parts) if i % 2 == 0 or i == len(parts) - 1)
    return SQ_RE.sub(" ", text)


def _ts_seconds(text):
    out = []
    for m in TS_RE.finditer(_strip_quotes(text)):
        out.append(int(m.group(1)) * 60 + float(m.group(2)))
    return out


def _norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def objective_oracle(view):
    """Independent evaluator-side ranking of fundable options (used only to grade, never by the agent)."""
    req = view.req
    st = view.store
    opts = []
    for s in view.case_scopes():
        if s["eligible"] != 1:
            continue
        ads = sorted({d["ad_id"] for d in view.deliveries_for_scopes([s["scope_id"]])})
        for ad_id in ads:
            ad = st.ads.get(ad_id)
            if not ad or ad["ad_source"] != "campaign" or ad["campaign_id"] != view.campaign_id:
                continue
            p = view.pooled_ad_scope(ad_id, s["scope_id"])
            if p["outcome_status"] != "confirmed" or p["secondary_status"] != "confirmed":
                continue
            if not calc.meets_limit(p["secondary_rate_pct"], req["secondary_operator"], req["secondary_limit_pct"]):
                continue
            cap = s["max_spend_usd"]
            lim = view.current_limit(s["scope_id"], ad_id)
            if lim and lim["max_spend_usd"] is not None:
                cap = lim["max_spend_usd"] if cap is None else min(cap, lim["max_spend_usd"])
            if cap is not None and cap <= 0:
                continue
            if req["objective"] == "cost_per_outcome":
                score = -(p["cost_per_outcome_usd"] if p["cost_per_outcome_usd"] is not None else 1e9)
            elif req["objective"] == "net_value" and req.get("outcome_value_usd") is not None:
                nv = calc.net_value(p["qualifying_outcomes"], req["outcome_value_usd"], p["spend_usd"], req.get("incentive_cost_usd") or 0)
                score = (nv or 0) / p["spend_usd"] if p["spend_usd"] else 0
            else:
                score = p["qualifying_outcomes"] or 0
            opts.append({"ad_id": ad_id, "scope_id": s["scope_id"], "cap": cap, "score": score, "pooled": p})
    return opts


def evaluate_case(store, req, row, trace, cache_entries):
    view = CaseView(store, req)
    res = {"case_id": req["case_id"], "evidence": [], "reasoning": [], "decision": [], "steps": [], "notes": []}
    ev_f, ev_w = res["evidence"], []
    re_f, re_w = res["reasoning"], []
    de_f, de_w = res["decision"], []
    if row is None:
        de_f.append("no output row")
        return _finish(res, ev_w, re_w, de_w)
    plan = _plan_from_row(row)
    errs, warns = verifier.verify(view, plan)
    for e in errs:
        if e.startswith("evidence_refs"):
            ev_f.append(e)
        elif e.startswith(("comparisons", "creative_recommendations")) or "status confirmed" in e or "meets_limit is" in e:
            re_f.append(e)
        else:
            de_f.append(e)
    for w in warns:
        if "cite" in w or "evidence_refs" in w:
            ev_w.append(w)
        elif w.startswith(("decision_metrics", "comparisons")):
            re_w.append(w)
        else:
            de_w.append(w)

    # ---------------------------------------------------------- evidence (trace)
    if trace is None:
        ev_f.append("no agent trace for this case")
    else:
        calls = _tool_calls(trace)
        names = Counter(n for _, n, _ in calls)
        res["steps"] = ["t%s:%s" % (t, n) for t, n, _ in calls]
        res["final_state"] = trace.get("final_state")
        res["turns"] = trace.get("turns")
        res["verify_rounds"] = trace.get("verify_rounds")
        if trace.get("final_state") != "ACCEPT":
            de_f.append("agent loop ended %s without an accepted plan" % trace.get("final_state"))
        for need in ("get_brief", "list_case_scopes", "get_scope_performance", "get_ad_limits"):
            if not names.get(need):
                ev_f.append("did not call %s" % need)
        eligible = {s["scope_id"] for s in view.case_scopes() if s["eligible"] == 1}
        perf_scopes = set()
        for _, n, inp in calls:
            if n == "get_scope_performance":
                perf_scopes.update(inp.get("scope_ids") or [])
        missing = sorted(eligible - perf_scopes)
        if missing:
            ev_f.append("eligible scopes never examined: %s" % missing)
        visible_cmps = [c for c in view.comparisons_for_case() if view.comparison_visible(c)]
        if visible_cmps and not names.get("get_ab_tests"):
            ev_f.append("case has completed comparisons %s but get_ab_tests was not called" % visible_cmps)
        retrieved = set(trace.get("retrieved_ids") or [])
        retrieved.update([req["case_id"], req["campaign_id"]])
        for ref in plan.get("evidence_refs") or []:
            sid = ref.get("source_id") if isinstance(ref, dict) else None
            if sid and store.id_kind(sid) not in (None, "brief", "media") and sid not in retrieved:
                ev_w.append("cites %s, which no tool returned to the agent" % sid)

    # ---------------------------------------------------------- reasoning extras
    q = req.get("question") or ""
    comps = plan.get("comparisons") or []
    if PRICE_RE.search(q):
        priced = [c for c in comps if isinstance(c, dict) and c.get("status") == "proposed" and "estimated_cost_usd" in c]
        if not priced:
            re_w.append("request prices a test but no proposed comparison reports estimated_cost_usd / available_for_test_usd / fits_budget")
    for i, r in enumerate(plan.get("creative_recommendations") or []):
        if not isinstance(r, dict):
            continue
        ad_id = r.get("ad_variant_id")
        ref = str(r.get("reference") or "")
        if ad_id and ad_id in store.ads:
            ad = store.ads[ad_id]
            secs = _ts_seconds(ref)
            if secs and (ad.get("media_path") or "").endswith(".mp4"):
                durs = [e.get("duration_s") for k, e in cache_entries.items() if k.startswith(ad_id + "|") and e.get("duration_s")]
                if durs and max(secs) > max(durs) + 0.5:
                    re_f.append("creative_recommendations[%d]: timestamp %s beyond clip length %.1fs" % (i, ref, max(durs)))
            # Quotes may come from any ad of the same campaign (e.g. "test the line from ad_153"),
            # so search the copy, CTA and inspected media of every campaign ad.
            camp_ads = [a for a in store.ads.values() if a.get("campaign_id") == ad.get("campaign_id")] or [ad]
            camp_ids = {a["ad_id"] for a in camp_ads}
            hay = _norm(" ".join((a.get("ad_copy") or "") + " " + (a.get("cta") or "") for a in camp_ads))
            desc = _norm(json.dumps([e.get("description") for k, e in cache_entries.items() if k.split("|", 1)[0] in camp_ids],
                                    ensure_ascii=False))
            for qt in _quoted_spans(ref):
                nq = _norm(qt)
                if len(nq) < 8:
                    continue
                if nq not in hay and nq not in desc:
                    re_w.append("creative_recommendations[%d]: quoted text not found in the campaign's ad copy or inspected media: %s" % (i, qt[:60]))

    # ---------------------------------------------------------- decision: objective fit
    opts = objective_oracle(view)
    alloc = defaultdict(float)
    for a in plan.get("allocations") or []:
        if isinstance(a, dict) and isinstance(a.get("scope"), dict):
            alloc[(a.get("ad_variant_id"), a["scope"].get("scope_id"))] += float(a.get("allocation_usd") or 0)
    funded_pairs = set(alloc)
    unalloc = plan.get("unallocated_budget_usd") or 0
    by_scope_best = {}
    for o in opts:
        b = by_scope_best.get(o["scope_id"])
        if b is None or o["score"] > b["score"]:
            by_scope_best[o["scope_id"]] = o
    if isinstance(unalloc, (int, float)) and unalloc > 0.5:
        for sid, best in sorted(by_scope_best.items()):
            scope_spend = sum(v for (ad, s), v in alloc.items() if s == sid)
            room = (best["cap"] - scope_spend) if best["cap"] is not None else unalloc
            if scope_spend == 0 and room > 0.5:
                de_w.append("budget left unallocated while %s @ %s (eligible, confirmed, within limit) was not funded" % (best["ad_id"], sid))
    opt_pairs = {(o["ad_id"], o["scope_id"]): o for o in opts}
    for (ad, sid) in funded_pairs:
        mine = opt_pairs.get((ad, sid))
        if mine is None:
            continue
        for o in opts:
            if o["scope_id"] != sid or o["ad_id"] == ad or o["score"] <= mine["score"] + 1e-9:
                continue
            # a better option is only skipped if it still had room under its own ad cap
            own_cap = o["cap"]
            lim = view.current_limit(sid, o["ad_id"])
            if lim and lim["max_spend_usd"] is not None:
                own_cap = lim["max_spend_usd"]
            room = (own_cap - alloc.get((o["ad_id"], sid), 0.0)) if own_cap is not None else 1.0
            if room > 0.5:
                de_w.append("funded %s @ %s although %s scores better on %s in that scope and had room" %
                            (ad, sid, o["ad_id"], req["objective"]))
                break
    res["oracle_options"] = len(opts)
    return _finish(res, ev_w, re_w, de_w)


def _finish(res, ev_w, re_w, de_w):
    def axis(fails, warns):
        return "FAIL" if fails else ("WARN" if warns else "PASS")
    res["evidence_verdict"] = axis(res["evidence"], ev_w)
    res["reasoning_verdict"] = axis(res["reasoning"], re_w)
    res["decision_verdict"] = axis(res["decision"], de_w)
    res["evidence_warn"], res["reasoning_warn"], res["decision_warn"] = ev_w, re_w, de_w
    vs = [res["evidence_verdict"], res["reasoning_verdict"], res["decision_verdict"]]
    res["verdict"] = "FAIL" if "FAIL" in vs else ("WARN" if "WARN" in vs else "PASS")
    return res


JUDGE_SYSTEM = """You audit a media-plan recommendation produced by an AI agent. Judge only from the request and the plan JSON given.
Return one JSON object: {"answers_question": "PASS|WARN|FAIL", "claims_supported": "PASS|WARN|FAIL", "test_design": "PASS|WARN|FAIL|NA", "comment": "<= 40 words"}.
answers_question: does the plan address every part of the specific question (amounts, places, explanations asked for)?
claims_supported: do the rationale/finding/creative claims follow from the numbers and records the plan cites (no invented evidence)?
test_design: if a test is proposed or analyzed, does it vary one element, hold the rest fixed, and state a decision rule using the primary metric and the secondary limit? Require cost / budget fit only when the request gives test prices, and timing only when the request gives a date for using the test result. Do not require sample sizes or significance thresholds unless the request asks. NA if no test.
Calibration notes: historical spend above a booking cap is not a conflict (caps apply to new spend). Proposed tests are plans for later, so they need not settle before today's decision deadline. Record ids like ad_123 or scope_45 are real if the plan cites them; do not flag them as invented. Grade WARN only for a concrete, checkable problem, and FAIL only for a wrong number, a violated limit or an unanswered core question."""


def judge_case(req, row):
    payload = {"request": {k: req.get(k) for k in ("case_id", "question", "as_of", "decision_deadline", "budget_usd", "objective",
                                                     "secondary_metric", "secondary_operator", "secondary_limit_pct")},
               "plan": {k: row.get(k) for k in config.OUTPUT_HEADER if k != "case_id"}}
    resp = llm.create("judge", config.JUDGE_MODEL, case_id=req["case_id"], use_fallbacks=False,
                      max_tokens=config.JUDGE_MAX_TOKENS, output_config={"effort": config.JUDGE_EFFORT},
                      system=JUDGE_SYSTEM, messages=[{"role": "user", "content": json.dumps(payload, ensure_ascii=False)}])
    text = llm.text_of(resp)
    m = re.search(r"\{.*\}", text, re.S)
    try:
        return json.loads(m.group(0)) if m else {"comment": text[:200]}
    except ValueError:
        return {"comment": text[:200]}


def compare_gold(store, reqs, rows, gold_rows):
    """Sample calibration against the worked plans."""
    out = []
    for cid, req in reqs.items():
        g = gold_rows.get(cid)
        r = rows.get(cid)
        if g is None or r is None:
            continue
        gp, rp = _plan_from_row(g), _plan_from_row(r)

        def aset(p):
            return {(a["ad_variant_id"], a["scope"]["scope_id"]) for a in p["allocations"] or []}

        def amap(p):
            m = defaultdict(float)
            for a in p["allocations"] or []:
                m[(a["ad_variant_id"], a["scope"]["scope_id"])] += float(a["allocation_usd"])
            return dict(m)
        gm, rm = amap(gp), amap(rp)
        gdm = {(m["ad_variant_id"], m["scope"]["scope_id"]): m for m in gp["decision_metrics"] or []}
        rdm = {(m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id")): m for m in rp["decision_metrics"] or [] if isinstance(m, dict)}
        common = set(gdm) & set(rdm)
        pv = sum(1 for k in common if _close(gdm[k]["primary"].get("value"), rdm[k].get("primary", {}).get("value")))
        sv = sum(1 for k in common if _close(gdm[k]["secondary"].get("value"), rdm[k].get("secondary", {}).get("value")))
        gst = sorted(c.get("status") for c in gp["comparisons"] or [])
        rst = sorted(c.get("status") for c in rp["comparisons"] or [] if isinstance(c, dict))
        out.append({
            "case_id": cid,
            "alloc_set_match": aset(gp) == aset(rp),
            "alloc_amount_match": set(gm) == set(rm) and all(abs(gm[k] - rm[k]) < 0.51 for k in gm),
            "unallocated_match": _close(gp["unallocated_budget_usd"], rp["unallocated_budget_usd"], 0.51),
            "dm_coverage": round(len(common) / len(gdm), 2) if gdm else 1.0,
            "dm_primary_match": round(pv / len(common), 2) if common else None,
            "dm_secondary_match": round(sv / len(common), 2) if common else None,
            "comparison_status_match": gst == rst,
            "gold_alloc": sorted("%s@%s:%g" % (k[0], k[1], v) for k, v in gm.items()),
            "agent_alloc": sorted("%s@%s:%g" % (k[0], k[1], v) for k, v in rm.items()),
            "gold_unalloc": gp["unallocated_budget_usd"], "agent_unalloc": rp["unallocated_budget_usd"],
        })
    return out


def _close(a, b, tol=0.011):
    if a is None and b is None:
        return True
    try:
        return abs(float(a) - float(b)) <= tol
    except (TypeError, ValueError):
        return False


def contract_checks(output_path, reqs):
    issues = []
    raw = Path(output_path).read_bytes()
    if b"\r\n" in raw:
        issues.append("CRLF line endings found")
    try:
        raw.decode("utf-8")
    except UnicodeDecodeError:
        issues.append("not valid UTF-8")
    with open(output_path, encoding="utf-8", newline="") as fh:
        rdr = csv.reader(fh)
        header = next(rdr)
        data = list(rdr)
    if header != config.OUTPUT_HEADER:
        issues.append("header mismatch: %s" % header)
    ids = [r[0] for r in data]
    if len(data) != len(reqs):
        issues.append("record count %d != requests %d" % (len(data), len(reqs)))
    if set(ids) != set(reqs):
        issues.append("case_id set differs: missing %s extra %s" % (sorted(set(reqs) - set(ids))[:10], sorted(set(ids) - set(reqs))[:10]))
    if len(set(ids)) != len(ids):
        issues.append("duplicate case_ids")
    for r in data:
        row = dict(zip(header, r))
        for k in header:
            if k.endswith("_json"):
                cell = row[k]
                if "\n" in cell:
                    issues.append("%s %s: multi-line JSON" % (row["case_id"], k))
                try:
                    v = json.loads(cell)
                except ValueError:
                    issues.append("%s %s: invalid JSON" % (row["case_id"], k))
                    continue
                if not isinstance(v, list) or not all(isinstance(x, dict) for x in v):
                    issues.append("%s %s: not an array of objects" % (row["case_id"], k))
                if cell != json.dumps(v, ensure_ascii=False, separators=(",", ":")):
                    issues.append("%s %s: JSON not compact" % (row["case_id"], k))
    return {"records": len(data), "issues": issues}


def write_evaluation_md(path, run_id, results, contract, calib, judge_on):
    counts = Counter(r["verdict"] for r in results)
    lines = ["# Evaluation report", "",
             "Run: `%s`. Generated %s by `evaluation/main.py`." % (run_id, time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())), "",
             "Each case is reviewed on three axes. **Evidence**: did the agent retrieve the brief, the case scopes, scope "
             "performance, ad limits and any completed comparisons, and does every cited record exist, belong to the case "
             "and fall within the `as_of` cutoff? **Reasoning**: do metrics recompute from the visible records, are "
             "comparisons and test feasibility correct, and are creative references real? **Decision**: does the plan respect "
             "eligibility, caps, budget and the secondary limit, and fit the client's objective? FAIL = a hard constraint or "
             "contract violation; WARN = a soft issue worth review; PASS = no issue found. The deterministic checks reuse "
             "`agent/verifier.py` independently of the agent loop; the objective-fit check uses an evaluator-only ranking.", "",
             "## Summary", "",
             "| Verdict | Cases |", "| --- | --- |"]
    for v in ("PASS", "WARN", "FAIL"):
        lines.append("| %s | %d |" % (v, counts.get(v, 0)))
    lines.append("")
    for ax in ("evidence", "reasoning", "decision"):
        c = Counter(r[ax + "_verdict"] for r in results)
        lines.append("- %s: PASS %d, WARN %d, FAIL %d" % (ax.capitalize(), c.get("PASS", 0), c.get("WARN", 0), c.get("FAIL", 0)))
    states = Counter(r.get("final_state") for r in results)
    lines.append("- Agent loop end states: %s" % dict(states))
    rounds = [r.get("verify_rounds") or 0 for r in results]
    if rounds:
        lines.append("- Verification rounds per case: mean %.2f, max %d (cases needing a revision: %d)" %
                     (sum(rounds) / len(rounds), max(rounds), sum(1 for x in rounds if x > 1)))
    lines.append("- Output contract: %d records; %s" % (contract["records"], "no issues" if not contract["issues"] else "; ".join(contract["issues"][:10])))
    lines.append("- LLM judge (%s): %s" % (config.JUDGE_MODEL, "on" if judge_on else "off"))
    top = Counter()
    for r in results:
        for ax in ("evidence", "reasoning", "decision"):
            for m in r[ax] + r[ax + "_warn"]:
                top[re.sub(r"\[\d+\]|ad_\d+|scope_\d+|delivery_\d+|[\d.]+", "#", m)[:110]] += 1
    if top:
        lines += ["", "### Most frequent findings", ""]
        for m, n in top.most_common(12):
            lines.append("- %d x %s" % (n, m))
    if calib:
        n = len(calib)
        lines += ["", "## Sample calibration against `sample_output.csv`", "",
                  "Cases %s appear as worked examples in the system prompt, so they are reported but excluded from the rates." %
                  ", ".join(calib[0].get("_examples", [])), ""]
        scored = [c for c in calib if not c.get("_is_example")]
        m = len(scored) or 1
        for k in ("alloc_set_match", "alloc_amount_match", "unallocated_match", "comparison_status_match"):
            lines.append("- %s: %d/%d (%.0f%%)" % (k, sum(1 for c in scored if c[k]), len(scored), 100.0 * sum(1 for c in scored if c[k]) / m))
        dmp = [c["dm_primary_match"] for c in scored if c["dm_primary_match"] is not None]
        dms = [c["dm_secondary_match"] for c in scored if c["dm_secondary_match"] is not None]
        cov = [c["dm_coverage"] for c in scored]
        lines.append("- decision-metric coverage of gold (ad, scope) pairs: mean %.2f" % (sum(cov) / len(cov) if cov else 0))
        lines.append("- primary value match on shared pairs: mean %.2f" % (sum(dmp) / len(dmp) if dmp else 0))
        lines.append("- secondary value match on shared pairs: mean %.2f" % (sum(dms) / len(dms) if dms else 0))
        lines += ["", "| case | alloc set | amounts | unallocated | gold allocation | agent allocation |", "| --- | --- | --- | --- | --- | --- |"]
        for c in calib:
            lines.append("| %s%s | %s | %s | %s | %s (%s) | %s (%s) |" % (
                c["case_id"], " (example)" if c.get("_is_example") else "", "Y" if c["alloc_set_match"] else "N",
                "Y" if c["alloc_amount_match"] else "N", "Y" if c["unallocated_match"] else "N",
                ", ".join(c["gold_alloc"]) or "none", c["gold_unalloc"], ", ".join(c["agent_alloc"]) or "none", c["agent_unalloc"]))
        _ = n
    lines += ["", "## Per-case verdicts", ""]
    for r in sorted(results, key=lambda x: _case_num(x["case_id"])):
        lines.append("### %s: %s" % (r["case_id"], r["verdict"]))
        lines.append("")
        lines.append("- Evidence %s, Reasoning %s, Decision %s; loop %s after %s turns, %s verification round(s)." % (
            r["evidence_verdict"], r["reasoning_verdict"], r["decision_verdict"], r.get("final_state"), r.get("turns"),
            r.get("verify_rounds")))
        reasons = (["FAIL: " + x for x in r["evidence"] + r["reasoning"] + r["decision"]]
                   + ["WARN: " + x for x in r["evidence_warn"] + r["reasoning_warn"] + r["decision_warn"]])
        if r.get("judge"):
            j = r["judge"]
            lines.append("- Judge: answers_question %s, claims_supported %s, test_design %s. %s" % (
                j.get("answers_question"), j.get("claims_supported"), j.get("test_design"), j.get("comment", "")))
        lines.append("- Reason: %s" % ("; ".join(reasons[:6]) if reasons else "all deterministic checks passed"))
        if r.get("steps"):
            lines.append("- Steps: %s" % " > ".join(r["steps"][:40]))
        lines.append("")
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def _case_num(cid):
    m = re.search(r"\d+", cid)
    return int(m.group(0)) if m else 0


def write_usage_md(path, run_id, n_requests, usage_rows, other_runs):
    by_model = defaultdict(lambda: Counter())
    by_phase = defaultdict(lambda: Counter())
    for r in usage_rows:
        for key, bucket in ((r.get("model") or r.get("model_requested"), by_model), ((r.get("phase"), r.get("model")), by_phase)):
            b = bucket[key]
            b["calls"] += 1
            for k in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"):
                b[k] += r.get(k) or 0
            b["cost"] += r.get("est_cost_usd") or 0.0
    models = []
    for m in [config.AGENT_MODEL, config.VISION_MODEL, config.JUDGE_MODEL] + sorted(by_model):
        if m not in models:
            models.append(m)
    n = max(1, n_requests)
    L = ["# Token usage and cost report", "",
         "Run `%s` over %d requests (the run that produced the submitted CSV, plus its evaluation). Provider: Anthropic "
         "(Claude API). Costs are estimates from list prices per million tokens in `agent/config.py`: input / output / "
         "cache write (5 min) / cache read." % (run_id, n_requests), "",
         "| Model | Role | Calls | Input (uncached) | Cache write | Cache read | Output | Total tokens | Est. cost USD |",
         "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    roles = defaultdict(list)
    for m, role in ((config.AGENT_MODEL, "agent loop"), (config.VISION_MODEL, "creative inspection (on demand, cached)"),
                    (config.JUDGE_MODEL, "evaluator judge")):
        roles[m].append(role)
    roles = {m: " + ".join(v) for m, v in roles.items()}
    tot = Counter()
    for m in models:
        b = by_model.get(m, Counter())
        total = b["input_tokens"] + b["cache_creation_input_tokens"] + b["cache_read_input_tokens"] + b["output_tokens"]
        L.append("| %s | %s | %d | %d | %d | %d | %d | %d | %.2f |" % (m, roles.get(m, "other"), b["calls"], b["input_tokens"],
                 b["cache_creation_input_tokens"], b["cache_read_input_tokens"], b["output_tokens"], total, b["cost"]))
        tot.update(b)
        tot["total"] += total
    L.append("| **All models** | | %d | %d | %d | %d | %d | %d | %.2f |" % (tot["calls"], tot["input_tokens"], tot["cache_creation_input_tokens"],
             tot["cache_read_input_tokens"], tot["output_tokens"], tot["total"], tot["cost"]))
    L += ["", "## Totals", "",
          "- Total tokens (input incl. cache write/read + output): %d" % tot["total"],
          "- Average tokens per request: %.0f" % (tot["total"] / n),
          "- Estimated total cost: $%.2f" % tot["cost"],
          "- Estimated cost per request: $%.4f" % (tot["cost"] / n),
          "- Model calls per request: %.2f" % (tot["calls"] / n), "",
          "## By phase", "", "| Phase | Model | Calls | Input | Cache write | Cache read | Output | Est. cost USD |",
          "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for (ph, m), b in sorted(by_phase.items(), key=lambda x: (str(x[0][0]), str(x[0][1]))):
        L.append("| %s | %s | %d | %d | %d | %d | %d | %.2f |" % (ph, m, b["calls"], b["input_tokens"], b["cache_creation_input_tokens"],
                 b["cache_read_input_tokens"], b["output_tokens"], b["cost"]))
    if other_runs:
        L += ["", "## Creative-cache provenance", "",
              "`inspect_creative` results are cached in `cache/creatives.json` and reused across runs, so vision calls made in "
              "earlier runs are not repeated here. Vision usage recorded in other runs:", ""]
        for rid, b in sorted(other_runs.items()):
            L.append("- run `%s`: %d %s calls, %d input + %d output tokens, $%.2f" % (rid, b["calls"], config.VISION_MODEL,
                     b["input_tokens"], b["output_tokens"], b["cost"]))
    L += ["", "## Reproducibility notes", ""] + _reproducibility_notes(usage_rows, n_requests)
    Path(path).write_text("\n".join(L) + "\n", encoding="utf-8")


def _models_in(rows, phases):
    return sorted({r.get("model_requested") or r.get("model") for r in rows if r.get("phase") in phases} - {None})


def _reproducibility_notes(usage_rows, n_requests):
    """Notes derived from the run's own usage records (models actually called), not from hardcoded model names."""
    thinking_models = _models_in(usage_rows, ("agent", "creative_inspection"))
    judge_models = _models_in(usage_rows, ("judge",))
    fallback_models = [m for m in _models_in(usage_rows, ("agent", "creative_inspection", "judge"))
                       if config.USE_FALLBACKS and not m.startswith("claude-haiku")]
    substituted = [r for r in usage_rows if r.get("model") and r.get("model_requested") and r["model"] != r["model_requested"]]
    judge_calls = sum(1 for r in usage_rows if r.get("phase") == "judge")
    fmt = lambda ms: ", ".join("`%s`" % m for m in ms) if ms else "none"
    notes = [
        "- Agent and creative-inspection calls (%s) use adaptive thinking, which cannot be turned off, and these models do "
        "not accept sampling parameters. Reruns can therefore differ in wording and occasionally in a decision. The "
        "deterministic verifier keeps every written plan within eligibility, caps, budget and the secondary limit."
        % fmt(thinking_models),
        "- Prompt caching: the tools and system prompt form a shared cached prefix; the growing turn history uses "
        "automatic caching.",
        "- Server-side refusal fallback (`fallbacks: \"default\"`) was enabled for %s. %s"
        % (fmt(fallback_models),
           ("It served %d call(s) with a different model; each is recorded per call." % len(substituted)) if substituted
           else "No call in this run was served by a different model."),
        "- Totals cover every call recorded under this run id, including calls for cases that were later re-run and "
        "calls made before an interrupted attempt.",
    ]
    if judge_calls and n_requests:
        passes = judge_calls / float(n_requests)
        notes.append("- Evaluator judge (%s): %d calls over %d requests (%s evaluation pass%s), all counted above."
                     % (fmt(judge_models), judge_calls, n_requests,
                        ("%d" % passes) if passes.is_integer() else "%.2f" % passes, "" if passes == 1 else "es"))
    return notes


def build_usage_report(run_id, n_requests, path):
    """Write usage_report.md from runs/<run_id>/usage.jsonl and other runs' vision usage. Makes no API calls."""
    run_dir = config.RUNS_DIR / run_id
    usage_rows = telemetry.load(run_dir / "usage.jsonl")
    other = {}
    for p in sorted(config.RUNS_DIR.glob("*/usage.jsonl")):
        rid = p.parent.name
        if rid == run_id:
            continue
        b = Counter()
        for r in telemetry.load(p):
            if r.get("phase") == "creative_inspection":
                b["calls"] += 1
                b["input_tokens"] += r.get("input_tokens") or 0
                b["output_tokens"] += r.get("output_tokens") or 0
                b["cost"] += r.get("est_cost_usd") or 0.0
        if b["calls"]:
            other[rid] = b
    write_usage_md(path, run_id, n_requests, usage_rows, other)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--requests", required=True)
    ap.add_argument("--data-dir", default=str(config.DEFAULT_DATA_DIR))
    ap.add_argument("--compare", default="")
    ap.add_argument("--no-judge", action="store_true")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--report", default=str(HERE / "evaluation.md"))
    ap.add_argument("--usage-report", default=str(HERE / "usage_report.md"))
    ap.add_argument("--usage-only", action="store_true",
                    help="only rebuild the usage report from runs/<run-id>/usage.jsonl (no evaluation, no API calls)")
    args = ap.parse_args(argv)

    reqs = {r["case_id"]: normalize_request(r) for r in load_requests(args.requests)}
    if args.usage_only:
        build_usage_report(args.run_id, len(reqs), args.usage_report)
        print("usage report %s (%d requests; no API calls)" % (args.usage_report, len(reqs)))
        return 0
    load_dotenv(config.CODE_DIR / ".env", config.CODE_DIR.parent / ".env", Path.cwd() / ".env")

    store = DataStore(Path(args.data_dir).resolve())
    with open(args.output, encoding="utf-8", newline="") as fh:
        rows = {r["case_id"]: r for r in csv.DictReader(fh)}
    run_dir = config.RUNS_DIR / args.run_id
    telemetry.set_path(run_dir / "usage.jsonl")
    cache_entries = _creative_cache()

    def trace_of(cid):
        p = run_dir / "cases" / ("%s.json" % cid)
        if p.exists():
            with open(p, encoding="utf-8") as fh:
                return json.load(fh)
        return None

    results = []
    for cid in sorted(reqs, key=_case_num):
        results.append(evaluate_case(store, reqs[cid], rows.get(cid), trace_of(cid), cache_entries))

    judge_on = not args.no_judge
    if judge_on:
        def j(r):
            row = rows.get(r["case_id"])
            if row is None:
                return None
            try:
                return judge_case(reqs[r["case_id"]], row)
            except Exception as exc:  # judge failure is reported, not fatal
                return {"comment": "judge error %s" % type(exc).__name__}
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            for r, jr in zip(results, pool.map(j, results)):
                r["judge"] = jr
                if jr:
                    for k, ax in (("answers_question", "decision"), ("claims_supported", "reasoning"), ("test_design", "reasoning")):
                        if jr.get(k) in ("WARN", "FAIL"):
                            r[ax + "_warn"].append("judge: %s %s" % (k, jr.get(k)))
                _finish(r, r["evidence_warn"], r["reasoning_warn"], r["decision_warn"])

    contract = contract_checks(args.output, reqs)
    calib = None
    if args.compare:
        with open(args.compare, encoding="utf-8", newline="") as fh:
            gold = {r["case_id"]: r for r in csv.DictReader(fh)}
        calib = compare_gold(store, reqs, rows, gold)
        from agent.loop import EXAMPLE_CASES
        for c in calib:
            c["_is_example"] = c["case_id"] in EXAMPLE_CASES
            c["_examples"] = list(EXAMPLE_CASES)
        calib.sort(key=lambda c: _case_num(c["case_id"]))
        with open(run_dir / "calibration.json", "w", encoding="utf-8") as fh:
            json.dump(calib, fh, indent=1)
    with open(run_dir / "evaluation.json", "w", encoding="utf-8") as fh:
        json.dump({"results": results, "contract": contract}, fh, indent=1, default=str)
    write_evaluation_md(args.report, args.run_id, results, contract, calib, judge_on)

    build_usage_report(args.run_id, len(reqs), args.usage_report)
    c = Counter(r["verdict"] for r in results)
    print("verdicts %s; contract issues %d; report %s" % (dict(c), len(contract["issues"]), args.report))
    if calib:
        sc = [x for x in calib if not x["_is_example"]]
        print("calibration (non-example %d): alloc_set %d, amounts %d, unallocated %d" % (
            len(sc), sum(x["alloc_set_match"] for x in sc), sum(x["alloc_amount_match"] for x in sc), sum(x["unallocated_match"] for x in sc)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
