"""as_of cutoff filtering and snapshot selection in agent/data.py."""
import unittest
from collections import defaultdict

from tests import _support as S
from agent.data import CaseView


@unittest.skipUnless(S.HAVE_DATA, S.SKIP_REASON)
class CutoffFilters(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.st = S.store()

    def view(self, case_id, campaign_id, as_of, **extra):
        return CaseView(self.st, S.synthetic_request(case_id, campaign_id, as_of, **extra))

    def _campaign_of(self, ad_id):
        return self.st.ads[ad_id]["campaign_id"]

    def test_delivery_hidden_before_its_date(self):
        d = next(d for d in self.st.deliveries.values() if self.st.scopes[d["scope_id"]]["case_id"])
        case_id = self.st.scopes[d["scope_id"]]["case_id"]
        camp = self._campaign_of(d["ad_id"])
        before = self.view(case_id, camp, S.day_before(d["delivery_date"]))
        on = self.view(case_id, camp, d["delivery_date"])
        self.assertNotIn(d["delivery_id"], [x["delivery_id"] for x in before.deliveries_for_scopes([d["scope_id"]])])
        self.assertIn(d["delivery_id"], [x["delivery_id"] for x in on.deliveries_for_scopes([d["scope_id"]])])
        self.assertFalse(before.visible(d["delivery_id"]))
        self.assertTrue(on.visible(d["delivery_id"]))

    def test_latest_visible_outcome_snapshot_wins(self):
        groups = defaultdict(list)
        for o in self.st.outcomes.values():
            groups[(o["delivery_id"], o["event"])].append(o)
        pair, rows = next((k, sorted(v, key=lambda r: r["reported_on"])) for k, v in sorted(groups.items())
                          if len({r["reported_on"] for r in v}) >= 2)
        first, last = rows[0], rows[-1]
        d = self.st.deliveries[pair[0]]
        camp = self._campaign_of(d["ad_id"])
        case_id = self.st.scopes[d["scope_id"]]["case_id"] or "case_0"
        self.assertEqual(self.view(case_id, camp, first["reported_on"]).outcome_snapshot(*pair)["report_id"], first["report_id"])
        self.assertEqual(self.view(case_id, camp, last["reported_on"]).outcome_snapshot(*pair)["report_id"], last["report_id"])
        early = self.view(case_id, camp, S.day_before(first["reported_on"]))
        self.assertIsNone(early.outcome_snapshot(*pair))
        self.assertEqual(early.outcome_status(None)["status"], "unavailable")
        self.assertFalse(early.visible(first["report_id"]))

    def test_pending_outcome_is_null_not_zero(self):
        o = next(o for o in sorted(self.st.outcomes.values(), key=lambda r: r["report_id"]) if o["count"] is None)
        d = self.st.deliveries[o["delivery_id"]]
        case_id = self.st.scopes[d["scope_id"]]["case_id"] or "case_0"
        v = self.view(case_id, self._campaign_of(d["ad_id"]), o["reported_on"],
                      success_event=o["event"], secondary_metric="__none__")
        status = v.outcome_status(v.outcome_snapshot(o["delivery_id"], o["event"]))
        self.assertEqual(status["status"], "pending")
        self.assertIsNone(status["count"])
        self.assertEqual(status["expected_on"], o["settles_on"])
        pooled = v.pooled_ad_scope(d["ad_id"], d["scope_id"])
        self.assertEqual(pooled["outcome_status"], "pending")
        self.assertIsNone(pooled["qualifying_outcomes"])
        self.assertIsNone(pooled["cost_per_outcome_usd"])

    def test_pending_secondary_is_null(self):
        s = next(s for s in sorted(self.st.secondaries.values(), key=lambda r: r["report_id"]) if s["numerator"] is None)
        d = self.st.deliveries[s["delivery_id"]]
        case_id = self.st.scopes[d["scope_id"]]["case_id"] or "case_0"
        v = self.view(case_id, self._campaign_of(d["ad_id"]), s["reported_on"])
        status = v.secondary_status(v.secondary_snapshot(s["delivery_id"], s["metric"]))
        self.assertEqual(status["status"], "pending")
        self.assertIsNone(status["numerator"])

    def test_ad_limit_in_force_and_future_versions(self):
        by_pair = defaultdict(list)
        for r in self.st.limits.values():
            by_pair[(r["scope_id"], r["ad_id"])].append(r)
        found = None
        for key, rows in sorted(by_pair.items()):
            rows = sorted(rows, key=lambda r: (r["effective_on"], r["reported_on"], r["limit_id"]))
            for a, b in zip(rows, rows[1:]):
                as_of = max(a["reported_on"], a["effective_on"], b["reported_on"])
                if b["effective_on"] > as_of:
                    found = (key, a, b, as_of)
                    break
            if found:
                break
        if not found:
            self.skipTest("no limit pair with a future effective date in this dataset")
        (sid, ad_id), a, b, as_of = found
        case_id = self.st.scopes[sid]["case_id"] or "case_0"
        v = self.view(case_id, self._campaign_of(ad_id), as_of)
        rows = {r["limit_id"]: r for r in v.ad_limits([sid]) if r["ad_id"] == ad_id}
        self.assertTrue(rows[b["limit_id"]]["effective_after_cutoff"])
        self.assertFalse(rows[b["limit_id"]]["in_force_at_cutoff"])
        current = v.current_limit(sid, ad_id)
        self.assertIsNotNone(current)
        self.assertLessEqual(current["effective_on"], as_of)
        self.assertNotEqual(current["limit_id"], b["limit_id"])

    def test_ad_limit_reported_after_cutoff_is_hidden(self):
        r = next(r for r in sorted(self.st.limits.values(), key=lambda r: r["limit_id"]))
        case_id = self.st.scopes[r["scope_id"]]["case_id"] or "case_0"
        v = self.view(case_id, self._campaign_of(r["ad_id"]), S.day_before(r["reported_on"]))
        self.assertNotIn(r["limit_id"], [x["limit_id"] for x in v.ad_limits([r["scope_id"]])])

    def test_comparison_visible_only_when_every_arm_reported(self):
        cid, rows = sorted(self.st.ab_by_comparison.items())[0]
        last = max(r["reported_on"] for r in rows)
        first = min(r["reported_on"] for r in rows)
        camp = "campaign_00"
        cut = first if first < last else S.day_before(first)
        self.assertFalse(self.view("case_0", camp, cut).comparison_visible(cid))
        self.assertTrue(self.view("case_0", camp, last).comparison_visible(cid))

    def test_unknown_ids_are_not_visible(self):
        v = self.view("case_0", "campaign_00", "2099-01-01")
        self.assertFalse(v.visible("outcome-report_does_not_exist"))
        self.assertIsNone(self.st.id_kind("nonsense_123"))

    def test_case_scopes_belong_to_the_case(self):
        req = next(iter(S.requests().values()))
        v = CaseView(self.st, req)
        scopes = v.case_scopes()
        self.assertTrue(scopes)
        self.assertTrue(all(s["case_id"] == req["case_id"] for s in scopes))
        peer = next(s for s in self.st.scopes.values() if s["case_id"] is None)
        self.assertFalse(v.is_case_scope(peer["scope_id"]))


if __name__ == "__main__":
    unittest.main()
