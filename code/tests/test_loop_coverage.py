"""Agent loop behaviour with a scripted stand-in for the model (agent/loop.py). No API calls."""
import unittest
from types import SimpleNamespace
from unittest import mock

from tests import _support as S
from agent import loop
from agent.data import CaseView
from agent.writer import empty_plan


def tool_use(i, name, args):
    return SimpleNamespace(type="tool_use", id="toolu_%d" % i, name=name, input=args)


def turn(*blocks, stop="tool_use"):
    return SimpleNamespace(content=list(blocks), stop_reason=stop, usage=None)


class Script:
    """Returns the scripted responses in order and records the messages sent with each call."""

    def __init__(self, responses):
        self.responses = list(responses)
        self.sent = []

    def __call__(self, phase, model, **params):
        self.sent.append([dict(m) for m in params["messages"]])
        if not self.responses:
            raise AssertionError("loop asked for more model turns than scripted")
        return self.responses.pop(0)


def tool_results(messages):
    last = messages[-1]["content"]
    return [b for b in last if isinstance(b, dict) and b.get("type") == "tool_result"] if isinstance(last, list) else []


@unittest.skipUnless(S.HAVE_DATA, S.SKIP_REASON)
class CoverageWarning(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.st = S.store()
        reqs = S.requests()
        # a case with at least two eligible scopes (case_452 in the kickoff data)
        cls.req = reqs["case_452"] if "case_452" in reqs else next(
            r for r in reqs.values()
            if sum(s["eligible"] == 1 for s in CaseView(cls.st, r).case_scopes()) >= 2)
        cls.eligible = [s["scope_id"] for s in CaseView(cls.st, cls.req).case_scopes() if s["eligible"] == 1]
        cls.plan = empty_plan(cls.req, "unit test")

    def run_script(self, responses):
        script = Script(responses)
        with mock.patch.object(loop.llm, "create", script):
            trace = loop.run_case(self.st, self.req)
        return trace, script

    def verify_events(self, trace):
        return [e for e in trace["events"] if e.get("state") == "VERIFY" and "errors" in e]

    def test_unexamined_scope_warns_then_clears(self):
        first, rest = self.eligible[0], self.eligible[1:]
        trace, script = self.run_script([
            turn(tool_use(1, "list_case_scopes", {"case_id": self.req["case_id"]}),
                 tool_use(2, "get_scope_performance", {"scope_ids": [first]})),
            turn(tool_use(3, "submit_plan", self.plan)),
            turn(tool_use(4, "get_scope_performance", {"scope_ids": rest})),
            turn(tool_use(5, "submit_plan", self.plan)),
        ])
        v1, v2 = self.verify_events(trace)
        cov1 = [w for w in v1["warnings"] if "never examined" in w]
        self.assertEqual(len(cov1), 1)
        for sid in rest:
            self.assertIn(sid, cov1[0])
        self.assertNotIn(first, cov1[0])
        # the warning reached the agent as a non-error tool result that says the plan is not accepted
        res = tool_results(script.sent[2])
        self.assertEqual(len(res), 1)
        self.assertFalse(res[0].get("is_error", False))
        self.assertIn("NOT accepted", res[0]["content"])
        self.assertIn("never examined", res[0]["content"])
        self.assertFalse([w for w in v2["warnings"] if "never examined" in w])
        self.assertEqual(trace["final_state"], "ACCEPT")
        self.assertEqual(trace["verify_rounds"], 2)

    def test_no_warning_when_all_eligible_scopes_examined(self):
        trace, _ = self.run_script([
            turn(tool_use(1, "get_scope_performance", {"scope_ids": self.eligible})),
            turn(tool_use(2, "submit_plan", self.plan)),
        ])
        (v1,) = self.verify_events(trace)
        self.assertFalse([w for w in v1["warnings"] if "never examined" in w])
        self.assertEqual(trace["final_state"], "ACCEPT")
        self.assertEqual(trace["verify_rounds"], 1)

    def test_warning_acknowledged_without_resubmission_is_accepted(self):
        trace, _ = self.run_script([
            turn(tool_use(1, "submit_plan", self.plan)),
            turn(SimpleNamespace(type="text", text="The plan stands as submitted."), stop="end_turn"),
        ])
        self.assertEqual(trace["final_state"], "ACCEPT")
        self.assertTrue(any(e.get("note", "").startswith("accepted: warnings acknowledged") for e in trace["events"]))

    def test_verifier_error_is_returned_as_error_and_blocks_acceptance(self):
        bad = dict(self.plan, unallocated_budget_usd=(self.req["budget_usd"] or 0) + 1)
        trace, script = self.run_script([
            turn(tool_use(1, "get_scope_performance", {"scope_ids": self.eligible})),
            turn(tool_use(2, "submit_plan", bad)),
            turn(tool_use(3, "submit_plan", self.plan)),
        ])
        res = tool_results(script.sent[2])
        self.assertTrue(res[0]["is_error"])
        self.assertIn("unallocated_budget_usd", res[0]["content"])
        self.assertEqual(trace["final_state"], "ACCEPT")
        self.assertEqual(trace["final_errors"], [])

    def test_refusal_is_retried_and_not_kept_in_history(self):
        trace, script = self.run_script([
            turn(stop="refusal"),
            turn(tool_use(1, "get_scope_performance", {"scope_ids": self.eligible})),
            turn(tool_use(2, "submit_plan", self.plan)),
        ])
        self.assertEqual(trace["final_state"], "ACCEPT")
        self.assertTrue(any("refusal; retrying" in str(e.get("note", "")) for e in trace["events"]))
        self.assertEqual(len(script.sent[0]), len(script.sent[1]))   # the refused turn was not appended


if __name__ == "__main__":
    unittest.main()
