"""Tool schemas and handlers exposed to the agent.

Handlers only retrieve evidence (already filtered to the request's as_of) and do
atomic arithmetic. They never rank, select or allocate.
"""
import json

from . import calc, creatives

SUBMIT_TOOL = "submit_plan"


def _obj(props, required):
    return {"type": "object", "properties": props, "required": required, "additionalProperties": False}


_STR_LIST = {"type": "array", "items": {"type": "string"}}

TOOL_DEFS = [
    {
        "name": "get_brief",
        "description": "Return the campaign brief (goal, audience, qualifying outcome, budget, testing allowance, deadline) for a campaign_id.",
        "input_schema": _obj({"campaign_id": {"type": "string"}}, ["campaign_id"]),
    },
    {
        "name": "list_case_scopes",
        "description": "List this case's client scopes (placements): market, audience, platform, channel, device, os, language, age band, eligibility and scope spend cap, plus how many deliveries are visible at the cutoff.",
        "input_schema": _obj({"case_id": {"type": "string"}}, ["case_id"]),
    },
    {
        "name": "list_campaign_ads",
        "description": "List the campaign's ads (client 'campaign' ads and 'peer' ads): copy, CTA, media path, brand.",
        "input_schema": _obj({"campaign_id": {"type": "string"}}, ["campaign_id"]),
    },
    {
        "name": "get_scope_performance",
        "description": ("For case scopes: every delivery visible at the cutoff with funnel numbers, the latest visible snapshot of every "
                        "outcome and secondary report (ids, counts, status, settles_on, measurement definition), and a pooled summary per "
                        "(ad, scope) for the request's success_event and secondary metric with atomic metrics. Optionally filter by ad_ids."),
        "input_schema": _obj({"scope_ids": _STR_LIST, "ad_ids": _STR_LIST}, ["scope_ids"]),
    },
    {
        "name": "get_ad_limits",
        "description": "Ad-specific spend caps / remaining capacity for case scopes, as reported by the cutoff, flagging the record in force at the cutoff and any future-effective ones.",
        "input_schema": _obj({"scope_ids": _STR_LIST}, ["scope_ids"]),
    },
    {
        "name": "get_ab_tests",
        "description": ("Completed comparisons visible at the cutoff for this case: design text (assignment, changed element, held fixed), "
                        "arms with their deliveries and per-arm pooled primary/secondary numbers. Omit comparison_id to list all."),
        "input_schema": _obj({"case_id": {"type": "string"}, "comparison_id": {"type": "string"}}, ["case_id"]),
    },
    {
        "name": "get_video_segments",
        "description": "Video segment engagement for deliveries (timestamps from the start of the original video, playbacks at start/end, CTA clicks, derived per-100 rates).",
        "input_schema": _obj({"delivery_ids": _STR_LIST}, ["delivery_ids"]),
    },
    {
        "name": "get_peer_benchmarks",
        "description": "Peer (competitor) ads linked to this campaign with their deliveries, outcome reports (with measurement definitions) and secondary reports visible at the cutoff. Benchmarks only; never fundable.",
        "input_schema": _obj({"campaign_id": {"type": "string"}}, ["campaign_id"]),
    },
    {
        "name": "inspect_creative",
        "description": ("Inspect an ad's image or video (sampled frames with timestamps from the original video start) plus its copy. Returns a "
                        "cached structured description: timeline, on-screen text, people/objects/background, product and CTA timing, copy "
                        "language, market cues, possible issues. Optional focus question / focus window (seconds) for a targeted look."),
        "input_schema": _obj({"ad_id": {"type": "string"}, "focus": {"type": "string"},
                              "focus_window_s": {"type": "array", "items": {"type": "number"}}}, ["ad_id"]),
    },
    {
        "name": "calc",
        "description": ("Atomic calculator. operations: cost_per_outcome(spend, outcomes); rate_pct(numerator, denominator); "
                        "per_100(count, base); outcomes_per_100_usd(outcomes, spend); net_value(outcomes, value_per_outcome, spend, "
                        "incentive_per_outcome); pool(items:[{spend_usd,outcomes,numerator,denominator}]); meets_limit(value, operator, limit); "
                        "max_numerator_within_limit(denominator, operator, limit_pct); test_cost(arm_costs:[...], fees:[...]); "
                        "add_days(date, days); days_between(start, end); sum(values:[...]); subtract(a, b); multiply(a, b); divide(a, b)."),
        "input_schema": {"type": "object", "properties": {"operation": {"type": "string"}, "args": {"type": "object"}},
                         "required": ["operation", "args"]},
    },
    {
        "name": SUBMIT_TOOL,
        "description": ("Submit the final plan. It is verified deterministically (schema, scope eligibility, caps, budget arithmetic, "
                        "cutoff visibility of cited records, metric recomputation, limit checks, comparison fields). Errors must be fixed "
                        "and the plan resubmitted. Call this once you are done; the case ends when a plan is accepted."),
        "input_schema": {
            "type": "object",
            "properties": {
                "allocations": {"type": "array", "items": {"type": "object"}},
                "unallocated_budget_usd": {"type": "number"},
                "decision_metrics": {"type": "array", "items": {"type": "object"}},
                "creative_recommendations": {"type": "array", "items": {"type": "object"}},
                "comparisons": {"type": "array", "items": {"type": "object"}},
                "evidence_refs": {"type": "array", "items": {"type": "object"}},
                "rationale": {"type": "string"},
            },
            "required": ["allocations", "unallocated_budget_usd", "decision_metrics", "creative_recommendations",
                         "comparisons", "evidence_refs", "rationale"],
        },
    },
]


class ToolError(Exception):
    pass


def _dump(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"), sort_keys=False, default=str)


class Toolbox:
    """Per-case tool handlers bound to one CaseView."""

    def __init__(self, store, view):
        self.store = store
        self.view = view
        self.req = view.req
        self.retrieved = set()   # record ids returned to the agent (for evaluator evidence checks)
        self.perf_scopes = set()   # scopes whose performance the agent has requested

    def _seen(self, *ids):
        for i in ids:
            if i:
                self.retrieved.add(i)

    def run(self, name, args):
        fn = getattr(self, "t_" + name, None)
        if fn is None:
            raise ToolError("unknown tool %s" % name)
        return _dump(fn(**(args or {})))

    # ------------------------------------------------------------------
    def t_get_brief(self, campaign_id):
        b = self.store.briefs.get(campaign_id)
        if not b:
            raise ToolError("no brief for %s" % campaign_id)
        if campaign_id != self.view.campaign_id:
            raise ToolError("this case belongs to %s" % self.view.campaign_id)
        self._seen(campaign_id)
        return {"campaign_id": campaign_id, "source": b["file"], "brief": b["text"]}

    def t_list_case_scopes(self, case_id):
        if case_id != self.view.case_id:
            raise ToolError("this conversation is about %s" % self.view.case_id)
        out = []
        for s in self.view.case_scopes():
            s = dict(s)
            s["visible_deliveries"] = len(self.view.deliveries_for_scopes([s["scope_id"]]))
            out.append(s)
            self._seen(s["scope_id"])
        self._seen(case_id)
        return {"case_id": case_id, "as_of": self.view.as_of, "scopes": out}

    def t_list_campaign_ads(self, campaign_id):
        if campaign_id != self.view.campaign_id:
            raise ToolError("this case belongs to %s" % self.view.campaign_id)
        ads = sorted(self.store.ads_by_campaign.get(campaign_id, []), key=lambda a: (a["ad_source"], a["ad_id"]))
        for a in ads:
            self._seen(a["ad_id"])
        return {"campaign_id": campaign_id, "ads": ads}

    def _check_scopes(self, scope_ids):
        bad = [s for s in scope_ids if not self.view.is_case_scope(s)]
        if bad:
            raise ToolError("not scopes of %s: %s (use list_case_scopes)" % (self.view.case_id, bad))

    def t_get_scope_performance(self, scope_ids, ad_ids=None):
        self._check_scopes(scope_ids)
        self.perf_scopes.update(scope_ids)
        v = self.view
        out = []
        for sid in scope_ids:
            dels = [d for d in v.deliveries_for_scopes([sid]) if not ad_ids or d["ad_id"] in ad_ids]
            drows = []
            for d in dels:
                x = dict(d)
                x["ctr_pct"] = calc.ctr_pct(d["clicks"], d["impressions"])
                x["outcome_reports"] = []
                for snap in v.all_outcome_snapshots(d["delivery_id"]):
                    st = v.outcome_status(snap)
                    rec = {"report_id": snap["report_id"], "event": snap["event"], "stage": snap["stage"],
                           "reported_on": snap["reported_on"]}
                    rec.update(st)
                    if snap.get("measurement_definition"):
                        rec["measurement_definition"] = snap["measurement_definition"]
                    x["outcome_reports"].append(rec)
                    self._seen(snap["report_id"])
                x["secondary_reports"] = []
                for snap in v.all_secondary_snapshots(d["delivery_id"]):
                    st = v.secondary_status(snap)
                    rec = {"report_id": snap["report_id"], "metric": snap["metric"], "window_days": snap["window_days"],
                           "reported_on": snap["reported_on"]}
                    rec.update(st)
                    if st["status"] == "confirmed":
                        rec["rate_pct"] = calc.rate_pct(st["numerator"], st["denominator"])
                    x["secondary_reports"].append(rec)
                    self._seen(snap["report_id"])
                x["in_ab_test"] = sorted({r["comparison_id"] for r in self.store.ab_by_delivery.get(d["delivery_id"], [])
                                          if v.comparison_visible(r["comparison_id"])})
                x["has_video_segments"] = any(s["reported_on"] <= v.as_of for s in self.store.segments_by_delivery.get(d["delivery_id"], []))
                drows.append(x)
                self._seen(d["delivery_id"], d["ad_id"])
            pooled = []
            for ad_id in sorted({d["ad_id"] for d in dels}):
                p = v.pooled_ad_scope(ad_id, sid)
                if self.req.get("outcome_value_usd") is not None and p["qualifying_outcomes"] is not None:
                    p["net_value_at_request_value_usd"] = calc.net_value(
                        p["qualifying_outcomes"], self.req["outcome_value_usd"], p["spend_usd"],
                        self.req.get("incentive_cost_usd") or 0)
                p["secondary_meets_request_limit"] = calc.meets_limit(
                    p["secondary_rate_pct"], self.req["secondary_operator"], self.req["secondary_limit_pct"])
                pooled.append(p)
            self._seen(sid)
            out.append({"scope_id": sid, "deliveries": drows, "pooled_by_ad": pooled})
        return {"success_event": self.req["success_event"], "secondary_metric": self.req["secondary_metric"],
                "secondary_rule": "%s %s%%" % (self.req["secondary_operator"], self.req["secondary_limit_pct"]),
                "scopes": out}

    def t_get_ad_limits(self, scope_ids):
        self._check_scopes(scope_ids)
        rows = self.view.ad_limits(scope_ids)
        for r in rows:
            self._seen(r["limit_id"])
        return {"as_of": self.view.as_of, "limits": rows}

    def _arm_summary(self, rows):
        v = self.view
        items = []
        dels = []
        for r in rows:
            d = self.store.deliveries.get(r["delivery_id"])
            if not d or not v.visible(d):
                continue
            o = v.outcome_status(v.outcome_snapshot(d["delivery_id"], self.req["success_event"]))
            s = v.secondary_status(v.secondary_snapshot(d["delivery_id"], self.req["secondary_metric"]))
            osnap = v.outcome_snapshot(d["delivery_id"], self.req["success_event"])
            ssnap = v.secondary_snapshot(d["delivery_id"], self.req["secondary_metric"])
            dels.append({"delivery_id": d["delivery_id"], "ad_id": d["ad_id"], "scope_id": d["scope_id"],
                         "delivery_date": d["delivery_date"], "spend_usd": d["spend_usd"], "impressions": d["impressions"],
                         "clicks": d["clicks"], "outcome": o, "outcome_report_id": osnap["report_id"] if osnap else None,
                         "secondary": s, "secondary_report_id": ssnap["report_id"] if ssnap else None})
            self._seen(d["delivery_id"], d["ad_id"], osnap and osnap["report_id"], ssnap and ssnap["report_id"])
            items.append({"spend_usd": d["spend_usd"],
                          "outcomes": o["count"] if o["status"] == "confirmed" else None,
                          "numerator": s["numerator"] if s["status"] == "confirmed" else None,
                          "denominator": s["denominator"] if s["status"] == "confirmed" else None})
        pooled = calc.pool(items)
        pooled["all_outcomes_confirmed"] = all(x["outcomes"] is not None for x in items) and bool(items)
        pooled["all_secondary_confirmed"] = all(x["numerator"] is not None for x in items) and bool(items)
        pooled["secondary_meets_request_limit"] = (calc.meets_limit(pooled["rate_pct"], self.req["secondary_operator"],
                                                                     self.req["secondary_limit_pct"])
                                                   if pooled["all_secondary_confirmed"] else None)
        return dels, pooled

    def t_get_ab_tests(self, case_id, comparison_id=None):
        if case_id != self.view.case_id:
            raise ToolError("this conversation is about %s" % self.view.case_id)
        cids = [c for c in self.view.comparisons_for_case() if self.view.comparison_visible(c)]
        if comparison_id:
            if comparison_id not in cids:
                raise ToolError("comparison %s is not visible for this case at the cutoff" % comparison_id)
            cids = [comparison_id]
        out = []
        for cid in cids:
            rows = self.store.ab_by_comparison[cid]
            arms = {}
            for r in rows:
                arms.setdefault(r["arm_id"], []).append(r)
            arm_out = []
            for arm_id in sorted(arms):
                rs = arms[arm_id]
                dels, pooled = self._arm_summary(rs)
                arm_out.append({"arm_id": arm_id, "assignment_method": rs[0]["assignment_method"],
                                "changed_element": rs[0]["changed_element"], "held_fixed": rs[0]["held_fixed"],
                                "reported_on": max(r["reported_on"] for r in rs), "deliveries": dels, "pooled": pooled})
            self._seen(cid)
            out.append({"comparison_id": cid, "arms": arm_out})
        return {"case_id": case_id, "comparisons": out}

    def t_get_video_segments(self, delivery_ids):
        out = []
        for did in delivery_ids:
            d = self.store.deliveries.get(did)
            if not d or not self.view.visible(d):
                raise ToolError("delivery %s not visible" % did)
            ad = self.store.ads.get(d["ad_id"]) or {}
            if ad.get("campaign_id") != self.view.campaign_id:
                raise ToolError("delivery %s belongs to %s, not %s" % (did, ad.get("campaign_id"), self.view.campaign_id))
            segs = []
            for s in self.store.segments_by_delivery.get(did, []):
                if s["reported_on"] > self.view.as_of:
                    continue
                x = dict(s)
                x["window"] = "%s-%s" % (creatives.fmt_ts(s["segment_start_ms"] / 1000.0),
                                         creatives.fmt_ts(s["segment_end_ms"] / 1000.0))
                x["retention_pct"] = calc.rate_pct(s["playbacks_at_end"], s["playbacks_at_start"])
                x["cta_clicks_per_100_playbacks_at_start"] = calc.per_100(s["cta_clicks"], s["playbacks_at_start"])
                segs.append(x)
                self._seen(s["segment_report_id"])
            self._seen(did)
            out.append({"delivery_id": did, "ad_id": d["ad_id"], "scope_id": d["scope_id"],
                        "video_starts": d["video_starts"], "segments": segs})
        return {"deliveries": out}

    def t_get_peer_benchmarks(self, campaign_id):
        if campaign_id != self.view.campaign_id:
            raise ToolError("this case belongs to %s" % self.view.campaign_id)
        v = self.view
        out = []
        for a in sorted(self.store.ads_by_campaign.get(campaign_id, []), key=lambda a: a["ad_id"]):
            if a["ad_source"] != "peer":
                continue
            dels = []
            for d in self.store.deliveries_by_ad.get(a["ad_id"], []):
                if not v.visible(d):
                    continue
                scope = self.store.scopes.get(d["scope_id"], {})
                orep = []
                for snap in v.all_outcome_snapshots(d["delivery_id"]):
                    rec = {"report_id": snap["report_id"], "event": snap["event"], "stage": snap["stage"],
                           "measurement_definition": snap.get("measurement_definition"), "reported_on": snap["reported_on"]}
                    rec.update(v.outcome_status(snap))
                    orep.append(rec)
                    self._seen(snap["report_id"])
                srep = []
                for snap in v.all_secondary_snapshots(d["delivery_id"]):
                    rec = {"report_id": snap["report_id"], "metric": snap["metric"], "window_days": snap["window_days"],
                           "reported_on": snap["reported_on"]}
                    rec.update(v.secondary_status(snap))
                    srep.append(rec)
                    self._seen(snap["report_id"])
                dels.append({"delivery": d, "scope": scope, "outcome_reports": orep, "secondary_reports": srep})
                self._seen(d["delivery_id"], d["scope_id"])
            self._seen(a["ad_id"])
            out.append({"ad": a, "deliveries": dels})
        return {"campaign_id": campaign_id, "peers": out, "note": "Benchmarks only when goal, audience and measurement window are comparable."}

    def t_inspect_creative(self, ad_id, focus=None, focus_window_s=None):
        ad = self.store.ads.get(ad_id)
        if ad is None:
            raise ToolError("unknown ad_id %s" % ad_id)
        if ad["campaign_id"] != self.view.campaign_id:
            raise ToolError("ad %s is not linked to %s" % (ad_id, self.view.campaign_id))
        res = creatives.inspect(self.store, ad_id, focus=focus, focus_window_s=focus_window_s, case_id=self.view.case_id)
        self._seen(ad_id)
        return res

    def t_calc(self, operation, args):
        a = args or {}
        ops = {
            "cost_per_outcome": lambda: calc.cost_per_outcome(a.get("spend"), a.get("outcomes")),
            "rate_pct": lambda: calc.rate_pct(a.get("numerator"), a.get("denominator")),
            "per_100": lambda: calc.per_100(a.get("count"), a.get("base")),
            "outcomes_per_100_usd": lambda: calc.outcomes_per_100_usd(a.get("outcomes"), a.get("spend")),
            "net_value": lambda: calc.net_value(a.get("outcomes"), a.get("value_per_outcome"), a.get("spend", 0),
                                                a.get("incentive_per_outcome", 0)),
            "pool": lambda: calc.pool(a.get("items") or []),
            "meets_limit": lambda: calc.meets_limit(a.get("value"), a.get("operator"), a.get("limit")),
            "max_numerator_within_limit": lambda: calc.max_numerator_within_limit(a.get("denominator"), a.get("operator"),
                                                                                  a.get("limit_pct")),
            "test_cost": lambda: calc.test_cost(a.get("arm_costs"), a.get("fees")),
            "add_days": lambda: calc.add_days(a.get("date"), a.get("days")),
            "days_between": lambda: calc.days_between(a.get("start"), a.get("end")),
            "sum": lambda: calc.r2(sum(float(x) for x in a.get("values") or [])),
            "subtract": lambda: calc.r2(float(a.get("a")) - float(a.get("b"))),
            "multiply": lambda: calc.r2(float(a.get("a")) * float(a.get("b"))),
            "divide": lambda: calc.r2(float(a.get("a")) / float(a.get("b"))) if float(a.get("b")) else None,
        }
        if operation not in ops:
            raise ToolError("unknown operation %s; valid: %s" % (operation, sorted(ops)))
        try:
            return {"operation": operation, "args": a, "result": ops[operation]()}
        except (TypeError, ValueError) as exc:
            raise ToolError("bad args for %s: %s" % (operation, exc))
