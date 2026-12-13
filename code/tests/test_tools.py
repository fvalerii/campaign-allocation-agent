"""Tool guards in agent/tools.py: campaign isolation for get_video_segments, case scope checks."""
import json
import unittest

from tests import _support as S
from agent.data import CaseView
from agent.tools import ToolError, Toolbox


@unittest.skipUnless(S.HAVE_DATA, S.SKIP_REASON)
class VideoSegmentsIsolation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.st = S.store()
        cls.reqs = S.requests()
        # a request whose own case has a visible delivery with visible segments
        cls.req, cls.own = None, None
        for req in cls.reqs.values():
            v = CaseView(cls.st, req)
            for d in v.deliveries_for_scopes(v.scope_ids):
                if any(s["reported_on"] <= v.as_of for s in cls.st.segments_by_delivery.get(d["delivery_id"], [])):
                    cls.req, cls.own = req, d
                    break
            if cls.req:
                break

    def toolbox(self):
        return Toolbox(self.st, CaseView(self.st, self.req))

    def test_own_campaign_delivery_returns_segments(self):
        out = json.loads(self.toolbox().run("get_video_segments", {"delivery_ids": [self.own["delivery_id"]]}))
        self.assertEqual(out["deliveries"][0]["delivery_id"], self.own["delivery_id"])
        self.assertTrue(out["deliveries"][0]["segments"])

    def test_other_campaign_delivery_is_refused(self):
        v = CaseView(self.st, self.req)
        other = next(d for d in sorted(self.st.deliveries.values(), key=lambda d: d["delivery_id"])
                     if self.st.ads[d["ad_id"]]["campaign_id"] != self.req["campaign_id"]
                     and v.visible(d) and self.st.segments_by_delivery.get(d["delivery_id"]))
        with self.assertRaises(ToolError) as cm:
            self.toolbox().run("get_video_segments", {"delivery_ids": [other["delivery_id"]]})
        self.assertIn("belongs to", str(cm.exception))

    def test_mixed_request_is_refused_entirely(self):
        other = next(d for d in sorted(self.st.deliveries.values(), key=lambda d: d["delivery_id"])
                     if self.st.ads[d["ad_id"]]["campaign_id"] != self.req["campaign_id"]
                     and d["delivery_date"] <= self.req["as_of"])
        with self.assertRaises(ToolError):
            self.toolbox().run("get_video_segments", {"delivery_ids": [self.own["delivery_id"], other["delivery_id"]]})

    def test_delivery_after_cutoff_is_refused(self):
        tb = Toolbox(self.st, CaseView(self.st, dict(self.req, as_of=S.day_before(self.own["delivery_date"]))))
        with self.assertRaises(ToolError):
            tb.run("get_video_segments", {"delivery_ids": [self.own["delivery_id"]]})

    def test_segments_reported_after_cutoff_are_dropped(self):
        segs = self.st.segments_by_delivery[self.own["delivery_id"]]
        late = min(s["reported_on"] for s in segs)
        if late <= self.own["delivery_date"]:
            self.skipTest("segments reported on the delivery date")
        tb = Toolbox(self.st, CaseView(self.st, dict(self.req, as_of=S.day_before(late))))
        out = json.loads(tb.run("get_video_segments", {"delivery_ids": [self.own["delivery_id"]]}))
        self.assertEqual(out["deliveries"][0]["segments"], [])


@unittest.skipUnless(S.HAVE_DATA, S.SKIP_REASON)
class ScopeGuards(unittest.TestCase):
    def test_foreign_scope_refused_and_perf_scopes_tracked(self):
        st = S.store()
        req = S.requests()["case_452"]
        tb = Toolbox(st, CaseView(st, req))
        foreign = next(s["scope_id"] for s in st.scopes.values() if s["case_id"] not in (None, "case_452"))
        with self.assertRaises(ToolError):
            tb.run("get_scope_performance", {"scope_ids": [foreign]})
        self.assertEqual(tb.perf_scopes, set())
        own = tb.view.scope_ids[0]
        tb.run("get_scope_performance", {"scope_ids": [own]})
        self.assertEqual(tb.perf_scopes, {own})

    def test_other_campaign_brief_and_creative_refused(self):
        st = S.store()
        req = S.requests()["case_452"]
        tb = Toolbox(st, CaseView(st, req))
        other_camp = next(c for c in sorted(st.briefs) if c != req["campaign_id"])
        other_ad = next(a for a in sorted(st.ads) if st.ads[a]["campaign_id"] != req["campaign_id"])
        with self.assertRaises(ToolError):
            tb.run("get_brief", {"campaign_id": other_camp})
        with self.assertRaises(ToolError):
            tb.run("inspect_creative", {"ad_id": other_ad})


if __name__ == "__main__":
    unittest.main()
