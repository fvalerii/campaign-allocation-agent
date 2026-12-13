"""Deterministic plan validator shared by the agent loop and the evaluator.

Each check is an atomic constraint or consistency test against the evidence
visible at the cutoff. The verifier never proposes an allocation; it reports
violations so the agent can revise its own plan.
"""
from collections import defaultdict

from . import calc

STATUSES = {"confirmed", "pending", "unavailable", "partial_window", "projected"}
TOL = 0.011


def _is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _close(a, b, tol=TOL):
    return _is_num(a) and _is_num(b) and abs(float(a) - float(b)) <= tol


def verify(view, plan):
    """Return (errors, warnings) for a submitted plan."""
    errors, warnings = [], []
    req = view.req
    st = view.store
    E, W = errors.append, warnings.append

    # ---------------------------------------------------------- structure
    arrays = ["allocations", "decision_metrics", "creative_recommendations", "comparisons", "evidence_refs"]
    for k in arrays:
        v = plan.get(k)
        if not isinstance(v, list) or not all(isinstance(x, dict) for x in v):
            E("%s must be an array of objects" % k)
    if not _is_num(plan.get("unallocated_budget_usd")):
        E("unallocated_budget_usd must be a number")
    if not isinstance(plan.get("rationale"), str) or not plan.get("rationale", "").strip():
        E("rationale must be a non-empty string")
    if errors:
        return errors, warnings

    budget = float(req["budget_usd"] or 0)

    # -------------------------------------------------------- allocations
    total = 0.0
    per_scope = defaultdict(float)
    per_pair = defaultdict(float)
    funded = []
    for i, a in enumerate(plan["allocations"]):
        ad_id = a.get("ad_variant_id")
        scope = a.get("scope") if isinstance(a.get("scope"), dict) else {}
        sid = scope.get("scope_id")
        amt = a.get("allocation_usd")
        tag = "allocations[%d] (%s @ %s)" % (i, ad_id, sid)
        if not _is_num(amt) or amt <= 0:
            E("%s: allocation_usd must be a positive number" % tag)
            continue
        ad = st.ads.get(ad_id)
        if ad is None:
            E("%s: unknown ad_variant_id" % tag)
        else:
            if ad["campaign_id"] != view.campaign_id:
                E("%s: ad belongs to %s, not %s" % (tag, ad["campaign_id"], view.campaign_id))
            if ad["ad_source"] != "campaign":
                E("%s: peer ads cannot be funded" % tag)
        if not view.is_case_scope(sid):
            E("%s: scope is not one of this case's scopes %s" % (tag, view.scope_ids))
        else:
            s = st.scopes[sid]
            if s["eligible"] != 1:
                E("%s: scope is not eligible (eligible=%s)" % (tag, s["eligible"]))
        total += float(amt)
        per_scope[sid] += float(amt)
        per_pair[(ad_id, sid)] += float(amt)
        funded.append((ad_id, sid))
    for sid, amt in per_scope.items():
        s = st.scopes.get(sid)
        if s and s["max_spend_usd"] is not None and amt > float(s["max_spend_usd"]) + 1e-6:
            E("scope %s: allocations total %s exceed the scope cap %s" % (sid, calc.r2(amt), s["max_spend_usd"]))
    for (ad_id, sid), amt in per_pair.items():
        lim = view.current_limit(sid, ad_id) if view.is_case_scope(sid) else None
        if lim and lim["max_spend_usd"] is not None and amt > float(lim["max_spend_usd"]) + 1e-6:
            E("%s @ %s: allocation %s exceeds ad limit %s (%s, in force at cutoff)" %
              (ad_id, sid, calc.r2(amt), lim["max_spend_usd"], lim["limit_id"]))
        if lim and lim["remaining_capacity"] is not None:
            pooled = view.pooled_ad_scope(ad_id, sid)
            cpo = pooled.get("cost_per_outcome_usd")
            if lim["remaining_capacity"] == 0:
                E("%s @ %s: ad limit %s reports remaining_capacity 0" % (ad_id, sid, lim["limit_id"]))
            elif cpo and amt / cpo > lim["remaining_capacity"] + 1e-6:
                W("%s @ %s: at the observed $%s per outcome, $%s buys about %s outcomes, above remaining_capacity %s (%s)" %
                  (ad_id, sid, cpo, calc.r2(amt), calc.r2(amt / cpo), lim["remaining_capacity"], lim["limit_id"]))
    if total > budget + 1e-6:
        E("allocations total %s exceed the budget %s" % (calc.r2(total), calc.r2(budget)))
    if not _close(plan["unallocated_budget_usd"], budget - total):
        E("unallocated_budget_usd %s != budget %s - allocations %s = %s (test costs never enter this)" %
          (plan["unallocated_budget_usd"], calc.r2(budget), calc.r2(total), calc.r2(budget - total)))

    # --------------------------------------------------- decision metrics
    dm_by_pair = {}
    for i, m in enumerate(plan["decision_metrics"]):
        tag = "decision_metrics[%d]" % i
        ad_id = m.get("ad_variant_id")
        sid = (m.get("scope") or {}).get("scope_id") if isinstance(m.get("scope"), dict) else None
        dm_by_pair[(ad_id, sid)] = m
        p, s = m.get("primary"), m.get("secondary")
        if not isinstance(p, dict) or not isinstance(s, dict):
            E("%s: needs primary and secondary objects" % tag)
            continue
        for part, obj in (("primary", p), ("secondary", s)):
            for k in ("name", "value", "unit", "status"):
                if k not in obj:
                    E("%s.%s: missing %s" % (tag, part, k))
            if obj.get("status") not in STATUSES:
                E("%s.%s: status must be one of %s" % (tag, part, sorted(STATUSES)))
            if obj.get("status") in ("pending", "unavailable") and obj.get("value") is not None:
                E("%s.%s: a %s value must be null" % (tag, part, obj.get("status")))
        for k in ("operator", "limit", "meets_limit"):
            if k not in s:
                E("%s.secondary: missing %s" % (tag, k))
        if s.get("name") and s.get("name") != req["secondary_metric"]:
            W("%s.secondary.name %s differs from the request's %s" % (tag, s.get("name"), req["secondary_metric"]))
        if s.get("operator") and s.get("operator") != req["secondary_operator"]:
            E("%s.secondary.operator must be %s" % (tag, req["secondary_operator"]))
        if "limit" in s and not _close(s.get("limit"), req["secondary_limit_pct"]):
            E("%s.secondary.limit must be %s" % (tag, req["secondary_limit_pct"]))
        expect = calc.meets_limit(s.get("value"), req["secondary_operator"], req["secondary_limit_pct"])
        if s.get("value") is None:
            expect = None
        if "meets_limit" in s and s.get("meets_limit") != expect:
            E("%s.secondary.meets_limit is %s but value %s %s %s gives %s" %
              (tag, s.get("meets_limit"), s.get("value"), req["secondary_operator"], req["secondary_limit_pct"], expect))
        # recompute from the evidence when the pair is a case scope
        if ad_id in st.ads and view.is_case_scope(sid):
            pooled = view.pooled_ad_scope(ad_id, sid)
            if not pooled["delivery_ids"]:
                W("%s: no visible deliveries for %s @ %s at the cutoff" % (tag, ad_id, sid))
            else:
                if _is_num(m.get("spend_usd")) and not _close(m["spend_usd"], pooled["spend_usd"]):
                    W("%s: spend_usd %s differs from visible deliveries total %s (%s)" %
                      (tag, m["spend_usd"], pooled["spend_usd"], pooled["delivery_ids"]))
                if (m.get("qualifying_outcomes") is not None and pooled["qualifying_outcomes"] is not None
                        and m.get("qualifying_outcomes") != pooled["qualifying_outcomes"]):
                    W("%s: qualifying_outcomes %s differs from the visible %s count %s" %
                      (tag, m.get("qualifying_outcomes"), req["success_event"], pooled["qualifying_outcomes"]))
                if p.get("name") == "cost_per_outcome" and p.get("status") == "confirmed":
                    if pooled["cost_per_outcome_usd"] is not None and not _close(p.get("value"), pooled["cost_per_outcome_usd"]):
                        W("%s.primary: cost_per_outcome %s; visible evidence gives %s (spend %s / outcomes %s)" %
                          (tag, p.get("value"), pooled["cost_per_outcome_usd"], pooled["spend_usd"], pooled["qualifying_outcomes"]))
                if p.get("status") == "confirmed" and pooled["outcome_status"] != "confirmed":
                    E("%s.primary: status confirmed but the outcome report is %s at the cutoff" % (tag, pooled["outcome_status"]))
                if s.get("status") == "confirmed" and pooled["secondary_status"] != "confirmed":
                    E("%s.secondary: status confirmed but the secondary report is %s at the cutoff" % (tag, pooled["secondary_status"]))
                if (s.get("status") == "confirmed" and pooled["secondary_rate_pct"] is not None
                        and not _close(s.get("value"), pooled["secondary_rate_pct"])):
                    W("%s.secondary: value %s; visible evidence gives %s (%s/%s)" %
                      (tag, s.get("value"), pooled["secondary_rate_pct"], pooled["secondary_numerator"],
                       pooled["secondary_denominator"]))

    for ad_id, sid in funded:
        m = dm_by_pair.get((ad_id, sid))
        if m is None:
            E("funded %s @ %s has no decision_metrics entry" % (ad_id, sid))
            continue
        s = m.get("secondary") if isinstance(m.get("secondary"), dict) else {}
        if s.get("meets_limit") is False:
            E("funded %s @ %s fails the secondary limit (%s %s %s)" %
              (ad_id, sid, s.get("value"), req["secondary_operator"], req["secondary_limit_pct"]))
        elif s.get("meets_limit") is None:
            W("funded %s @ %s has no confirmed secondary result meeting the limit; justify it or do not fund" % (ad_id, sid))
        if view.is_case_scope(sid) and ad_id in st.ads:
            pooled = view.pooled_ad_scope(ad_id, sid)
            if pooled["outcome_status"] != "confirmed":
                W("funded %s @ %s has no confirmed qualifying outcomes at the cutoff (%s)" % (ad_id, sid, pooled["outcome_status"]))

    # ------------------------------------------------------- comparisons
    alloc_left = budget - total
    for i, c in enumerate(plan["comparisons"]):
        tag = "comparisons[%d]" % i
        status = c.get("status")
        for k in ("arms", "varied", "held_fixed"):
            if not isinstance(c.get(k), list) or not all(isinstance(x, str) for x in c.get(k) or []):
                E("%s.%s must be a list of strings" % (tag, k))
        if status == "analyzed":
            cid = c.get("comparison_id")
            if cid not in st.ab_by_comparison:
                E("%s: unknown comparison_id %s" % (tag, cid))
            elif not view.comparison_visible(cid):
                E("%s: %s is not reported by the cutoff" % (tag, cid))
            elif cid not in view.comparisons_for_case():
                W("%s: %s does not involve this case's scopes" % (tag, cid))
            else:
                real = sorted({r["arm_id"] for r in st.ab_by_comparison[cid]})
                if isinstance(c.get("arms"), list) and sorted(c["arms"]) != real:
                    E("%s.arms must be the recorded arm ids %s" % (tag, real))
            if not c.get("finding"):
                E("%s: analyzed comparison needs a finding" % tag)
            if isinstance(c.get("varied"), list) and len(c["varied"]) > 1:
                W("%s varies %d elements; do not credit a single element from it" % (tag, len(c["varied"])))
        elif status == "proposed":
            if c.get("comparison_id") is not None:
                E("%s: proposed comparison must have comparison_id null" % tag)
            if not c.get("decision_rule"):
                E("%s: proposed comparison needs a decision_rule" % tag)
        else:
            E("%s.status must be analyzed or proposed" % tag)
        if "available_for_test_usd" in c and not _close(c.get("available_for_test_usd"), alloc_left):
            E("%s.available_for_test_usd %s != budget - rollout allocations = %s" %
              (tag, c.get("available_for_test_usd"), calc.r2(alloc_left)))
        if "fits_budget" in c and _is_num(c.get("estimated_cost_usd")) and _is_num(c.get("available_for_test_usd")):
            exp = float(c["estimated_cost_usd"]) <= float(c["available_for_test_usd"]) + 1e-9
            if c.get("fits_budget") != exp:
                E("%s.fits_budget should be %s (estimated %s vs available %s)" %
                  (tag, exp, c["estimated_cost_usd"], c["available_for_test_usd"]))
        if "estimated_cost_usd" in c and "available_for_test_usd" not in c:
            W("%s: add available_for_test_usd and fits_budget next to estimated_cost_usd" % tag)

    # -------------------------------------------------- creative recommendations
    for i, r in enumerate(plan["creative_recommendations"]):
        tag = "creative_recommendations[%d]" % i
        ad_id = r.get("ad_variant_id")
        if ad_id is not None and ad_id not in st.ads:
            E("%s: unknown ad_variant_id %s" % (tag, ad_id))
        for k in ("element", "proposed_change"):
            if not r.get(k):
                E("%s: missing %s" % (tag, k))

    # ---------------------------------------------------------- evidence
    cited = set()
    for i, ref in enumerate(plan["evidence_refs"]):
        sid = ref.get("source_id")
        if not sid or not ref.get("detail"):
            E("evidence_refs[%d] needs source_id and detail" % i)
            continue
        cited.add(sid)
        kind = st.id_kind(sid)
        if kind is None:
            E("evidence_refs[%d]: unknown source_id %s" % (i, sid))
            continue
        if kind == "case" and sid != view.case_id:
            E("evidence_refs[%d]: cites another case %s" % (i, sid))
        if kind == "scope" and st.scopes[sid]["case_id"] not in (None, view.case_id):
            E("evidence_refs[%d]: scope %s belongs to %s" % (i, sid, st.scopes[sid]["case_id"]))
        if kind == "campaign" and sid != view.campaign_id:
            E("evidence_refs[%d]: cites another campaign %s" % (i, sid))
        if not view.visible(sid):
            E("evidence_refs[%d]: %s was not reported by the cutoff %s" % (i, sid, view.as_of))
    if view.case_id not in cited:
        W("cite the request itself (%s) in evidence_refs" % view.case_id)
    for ad_id, sid in funded:
        if sid not in cited:
            W("funded scope %s is not cited in evidence_refs" % sid)
        pooled = view.pooled_ad_scope(ad_id, sid) if view.is_case_scope(sid) and ad_id in st.ads else None
        if pooled and pooled["outcome_report_ids"] and not (set(pooled["outcome_report_ids"]) & cited):
            W("funded %s @ %s: cite its outcome report(s) %s" % (ad_id, sid, pooled["outcome_report_ids"]))
        if pooled and pooled["secondary_report_ids"] and not (set(pooled["secondary_report_ids"]) & cited):
            W("funded %s @ %s: cite its secondary report(s) %s" % (ad_id, sid, pooled["secondary_report_ids"]))
    for c in plan["comparisons"]:
        if c.get("status") == "analyzed" and c.get("comparison_id") and c.get("comparison_id") not in cited:
            W("cite %s in evidence_refs" % c.get("comparison_id"))
    return errors, warnings
