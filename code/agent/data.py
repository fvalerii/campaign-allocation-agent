"""Read-only access to the kickoff dataset.

All evidence-cutoff (as_of) filtering lives in this module. Tools never see a
record that was reported after the request's as_of date.
"""
import csv
import re
import sqlite3
from collections import defaultdict
from pathlib import Path

from . import calc


def _rows(db_path, table):
    con = sqlite3.connect("file:%s?mode=ro" % db_path, uri=True)
    try:
        cur = con.execute('SELECT * FROM "%s"' % table)
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, r)) for r in cur.fetchall()]
    finally:
        con.close()


def load_requests(path):
    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _num(v):
    if v is None or v == "":
        return None
    f = float(v)
    return int(f) if f.is_integer() else f


def normalize_request(raw):
    """Typed copy of one marketing request row."""
    r = dict(raw)
    for k in ("budget_usd", "outcome_value_usd", "incentive_cost_usd", "secondary_limit_pct"):
        r[k] = _num(raw.get(k))
    return r


class DataStore:
    """Whole dataset in memory (it is small). Immutable after load, so thread-safe."""

    def __init__(self, data_dir):
        self.data_dir = Path(data_dir)
        d = self.data_dir
        self.scopes = {r["scope_id"]: r for r in _rows(d / "case_scopes.sqlite", "case_scopes")}
        self.ads = {r["ad_id"]: r for r in _rows(d / "ads.sqlite", "ads")}
        self.deliveries = {r["delivery_id"]: r for r in _rows(d / "delivery_report.sqlite", "delivery_report")}
        self.outcomes = {r["report_id"]: r for r in _rows(d / "outcome_reports.sqlite", "outcome_reports")}
        self.secondaries = {r["report_id"]: r for r in _rows(d / "secondary_reports.sqlite", "secondary_reports")}
        self.limits = {r["limit_id"]: r for r in _rows(d / "ad_limits.sqlite", "ad_limits")}
        self.ab_rows = _rows(d / "ab_tests.sqlite", "ab_tests")
        self.segments = {r["segment_report_id"]: r for r in _rows(d / "video_segment_metrics.sqlite", "video_segment_metrics")}

        self.scopes_by_case = defaultdict(list)
        for s in self.scopes.values():
            if s["case_id"]:
                self.scopes_by_case[s["case_id"]].append(s)
        self.ads_by_campaign = defaultdict(list)
        for a in self.ads.values():
            self.ads_by_campaign[a["campaign_id"]].append(a)
        self.deliveries_by_scope = defaultdict(list)
        self.deliveries_by_ad = defaultdict(list)
        for dl in self.deliveries.values():
            self.deliveries_by_scope[dl["scope_id"]].append(dl)
            self.deliveries_by_ad[dl["ad_id"]].append(dl)
        self.outcomes_by_delivery = defaultdict(list)
        for o in self.outcomes.values():
            self.outcomes_by_delivery[o["delivery_id"]].append(o)
        self.secondaries_by_delivery = defaultdict(list)
        for s in self.secondaries.values():
            self.secondaries_by_delivery[s["delivery_id"]].append(s)
        self.limits_by_scope = defaultdict(list)
        for lim in self.limits.values():
            self.limits_by_scope[lim["scope_id"]].append(lim)
        self.ab_by_comparison = defaultdict(list)
        self.ab_by_delivery = defaultdict(list)
        for r in self.ab_rows:
            self.ab_by_comparison[r["comparison_id"]].append(r)
            self.ab_by_delivery[r["delivery_id"]].append(r)
        self.segments_by_delivery = defaultdict(list)
        for s in self.segments.values():
            self.segments_by_delivery[s["delivery_id"]].append(s)
        for idx, key in ((self.deliveries_by_scope, "delivery_id"), (self.deliveries_by_ad, "delivery_id"),
                         (self.outcomes_by_delivery, "report_id"), (self.secondaries_by_delivery, "report_id"),
                         (self.limits_by_scope, "limit_id")):
            for v in idx.values():
                v.sort(key=lambda x, k=key: x[k])
        for v in self.segments_by_delivery.values():
            v.sort(key=lambda x: (x["segment_start_ms"], x["segment_report_id"]))

        self.briefs = {}
        for p in sorted((d / "campaign_briefs").glob("*.md")):
            text = p.read_text(encoding="utf-8")
            m = re.search(r"campaign_\d+", text)
            if m:
                self.briefs[m.group(0)] = {"file": "campaign_briefs/" + p.name, "text": text}

    # ------------------------------------------------------------------ ids
    def id_kind(self, source_id):
        """Return the record type of a source id, or None if unknown."""
        sid = str(source_id)
        if sid in self.scopes:
            return "scope"
        if sid in self.ads:
            return "ad"
        if sid in self.deliveries:
            return "delivery"
        if sid in self.outcomes:
            return "outcome_report"
        if sid in self.secondaries:
            return "secondary_report"
        if sid in self.limits:
            return "ad_limit"
        if sid in self.ab_by_comparison:
            return "ab_test"
        if sid in self.segments:
            return "video_segment"
        if sid in self.briefs:
            return "campaign"
        if re.fullmatch(r"case_\d+", sid):
            return "case"
        if sid.startswith("campaign_briefs/") or sid.endswith(".md"):
            return "brief"
        if sid.startswith("media/"):
            return "media"
        return None


class CaseView:
    """Evidence visible to one request at its as_of cutoff."""

    def __init__(self, store, request):
        self.store = store
        self.req = request
        self.case_id = request["case_id"]
        self.campaign_id = request["campaign_id"]
        self.as_of = request["as_of"]
        self.scope_ids = sorted(s["scope_id"] for s in store.scopes_by_case.get(self.case_id, []))

    # --------------------------------------------------------- visibility
    def visible(self, record_or_id):
        """True when a record is visible at the cutoff (unknown ids -> False)."""
        st = self.store
        rec = record_or_id
        if isinstance(record_or_id, str):
            kind = st.id_kind(record_or_id)
            if kind in ("scope", "ad", "case", "campaign", "brief", "media"):
                return True
            rec = (st.deliveries.get(record_or_id) or st.outcomes.get(record_or_id)
                   or st.secondaries.get(record_or_id) or st.limits.get(record_or_id)
                   or st.segments.get(record_or_id))
            if kind == "ab_test":
                return self.comparison_visible(record_or_id)
            if rec is None:
                return False
        if "delivery_date" in rec:
            return rec["delivery_date"] <= self.as_of
        return rec.get("reported_on", "9999") <= self.as_of

    def comparison_visible(self, comparison_id):
        rows = self.store.ab_by_comparison.get(comparison_id, [])
        return bool(rows) and all(r["reported_on"] <= self.as_of for r in rows)

    # ------------------------------------------------------------ scopes
    def case_scopes(self):
        return [dict(s) for s in sorted(self.store.scopes_by_case.get(self.case_id, []), key=lambda s: s["scope_id"])]

    def is_case_scope(self, scope_id):
        return scope_id in self.scope_ids

    # -------------------------------------------------------- deliveries
    def deliveries_for_scopes(self, scope_ids):
        out = []
        for sid in scope_ids:
            for d in self.store.deliveries_by_scope.get(sid, []):
                if self.visible(d):
                    out.append(d)
        return out

    def latest_snapshots(self, rows, key):
        """Latest visible snapshot per key among report rows."""
        best = {}
        for r in rows:
            if r["reported_on"] > self.as_of:
                continue
            k = r[key]
            if k not in best or r["reported_on"] > best[k]["reported_on"]:
                best[k] = r
        return best

    def outcome_snapshot(self, delivery_id, event):
        snaps = self.latest_snapshots(self.store.outcomes_by_delivery.get(delivery_id, []), "event")
        return snaps.get(event)

    def all_outcome_snapshots(self, delivery_id):
        snaps = self.latest_snapshots(self.store.outcomes_by_delivery.get(delivery_id, []), "event")
        return [snaps[k] for k in sorted(snaps)]

    def secondary_snapshot(self, delivery_id, metric):
        snaps = self.latest_snapshots(self.store.secondaries_by_delivery.get(delivery_id, []), "metric")
        return snaps.get(metric)

    def all_secondary_snapshots(self, delivery_id):
        snaps = self.latest_snapshots(self.store.secondaries_by_delivery.get(delivery_id, []), "metric")
        return [snaps[k] for k in sorted(snaps)]

    def outcome_status(self, snap):
        if snap is None:
            return {"status": "unavailable", "count": None, "note": "no report visible at cutoff"}
        if snap["count"] is None:
            note = "pending; expected to settle on %s" % snap["settles_on"]
            if snap["settles_on"] and snap["settles_on"] <= self.as_of:
                note += " (no settled report visible by the cutoff)"
            return {"status": "pending", "count": None, "expected_on": snap["settles_on"], "note": note}
        return {"status": "confirmed", "count": snap["count"]}

    def secondary_status(self, snap):
        if snap is None:
            return {"status": "unavailable", "numerator": None, "denominator": None, "note": "no report visible at cutoff"}
        if snap["numerator"] is None:
            return {"status": "pending", "numerator": None, "denominator": snap["denominator"],
                    "expected_on": snap["settles_on"],
                    "note": "pending; expected to settle on %s" % snap["settles_on"]}
        if not snap["denominator"]:
            return {"status": "unavailable", "numerator": snap["numerator"], "denominator": snap["denominator"],
                    "note": "zero denominator"}
        return {"status": "confirmed", "numerator": snap["numerator"], "denominator": snap["denominator"]}

    # ------------------------------------------------------------ limits
    def ad_limits(self, scope_ids):
        """Visible ad limits; marks the record in force at the cutoff per (scope, ad)."""
        out = []
        for sid in scope_ids:
            rows = [r for r in self.store.limits_by_scope.get(sid, []) if r["reported_on"] <= self.as_of]
            by_ad = defaultdict(list)
            for r in rows:
                by_ad[r["ad_id"]].append(r)
            for ad_id in sorted(by_ad):
                recs = sorted(by_ad[ad_id], key=lambda r: (r["effective_on"], r["reported_on"], r["limit_id"]))
                in_force = [r for r in recs if r["effective_on"] <= self.as_of]
                current = in_force[-1]["limit_id"] if in_force else None
                for r in recs:
                    x = dict(r)
                    x["in_force_at_cutoff"] = r["limit_id"] == current
                    x["effective_after_cutoff"] = r["effective_on"] > self.as_of
                    out.append(x)
        return out

    def current_limit(self, scope_id, ad_id):
        for x in self.ad_limits([scope_id]):
            if x["ad_id"] == ad_id and x["in_force_at_cutoff"]:
                return x
        return None

    # --------------------------------------------------------- A/B tests
    def comparisons_for_case(self):
        delivery_ids = set()
        for sid in self.scope_ids:
            for d in self.store.deliveries_by_scope.get(sid, []):
                delivery_ids.add(d["delivery_id"])
        cids = set()
        for did in delivery_ids:
            for r in self.store.ab_by_delivery.get(did, []):
                cids.add(r["comparison_id"])
        return sorted(cids)

    # --------------------------------------------------- pooled metrics
    def pooled_ad_scope(self, ad_id, scope_id):
        """Pool visible deliveries of one ad in one scope (atomic arithmetic only)."""
        req = self.req
        dels = [d for d in self.store.deliveries_by_scope.get(scope_id, []) if d["ad_id"] == ad_id and self.visible(d)]
        spend = sum(d["spend_usd"] for d in dels)
        outcomes = 0
        o_status = "confirmed"
        o_refs = []
        num = 0
        den = 0
        s_status = "confirmed"
        s_refs = []
        for d in dels:
            snap = self.outcome_snapshot(d["delivery_id"], req["success_event"])
            st = self.outcome_status(snap)
            if snap:
                o_refs.append(snap["report_id"])
            if st["status"] == "confirmed":
                outcomes += st["count"]
            else:
                o_status = st["status"] if o_status == "confirmed" else o_status
            ssnap = self.secondary_snapshot(d["delivery_id"], req["secondary_metric"])
            sst = self.secondary_status(ssnap)
            if ssnap:
                s_refs.append(ssnap["report_id"])
            if sst["status"] == "confirmed":
                num += sst["numerator"]
                den += sst["denominator"]
            else:
                s_status = sst["status"] if s_status == "confirmed" else s_status
        if not dels:
            o_status = s_status = "unavailable"
        return {
            "ad_id": ad_id,
            "scope_id": scope_id,
            "delivery_ids": [d["delivery_id"] for d in dels],
            "spend_usd": calc.r2(spend),
            "qualifying_outcomes": outcomes if o_status == "confirmed" else None,
            "outcome_status": o_status,
            "outcome_report_ids": o_refs,
            "cost_per_outcome_usd": calc.cost_per_outcome(spend, outcomes) if o_status == "confirmed" else None,
            "secondary_numerator": num if s_status == "confirmed" else None,
            "secondary_denominator": den if s_status == "confirmed" else None,
            "secondary_rate_pct": calc.rate_pct(num, den) if s_status == "confirmed" else None,
            "secondary_status": s_status,
            "secondary_report_ids": s_refs,
        }
