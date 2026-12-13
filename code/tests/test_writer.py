"""plan_for_output fallback and CSV formatting in agent/writer.py (no dataset needed)."""
import csv
import json
import os
import tempfile
import unittest

from tests import _support  # noqa: F401  (path setup and API block)
from agent.config import OUTPUT_HEADER
from agent.writer import empty_plan, plan_for_output, plan_to_row, write_csv

REQ = {"case_id": "case_9", "budget_usd": 125}
AGENT_PLAN = {"allocations": [{"ad_variant_id": "ad_1", "scope": {"scope_id": "scope_1"}, "allocation_usd": 125}],
              "unallocated_budget_usd": 0, "decision_metrics": [], "creative_recommendations": [],
              "comparisons": [], "evidence_refs": [{"source_id": "case_9", "detail": "x"}], "rationale": "fund it"}


class PlanForOutput(unittest.TestCase):
    def assertFallback(self, trace):
        p = plan_for_output(REQ, trace)
        self.assertEqual(p["allocations"], [])
        self.assertEqual(p["unallocated_budget_usd"], 125)
        self.assertEqual(p["evidence_refs"][0]["source_id"], "case_9")
        self.assertIn("No plan passed verification", p["rationale"])
        return p

    def test_clean_accept_keeps_agent_plan(self):
        self.assertIs(plan_for_output(REQ, {"final_state": "ACCEPT", "final_errors": [], "plan": AGENT_PLAN}), AGENT_PLAN)

    def test_exhausted_with_errors_falls_back(self):
        p = self.assertFallback({"final_state": "EXHAUSTED", "final_errors": ["allocations total 999 exceed the budget"],
                                 "plan": AGENT_PLAN})
        self.assertIn("exceed the budget", p["rationale"])

    def test_accept_with_recorded_errors_falls_back(self):
        self.assertFallback({"final_state": "ACCEPT", "final_errors": ["x"], "plan": AGENT_PLAN})

    def test_exhausted_without_errors_falls_back(self):
        self.assertFallback({"final_state": "EXHAUSTED", "final_errors": [], "plan": AGENT_PLAN})

    def test_missing_plan_falls_back(self):
        self.assertFallback({"final_state": "ACCEPT", "final_errors": [], "plan": None})

    def test_missing_state_falls_back(self):
        self.assertFallback({"plan": AGENT_PLAN})

    def test_zero_budget(self):
        self.assertEqual(empty_plan({"case_id": "case_9", "budget_usd": None}, "r")["unallocated_budget_usd"], 0)


class RowFormat(unittest.TestCase):
    def test_row_is_compact_single_line(self):
        plan = dict(AGENT_PLAN, unallocated_budget_usd=5.0, rationale="line one\n  line   two")
        row = plan_to_row("case_9", plan)
        self.assertEqual(len(row), len(OUTPUT_HEADER))
        self.assertEqual(row[2], "5")
        self.assertEqual(row[7], "line one line two")
        self.assertNotIn(" ", row[1])
        self.assertEqual(json.loads(row[1]), plan["allocations"])

    def test_non_list_fields_become_empty_arrays(self):
        row = plan_to_row("case_9", dict(AGENT_PLAN, comparisons=None))
        self.assertEqual(row[5], "[]")

    def test_csv_header_and_lf(self):
        fd, path = tempfile.mkstemp(suffix=".csv")
        os.close(fd)
        try:
            write_csv(path, [plan_to_row("case_9", AGENT_PLAN)])
            with open(path, "rb") as fh:
                raw = fh.read()
            self.assertNotIn(b"\r", raw)
            with open(path, encoding="utf-8", newline="") as fh:
                rows = list(csv.reader(fh))
            self.assertEqual(rows[0], OUTPUT_HEADER)
            self.assertEqual(rows[1][0], "case_9")
        finally:
            os.remove(path)


if __name__ == "__main__":
    unittest.main()
