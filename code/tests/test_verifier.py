"""Constraint checks in agent/verifier.py, driven from the worked sample plans."""
import unittest

from tests import _support as S
from agent import verifier
from agent.data import CaseView


@unittest.skipUnless(S.HAVE_DATA, S.SKIP_REASON)
class VerifierConstraints(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.st = S.store()
        cls.reqs = S.requests("sample_marketing_requests.csv")
        cls.gold = S.gold_plans()
        # a funded gold case with room to add a test comparison
        cls.cid = next(c for c in sorted(cls.gold) if cls.gold[c]["allocations"] and cls.gold[c]["decision_metrics"])

    def setUp(self):
        self.req = self.reqs[self.cid]
        self.view = CaseView(self.st, self.req)
        self.plan = S.clone(self.gold[self.cid])

    def errors(self, plan=None, view=None):
        return verifier.verify(view or self.view, plan or self.plan)[0]

    def assertError(self, needle, plan=None, view=None):
        errs = self.errors(plan, view)
        self.assertTrue(any(needle in e for e in errs), "expected an error containing %r, got %r" % (needle, errs))

    # ---------------------------------------------------------------- baseline
    def test_all_gold_sample_plans_pass(self):
        for cid, plan in sorted(self.gold.items()):
            errs = verifier.verify(CaseView(self.st, self.reqs[cid]), plan)[0]
            self.assertEqual(errs, [], cid)

    # -------------------------------------------------------------- structure
    def test_arrays_must_be_lists(self):
        self.plan["allocations"] = {"not": "a list"}
        self.assertError("allocations must be an array")

    def test_rationale_required(self):
        self.plan["rationale"] = "  "
        self.assertError("rationale must be a non-empty string")

    # ------------------------------------------------------------ allocations
    def _set_amount(self, amt):
        self.plan["allocations"] = [dict(self.plan["allocations"][0], allocation_usd=amt)]
        self.plan["unallocated_budget_usd"] = self.req["budget_usd"] - amt

    def test_budget_identity(self):
        self.plan["unallocated_budget_usd"] = self.plan["unallocated_budget_usd"] + 1
        self.assertError("unallocated_budget_usd")

    def test_total_above_budget(self):
        self._set_amount(self.req["budget_usd"] + 1)
        self.assertError("exceed the budget")

    def test_non_positive_allocation(self):
        self._set_amount(0)
        self.assertError("must be a positive number")

    def test_scope_cap(self):
        for cid in sorted(self.gold):
            req = self.reqs[cid]
            plan = S.clone(self.gold[cid])
            if not plan["allocations"]:
                continue
            sid = plan["allocations"][0]["scope"]["scope_id"]
            cap = self.st.scopes[sid]["max_spend_usd"]
            if cap is not None and cap + 1 <= req["budget_usd"]:
                plan["allocations"] = [dict(plan["allocations"][0], allocation_usd=cap + 1)]
                plan["unallocated_budget_usd"] = req["budget_usd"] - cap - 1
                self.assertError("exceed the scope cap", plan, CaseView(self.st, req))
                return
        self.skipTest("no sample case with a scope cap below its budget")

    def test_ineligible_scope(self):
        for cid in sorted(self.gold):
            req = self.reqs[cid]
            plan = S.clone(self.gold[cid])
            v = CaseView(self.st, req)
            bad = [s["scope_id"] for s in v.case_scopes() if s["eligible"] != 1]
            if plan["allocations"] and bad:
                plan["allocations"][0]["scope"] = {"scope_id": bad[0]}
                self.assertError("not eligible", plan, v)
                return
        self.skipTest("no sample case with an ineligible scope")

    def test_scope_of_another_case(self):
        foreign = next(s for s in sorted(self.st.scopes) if self.st.scopes[s]["case_id"] not in (None, self.cid))
        self.plan["allocations"][0]["scope"] = {"scope_id": foreign}
        self.assertError("not one of this case's scopes")

    def test_peer_ad_cannot_be_funded(self):
        peer = next((a["ad_id"] for a in self.st.ads_by_campaign[self.req["campaign_id"]] if a["ad_source"] == "peer"), None)
        if peer is None:
            peer = next(a for a in sorted(self.st.ads) if self.st.ads[a]["ad_source"] == "peer")
        self.plan["allocations"][0]["ad_variant_id"] = peer
        self.assertError("peer ads cannot be funded")

    def test_ad_of_another_campaign(self):
        other = next(a for a in sorted(self.st.ads) if self.st.ads[a]["campaign_id"] != self.req["campaign_id"]
                     and self.st.ads[a]["ad_source"] == "campaign")
        self.plan["allocations"][0]["ad_variant_id"] = other
        self.assertError("ad belongs to")

    def test_unknown_ad(self):
        self.plan["allocations"][0]["ad_variant_id"] = "ad_does_not_exist"
        self.assertError("unknown ad_variant_id")

    # ------------------------------------------------------- decision metrics
    def _funded_metric(self):
        a = self.plan["allocations"][0]
        return next(m for m in self.plan["decision_metrics"]
                    if m["ad_variant_id"] == a["ad_variant_id"] and m["scope"]["scope_id"] == a["scope"]["scope_id"])

    def test_funded_pair_needs_decision_metrics(self):
        m = self._funded_metric()
        self.plan["decision_metrics"] = [x for x in self.plan["decision_metrics"] if x is not m]
        self.assertError("has no decision_metrics entry")

    def test_pending_value_must_be_null(self):
        m = self._funded_metric()
        m["primary"]["status"] = "pending"
        m["primary"]["value"] = 1.0
        self.assertError("value must be null")

    def test_meets_limit_must_match_value(self):
        m = self._funded_metric()
        m["secondary"]["meets_limit"] = not m["secondary"]["meets_limit"]
        self.assertError("meets_limit is")

    def test_funded_pair_failing_limit(self):
        m = self._funded_metric()
        op, lim = self.req["secondary_operator"], self.req["secondary_limit_pct"]
        m["secondary"]["value"] = lim + 50 if op.startswith("<") else lim - 50
        m["secondary"]["meets_limit"] = False
        self.assertError("fails the secondary limit")

    def test_operator_and_limit_must_match_request(self):
        m = self._funded_metric()
        m["secondary"]["operator"] = ">=" if self.req["secondary_operator"] == "<=" else "<="
        m["secondary"]["limit"] = self.req["secondary_limit_pct"] + 1
        errs = self.errors()
        self.assertTrue(any("operator must be" in e for e in errs))
        self.assertTrue(any("limit must be" in e for e in errs))

    def test_bad_status_value(self):
        self._funded_metric()["primary"]["status"] = "guessed"
        self.assertError("status must be one of")

    # ------------------------------------------------------------ comparisons
    def _proposed(self, **kw):
        left = self.req["budget_usd"] - sum(a["allocation_usd"] for a in self.plan["allocations"])
        c = {"status": "proposed", "comparison_id": None, "arms": ["a", "b"], "varied": ["x"], "held_fixed": ["y"],
             "decision_rule": "switch if cheaper and within the limit", "estimated_cost_usd": 10,
             "available_for_test_usd": left, "fits_budget": 10 <= left}
        c.update(kw)
        self.plan["comparisons"] = [c]

    def test_valid_proposed_comparison_passes(self):
        self._proposed()
        self.assertEqual([e for e in self.errors() if e.startswith("comparisons")], [])

    def test_proposed_comparison_needs_null_id(self):
        self._proposed(comparison_id="ab-test_1")
        self.assertError("must have comparison_id null")

    def test_proposed_comparison_needs_decision_rule(self):
        self._proposed(decision_rule="")
        self.assertError("needs a decision_rule")

    def test_available_for_test_matches_budget_left(self):
        self._proposed(available_for_test_usd=10 ** 6, fits_budget=True)
        self.assertError("available_for_test_usd")

    def test_fits_budget_consistency(self):
        left = self.req["budget_usd"] - sum(a["allocation_usd"] for a in self.plan["allocations"])
        self._proposed(estimated_cost_usd=left + 1000, fits_budget=True)
        self.assertError("fits_budget should be False")

    def test_analyzed_comparison_must_be_real(self):
        self.plan["comparisons"] = [{"status": "analyzed", "comparison_id": "ab-test_nope", "arms": [], "varied": [],
                                     "held_fixed": [], "finding": "x"}]
        self.assertError("unknown comparison_id")

    # -------------------------------------------------------------- evidence
    def test_unknown_evidence_id(self):
        self.plan["evidence_refs"].append({"source_id": "outcome-report_does_not_exist", "detail": "x"})
        self.assertError("unknown source_id")

    def test_evidence_after_cutoff(self):
        late = next(o for o in sorted(self.st.outcomes) if self.st.outcomes[o]["reported_on"] > self.req["as_of"])
        self.plan["evidence_refs"].append({"source_id": late, "detail": "x"})
        self.assertError("was not reported by the cutoff")

    def test_evidence_from_another_case(self):
        other = next(c for c in sorted(self.reqs) if c != self.cid)
        self.plan["evidence_refs"].append({"source_id": other, "detail": "x"})
        self.assertError("cites another case")


if __name__ == "__main__":
    unittest.main()
