"""Evaluator fixes in evaluation/main.py: quote pairing, quote-aware timestamps, campaign-wide quote search."""
import unittest

from tests import _support as S

LQ, RQ = chr(0x201C), chr(0x201D)


class QuoteAndTimestampParsing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ev = S.load_evaluator()

    def test_straight_quotes_pair_in_order(self):
        text = 'the image button says "Read the guide" while the platform CTA says "Download"'
        spans = self.ev._quoted_spans(text)
        self.assertEqual(spans, ["Read the guide", "Download"])
        self.assertNotIn(" while the platform CTA says ", spans)

    def test_curly_quotes_pair(self):
        text = "copy says " + LQ + "playbook" + RQ + " and image says " + LQ + "guide" + RQ
        self.assertEqual(self.ev._quoted_spans(text), ["playbook", "guide"])

    def test_unbalanced_trailing_quote_is_ignored(self):
        self.assertEqual(self.ev._quoted_spans('a "b" c "dangling'), ["b"])

    def test_timestamps_inside_single_quotes_are_ignored(self):
        ref = ("00:00-00:03 (woman with iced drink, 'Coffee break? We've got you.') versus selector at "
               "00:04-00:07.5 ('Pickup time', 'ASAP in 3-6 mins', '11:10-11:15')")
        self.assertEqual(self.ev._ts_seconds(ref), [0.0, 3.0, 4.0, 7.5])

    def test_timestamps_inside_double_and_curly_quotes_are_ignored(self):
        ref = 'scene 00:02 shows "open 09:30-21:00" and ' + LQ + "pickup 11:10" + RQ + " then 00:05"
        self.assertEqual(self.ev._ts_seconds(ref), [2.0, 5.0])

    def test_apostrophes_do_not_hide_timestamps(self):
        self.assertEqual(self.ev._ts_seconds("the brand's cup appears at 00:06 and the logo's at 00:08"), [6.0, 8.0])


class UsageReportNotes(unittest.TestCase):
    """Reproducibility notes are derived from the usage records, never from hardcoded model names."""

    @classmethod
    def setUpClass(cls):
        cls.ev = S.load_evaluator()

    def rows(self, agent, judge_calls, substituted=0):
        rows = [{"phase": "agent", "model_requested": agent, "model": agent} for _ in range(3)]
        rows += [{"phase": "creative_inspection", "model_requested": agent, "model": agent}]
        rows += [{"phase": "judge", "model_requested": "claude-haiku-5-5", "model": "claude-haiku-5-5"}
                 for _ in range(judge_calls)]
        rows += [{"phase": "agent", "model_requested": agent, "model": "fallback-model"} for _ in range(substituted)]
        return rows

    def test_names_the_models_actually_used(self):
        text = "\n".join(self.ev._reproducibility_notes(self.rows("claude-sonnet-5-5", 4), 2))
        self.assertIn("`claude-sonnet-5-5`", text)
        self.assertNotIn("Opus", text)
        self.assertIn("4 calls over 2 requests (2 evaluation passes)", text)
        self.assertIn("No call in this run was served by a different model", text)

    def test_fallback_excludes_haiku_and_reports_substitutions(self):
        text = "\n".join(self.ev._reproducibility_notes(self.rows("claude-opus-5-5", 2, substituted=1), 2))
        fallback_line = next(l for l in text.splitlines() if "fallbacks" in l)
        self.assertIn("claude-opus-5-5", fallback_line)
        self.assertNotIn("claude-haiku-5-5", fallback_line)
        self.assertIn("1 call(s) with a different model", fallback_line)
        self.assertIn("(1 evaluation pass)", text)


@unittest.skipUnless(S.HAVE_DATA, S.SKIP_REASON)
class CampaignWideQuoteSearch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from agent.config import OUTPUT_HEADER
        from agent.writer import empty_plan, plan_to_row
        cls.ev = S.load_evaluator()
        cls.st = S.store()
        # an ad with no copy and a sibling ad (same campaign) whose copy we quote
        target = next(a for a in sorted(cls.st.ads) if cls.st.ads[a]["ad_source"] == "campaign" and not cls.st.ads[a]["ad_copy"])
        camp = cls.st.ads[target]["campaign_id"]
        sibling = next(a for a in sorted(cls.st.ads) if cls.st.ads[a]["campaign_id"] == camp and cls.st.ads[a]["ad_copy"]
                       and len(cls.st.ads[a]["ad_copy"].split("\n")[0]) >= 12)
        cls.target, cls.sibling_line = target, cls.st.ads[sibling]["ad_copy"].split("\n")[0]
        cls.req = next(r for r in S.requests().values() if r["campaign_id"] == camp)
        cls.OUTPUT_HEADER = OUTPUT_HEADER
        cls.empty_plan, cls.plan_to_row = staticmethod(empty_plan), staticmethod(plan_to_row)

    def quote_warnings(self, reference):
        plan = self.empty_plan(self.req, "unit test")
        plan["creative_recommendations"] = [{"ad_variant_id": self.target, "element": "copy",
                                             "proposed_change": "add the line", "reference": reference}]
        row = dict(zip(self.OUTPUT_HEADER, self.plan_to_row(self.req["case_id"], plan)))
        res = self.ev.evaluate_case(self.st, self.req, row, None, {})
        return [w for w in res["reasoning_warn"] if "quoted text not found" in w]

    def test_quote_from_sibling_campaign_ad_is_found(self):
        self.assertEqual(self.quote_warnings('Sibling ad line: "%s"' % self.sibling_line), [])

    def test_invented_quote_is_flagged(self):
        self.assertEqual(len(self.quote_warnings('Copy says "this sentence appears in no ad of the campaign"')), 1)


if __name__ == "__main__":
    unittest.main()
