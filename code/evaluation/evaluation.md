# Evaluation report

Run: `final`. Generated 2026-12-12T19:39:44Z by `evaluation/main.py`.

Each case is reviewed on three axes. **Evidence**: did the agent retrieve the brief, the case scopes, scope performance, ad limits and any completed comparisons, and does every cited record exist, belong to the case and fall within the `as_of` cutoff? **Reasoning**: do metrics recompute from the visible records, are comparisons and test feasibility correct, and are creative references real? **Decision**: does the plan respect eligibility, caps, budget and the secondary limit, and fit the client's objective? FAIL = a hard constraint or contract violation; WARN = a soft issue worth review; PASS = no issue found. The deterministic checks reuse `agent/verifier.py` independently of the agent loop; the objective-fit check uses an evaluator-only ranking.

## Summary

| Verdict | Cases |
| --- | --- |
| PASS | 154 |
| WARN | 346 |
| FAIL | 0 |

- Evidence: PASS 500, WARN 0, FAIL 0
- Reasoning: PASS 220, WARN 280, FAIL 0
- Decision: PASS 332, WARN 168, FAIL 0
- Agent loop end states: {'ACCEPT': 500}
- Verification rounds per case: mean 1.07, max 3 (cases needing a revision: 33)
- Output contract: 500 records; no issues
- LLM judge (claude-haiku-5-5): on

### Most frequent findings

- 242 x judge: claims_supported WARN
- 132 x judge: answers_question WARN
- 35 x judge: test_design WARN
- 23 x comparisons# varies # elements; do not credit a single element from it
- 16 x funded # @ # although # scores better on cost_per_outcome in that scope and had room
- 12 x funded # @ # although # scores better on net_value in that scope and had room
- 10 x judge: claims_supported FAIL
- 10 x funded # @ # although # scores better on max_confirmed_outcomes in that scope and had room
- 8 x judge: answers_question FAIL
- 8 x decision_metrics#: spend_usd # differs from visible deliveries total # (['#'])
- 6 x decision_metrics#: qualifying_outcomes # differs from the visible first_fulfilled_attributed_app_order count #
- 3 x judge: test_design FAIL

## Per-case verdicts

### case_36: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported FAIL, test_design NA. Leads with ad_09, which holds under contribution math (about $574 vs $522). But the stated $449.42 and $397.25 do not use the $22/$25 contributions and cannot be reproduced from the cited records. The rationale's cost-per-unit logic also ignores the requested basis.
- Reason: WARN: judge: claims_supported FAIL; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t4:submit_plan

### case_37: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan answers which ad, where, and how much: ad_98 in Colorado ($65) and Texas ($35), with $30 left unallocated. Figures recompute correctly from the cited spend, outcome, and uninstall records. The 'planning attribution' label is an uncited characterization, but it does not change the decision.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_38: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan answers the question: it funds ad_67 with the full $145. Recomputed figures match the cited records ($2.62 vs $3.31; 8.0% vs 6%). The ad_67 rate meets the limit exactly, and the plan says so. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_41: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Cost-per-claim figures ($3.80 vs $8.64) and rejected rates (6.86%, 7.27%) recompute correctly from the cited counts. The plan scopes the credit to Greater London, one day, and says West Midlands is not fundable. The randomisation claim is asserted, not evidenced.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_43: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out (4.15, 7.14%, 7.54, 7.41%) and both ads clear the 9-outcome minimum. Rationale wrongly ties ad_42 getting nothing to its $80 cap, which is a limit, not a reason. Other ads' lack of evidence is asserted without a cited record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_44: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recomputed projections check out: ad_50 about $584.6 net versus ad_51 about $520.1, after subtracting the $125 spend. Both pass the 8% late-delivery limit. The plan states its assumption that observed cost per outcome holds at the smaller block size. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t4:submit_plan

### case_46: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Answers both parts: rejects delivery_1963 as a benchmark and allocates the full $135 to ad_58 in eligible scope_1082. The arithmetic checks out. The rationale presents $4.14 and 10.42% as expected results at $135, but both come from $310.15 of historical spend.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_47: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Plan states the claim is limited to US Eastern desktop prompt, bans Pacific repeat, and requires a new test elsewhere. Arithmetic checks: $4.36 vs $9.44, 10.75% and 11.24% failure rates, both under 12%.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_48: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. The plan answers the claim and repeat-scope questions, but never confirms the 100 and 44 outcomes were deduplicated to one attended demo per company, as requested. Arithmetic and the single-variable test check out.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_49: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The $150 allocation to ad_72/scope_666 matches its $150 cap. Cost per outcome ($5.98 vs $8.70) and invalid rates (7.59%, 6.76%) recompute correctly from the cited counts. Market and device/OS is identified as the relevant breakdown. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_50: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Budget math ($115 + $50 ≤ $166) and the Jan 31 timing check out. The claims that ad_05 uses 'generic copy' and that '34 available' recipients exist are not in any cited record. Test design varies one element and gives a clear decision rule.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t4:submit_plan

### case_52: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arithmetic checks out, and the plan answers the allocation, crediting, and clearance questions. But it calls $7.34 a verified purchase cost while dedup is unverified, and funding ad_71 adds a caption its control arm never had.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t3:submit_plan

### case_54: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Projections check out: ad_41 150/1453.08×108≈11.15→11 and ad_42 71/1453.08×156≈7.62→7. Both return rates are under 10%. Booking the $150 ad_41 block and leaving $10 unallocated follows the stated rules.
- Reason: WARN: funded ad_41 @ scope_336 although ad_42 scores better on max_confirmed_outcomes in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_55: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Commits $60 to ad_47 and leaves $60 unallocated, with numbers that reconcile. The ad_46 CTA test is triggered by the zero settled count. However, it never states the test's spend or start condition beyond vague 'after budget is available'.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_57: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Addresses both parts: delivery_1967 is rejected as a benchmark (ineligible scope, Feb window, no four-line or transfer data), and $145 goes to ad_28 in eligible scope_1085. Cost and failure figures recompute correctly from the cited records.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_58: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Recomputed ad_131 ($11.20, 8.89%) and ad_184 failure (8.77%) correctly, and the 56-publication threshold checks out. However, the requested count of one verified first campaign per eligible marketer is never computed; dedup is deferred.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_59: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 5 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recomputed both bookings: ad_101 gives 21 orders, net $46.65; ad_102 gives 28 orders, net $26.00. Both meet the 8% cancellation limit. ad_101 is the better full-budget choice, and the $135 allocation fits the cap.
- Reason: WARN: funded ad_101 @ scope_340 although ad_102 scores better on net_value in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:calc > t3:calc > t4:calc > t4:calc > t5:submit_plan

### case_60: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recommendation of ad_71 in scope_343 follows from cited metrics: 9.34 CPO, 8% invalid rate, and ad_72 failing at 11%. However, the rationale labels scope_344 as Nashik, which the evidence does not state, and 'no ad limits are in force' is unsupported.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_61: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. The plan names ad_64, the keep-visible elements, and the unproven copy test. The creative rationale cites a '$50,000 headline' that does not appear in the referenced copy, so that claim is unsupported.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t2:inspect_creative > t3:submit_plan

### case_62: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates $62 to ad_136 and leaves $63 unallocated, with the ad_135 $0 cap explained. Cost-per-outcome and failure-rate figures recompute correctly from the cited spend, outcomes, and failure counts. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_63: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recomputed both projections (131/414.16×48≈15.18→15; 62/414.16×64≈9.58→9) and both transfer-failure rates (7.69%, 7.46%); all match the cited records. One complete block booked within $145. No test is proposed.
- Reason: WARN: funded ad_28 @ scope_345 although ad_29 scores better on max_confirmed_outcomes in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_64: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Funding choice, visible copy, and the reorder answer are addressed, and the arithmetic checks. However, the plan never states whether outcomes count each eligible organization once. It also calls ad_134 'better' in New York without citing any ad_134 figures.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t4:submit_plan

### case_65: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out and the $135 goes to ad_58 in scope_347. However, the rationale treats 288 scheduled announcements and 69 outcomes as workspace counts, though the records describe announcements and cross-posts. The funnel comparison's unit is unverified.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_67: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation, scope cap, and per-ad figures check out ($3,745.92/112 vs $2,401.92/80; 6.32% and 5.74% return rates). The rationale's claim of 'no ad-specific limit in force' has no supporting record, and the gap's split by unfulfilled and different-SKU orders is not quantified.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_68: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design WARN. Spend, New Balance bar, and peer idea are addressed, and the metric arithmetic checks out. But the rationale calls ad_93 an ineligible New York scope, while decision_metrics places ad_93 in scope_1092, and 'New York' appears nowhere in the evidence. The test rule also switches on an interaction bar rather than the primary metric alone.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:submit_plan

### case_70: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation and per-order costs check out ($79.45/19 = $4.18). Return-rate figures match 3/38 and 3/39. The 38-order return denominator doesn't reconcile with 19 retained orders, so the rationale should explain that gap.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_71: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Recommends ad_200 at the $150 cap, citing the 00:00.4-00:04.4 caption and ad-limit_819, and reports both arms correctly. The 'CTA clicks rise to 0.79' claim lacks a baseline in the records. The follow-up test varies one element with a decision rule.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_200 @ scope_1094 although ad_201 scores better on cost_per_outcome in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t2:inspect_creative > t3:get_video_segments > t4:submit_plan

### case_72: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Addresses all parts: $120 to ad_85, Meesho as directional target, and one peer copy idea. Metrics recompute correctly. WARN: the 2.51% target includes reactions and a different scope, yet the decision rule uses it without that caveat.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_73: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Plan rejects delivery_1988 as a benchmark for ineligible scope, missing reviews and failure data, and allocates the full $125 to ad_135 in scope_1100. Cited costs and rates match the spend and counts, and the failure rate is within the 12% limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_74: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Numbers check out: $3.53 (77.56/22) and 7.27% (4/55) for ad_127, both within the 11-outcome and 10% limits. The no-cap assumption is flagged as such. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_75: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question FAIL, claims_supported PASS, test_design NA. Picks ad_54 and names the ownership-breakdown cue, but never addresses the requested one-attended-demo-per-qualifying-company credit. The 40 outcomes are not shown as deduplicated by company. Arithmetic and no-show figures match the cited records.
- Reason: WARN: judge: answers_question FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t3:inspect_creative > t4:submit_plan

### case_76: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question FAIL, claims_supported PASS, test_design NA. The plan never computes the requested ratio of audited QR sessions at signed Greater London posters to all audited ad-attributed QR sessions. It uses claim-entry shares instead. Cited figures and the $135 allocation to ad_23 check out.
- Reason: WARN: judge: answers_question FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_77: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Cost-per-outcome ($4.45 vs $9.23) and failure rates (7.14%) match the cited counts. The plan correctly declines to credit one edit, names the eligible scope, and proposes a single-variable CTA test with a decision rule.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t5:submit_plan

### case_78: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Figures check out ($5.57, $7.51, 7.02%, 7.14%). However, the plan never explicitly states how one paid, fulfilled, retained order is counted. The claim that the file name implies on/off-field use, and the 'ad_92 wording' reference, have no support in the cited records.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t2:inspect_creative > t3:submit_plan

### case_80: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Cost figures ($4.40 vs $8.81) and misrouting rates (0.95%, 0.99%) recompute correctly from the cited spend, outcomes, and counts. The plan limits the claim to the combined edit and names the eligible repeat scope. The proposed CTA-only test varies one element and has a decision rule.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t4:submit_plan

### case_81: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation and return-rate figures check out (4/72, 6/103, net values, equal spend). However, the claims that ad_125 and ad_182 have no delivery evidence and that scope_355 is the only eligible scope are not backed by any cited record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_82: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. The $110 shared cap, the $72/$38 split, and the $15 unallocated remainder are consistent with the cited limits. Cost and failure-rate figures recompute correctly from the cited spend, outcomes, and failure counts. The proposed test varies one element, holds the rest fixed, and states a rule on the primary metric and the 12% limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_ad_limits > t2:get_scope_performance > t2:get_ab_tests > t3:submit_plan

### case_83: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Commits $77 to ad_76 (its cap), defers any ad_75 test until the outcome settles, and leaves $78 unallocated. Figures recompute correctly from the cited spend, outcomes, and no-show counts. The $78 reserve has no stated reason.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_85: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Answers the Colorado question: the edit can't be cleared before the 10-21 deadline, so control ad_97 is funded. Arithmetic checks out ($5.68, $3.24, 9.47%). The one-element A/B design and the decision rule are stated.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_86: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Arithmetic checks out ($7.84, $10.55, 6.52%, 7.41%). The ad_208 opening is cited at 00:00-00:01.2 and matches the handoff. The follow-up test changes one element with a clear decision rule, though the new end-card position is unspecified.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t2:inspect_creative > t3:submit_plan

### case_87: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan explains the $65 limit: ad_12 is capped at $65 and ad_13 lacks 11 confirmed outcomes before the deadline. The cited figures check out: $5.99 CPO, 7.84% and 7.38% uninstall rates.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_88: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Bookings ($81 NYC, $68 Chicago) and the $50 test shortfall check out. The timing claim is off: 30 recipients at 18/day needs 2 delivery days, not 1. The Jan 31 result still holds, so the decision is unchanged.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_89: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Answers the edit question: hold until 05-19. Retained counts 84 and 138 are cited, but the plan never ties them explicitly to paid, fulfilled, eligible Stack Leatherette orders. Arithmetic checks out.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_90: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The $125 allocation, 38-unit count, and device/OS breakdown answer the question, and the cost and late-rate figures check out. The claim that ad_09 and ad_11 rank differently in the desktop and Android scopes has no cited ad_09 data behind it.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_91: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Caps, allocations, and the $27 remainder check out, and the test is correctly flagged as unaffordable and unable to settle by Apr 10. However, ad_60 and its 'differs only in one line' claim have no cited record, and the 'could proceed with more budget' note ignores the timing failure.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_93: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design WARN. Arithmetic checks out ($9.51, $7.04, 4.76%, 5.97%). The go-live copy and image are cited, but no timestamp is given and the verified-estimate count is not stated. The proposed copy test has no budget yet must settle by 11-10.
- Reason: WARN: judge: test_design WARN; WARN: funded ad_214 @ scope_1108 although ad_215 scores better on cost_per_outcome in that scope and had room; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t3:inspect_creative > t4:submit_plan

### case_94: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Allocation, cost-per-outcome and invalid-rate figures recompute correctly. However, the 2026-03-08 single-delivery date and 'single delivery' claim aren't in cited records, and two delivery IDs appear. The plan also doesn't confirm the receipt-verified, one-per-code counting rule.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_99: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan answers both parts: it rejects delivery_2004 as a benchmark and allocates the full $145 to ad_67 in scope_1111. The cited ad_67 and ad_68 figures recompute correctly. The rationale calls delivery_2004's scope a London scope, and assigns the $4.23 result to ad_68, but the evidence supports neither attribution.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_100: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Split ($95/$65), current allocation, and the no-impact-on-today's-spend answer all match the cited caps and metrics. The proposed comparison varies one element with a clear decision rule. Note that all three decision rows show identical $661.71 spend, which is worth a data check.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_101: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recommends ad_102 and the cocoa-dusted cup, which the cited ad-limit and metrics support; arithmetic checks out (4.40, 5.88%, 5.17%). The 'drop matcha mention from copy' change cites no matcha text in ad_102's reference.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t3:inspect_creative > t4:submit_plan

### case_102: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan answers yes and allocates the full $130 to ad_13 in scope_361. Its 22 outcomes, $3.36 CPO, and 9/122 (7.38%) uninstall rate match the cited records and clear both thresholds. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_103: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Core eligibility answer (ad_55, $108 cap, $22 unallocated) and CTA check are supported. The plan never addresses counting attended demos once per company. Claims about ad_160, ad_161, ad_56, ad_57 and the 'Cursor $1,090' label cite no records.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t4:submit_plan

### case_106: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design WARN. Per-ad cost, return rate, and CTR arithmetic checks out. The creative rationale overreaches: 'drove' implies causation from aggregate CTR, and 'caption truncated' is not in the cited record. The test's switch rule mixes a CTR engagement target with cost and return criteria it cannot measure.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:calc > t4:submit_plan

### case_107: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arithmetic checks out: $582.48 total, 168 orders, $3.47, 80/936 returns. The rationale says the opener gain 'can be credited', but batch 1 was worse than control, so batch consistency is unproven. The rerun varies one element and states a rule on cost and the 10% limit.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_109: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design WARN. The plan answers both parts: commit $67 to ad_61 now, and propose the ad_58 test for later funding. The figures check out. The rationale's 'Pacific is ineligible' is not in the cited records. The test's cost-comparison rule is undefined because arm A has zero outcomes.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_111: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out: ad_140 is $5.50 and 10% (42/420), meeting the cap; ad_139 is 13%, failing it. The claim that no ad-specific limits exist has no cited source.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_112: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 6 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Recomputed figures match the cited records ($3.85, $7.71, 8.85%, 9.09%). The claim is limited to the combined edit, repeat scope is scope_204, and the follow-up isolates the opening line with a decision rule. The CTA direction per arm is slightly ambiguous.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t6:submit_plan

### case_113: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported FAIL, test_design FAIL. The plan addresses budget and timing, but the test's arm A puts $24 more on ad_58 in scope_311, taking it to $69 against the signed $45 limit. The rationale's claim that the budget supports the test ignores this.
- Reason: WARN: judge: claims_supported FAIL; WARN: judge: test_design FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_114: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out: $5.43, $9.51, 7.89% and 7.53% all match spend and counts. The plan does not show the one-order-per-customer dedupe, and the claim that other ads lack delivery evidence is not in the records cited.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_115: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The $125 allocation to ad_09 respects the in-force cap, and the cited unit costs ($6.26, $10.02) and late rates (1.96%, 2.53%) recompute correctly. The plan does not project net units from the new $125.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_116: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recommendation of ad_72 in scope_373 for $150 answers the question. Per-purchase costs ($6.52, $9.78) and invalid rates (10%, 8%) check out. The rationale wrongly labels ineligible scope_375 as Nashik; the evidence places Nashik at scope_374.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_117: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the full $135 to ad_21 in scope_706. I recomputed all four cost-per-outcome and rejected-rate figures and they match the cited records. The device/placement breakdown is correctly identified as the one that flips the ranking by scope.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_118: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Addresses the $155 question: commits $77 to ad_38 (10 confirmed outcomes, 5.49% invalid, under the ceiling) and leaves $78 unallocated because ad_37's outcome is pending past the deadline. Figures check out; $10.39 is a truncation of $10.395.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_119: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Commits $65 to ad_55 and proposes a single-variable CTA test on ad_54 with a clear rule. The ad_54 CTR figures (3.05% to 2.39%) cite no record in evidence_refs, so they are unverified.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_121: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Allocations respect the $52 ad-limit_58 and $70 scope caps, and the $60 test fits the $62 remainder. Return rates and cost-per-outcome figures recompute correctly. The plan correctly states the test cannot settle by Sep 26.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:calc > t4:submit_plan

### case_122: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Allocations ($68 + $71), $37 remainder, per-order costs, and cancellation rates all check out against the cited records. The test is correctly flagged as unfundable at $54 and the review date is handled honestly. However, the plan does not say what happens for the next pickup flight if the test is not funded.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_123: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. The arithmetic checks out ($3.74 vs $7.77; 7.5% vs 6.6%), and the single-edit confounding is disclosed. However, 'where could we repeat it' is answered only as LA scope_217. The plan never addresses other scopes or markets.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t5:submit_plan

### case_124: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Commits $72 to ad_114 within its ceiling and gates the ad_113 CTA test on a confirmed zero count. The claim that ad_114 used the 'example brief' framing has no cited record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_126: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Arithmetic checks out. The plan never explicitly credits the first qualifying publication after the workflow and URL verification. Ad_199's played window is 00:00-00:05.2 in one place and 00:00-00:01.7 in another, and the copy-mismatch flag sits oddly with calling it rollout-ready.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:get_video_segments > t2:inspect_creative > t3:submit_plan

### case_127: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 6 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arithmetic and the reserve decision are consistent. But the ad_196 played range is 00:01.7-00:05.4 in the plan, while video-segment_531 records 00:01.7-00:02.9. The go-live claim needs that reconciled before launch.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: claims_supported WARN; WARN: funded ad_196 @ scope_1122 although ad_197 scores better on cost_per_outcome in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t3:get_video_segments > t4:submit_plan > t6:submit_plan

### case_128: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Answers the hold-or-apply question with net unit counts (91 and 154), and the per-unit costs and 5.49% late rate recompute correctly from cited spend and denominators. The single-element test holds the other elements fixed, and the decision rule uses both metrics.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_129: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan answers the question: it commits $70 to ad_25, leaves $70 unallocated, and explains why ad_24 can't be funded before the deadline. The cited figures check out: $108.27/11 = $9.84, and 6/103 = 5.83%. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_131: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design WARN. Answers all parts, but the 200/160 unit counts come from outcome reports, not the requested delivery_2024 reference. The $4.08/unit figure is from $815 spend, not the $125 allocation. The 2,331 interactions figure is uncited, and the proposed test lacks a decision rule on the primary metric and secondary limit.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:calc > t3:inspect_creative > t4:submit_plan

### case_132: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Allocates the $125 cap to ad_09 with the required Apple Watch close-up, keeps the creative visible, and declines pickup-first. Figures check: $4.65/unit, 20/480 = 4.17%, 9/306 = 2.94%. The proposed test varies one element and states a rule with the 6% limit.
- Reason: WARN: decision_metrics[2]: no visible deliveries for ad_145 @ scope_1127 at the cutoff
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t2:inspect_creative > t3:submit_plan > t4:submit_plan

### case_133: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Addresses both questions: delivery_2031 is rejected as a benchmark (ineligible scope, no attended-demo or no-show data), and the full $130 goes to ad_54 in eligible scope_1130. Cost per demo ($4.60) and no-show rate (18.42%) match the cited counts and limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_134: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design WARN. Plan credits only the combined edit and limits repeat to eligible scope_142; the figures check out. The proposed opening-line follow-up varies one element but states no decision rule on cost per outcome or the 8% rejection limit.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t5:submit_plan

### case_135: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation of $135 to ad_61 in scope_384 matches the cited cost-per-outcome and failure-rate figures, which recompute correctly. The claim that 'scheduled' counts only set-up announcements is inferred, not stated in the records, and the 'no A/B tests or ad-specific limits' claim has no source.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_138: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Allocations ($58 + $77), the $46 London test pricing, and the Dec 13 settle answer are all addressed. The plan never states that outcomes count once per eligible participant on confirmation, which the request asked for. Recomputed rates and costs match the cited records.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:calc > t4:submit_plan

### case_139: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recomputed figures match: 72.82/11 = $6.62, 2/27 = 7.41%, 2/28 = 7.14%. The $80 commitment matches the in-force cap. The plan explains the $80 held back and that ad_41 is pending past the deadline. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_140: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan answers both parts: delivery_2035 is rejected as a benchmark and the full $145 goes to ad_113 in scope_1133. The per-ad cost and failure figures recompute correctly. However, the cited West Coast ad_114 cost of $3.35 appears in no referenced record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_141: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Recommends ad_101 with the full $135, which matches the cited cancellation data. It never confirms the outcomes are featured tiramisu orders or that order IDs were deduplicated. The claim that no ad-specific limits apply is not in the request or records.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_142: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers both parts: the delivery_2039 benchmark is rejected for scope and missing retained-order data, and the $160 goes to ad_127 in scope_1136. Cited per-order costs and substitution rates recompute from the cited counts and spend.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_143: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Allocation ($82 + $63 = $145) and the cited cost and failure figures check out. The rationale's 'signed clearances' and the identical $516.95 spend for both ads are not supported by the cited records. The test varies one element and uses a clear decision rule.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_145: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Arithmetic checks out: ad_92 gives 18 orders and $343 net, ad_93 gives 24 orders and $259 net, using the stated $125 price and $2 incentive. Return rates match their cited numerators and denominators, and the plan chooses the higher net.
- Reason: WARN: funded ad_92 @ scope_389 although ad_93 scores better on net_value in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t4:submit_plan

### case_147: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recommends ad_55 at $130, which fits the 18% no-show limit; the arithmetic checks out. The claims that no ad-specific limits exist and no pending reports exist have no cited record. The plan also does not address the one-demo-per-company counting rule.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_148: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocations match the in-force caps: $60 to ad_47 and $60 unallocated, totaling $120. CPO and failure-rate arithmetic checks out. Both ads report identical $496.85 spend, which the sources cite but is worth verifying.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_149: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. The plan answers yes, allocates $120 to ad_131, and recomputes the metrics correctly. It never states the unique-organization count the request requires, and the 19 outcomes are not shown to be org-deduplicated.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_150: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Plan answers which creative, where, and how much. Allocations ($62 ad_50 Northeast, $35 ad_51 Midwest) respect the cited caps, and the 184-order misattribution is corrected. Late-delivery rates and per-order math check out.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_151: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates the full $155 to ad_124, the only variant meeting the 8% return cap. Cited figures check out: 18/300 = 6%, 36/400 = 9%, and the net values match the outcome reports. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_152: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Plan says delivery_2043 has no retained-order data but never explicitly reports the requested count of eligible Stack Leatherette orders (paid, fulfilled, kept). Allocation and metric arithmetic check out.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_153: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Allocations respect the $80 and $73 caps, and the $17 shortfall and Jan 18 settlement after the Jan 17 deadline are arithmetically correct. The plan never confirms that outcomes were counted one per qualifying company, as the request asked.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_155: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Arithmetic checks out: net values, return rates and the 160/112 retained counts reconcile. The gap beyond returns (about 300 orders) is attributed to unpaid or unfulfilled orders without any breakdown, so the explanation is inferred rather than shown.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_156: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Answers version, place, and amounts, and the cited per-unit costs and late rates recompute correctly. Warn: the $28 leftover ignores ad-limit_187 (ad_11 Twin Cities, $62 cap in force), which is not reconciled with the scope_725 cap.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_157: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design WARN. Funding ad_98 at $130 and keeping its copy and image is supported by the cited figures, which check out. The proposed test changes cue position and adds on-image text, so it does not isolate one variable. Arm B's copy also drops the required 'first app order' phrasing.
- Reason: WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:inspect_creative > t3:inspect_creative > t4:submit_plan

### case_158: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out: 220×$22 − $996.93 = $3,843.07, and 176×$25 − $996.93 = $3,403.07. The plan never confirms the products are Coastal Collection, and 'no ad-specific limits' is not in the cited records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t4:submit_plan

### case_160: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design WARN. Core question is answered: $135 to ad_21, Lindt 2.65% CTR target, and a peer-inspired idea. The ad_21 (1.22%) and ad_23 (2.14%) CTRs have no cited source. The creative change bundles several elements, and the decision rule is vague.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:calc > t4:submit_plan

### case_161: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Checked the arithmetic: $9.83, $5.65, 9.35% and 10.46% all match the cited spend, outcomes and returns. The pooled 10.46% equals the 30/330 and 27/215 blocks combined. The follow-up varies one element with a primary and secondary decision rule.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_162: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Reserve choice, cap, and Learn More/route-fit caption are supported. The plan never states the credit rule for an eligible attended Kangoo E-Tech drive. Creative reason cites ad-limit_685, which is superseded and not in force.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_ad_limits > t2:get_scope_performance > t2:get_ab_tests > t3:submit_plan

### case_164: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan answers the allocation and cites the 17-request, 10/104 and 12/129 counts, and the arithmetic checks out. WARN: 'only ad with a signed reconciliation' and 'latest signed at cutoff' are not verified by the cited records, which give no dates.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_05 @ scope_400 although ad_01 scores better on cost_per_outcome in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_165: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question FAIL, claims_supported PASS, test_design PASS. The plan allocates today's $125 but never states how many dollars can go into next week's budget, a core part of the question. The cited metrics, cap supersession, and ad_135 limit timing all check out. The test varies one element and uses the 12% limit in its decision rule.
- Reason: WARN: judge: answers_question FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_166: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Numbers recompute correctly ($4.67, $10.61, 8.54%, 8.8%). The plan never confirms the one-project-per-builder count rule. 'In-feed' placement appears in the rationale but not in the test records.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_168: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Budget split ($72 plus $73 held) and the single-element test with its decision rule are sound. The rationale calls the 254 denominator 'switch starts', which the cited records don't support; it is the transfer-failure base.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_169: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation of $120 to ad_47/scope_733 and the cost and failure figures check out arithmetically. The device/OS breakdown is addressed. However, the claim that form submissions and clicks favor desktop cites no record in the plan.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_170: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design WARN. Arithmetic checks out. The plan answers the engagement-target and spend questions. But it does not show the first-completed-checkout credit rule, and it attributes Square's 3.35% click rate to the headline alone. The test's 3.35% target is not clearly part of the switch rule.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t2:inspect_creative > t3:calc > t3:calc > t4:submit_plan

### case_171: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Funding ad_68 at $145 and the order test are answered. The rationale says ad_68 meets the approval requirement, but its video does not yet show weekend availability, so compliance depends on the proposed edit.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t3:inspect_creative > t4:submit_plan

### case_172: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Commits $77 to ad_76, leaves $78 unallocated, and proposes a CTA-only test with a primary and secondary decision rule. Numbers check out. The creative recommendation changes both copy and CTA, which conflicts with the one-element test. It also calls the 244 no-show denominator 'bookings', which the records don't state.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_173: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out: $4.43 (929.6/210), 5.38% (40/744), and $11.62 for ad_67. The 'No ad limits apply' statement cites no record. Allocation of $145 to scope_736 answers the question and names the breakdown that matters.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_175: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Arithmetic checks out and the $130 goes to ad_140 in scope_742. The plan never explains how the attributed-install, first-assigned-workflow count was applied. The 'no ad-specific limits' claim has no cited record.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_176: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported FAIL, test_design NA. Core questions are answered and the arithmetic checks out. However, the 2.82% outbound-click rate for ad_41 appears in no cited record, and the recommended target depends on it. The one-order-per-household counting rule is also not explicitly confirmed.
- Reason: WARN: judge: claims_supported FAIL; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:submit_plan

### case_177: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Plan commits $125 to ad_50 and its net values, outcome counts and late-delivery rates check out against the cited reports. The rationale's claim that ads 159, 52 and 53 lack delivery evidence cites no record in the plan.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_178: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Allocates $120 to ad_46 in scope_744 and names device/OS as the breakdown that matters. Per-outcome and failure rates recompute correctly. However, it never states the first-confirmed-delivery-after-eligible-click credit rule, and identical $320.44 spend across all four rows is unexplained.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_179: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates the full $125 to ad_09, and its cited figures check out: 198 vs 153 units on equal spend, and 36/600 = 6% meets the cap. The rationale correctly notes the zero margin at the limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_180: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocates the full $125 to ad_50, with arithmetic matching the cited records (52/650 = 8%, net $4,385.92 vs $2,955.92). The claim that other ads lack delivery evidence cites no record, and the $26-per-outcome figure is not reconciled to the outcomes.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_182: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Budget arithmetic ($133 rollout, $63 left, $60 test) and all cited CPA and no-show figures check out. The single-element test holds other factors fixed and has a switch rule using both metrics. The plan correctly says the result cannot be read by Jan 17.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_183: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recommends $125 to ad_50 in scope_749 and names device/OS as the deciding breakdown. Net values, cost per outcome, and late rates recompute correctly from cited counts. The late-rate limit is met. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_184: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Answers both parts: claim the full ad_169 package, repeat only in scope_196. The plan never confirms the one-attended-test-drive-per-business counting rule the request specified. Numbers recompute correctly.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t5:submit_plan

### case_188: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Recommendation, $118 allocation, and creative keep-list are addressed. The plan does not explicitly confirm the paid and fulfilled criteria for the 128 outcomes, only 'retained', so that part of the count is unverified. The lighter-background suggestion has no cited support.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t4:submit_plan

### case_189: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Plan defers pending ad_140 and allocates the full $130 to ad_139, whose confirmed 83.33% audit meets the 82% floor. Arithmetic checks ($559.38/84 = $6.66; 50/60 = 83.33%). No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_190: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design WARN. All parts are addressed: the Gong cha exclusion, the $135 allocation to ad_102, the delivery_2071 exclusion and the peer idea. Metrics recompute correctly. The rationale asserts 'unlabelled drinks' and 'no branding' for ad_105, which the cited evidence does not show. The proposed composition test has no decision rule.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:submit_plan > t4:submit_plan

### case_191: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates $75 to ad_118 under approved Florida capacity and explains why ad_117's $0 cap blocks California spend before the deadline. Recomputed cost per order and return rates match the cited reports. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_192: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 5 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arithmetic checks out (685.71/69=$9.94, 20/315=6.35%). The buy decision and proposed start-point A/B with a return-rate guardrail are sound. Timestamps conflict: 00:33.45-00:34.9 in one place, 00:33.0-00:34.6 in another (video-segment_562).
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t2:inspect_creative > t3:get_video_segments > t4:inspect_creative > t5:submit_plan

### case_193: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design WARN. Recomputed spend/order, cancellation rates and peer rates all match the cited records. The proposed creative test changes several elements at once (title, lineup, CTA) and gives no decision rule with the primary metric and the 8% secondary limit.
- Reason: WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:submit_plan

### case_195: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Metrics and in-force 60/90 split check out, and today's spend is correctly unaffected by the test. However, the plan never states how the full $160 would be split once the May 10 limit applies, and it labels the $160 limit as ad_127's cap without clear support in the evidence.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_196: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Answers yes and gives the Atlanta allocation and metrics. It never confirms one outcome per eligible customer, as the request asks. 'No ad-specific limits are in force' has no cited source. The single-element test is clean, and the figures check out.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_197: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out: floor(69/432.6×130)=20, floor(142/432.6×100)=32, and both no-show rates are correct. The plan calls the outcomes eligible drives, but the request asks for eligible businesses with one drive each, and the cited records don't show that one-per-business count.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_76 @ scope_417 although ad_75 scores better on max_confirmed_outcomes in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_198: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Addresses both parts: delivery_2082 is rejected as a benchmark (ineligible scope, funnel-only, partial day), and $160 goes to ad_81 in scope_1167. The CPO and substitution figures recompute correctly from the cited spend, outcomes and counts. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_199: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Allocation math and late-delivery rates check out. The cart-versus-final explanation cites no cart counts, and the claims that no ad-specific limits exist and that ad_52/53/159 lack delivery evidence are not backed by any cited record.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_200: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. The plan answers that the edit cannot be applied before the 07-08 deadline, allocates $160 to Atlanta scope_200, and cites the figures. Recomputed values match: $10.13, $5.99, and 8.85%. The A/B test varies one caption line with other elements held fixed, and the decision rule uses both metrics.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_201: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan answers which version, where, and how much: ad_41 in CA for $80, ad_42 in TX for $35, $45 unallocated. Cited spend, CPO, and return-rate figures recompute correctly, and the 224-order attribution correction is supported by the outcome report. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_202: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Numbers check out (5.62, 7.87, 3.85%, 4.17%). The gross-versus-net explanation covers orders, but checkout starts are never quantified or explained, so part of the question is unanswered.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_205: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. The $85/$55 split sums to $140, and the cost and rejection figures recompute from the cited spend and counts. The test varies only the copy sentence, holds the rest fixed, and gives a rule using the primary metric and the 5% limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_207: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. The $105 allocation fits the in-force shared cap, and the $15 remainder is correctly held back. Cost-per-outcome and failure-rate figures recompute from the cited counts. The ad_184 vs ad_131 test varies one element and states a decision rule. Both spends show an identical $733.80, which the plan does not flag.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_208: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported FAIL, test_design NA. Arithmetic checks out and scope_766 is the only fundable scope. But the plan never addresses the four-active-lines, completed-ports, or seven-day credit rules. The rationale also cites an Oct 2025 date and image/video/copy/CTA differences that appear in no cited record.
- Reason: WARN: judge: claims_supported FAIL; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_209: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Arithmetic checks out and ad_55 is correctly chosen over ad_54. However, the plan never shows the one-attended-demo-per-company deduplication or the audit definition. The 'no ad-specific limits' claim has no cited source.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_210: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Arithmetic checks out: $62 + $63 = $125, $698.05/55 = $12.69, and 45/430 and 65/640 match. The plan never states whether to revise the next creative after the disappointing launch, and creative_recommendations is empty.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_211: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan funds ad_51 in scope_770 and cites 364 retained orders. It labels $4.31 as net value per retained order, but 1570.38/364 is spend per order; net value per order is about $21.69. Late-rate figures check out.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_212: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. The plan answers the version, market, and amount questions, but leaves $43 unallocated while citing an in-force $77 NY cap (ad-limit_216) for ad_124, which has delivery support. The 'no approved room' claim conflicts with that record.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_213: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question None, claims_supported None, test_design None. {"answers_question": "WARN", "claims_supported": "WARN", "test_design": "NA", "comment": "Allocation of $135 to ad_58 in scope_774 and the metric arithmetic check out. But the rationale calls the brea
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_214: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation, cost, and failure-rate figures recompute correctly, and the scope rationale answers the question. However, the 'April' data date and the home/pet versus clothing imagery claim are not in the cited records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_215: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the full $160 to ad_82 in scope_781 and names scope as the breakdown that matters. The cited CPO and substitution figures recompute correctly from the reports. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_216: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Arithmetic checks out and the $160 ad_195 allocation is cited to the signed handoff. However, usable lift is never quantified in dollars or orders. The follow-up's arm B copy omits the 'See how Quick Share works' sentence from the recommendation.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:get_video_segments > t2:inspect_creative > t3:submit_plan

### case_217: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Allocation of $120 to ad_131 in scope_1172 and the cost and failure-rate figures match the cited records. The request's instruction to count each eligible organization once is never addressed. The 2.31% and 1.39% click rates are not in any cited record and cannot be checked.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_218: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out: $5.08 vs $7.20 CPO and 10% vs 8% substitution match the cited reports. The claim that no ad-specific limits exist and the per-customer dedupe of first orders are not shown in the records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_219: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Core question answered: ad_13 is booked at $130 and the next test needs random caption assignment in scope_137. The plan never confirms that outcomes count only when a participating store fulfills them.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_221: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Allocations of $75 and $40 total $115, matching the in-force shared cap, and sit within the per-ad limits. Outcomes, costs and failure rates recompute correctly. The test varies one sentence with a decision rule on cost and the 12% limit. Timing and cost fit are correctly not estimated.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_ad_limits > t2:get_scope_performance > t2:get_ab_tests > t3:submit_plan

### case_222: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. The plan answers the retained-order, net-value, and Northeast-edit questions. The finding labels $8.84 and $5.38 as 'per order' net figures, but they equal spend divided by orders; net per order is about $17.16 and $20.62.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_224: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design WARN. Split and caps check out ($45 and $75, $10 unallocated, CPO and uninstall math correct). But the draft question is about low-intent installs, while the test measures cost per order. Arm B also adds a sentence, confounding the cue.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_225: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers the question: commits $75 to ad_71 and explains why the other $75 stays unallocated. Outcome counts, cost per outcome, and invalid-code rates all match the cited records and limits. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_226: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recommends ad_76 in scope_433 with the full $155, and the cited figures check out (5.71, 16%, 4.41, 19%). Warn: the plan never confirms outcomes count one featured-trim drive per business, and 'no other ads have delivery evidence' is unsupported.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_227: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Plan commits $77 to ad_124 and leaves $78 unallocated, with the cap and the pending ad_123 result explaining why. The net value (12×42−94.21=409.79), return rate (6/103=5.83%), and the 10-outcome threshold all check out against the cited records.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_228: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question FAIL, claims_supported WARN, test_design PASS. Omits the requested first qualifying publication credit and its timestamp. The 'CTA rose' claim lacks a baseline. The readout says copy was held fixed, yet ad_199's copy is described as mismatched. The follow-up test varies one element with a clear decision rule.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_198 @ scope_1174 although ad_199 scores better on cost_per_outcome in that scope and had room; WARN: judge: answers_question FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t2:get_video_segments > t2:inspect_creative > t3:submit_plan

### case_229: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design WARN. Numbers reconcile, and the $135 allocation to scope_1177 and Lindt benchmark are addressed. The 'no ad limits exist' claim has no cited evidence. The test changes headline and product visibility together, and its switch rule mixes an engagement gate with cost.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_231: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The $140 allocation to ad_25 answers the question. Both cost figures and the 9% vs 6% delivery rates check out. The claim that other campaign ads lack eligible-scope delivery evidence is not backed by any cited record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_232: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Commit $67 to ad_101 and hold $68 is supported, and the arithmetic checks out. The plan never states whether the launch was disappointing or whether creative should be revised now, which the client asked.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_233: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Budget math ($64 needed vs $44 left, $20 short) and the March 15 timing conflict are correct. The rollout figures and failure rates match the cited reports. However, it never recommends an alternative earlier-qualifying test, only deferring the one proposed.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_234: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Allocation to ad_114/scope_788 at $145 and the device/OS breakdown are addressed, and the figures recompute correctly. The plan never shows the one-project-per-builder dedupe. It also asserts that no ad-specific limits or A/B tests exist, which no cited record supports.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_235: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Commits $65 to ad_55 in scope_442, leaves $65 unallocated, and proposes no test. The cited figures check out (9.86 CPO, 18.06% no-show, 17.65% for ad_54). The ad_54 zero is unsettled until 01-18, so the account condition is not met.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_236: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Booking ad_13 at $105 with $25 unallocated matches the approval cap and budget. The 'versus 0.9 in other segments' comparison is not in the cited records, which give only the 00:00-03 figure. 'Drives the most clicks' overstates a correlation. The test varies one element and states a decision rule.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:get_video_segments > t3:inspect_creative > t4:submit_plan

### case_237: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Picks ad_23 at $135 and retains both wording lines, with math checking out. Minor mismatch: the plan says ad_21's sign appears ~1.0s, but the cited evidence says readable ~1.25s. The ad_23 gift promise fades in from 0.2s, so it is only partly visible in the first second.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t3:inspect_creative > t3:get_video_segments > t4:submit_plan

### case_238: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out: $6.01 and $10.92 CPOs and 7.25%/7.95% uninstall rates match the cited records. The rationale's claim that ad_99, ad_100 and ad_174 lack delivery evidence cites no record and those ads are absent from the plan JSON.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_240: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan answers the benchmark question and allocates the full $125 to ad_135 in scope_1184, with cost and failure-rate figures that check out. However, the West Coast ad_136 figure of $4.32 appears in no cited record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_241: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Numbers recompute correctly and the ad_211 live decision matches the cover handoff. However, the plan never shows the first-successful-delivery crediting the request asked for; it counts 'downloads' without explaining deduplication. No timestamp is cited, though the copy line is.
- Reason: WARN: funded ad_211 @ scope_1186 although ad_210 scores better on cost_per_outcome in that scope and had room; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t2:inspect_creative > t3:submit_plan

### case_242: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Funds ad_97 at $130 and keeps early-access copy and image visible, as asked. The plan says the cue effect is unproven, but its decision rule uses cost per order, not low-intent installs. The claim that ad_100 and ad_174 have no results cites no record. Metrics recompute correctly.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:inspect_creative > t4:submit_plan

### case_243: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The $155 allocation to ad_123 answers the question, and the net values reconcile with $42 per order less spend. The rationale names the product 'Sport Open Earbuds' and says it is a Coastal Collection featured product, but no cited record supports either claim.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_244: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Arithmetic checks out, and the plan correctly limits the claim to the combined edit and repeats only in scope_146. However, it never confirms that the 156 outcomes are one per eligible person, as the request specified.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t5:submit_plan

### case_245: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Projections and net values check out (ad_33 $45, ad_34 $9.60) and both pass the 10% limit. The plan never reports the paid, fulfilled, and kept order counts the request asks for.
- Reason: WARN: funded ad_33 @ scope_449 although ad_34 scores better on net_value in that scope and had room; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_246: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Arithmetic, clearance timestamps, and the single-element CTA test check out. The plan never defines the required metric: counting the first submitted passing-change review after starter tests is not addressed, and the metric used is 'qualifying_outcomes'.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: funded ad_206 @ scope_1190 although ad_207 scores better on cost_per_outcome in that scope and had room; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t2:get_video_segments > t3:inspect_creative > t3:inspect_creative > t4:submit_plan > t5:submit_plan

### case_247: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 5 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recomputed projections (floor 12 for $53 ad_131, floor 17 for $107 ad_132) and failure rates (7.92%, 7.04%) match the cited records. The $107 block is the only one that fits, the $120 cap is respected, and the $13 remainder is consistent. Organization-level deduplication is not addressed, but the outcome counts are taken as given.
- Reason: WARN: funded ad_132 @ scope_451 although ad_131 scores better on max_confirmed_outcomes in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t4:calc > t4:calc > t5:submit_plan

### case_249: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Cost and uninstall figures recompute correctly, and the plan selects ad_192 and proposes a single-change test. The creative evidence conflicts: the reason cites segment 00:01.2-00:03.9, but evidence lists 00:02.8-00:03.9. The rationale also says ad_192 'shows' the order-ahead message, though it appears only partly.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: claims_supported WARN; WARN: funded ad_192 @ scope_792 although ad_193 scores better on cost_per_outcome in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t2:inspect_creative > t3:get_video_segments > t4:submit_plan > t5:submit_plan

### case_250: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 2 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. The plan answers the claim and repeat-location questions, and the cited figures check out. It never confirms that the 75 and 33 outcomes count one attended demo per qualifying company, as the request specifies.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t4:submit_plan

### case_251: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Recomputed CPO ($3.70 vs $6.09), substitution rates (8.77%, 8.79%) and the $160 allocation all match the cited records. The single-delivery caveat is stated, though the causal credit to the opening line rests on one run.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_253: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out: $4.75 and $8.03 CPOs, 6.25% and 5.41% cancellation rates, and the 22 and 13 outcome counts. The rationale's claim that ad_166, ad_69 and ad_70 have no delivery evidence cites no records. The plan also never confirms ad_67 is the featured multipack.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_254: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers the no-to-full-$160 question with an $80 allocation to ad_128, which has 13 confirmed outcomes and an 8.11% substitution rate. The $6.29 cost, the rate and the pending ad_127 status all match the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_255: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan answers the question: it names scope_798 and ad_61 for the full $135 and explains the placement breakdown. The arithmetic checks out. The claim 'No ad limits were in force' cites no record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_256: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocations, caps, and per-outcome and failure-rate figures reconcile with the cited reports. The rationale's 'pet-accessory creative' description has no support in the records, and 'no more approved room' is only partly evidenced.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_257: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Funding ad_63 at $140 and the copy-only test are addressed. Recomputed CPO ($7.75) and rejection rates (1.67%, 2.27%) match. The claim that the image shows no app UI has no supporting record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t4:submit_plan

### case_258: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recommends ad_108 with $70 in scope_802 and $35 in scope_803, leaving $35 unallocated. The $6.04 vs $9.66 figures match the cited reports. The rationale omits the $14.67 scope_803 cost, and its 'no other placement can absorb it' claim is unclear because the cited caps don't show whether ad_107 has room in scope_802.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_260: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Commit of $60 to ad_47 and the no-test decision follow from the cited records, and the per-outcome and failure-rate figures recompute correctly. Minor issue: the rationale says ad_46 'settles 2026-08-23', but the source only gives that as an expected date.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_261: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Answers version, places and amounts, and explains the $25 hold within the caps. Minor issue: 348.90/60 = 5.815, which rounds to $5.82, not the $5.81 cited for Chicago.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_263: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Commits $67 to ad_61 and leaves $68 unallocated, with the reason stated. No ad_58 follow-up test is proposed because the outcome count is pending, not a settled zero. The arithmetic checks out against the cited records.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_264: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Allocations ($80 + $60) respect the in-force caps and the $140 shared cap, and the metrics recompute correctly. However, the plan never states a next-week dollar figure or how unique downloads are deduplicated, so part of the question is unanswered.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_265: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recommends ad_33 in Mumbai at $75 and ad_34 in Delhi NCR at $35, leaving $40 unallocated. Ratios and return rates recompute from cited counts. Both Mumbai ads show identical $554.58 spend, which is worth a quick check against the delivery records.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_266: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocations total $100 within the $130 budget and respect the $65 and $35 scope caps. Per-demo costs and no-show rates recompute correctly from the cited spend, outcome, and numerator/denominator figures. The deck misattribution is correctly flagged. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_267: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design WARN. Figures check out (3.88 = 174.39/45; 6.12% = 9/147). The plan names the NVIDIA DGX guide, not the requested AI factory guide, which is unverified. Test arm B also changes the headline, not only the audience wording.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t2:inspect_creative > t3:submit_plan

### case_268: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Funds ad_203 at $130 and keeps the 00:03-00:06 dialog, but never states the once-per-developer credit rule or an explicit go-live decision. ad_202's $8.92 should be $8.93 (419.46/47). The 'highest CTA rate' claim is unverified.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t2:inspect_creative > t3:get_video_segments > t4:submit_plan

### case_270: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recomputed CPOs, cancellation rates, and the $135 allocation match the cited records, and the device breakdown is explained. However, no record shows the outcomes are featured tiramisu drink orders, so that scope is unverified.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_272: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question FAIL, claims_supported WARN, test_design NA. The plan never addresses checkout starts, the first part of the question. Its arithmetic checks out: per-unit costs, late rates and survival shares are correct. But the deduction explanation is cited only from ad_09's outcome report, yet is applied to ad_11 too.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_273: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Benchmark rejection and the $125 allocation to ad_50 are answered. Net values and late-delivery rates recompute correctly from cited records. The claim that ad_159, ad_52 and ad_53 lack scope evidence cites no record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_274: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Plan answers both parts: delivery_2132 is not a usable benchmark (ineligible scope, clicks only), and the full $120 goes to ad_01 in eligible scope_1202. The cited cost-per-outcome and rejection-rate figures recompute correctly from the spend, outcome and rejection counts. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_275: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. The brief, borrowed detail, and $130/$25 split are answered. The claim that ad_77 measured Ranger drives is not in the cited evidence. The 'qualifying' outcome counts are not shown to meet the trim and per-business rule. The A/B test varies only the image and states a rule on both metrics.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t2:inspect_creative > t2:inspect_creative > t3:submit_plan

### case_276: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Funds ad_46 at the $120 cap and says what to keep visible. Answers the audience question: make it explicit, but test first. Cited rates recompute correctly (400.56/90 = $4.45; 18/360 = 5%; 18/294 = 6.12%). The test varies one element with a decision rule.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t3:inspect_creative > t4:submit_plan

### case_277: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Addresses the benchmark question and the $130 allocation, and the cited metrics recompute correctly (432.9/96 = $4.51; 24/228 = 10.53%). The claim 'no ad-specific limits exist' has no supporting record in the plan.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_281: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design WARN. Arithmetic checks out ($62 to ad_136, $11.88, 10.47%). The rationale calls the 512 denominator 'review-opened events', which the records don't support. The test rule compares against arm A's cost, which is undefined at zero outcomes.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_282: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Projections check out: ad_34 gives 25 orders and $68.75 net, ad_33 gives 32 orders and $21.20. Both pass the 10% return ceiling. Allocating the full $150 to ad_34 follows the stated rule.
- Reason: WARN: funded ad_34 @ scope_471 although ad_33 scores better on net_value in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t4:submit_plan

### case_283: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design WARN. Core numbers recompute correctly. But the plan never confirms one-order-per-household counting. Its metrics table places ad_42 in scope_1210, contradicting the Texas ineligibility rationale. The test's decision rule mixes click rate with cost per outcome.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t2:inspect_creative > t3:calc > t4:submit_plan

### case_285: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Both questions are answered: delivery_2147 is rejected as a benchmark, and the full $155 goes to ad_123 in scope_1213. The net values and return rates recompute correctly. The rationale calls delivery_2147 a 'New York scope', but the cited evidence does not state scope_1212's location.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_287: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Answers both parts: the delivery_2151 benchmark is rejected and the full $150 goes to scope_1216. The metrics recompute correctly. However, the rationale labels scope_1218 as Nashik, which no cited record supports.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_288: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Addresses both parts: delivery_2155 is rejected as a benchmark, and ad_28 in scope_1220 gets the full $145. The arithmetic checks out. However, the plan never confirms that the 105 households match the four-active-lines and completed-ports definition.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_289: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recomputed all CPO and failure rates from spend, outcomes and counts; they match. The $0-cap scope_821 exclusion and the device-level ranking flip are supported. The one-review-per-developer credit rule is not explicitly addressed, but it does not change the recommendation.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_290: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers the question: $80 usable on ad_128 under its in-force cap, ad_127's $160 cap starts after the deadline, and the remaining $80 stays unallocated. Recomputed CPO and substitution rates match the cited records, and the limit check holds.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_291: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. I rechecked the arithmetic: ad_128 gives 36 orders, (7.55-0.65)×36−160 = $88.40, and 7.46% substitution. ad_127 gives 46 orders and $49.30. Both figures and the choice of ad_128 are supported by the cited records. No test is proposed.
- Reason: WARN: decision_metrics[0]: spend_usd 160 differs from visible deliveries total 1059.52 (['delivery_1038']); WARN: decision_metrics[0]: qualifying_outcomes 36 differs from the visible retained_order_with_featured_creme_bar count 242; WARN: decision_metrics[1]: spend_usd 160 differs from visible deliveries total 1059.52 (['delivery_1037']); WARN: decision_metrics[1]: qualifying_outcomes 46 differs from the visible retained_order_with_featured_creme_bar count 308; WARN: funded ad_128 @ scope_475 although ad_127 scores better on net_value in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t3:calc > t4:submit_plan > t5:submit_plan

### case_293: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Booking Seattle plus Boston (20 orders, 4/40 = 10.00%, within the cap and budget) is correct. The decision_metrics list includes a historical $105 row labeled 'confirmed', which mixes context into projected rollout metrics.
- Reason: WARN: decision_metrics[0]: spend_usd 60 differs from visible deliveries total 105 (['delivery_756']); WARN: decision_metrics[0]: qualifying_outcomes 12 differs from the visible first_fulfilled_attributed_app_order count 23; WARN: decision_metrics[1]: spend_usd 60 differs from visible deliveries total 105 (['delivery_757']); WARN: decision_metrics[1]: qualifying_outcomes 8 differs from the visible first_fulfilled_attributed_app_order count 18; WARN: decision_metrics[2]: spend_usd 42 differs from visible deliveries total 105 (['delivery_756']); WARN: decision_metrics[2]: qualifying_outcomes 10 differs from the visible first_fulfilled_attributed_app_order count 23
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan > t4:submit_plan

### case_294: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Numbers check out: $3.84 and $7.97 per household, 33/381 and 21/245 failure rates, and the $145 allocation. Claims stay limited to the full ad_152 package. The plan never confirms the four-active-lines and completed-ports definition matches the cited outcome counts.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t5:submit_plan

### case_295: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation, cost per outcome, rejection rates and the device/city breakdown all match the cited records. The unsupported part is the claim that no ad-specific limits were in force and nothing is pending, which no cited record shows.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_296: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation to ad_124 follows from the signed $25 vs $18 contributions, and the return-rate figures check out. However, the rationale invents a 'June 5' result date and a 'QuietComfort Headphones' product name, neither in the request or records.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_124 @ scope_1402 although ad_123 scores better on net_value in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_297: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Addresses the spend destination, the device/OS breakdown, and the cap-blocked desktop scope. Cost and substitution figures recompute from the cited counts. All four rows show identical $1494.22 spend, which the plan does not explain.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_298: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates $75 to ad_34 (13 confirmed outcomes, $8.90 CPO, 8% return rate) and holds $75, with ad_33 deferred until its May 16 settlement. Figures check against the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_299: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recomputed values match: ad_135 is $4.47 per outcome (688.24/154) and 12% (54/450), and ad_136 is $5.78 and 10%. Allocating the full $125 to ad_135 meets the <=12% limit. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_300: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. All four questions are addressed, and the core figures check out ($4.35, $5.60, 3.07%). However, the 2.63% and 3.34% baselines and the ad_110 'blurred terminal' and 'no in-image CTA' flaws are not in the cited evidence.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t2:inspect_creative > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_302: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Arithmetic checks: 896.07/84 = $10.67, 896.07/147 = $6.10, 55/590 = 9.32%. The single-line caption test holds the other elements fixed and gives a decision rule. The $150 allocation matches the cap; historical spend is not a conflict.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_303: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Answers the $150 amount, gallery-versus-in-hand choice, and surviving card descriptions, but card numbers are unconfirmed. The ad_33 and ad_34 records show identical spend and outcomes, which is suspicious and unflagged. No test is proposed.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t4:submit_plan

### case_304: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Funds ad_124 at $155 and specifies the visible name and end-card changes. Availability-first is correctly labeled untested. The return-rate figures (15/310, 18/360) match the cited records, and the test holds other elements fixed with a rule using net value and the 8% limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t4:submit_plan

### case_305: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Arithmetic checks out (14.07, 19.15, 8.82%, 9.8%) and the $120 allocation fits. The follow-up test varies only the overlay, holds the rest fixed, and uses the cost and 12% rule. Ad_212 exclusion cites ad-limit_892.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t2:inspect_creative > t3:submit_plan

### case_306: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Addresses both questions: delivery_2172 is rejected as a benchmark (ineligible scope, clicks only), and the $140 goes to ad_63 in scope_1232. The cited CPO and rejection figures recompute correctly from the spend, outcomes and numerators/denominators.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_307: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Arithmetic checks out: 151/1041.5×130≈18.85→18 and 75/1041.5×190≈13.68→13. Return rates (7.41%, 7.63%) are under the 10% limit. The superseded $81 quote is correctly excluded. The $151 block fits the $160 budget.
- Reason: WARN: funded ad_42 @ scope_480 although ad_41 scores better on max_confirmed_outcomes in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_308: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Projections (12 vs 8), failure rates (7.92%, 7.04%), and the $112 signed block all check out. The plan never states that first publications were credited once per eligible organization, which the request asked to be confirmed.
- Reason: WARN: funded ad_131 @ scope_482 although ad_132 scores better on max_confirmed_outcomes in that scope and had room; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_309: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the full $155 to ad_38 in scope_484. I rechecked the cited figures: $7.40 CPO, 6% invalid rate, and ad_37's 9% failure all match. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_311: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers the question: the full $120 can't be committed, only $60 to ad_132. The outcome count, cost per outcome, failure rates and $60 cap all match the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_312: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the full $145 to ad_67 under the in-force $145 cap. Per-order costs and cancellation rates recompute correctly from the cited spend, outcome, and numerator/denominator figures. The ad_68 cap and the 21 Dec release are handled consistently with the evidence. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_313: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Split $95/$65 and the no-effect-on-today's-spend answer are supported, and recomputed CPA and substitution figures match. The claim that ad_170 differs from ad_81 by an added sentence cites no record in the evidence.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_314: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers both parts: delivery_2176 is not a usable benchmark, and the full $130 goes to ad_139 in eligible scope_1235. Cost per outcome ($4.53 vs $6.04) and failure rates (10.53%, 9.38%) recompute correctly from the cited counts and meet the 12% limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_315: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan commits the full $150 to ad_117 in scope_487. Its cost per outcome ($4.26, 20 outcomes) and return rate (7.14%) match the cited reports, and ad_118's $75 cap is sourced. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_316: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. The plan answers the core question: it funds scope_843 at $2.57 and names the breakdown that matters. It does not address the one-download-per-eligible-person crediting rule, since the outcome records only say 'confirmed downloads'. Figures check out.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_317: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. The plan does not address the seven-day outcome window or the four-active-lines criterion; failure reports use a 3-day window. The claim rests on one date and needs a stated caveat. Spend, CPA and failure-rate arithmetic checks out.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_318: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Amounts, CPO ($8.71 to $3.83), invalid rates and the California-only scope are correct and match the cited records. However, the plan never confirms the 'first completed estimate' counting rule, and it names no other eligible repeat location.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_319: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Split ($92 + $63 = $155), CPO and invalid-rate arithmetic, and the no-effect-on-today's-spend call all check out. Minor: all three rows show identical spend of $1084.09, which is worth verifying, though the CPOs reconcile to it.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_320: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Split ($55 CA, $85 FL, $10 unallocated) follows the in-force caps. Metrics recompute correctly, and the ad_121 exclusion fits the 10% limit. The unapproved test correctly leaves today's spend unchanged and uses a primary-plus-secondary rule.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_322: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. The plan funds ad_102 with the full $135 and reports the right cost ($4.34) and cancellation (8.00%). It never confirms that outcomes are featured tiramisu drink orders or that order IDs were deduplicated, both required by the question.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_323: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recommends ad_05 with the full $120. Its 17 signed household-unique requests ($6.58) and 10/104 rejection rate check out, as do ad_01's 12/129 and $4.14 dashboard figure. No test is proposed.
- Reason: WARN: funded ad_05 @ scope_490 although ad_01 scores better on cost_per_outcome in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_325: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out (4.86, 4.08%, 6.07, 6.12%). The plan attributes historical delivery_2177/2178 metrics to scope_1238, but the evidence never ties those records to that scope. The $120 forward spend rests on past results.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_326: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. The plan funds ad_61 at the full $135 in scope_1240 and keeps the preview and checklist lines. Its cited figures check out: $216.54/45 is $4.81, 15/183 is 8.2%, and 18/186 is 9.68%. The proposed test varies one line and uses the primary metric and the 12% limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_327: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Plan commits $60 to ad_86 and leaves $60 unallocated, with reasons. The 13 orders, $6.33 cost, and 8.22% failure rate match the cited records. ad_85 is correctly excluded as pending past the deadline. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_328: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Split $90/$60 matches the caps, and the CPO and return-rate figures recompute correctly from the cited spend and counts. The proposed first-shot test varies one element and uses both metrics in its decision rule. The plan does not state the combined retained-order total (333), which is a minor gap.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_329: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. The plan explains the tap-versus-purchase gap and allocates the full $150 to ad_72. Its per-ad figures check out. It never states that purchases were counted one per campaign code and verified by store receipt, as the request asked.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_330: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Funds ad_21 in London at its $67 cap and ad_23 in West Midlands at its $35 cap, leaving $33 unallocated. Cost-per-claim and rejection-rate figures recompute correctly from the cited spend, counts, and rejection numbers. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_331: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design WARN. Arithmetic checks out (5.30, 6.25%, 3.19%, 2.66%, $9.97). The test's decision rule compares against ad_85's historical $5.30 rather than a concurrent control arm, so drift could confound the result.
- Reason: WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t2:inspect_creative > t3:calc > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_332: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Allocation of $105 under the in-force $105 shared cap is correct, but the plan never states a next-week dollar figure. Both ads show identical spend of $464.12 across different scopes, which is unexplained. The copy-only test has a clear decision rule.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_333: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Allocates $135 under the 2026-05-18 shared cap ($85 ad_72, $50 ad_71), leaving $15. Figures check out: $5.21, $6.78, 8% and 9.09% invalid. Test varies only the opening line and uses cost plus the 10% limit. Both ads show identical $677.65 spend, which is worth verifying.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_334: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Funds ad_23 in London ($67) and West Midlands ($35) and recomputes the cited CPO and rejection rates correctly. But the $33 left unallocated rests on an unsupported claim that no other placement can absorb it, and the West Midlands CPO of $18.30 is not weighed against London.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_335: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Identifies the usable $75 on ad_34 and the blocked Mumbai spend, but never estimates the retained eligible orders the $75 would buy (about 11 at $6.89). Per-ad cost and return figures check out against the cited reports.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_336: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Plan answers both parts: delivery_2191 is rejected as a benchmark for the stated reasons, and the $140 goes to ad_63 in eligible scope_1246. Cost and rejection figures recompute from the cited spend, outcomes and counts. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_337: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Plan answers both parts: the claim is limited to scope_144 and Canada is ineligible. It does not confirm that counts are unique per person, as the request specifies. The per-download figures check out arithmetically.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_339: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Plan answers where the $125 goes and explains the funnel-versus-retained gap. Arithmetic checks out. WARN: funding choice rests on average cost per retained order, not marginal return, and the 'no ad-specific limits' claim has no cited record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_340: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Recomputed cost and failure rates match the cited records, and the $145 goes to scope_854 ad_113. The one-project-per-builder count is never confirmed. The rationale's 'nearly twice as costly' overstates the 11.29 vs 4.91 gap (about 2.3x).
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_342: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. The $135 allocation to ad_101/scope_860 and the breakdown rationale follow from the cited rows. However, the plan never confirms the featured tiramisu drink or de-duplication of order IDs. Identical $1006.48 spend appears on all four rows and is unverified.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_343: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 5 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recalculated: ad_81 gives 41 orders and $57.30 net; ad_82 gives 29 orders and $89.40 net. Both pass the 8% and 7.23% substitution checks. Booking the full $160 to ad_82 follows the one-reservation rule. No test is proposed.
- Reason: WARN: funded ad_82 @ scope_500 although ad_81 scores better on net_value in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t4:calc > t4:calc > t4:calc > t5:submit_plan

### case_346: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recomputed values check out: ad_93 21 orders, net $396.85; ad_92 28 orders, net $289.40, with per-order incentive. The rationale's stated formula (21×$27.85 minus $3 minus $125) gives $456.85, not $396.85, so its explanation is inconsistent.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_93 @ scope_504 although ad_92 scores better on net_value in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_347: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Per-estimate costs and invalid rates recompute correctly from the cited counts. The timing claim (outcomes about 3 days, secondary about 10 days) has no cited source. The plan also never confirms that the 150 and 66 counts are first completed eligible estimates.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t4:submit_plan

### case_348: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Arithmetic checks out: 135.61/22 ≈ $6.16, 8/108 ≈ 7.41%, and $150 is fully allocated to ad_33. However, the plan never states that the 22 outcomes are Stack Leatherette orders, which the question requires.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_349: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Funding ad_25 at $140 answers the question, and the cited figures check out (104/130 = 80%, $7.01). However, the rationale invents a 'LinkedIn' channel not in the request or evidence, and asserts 'no ad-specific limits exist' without support.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_350: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Addresses both parts: rejects delivery_2195 as a benchmark (ineligible scope, click-only) and allocates the $160 cap to ad_81 in scope_1249. Cited per-order and substitution figures recompute correctly. The per-customer dedup instruction is not explicitly confirmed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_351: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation, scope, and cost-per-outcome figures match the cited reports and recompute correctly. The claims that no ad-specific limits exist and that each ad had one delivery are not in the cited records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_352: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design WARN. Rollout allocations match the signed caps and metrics recompute correctly. The test is correctly flagged as unable to settle by Mar 15. However, the two $32 test arms on ad_28 in scope_299 would add spend under the $69 ad cap already used by rollout, and the plan leaves this unresolved.
- Reason: WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_353: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers which ad, where, and how much: ad_107 in Eastern at $70 and ad_108 in Pacific at $35, with the $35 remainder left unallocated. Cost-per-outcome and misrouting figures recompute correctly from cited spend and counts, and the deck's 48-checkout misattribution is flagged. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_354: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan answers both questions: delivery_2199 is not a usable benchmark, and the full $130 goes to ad_54 in eligible scope_1252. Cost-per-demo and no-show figures recompute correctly from the cited spend, counts and ratios. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_355: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design WARN. Arithmetic checks out. But the answer never confirms first-verified-result crediting. The 'improves' claim is stated firmly despite batch 1 being worse. The test claims delivery dates were held fixed, yet treatment ran in two deliveries, and no explicit decision rule is given.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_358: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. The plan allocates $130 to ad_140 and applies the 82% floor, but never confirms ad_140 is the GitHub creative or that the iOS YouTube scope targets Northeast developers. Its secondary denominators (87 and 90) conflict with the audit definition, which includes non-verified starts, and ad_139's 87 starts is fewer than its 120 outcomes.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_359: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Addresses all parts: engagement target (3.40% from delivery_2014), $150 to ad_117, the peer idea, and retained order counts. Arithmetic checks out. Minor issue: the 'comparable California iOS Facebook feed' label for delivery_2014 is not stated in its cited evidence, which says only 'matching-audience scope'.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:calc > t3:calc > t4:submit_plan

### case_360: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Plan answers the question: fund ad_68 with $145 in scope_511. Arithmetic checks out (3.19 CPO, 6% cancellations). WARN: the ad_67 outcome record says 'orders', not 'fulfilled', so the comparison may not match the fulfilled-order definition, though ad_67 is excluded by its 9% cancellation rate anyway.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_361: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Picks ad_85 for the full $120, matching the question. Recomputed CPO ($3.79 vs $5.37) and failure rates (10%, 8%) match the cited reports. The 10% failure rate meets the <=10% limit. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_362: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design WARN. Allocation, cost-per-outcome and invalid-rate arithmetic check out. The plan never states how the first supported-device, condition-level estimate is counted. It also asserts ad_38 used iPhone copy, which no record shows (ad_40 is uncited). The proposed copy test has no decision rule.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_364: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 4 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Plan answers both parts: delivery_2207 is rejected as a benchmark (ineligible scope, sessions only), and the full $155 goes to ad_123 in eligible scope_1258. Net values and return rates recompute correctly from the cited records.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan > t4:submit_plan

### case_365: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the full $160 to ad_127 within its in-force cap. Recomputed costs ($4.79, $6.39) and substitution rates (6.38%, 7.59%) match the cited records. The rationale omits the $80 cap on ad_128, which does not change the decision.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_366: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Addresses the $72 commitment, $73 holdback, and no ad_28 test. Figures check out (10.26, 7.55%, 7.87%). Pending ad_28 count is correctly not treated as a settled zero. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_367: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The $65 Boston allocation and $65 unallocated split match the cited cap records and recomputed CPO and uninstall figures. However, the outcome counts are not shown to match the first-fulfilled-order definition, and both scopes report identical $742.91 spend.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_370: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the in-force $80 cap to ad_42 in scope_884 and leaves $80 unallocated. Cited ad_41 cap ($0) and the 03-29 reopening match the evidence. Cost and return-rate figures recompute correctly from the cited spend, outcomes and counts.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_371: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design WARN. Allocation of $155 to ad_75 and the cost and no-show math check out. The plan never addresses the one-per-business, featured-trim counting rule. It asserts delivery_2211 shares the Greater London iOS Feed setting and click window, which the evidence does not show. The proposed creative test has no decision rule.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t2:inspect_creative > t3:submit_plan

### case_372: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Math checks out (979.77/209≈4.69; 33/550=6.00%). The rationale asserts that 'no ad-specific limits are in force' and that pending results 'would not change this', which no cited record supports.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_374: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Budget math, caps, and per-placement cost and return figures check out. The eligible retained-order count is never stated explicitly; only per-placement qualifying outcomes (20, 27, 14) are given, so the total must be inferred.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_375: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Allocates the in-force $130 cap ($82 + $48) and the test varies only check placement. However, the plan never counts verified first-published projects per builder. Arm A says the check is 'mentioned last', which conflicts with the cited copy placing it before publishing.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_376: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Core decision, both arms, and CTA-only follow-up are addressed. But ad_205's played window conflicts across fields (00:21.0-00:25.8 vs 00:21.0-00:22.5), and the 'PHP' currency cue appears nowhere in the records. Outcomes are not shown as first completed test-mode checkouts.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:get_video_segments > t3:inspect_creative > t4:submit_plan > t5:submit_plan

### case_377: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arithmetic checks out (1414.72/320=$4.42; 39/598=6.52%; 1296/37016=3.5%). The rationale says the UGC feel 'produced' 3.5% engagement, but that is Dunkin's blended rate, not a creator-style effect. The engagement bar is also in tension with the switch rule, which relies on cost alone.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_378: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Figures recompute correctly ($3.93, $8.17, 7.41%, 6.6%) and the $135 allocation fits. The plan does not confirm the once-per-order-ID count the request asked for. Its recommendation to reuse the line on other tiramisu ads goes beyond the single-scope evidence.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_379: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 6 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arithmetic checks out (11.27, 15.26, 8.70%, 8.96%). The 'UI not shown until ~00:24' claim does not appear in any cited record and should be verified against the creative.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:get_video_segments > t3:inspect_creative > t3:inspect_creative > t4:submit_plan > t6:submit_plan

### case_380: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Selects ad_21 at $135, the only cut meeting the 85% floor, and the per-claim figures reconcile. The 120 denominator is labelled 'QR entries' but the question requires all attributed sessions, and the plan never confirms that definition.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_382: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates the full $140 to ad_107, the only ad meeting the 95% first-attempt floor with 0 live misroutes. The cost-per-outcome figures ($6.95 vs $5.31) and the 95/100 and 91/100 shares match the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_383: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Allocations ($70 ad_85 + $50 ad_86 = $120) match the in-force shared cap, and the metrics recompute correctly. The creative reference to ad_216 copy has no matching evidence record. The test varies one element, has a primary/secondary decision rule, and is correctly marked not usable by the deadline.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_384: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arithmetic checks out for the cost, return-rate, and benchmark figures. However, the 4.28 engagement rate is an account-level aggregate, so attributing it to ad_95's headline is unsupported. The test varies one element with a clear rule.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:submit_plan

### case_385: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates $65 to ad_98 within its $65 cap in force and leaves $65 unallocated, with the reasons for excluding ad_97 tied to cited cap records. Cost and uninstall figures recompute correctly from the cited spend, outcomes and denominators.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_386: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Allocations ($80 + $60 = $140) match the in-force 2026-10-20 caps, and the cited spend, outcome and misrouting figures check out. It does not state an explicit next-week dollar figure for test-mode checkouts, and it does not say how the $140 ad_107-only cap from 2026-10-25 would apply.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_387: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Cost and substitution figures check out ($694.16/152 = $4.57; $694.16/88 = $7.89; 48/660 and 60/756). The plan never confirms one order per eligible customer. The claim 'no ad-specific limits were in force' is not in the cited records.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_388: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Funds ad_216 at $120 with cited copy and image details, reports both arms, and reproduces the cost and failure figures. The proposed PIN-line test varies one element with a primary and secondary decision rule.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t3:submit_plan

### case_389: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the full $130 to ad_54 in scope_527 and explains why. Cost per outcome (187.77/45≈4.17; 187.77/57≈3.29) and shares (60/80=75%, 72/100) match the cited records. ad_55 is correctly excluded by the 75% limit. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_390: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocation of $75 to ad_118 matches the $75 cap and the cited records. Its 11 outcomes ($7.46 each) and 8% return rate (4/50) check out. ad_117 is correctly excluded as unsettled before the deadline. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_391: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Spend, CPO, and substitution math check out. The plan never states that orders were deduplicated to one per eligible customer. Its claim that the full 00:04.9 window shows the table conflicts with the cleared window starting at 00:05.4.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_221 @ scope_1275 although ad_220 scores better on cost_per_outcome in that scope and had room; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t2:get_video_segments > t2:inspect_creative > t3:inspect_creative > t3:inspect_creative > t4:submit_plan > t5:submit_plan

### case_392: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Allocations ($80 and $45, $15 unallocated) respect the $125 shared cap and the 8% limit. The plan does not clearly state the next-week amount under the $140 limit effective 2026-02-22. Both ads report identical spend of $797.30, which should be verified before the cost comparison is relied on.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_393: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Recomputed CPOs ($3.57, $7.74) and rejection rates (10.89%, 10.71%) match the cited counts. The plan correctly limits the claim to the combined edit, names NYC iOS Instagram feed as the only eligible repeat place, and proposes a one-element CTA test with a decision rule.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t4:submit_plan

### case_394: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 2 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Recommends ad_193 with both arms reported and the played-length and CTA confound flagged. However, the first-paid-order-after-install outcome definition is not explicitly stated. The 0.95 and 0.44 CTA-click rates are not in the cited records.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t2:get_video_segments > t2:inspect_creative > t3:submit_plan > t4:submit_plan

### case_395: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates the full $120 to ad_86 in scope_530 and explains the choice. Recomputed figures match the cited records: $3.74 and $5.30 per order, and 11% vs 8% failure. ad_85 is excluded for missing the 10% limit. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_396: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recommends ad_46 in Northeast ($60) and ad_47 in West Coast ($35), with $25 unallocated. Cost-per-download and failure-rate figures recompute from cited spend, outcome, and failure counts. The deck attribution correction is backed by outcome-report_3563. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_397: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arm numbers and cost-per-order math check out, and the live decision cites the ad_209 0:00-0:01.2 wrapper. The claim that packaging is visible 'only in the first ~3s' has no cited source, so it is unsupported.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_209 @ scope_1277 although ad_208 scores better on cost_per_outcome in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t2:inspect_creative > t3:submit_plan

### case_398: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The $125 allocation to ad_135 matches its in-force cap and the arithmetic checks out. However, the $4.06 cost per outcome is a historical average, not a forecast for the new spend, and the plan doesn't say so. The unmentioned $75 vs $62 West Coast cap difference is also unaddressed.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_399: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Answers the apply-now question: holds the ad_182 edit because its return rate settles 2026-06-24, after the deadline, and funds ad_123 at $155. Figures match the cited records, and the A/B test varies one element with a clear adopt-if-≤8% rule.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_400: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates the full $120 to ad_46 within its in-force $120 cap, and the cited CPO, failure-rate and cap figures recompute correctly. Historical CPO is used as a proxy for marginal downloads, which is reasonable but unverified.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_401: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Allocations ($70/$50) and the metric arithmetic check out. The plan never states the amount for next week's budget, which the question asks for. It also asserts that no other eligible ad/placement pairs have limits, which the cited records don't show.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_402: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Allocations match in-force caps and recomputed CPO and cancellation rates. The test varies one element with a decision rule using both metrics. The rationale calls the caps 'signed', which the evidence never states.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_404: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. The $87/$58 split matches the in-force caps and the recomputed CPO and cancellation figures. ad_70 is correctly excluded for failing the 8% limit. The pending availability-first test is correctly kept out of today's spend, and its decision rule uses the primary and secondary metrics.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_406: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. The plan commits $72 to ad_114 and defers the ad_113 test until the cohort settles, which answers the test question. It never says whether to revise the next creative after the disappointing launch.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_407: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Funds ad_51 at $125 within scope_1279's cap. Net value ($1,315.51 = 77×$26 − $686.49) and late-delivery rates (21/427, 21/364) recompute correctly. The callout test varies one element, holds the rest fixed, and uses the net value and 8% limit in its decision rule.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t4:submit_plan

### case_408: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recommends ad_114 for the full $145. Its 8% failure rate meets the 10% limit, and $6.17 per verified project matches 518.40/84. ad_113 is correctly shown as failing at 11%. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_409: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Cost and rejection figures recompute correctly. The proposed added copy line, 'Only eligible IKEA dressers qualify,' has no cited clearance; the trafficking notes clear the image, not the copy. The test is well specified.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_212 @ scope_1281 although ad_213 scores better on cost_per_outcome in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t2:inspect_creative > t3:submit_plan

### case_411: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design WARN. Figures check out (3.81 vs 7.63 USD, 9.09% failure both arms). The claim is scoped to Hyderabad iOS on one July day, and repeats need a new test. The test lacks an explicit decision rule tying the primary metric to the secondary limit.
- Reason: WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_412: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Arithmetic checks out. The plan credits the caption and funds ad_146 at $130, but never says whether the disjoint assignment needs changing. Its own caveat (block 1 worse than control, data from Nov 2025) is not reflected in the promote decision.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t4:submit_plan

### case_413: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Addresses both parts: delivery_2244 is rejected as a benchmark, and the full $160 goes to ad_127 in eligible scope_1284. Recomputed CPOs ($4.66, $5.70) and substitution rates (8.11%, 7.81%) match the cited counts. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_414: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Allocations ($73 CA, $70 NY, $41 left) match the caps and sum correctly. The test ($60 needed) is correctly shown as unaffordable and unable to settle by Sep 26, with a clear switch rule including the 10% limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_415: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Recomputed figures match: $4.24 and $6.96 CPO, 6.6% and 7.29% cancellations, and the $145 allocation fits the budget. The claim 'no ad-specific limits are in force' is not in the cited records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_416: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Allocations total $125, matching the in-force 10-20 cap, with $15 unallocated. Per-ad allocations are within their $80 and $60 caps. The proposed test varies one element, holds the rest fixed, and uses cost per outcome with the 2% misrouting limit. Figures match the cited reports.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_417: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the full $140 to ad_24, which has the lower confirmed cost per download ($4.00 vs $5.25) and meets the 8% failed-delivery limit at exactly 8%. The arithmetic and cited records check out. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_418: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Answers the commit question and the 8-outcome rule; the arithmetic checks out. The claim that ad_72 has no ad-specific cap is an inference from absent records, not a cited record. No test is proposed.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_419: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recommends ad_01 in NYC at $60 and ad_05 in Chicago at $35, with $25 unallocated. Recomputed CPOs, rejection rates, and the 63-vs-45/36 attribution all match the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_421: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan answers the question: it commits the full $140 to ad_24, and its cost, delivery-rate and outcome figures check out against the cited records. The claim that other campaign ads have no delivery evidence cites no record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_422: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan answers yes, allocating the full $120 to ad_01 in scope_547. Its cost per outcome ($4.18 on 20 outcomes) and rejection rate (10/105 = 9.52%, within the 12% limit) match the cited records. The ad_05 cap and absent scope cap are cited correctly. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_423: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The $70 to ad_64 and the $0 cap on ad_63 are supported by the cited limits, and the per-outcome and rejection figures recompute correctly. Evidence scope_909 says 'scope cap $140' while ad-limit_337 caps ad_64 at $70; the plan does not reconcile this.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_424: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Recomputed costs ($5.04, $10.47) and failed-delivery rates (7.07%, 7.14%) match the cited records. The creative recommendation to add the line to other ads is untested, so it should be limited to the Northeast iOS scope.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_425: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Plan rejects delivery_2248 as a benchmark and allocates the full $130 to ad_97 in scope_1287. Cited spend, order counts, cost per order and uninstall rates all recompute correctly. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_426: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Answers the Dec 13 timing question (no, result expected Dec 14). Allocations sum to $135 plus $46 unallocated, matching the $181 budget. Cost and rate figures recompute correctly from the cited spend, outcomes and counts. The test varies one element and states a rule on both metrics.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t3:calc > t4:submit_plan

### case_427: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Math checks out and the West Coast limit is correct. But the per-developer one-review crediting rule is never addressed. The 'desktop' placement and 'no ad-specific limits' claims are not in the cited records.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_429: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design WARN. Core question answered: neither ad clears the 94% first-attempt floor, so nothing is released. Figures match the cited reports. The proposed copy re-test lacks an explicit decision rule using cost per outcome and the secondary limit.
- Reason: WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_430: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recommends ad_67 in London at $72 and ad_68 in West Midlands at $35, leaving $38 unallocated. Arithmetic checks out: spend/orders and cancellation ratios match the cited records. Scope_913 is full at $72, so the unallocated remainder is supported by the cited caps.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_431: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Ratios check out (108/126, 96/122, $518.95/55 and /75). The plan does not show that the 55 and 75 outcomes meet the once-per-eligible-person delivery rule. The ranking covers only two ads and reserves the full $140 for ad_24.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_432: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Commits $67 to ad_23 within its cap, leaves $68 unallocated, and defers any ad_21 test. The ad_21 count is pending, not settled zero, which matches the cited records. Recalculated rates match the reports.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_433: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Addresses rollout, the one-element A/B design with held-fixed elements, the accelerated slot choice, budget fit, and the deadline. Figures check: $90/17 = $5.29 and 1/18 = 5.56%. The two-day review assumption is not sourced, but the cited records support the timing conclusion.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_434: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan names the $140 allocation and scope_918/ad_64 with matching cost ($5.68 vs $9.47), rejection rates, and math. It explains that region and creative are confounded. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_435: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported FAIL, test_design PASS. Arithmetic checks out. But the plan funds ad_220 today although its cutaway violates signed handoff ad-limit_946, and it never confirms once-per-customer counting. The follow-up A/B has a clear single change and decision rule.
- Reason: WARN: judge: claims_supported FAIL; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t2:get_video_segments > t3:inspect_creative > t3:inspect_creative > t4:submit_plan

### case_436: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers the question: $72 on ad_68 (in-force cap), $73 unused, ad_67's $145 release starts after the deadline. Cost and cancellation figures recompute correctly from cited counts. Both ads show identical $1344.72 spend; not flagged.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_437: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Arithmetic checks out: 652.88/112 = $5.83, 652.88/184 = $3.55, 64/728 = 8.79%. The $160 allocation fits the budget. The plan correctly says the edit cannot be verified before the 05-12 deadline. The A/B varies one caption line with the rest held fixed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_438: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Recomputed spend/outcome and failure rates match the cited records. The plan correctly limits the claim to the full ad, funds only eligible scope_179, and gives a CTA-only test with a primary and secondary decision rule.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t5:submit_plan

### case_440: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Arithmetic checks out: 138/447.08×64→19 and 65/447.08×88→12, with failure rates 7.46% and 7.69%. The plan never states that the four-active-lines and seven-day transfer-settlement eligibility rule was applied to the 64 and 88 outcome counts.
- Reason: WARN: funded ad_29 @ scope_556 although ad_28 scores better on max_confirmed_outcomes in that scope and had room; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t4:submit_plan

### case_441: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Recomputed cost-per-outcome and failed-rate figures match the cited records, and ad_47 is supported in both scopes. However, the $25 left unallocated is not justified: ad_46 has its own $60 Northeast cap (ad-limit_344) and the plan never checks it, despite the account note to use available room.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_442: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 5 turns, 3 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Plan books the $100 bundle for 17 orders, with 2/30 = 6.67% uninstalls and each market under 12%. The arithmetic checks out. Seattle video alone breaks the 12% cap, so excluding it is correct. The stray historical ad_12 Seattle row is labelled and not booked, so it is harmless.
- Reason: WARN: decision_metrics[0]: spend_usd 42 differs from visible deliveries total 105 (['delivery_759']); WARN: decision_metrics[0]: qualifying_outcomes 10 differs from the visible first_fulfilled_attributed_app_order count 23; WARN: decision_metrics[1]: spend_usd 58 differs from visible deliveries total 105 (['delivery_760']); WARN: decision_metrics[1]: qualifying_outcomes 7 differs from the visible first_fulfilled_attributed_app_order count 18
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan > t4:submit_plan > t5:submit_plan

### case_443: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates the full $140 to ad_63 within the in-force $140 cap. Its CPA and rejection figures recompute correctly from the cited spend, outcomes, and counts. The ad_64 backup and the post-deadline release are handled correctly.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_444: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design WARN. Leaves $25 unallocated, saying no supported placement can absorb it, but ad_86 Hyderabad has a $60 cap (ad-limit_350), delivery evidence meeting the limit, and the account note asks to use available room. The suggested ad_85 Pune test lacks a decision rule.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_446: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question FAIL, claims_supported PASS, test_design PASS. The $54 test spends more ad_102 and scope_323 Los Angeles money than the caps allow. Arm A and arm B both run on ad_102 in LA, so new spend reaches $105 against the $51 ad cap and the $86 scope cap. The plan checks only the remaining balance and misses this.
- Reason: WARN: judge: answers_question FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t3:inspect_creative > t4:submit_plan

### case_447: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation, cost-per-outcome, and rejection-rate figures recompute correctly. The rationale's claim that ad_01 wins on NYC iOS and ad_05 wins on Chicago Android is not backed by cited comparison data; only one ad's cost is cited per ineligible scope.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_448: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers both parts: delivery_2255 is not a usable benchmark (ineligible scope, no fulfilled orders or uninstalls), and $130 goes to ad_97 in eligible scope_1292. Per-order costs and uninstall rates recompute correctly from the cited spend and counts, and the uninstall rate meets the 10% limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_449: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Arithmetic checks out: $5.32 and $9.83 cost per order, and 9.17% and 9.35% return rates match the cited counts. The plan never states the requested count of one kept eligible order after the return window, and it does not address what the test supports if the better result could not ship.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_450: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates the full $160 to ad_128 in scope_933 and names device/OS by ad as the breakdown that matters. Recomputed CPO and substitution rates match the cited spend, counts, and numerators. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_451: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design WARN. Funds ad_50 at $125 and the net value and late-delivery figures check out. The French packshot claim has no cited record. The test arm B adds only the callout, but the creative recommendation also adds a gift cue and box shot.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t4:submit_plan

### case_452: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Funds ad_72 at $150 and names what to keep visible. The metrics check out: 488.52/96 ≈ $5.09 and 24/300 = 8%. The untested name-first hypothesis is clearly labelled, with a one-variable test and a decision rule.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t2:inspect_creative > t3:submit_plan > t4:get_scope_performance > t4:get_ad_limits > t5:submit_plan

### case_453: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported FAIL, test_design NA. The allocation of $130 to ad_98 and the metrics match the records. The rationale cites Texas ad_97 figures (9%, $3.78) and a 'June deliveries' date that appear in no record, so they are invented evidence.
- Reason: WARN: judge: claims_supported FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_454: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design WARN. Math checks out and the silver image is tied to ad-limit_910. But the plan gives no go-live timestamp or copy line, leaves launch conditional on a spec check, and does not count a verified eligible estimate. The proposed test omits placement from its held-fixed list.
- Reason: WARN: judge: test_design WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t2:inspect_creative > t3:submit_plan

### case_455: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Both arms, spend, outcomes, and failure rates match the cited records, and the ad_217 decision follows from the in-force handoff. The plan gives no delivered-message timestamp and does not show the delivered message was checked, so the 'check the actual delivered message' part is only partly answered.
- Reason: WARN: funded ad_217 @ scope_1301 although ad_216 scores better on cost_per_outcome in that scope and had room; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t3:submit_plan

### case_456: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Arithmetic checks out ($775.44/69 = $11.24; $775.44/93 = $8.34; 40/536 and 28/427 match). The ad_195 window (00:00-00:05.2) excludes the Quick Share UI at 00:09.5-00:11.2, as cited. The proposed test varies one element and states a decision rule.
- Reason: WARN: funded ad_194 @ scope_1303 although ad_195 scores better on cost_per_outcome in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:get_video_segments > t2:inspect_creative > t3:submit_plan

### case_457: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Arithmetic checks out: 352.23/81 = $4.35, 27/321 = 8.41%, and receipts 24+57 = 81. The plan never states that rejected codes were excluded or that purchases were deduplicated per eligible code. It also gives no per-caption display rule for ad_71.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t3:submit_plan

### case_458: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Arithmetic checks out (161×$26−$728.28=$3457.72; late rates 7.08%/7.14%). But it never addresses whether the edit can land before the next flight. It also cites an unsupported 'Dec 2 test day' and 'no ad-specific limits' not in the records.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_459: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. The plan answers the timing question directly: the standard slot lands Feb 26, after the readout, and the accelerated slot has too few users. Spend, budget and the scope_1306 allocation reconcile, and the cited metrics recompute correctly from the cited counts.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:calc > t4:submit_plan

### case_460: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates the full $155 to ad_123 in scope_935 and names device as the breakdown that matters. Its cited net values, return rates, and the desktop $0 cap all match the records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_461: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan names ad_97, allocates the full $130 to scope_560, and reports the figures. Cost per outcome ($775.40/210 = $3.69) and the uninstall rate (67/670 = 10%, meets the cap) check out. The zero-margin caveat is stated. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_462: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the $62 in-force ad_11 cap in scope_939, leaves $63 unallocated, and excludes ad_09 correctly. Late-gift rates (2.53%, 1.96%) match the cited counts. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_463: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported FAIL, test_design NA. Per-ad figures and return rates check out. But the $28 is left unallocated, though the account note asks for available room to be used. ad-limit_359 and delivery_1754 show ad_93 has a $62 California cap and supported CA results, which contradicts the claim that no placement can absorb it.
- Reason: WARN: judge: claims_supported FAIL; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_464: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The $125 allocation to ad_11 in scope_943, the per-unit costs, and the late-rate arithmetic all check out. The claim that no ad-specific limits were in force is not in the cited records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_465: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Split ($57/$88, $10 unallocated), the no-impact-on-today answer, and the proposed comparison are all addressed. The claim that ad_37 and ad_38 are 'the only options' is broader than the cited records support.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_466: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The allocation of $125 to ad_11 in scope_562 and the 153-unit, 4% versus 198-unit, 7% comparison answer the question. The rationale's 'Chicago result (5%)' for ad_09 is not in any cited record; scope_563 is cited only as ineligible.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_467: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The $130 allocation to ad_13 Seattle fits its in-force cap. Recomputed figures match: $6.32 and $9.23 per order, and 7.41% and 6.45% uninstalls, all under the 10% limit. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_468: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported FAIL, test_design NA. The plan answers with $155 to ad_123 NY, which is within its in-force cap. The rationale's $13.2 and $9.8 per-dollar figures don't match the cited records: net_value/spend gives about $12.2 and $8.8.
- Reason: WARN: judge: claims_supported FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_469: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Addresses both parts: delivery_2278 is not a usable benchmark, and the full $155 goes to ad_37 in eligible scope_1309. The arithmetic checks out. The rationale's claim that ad_37 has Android-focused copy shown to iOS users has no supporting record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_470: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Arithmetic checks out: floors of 19 and 14 orders, nets of -35.25 and -44.00, and both secondary rates under 8%. The plan does not state the one-credit-per-order dedup or confirm the settled secondary-rate source.
- Reason: WARN: budget left unallocated while ad_101 @ scope_564 (eligible, confirmed, within limit) was not funded; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ad_limits > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_471: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Arithmetic checks out (184 retained orders, $5.33 vs $8.76, 9.2% return). The plan never ties the 184 to Stack Leatherette or the paid/fulfilled/kept definition. 'No ad-specific limits are in force' has no cited support.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_472: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Names ad_51 and both scopes with $97 allocated, and the late-rate and retained-order figures check out. The leftover $28 is justified only by caps, and the plan does not show whether ad_50 or other ads in scope_950 could use that room under the account note.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_473: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Answers the question: $77 usable on ad_38 under the in-force cap, $78 unallocated. Recomputed CPO and invalid-rate figures match the cited records. The rationale's 'local backup cap' label is not in the cited ad-limit records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_474: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Arithmetic checks out (net = 176×$42 − $642.32). But the return-rate denominator (744) doesn't reconcile with 176 retained orders, and net value isn't shown as explicitly net of returns.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_477: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Arithmetic checks out: ad_12 gives 116/1183.49×187 = 18.33 (floor 18), ad_13 gives 12.19 (floor 12). Uninstall rates 7.14% and 7.89% match the cited counts. The superseded $122 quote is correctly excluded, and the $14 remainder is left unallocated.
- Reason: WARN: funded ad_12 @ scope_568 although ad_13 scores better on max_confirmed_outcomes in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_479: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Counts (189 vs 108), cost per outcome, and return rates recompute correctly from the cited spend and records. The claim that 'no ad-specific limits are in force' has no cited support. The single-day evidence is disclosed.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_480: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recomputed all figures correctly: $5.17 and $7.55 cost per outcome, 8.75% and 9.21% failure rates. The $135 allocation to ad_58 fits its in-force cap, and ad_61's $67 cap and the post-deadline limit are handled correctly. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_481: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the full $140 to ad_107. Recomputed CPO ($3.73 vs $5.06) and misrouting (7/350 = 2.00%, meets <=2%) match the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_482: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Commits $67 to ad_101 under the in-force cap and defers $68. The arithmetic checks out (540/48 = $11.25; 18/303 = 5.94%). The image-only test holds copy, audience and spend fixed, and its decision rule names the primary metric and the 8% limit. The plan is supported.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_483: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Both questions are answered: the benchmark is rejected and $145 goes to ad_67. The arithmetic checks out. However, 'Greater London' and 'no ad-specific caps' are not in the cited records, and delivery_2279 is not tied to scope_1312.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_484: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out: $5.21 and $7.38 CPO, 2.67% and 3.07% rejection, and the $140 fits the cap. The rationale calls scope the breakdown that matters, then says it is confounded with the ad, so the scope-vs-ad attribution is left unresolved.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_485: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Answers both parts: delivery_2286 is not a usable benchmark, and all $120 goes to ad_46 in scope_1315. The $4.80 and 4.08% figures check out. The cited $3.77 ad_47 West Coast cost is not in the cited records, which show only 120 downloads.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_486: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 6 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design WARN. Arithmetic checks out and the repeat location (scope_183 only) is supported. The rationale projects the $3.25 rate onto a $140 cap without evidence. The creative recommendation says to test the opening line, but the proposed test varies the CTA.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: claims_supported WARN; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t6:submit_plan

### case_487: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers the commit question: $60 of $120 is committable. Cited figures check out (8.12, 9.88%, 9.52%) and the 11-outcome proven option clears the 9-minimum and 12% limit. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_488: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. The plan allocates the $155 to ad_75 and explains the choice with in-force caps. It does not confirm that outcomes count the featured Kangoo E-Tech trim per business. 55/352 is 15.625%, which rounds to 15.63, not 15.62.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_490: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Rollout caps, metrics and the $41 vs $56 shortfall check out. But the rationale cites a 3.28% CTR, an ad_80 reference and a 6-day outcome lag that appear in no record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_491: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Amounts, cost per outcome, and failure rates recompute correctly, and the scope breakdown is explained. However, the plan never addresses counting each eligible organization once. The claim that the same audience drove different results is not supported by any cited record.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_492: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The $77 ad_124 allocation, the $78 unallocated remainder, and the ad_123 $0 cap are all covered. The arithmetic checks out. The claim that no other ads have evidence or limits in these scopes is not supported by the cited records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_494: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design WARN. Unit counts, cost per unit, late rates and the 3.40 benchmark recompute correctly. But 'similar Twin Cities iOS audience' for Best Buy and 'small copy' on our ad have no cited record. The test rule judges on interactions, not the confirmed-outcome primary.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_495: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design WARN. Allocation of $70 and $50 totals $120, matching the shared cap, and the cost and failure figures recompute correctly. The plan does not state how organizations are counted once. The test changes placement but also adds a sentence, a confound the plan only partly discloses.
- Reason: WARN: judge: test_design WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_497: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation, cost-per-outcome math ($4.48 vs $6.08) and the 10% failure check all match the cited records. The claim that no ad limits apply is not directly supported by any cited record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_498: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan answers the question: it commits $72 to ad_68 and holds $73 back, with reasons. The cited figures check out: 13 orders at $8.60, 4/74 = 5.41% cancellations, and ad_67 pending. The cap and deadline are cited correctly. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_499: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recomputed cost per outcome and return rates match the cited records, and the $160 cap is in force. However, the rationale says ad_41 can absorb the full $160, but cited evidence shows only the cap, not remaining headroom or capacity.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_500: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Allocates $75 and $55 to total $130, but the plan treats the $130 cap as current while ad-limit_596 also sets $130 from 11-15, so the 'next week' amount is unclear. Both arms report identical $875.84 spend, which needs checking before the cost figures are relied on. The test varies one element, holds the rest fixed, and states a decision rule.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_501: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. The plan states the claim scope and repeat limits. Cost and rejection figures recompute correctly. The ad_64 figure of $2.29 per open has no outcome count in the records, so it cannot be verified.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_502: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Rejects delivery_2294 as a benchmark and allocates the full $120 to ad_01 in eligible scope_1321. Cost per outcome (341.72/64 = $5.34) and rejection (16/176 = 9.09%) recompute correctly and meet the 12% limit. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_503: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design WARN. Answers the claim and repeat-scope questions, and the cited per-review costs and failure rates recompute correctly. The proposed ad_185 test lists CTA as held fixed, but ad_135's CTA is never stated, so the control's match is unverifiable.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t5:submit_plan

### case_505: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Per-order math and return rates check out. But the plan leaves $40 unallocated, though the account note asks for available room, and ad_118 California has a $75 cap in force with supported results. The claim that no option can absorb the $40 is contradicted by that record.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_507: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation of $155 to ad_37 and the metric arithmetic check out. The rationale's claim that ad_37's copy mentions Android is not in any cited record, and the claim that other ads had no eligible deliveries is also uncited.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_510: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Picks ad_132, the only creative under the 10% failure cap, with correct figures. However, the plan never confirms the once-per-organization count the question requires. The claim that ads 133, 134 and 184 have no evidence or tests is not backed by any cited record.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_512: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recommends ad_11 at $62 in Twin Cities and $35 in Chicago, with $28 unallocated. Figures match the cited reports. The claim that no other approved room exists is not backed by any cited record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_513: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Core answer is sound: ad_101 is the matching image, its 8.91% cohort fails, and $0 is reservable. But the plan never addresses crediting each order once. ad_101 and ad_102 show identical spend and 138 outcomes on the same scope, a possible double-count that goes unflagged.
- Reason: WARN: judge: claims_supported WARN; WARN: budget left unallocated while ad_102 @ scope_1323 (eligible, confirmed, within limit) was not funded; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:inspect_creative > t3:inspect_creative > t4:submit_plan

### case_514: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates $62 to ad_93 and leaves $63 unallocated, matching the in-force caps. The per-order costs, return rates and the $125 release date for ad_92 all check against the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_515: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Allocations ($85 ad_72 + $65 ad_71 = $150) respect the in-force shared cap. Cost-per-outcome and invalid-code figures recompute correctly from the cited records. The proposed test varies one element, holds the rest fixed, and has a decision rule using the primary metric and the 10% limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_516: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Funds ad_11 at the $125 cap, names the visible elements, and rejects pickup-led copy. Figures check out (15/510=2.94%, 20/480=4.17%). Minor overstatement: ad_145 has 'no delivery evidence', not confirmed 'no deliveries'.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t2:inspect_creative > t3:submit_plan

### case_517: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan rejects delivery_2304 as a benchmark and allocates the full $150 to ad_33 in eligible scope_1328. The cited CPO and return-rate figures recompute correctly from the spend, outcome and return counts. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_peer_benchmarks > t3:submit_plan

### case_518: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recomputed both projections: ad_127 gives 31 orders and $70.95 net; ad_128 gives 39 orders and $50.60 net. Both substitution rates (7.69%, 7.46%) pass the 10% ceiling. The ranking and full $160 allocation to ad_127 are correct.
- Reason: WARN: funded ad_127 @ scope_594 although ad_128 scores better on net_value in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t4:submit_plan

### case_519: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Allocation, per-scope CPO and failure rates recompute correctly from cited spend, counts and limits. The plan names the device/OS and country breakdown but never addresses the one-download-per-eligible-person crediting rule or unique intended downloads.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_520: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recomputed projections (123/811.3×91≈13.8→13; 60/811.3×119≈8.8→8) and uninstall rates (7.89%, 7.14%) match the cited records. Booking the single $123 ad_13 block fits the $130 budget and the one-block rule.
- Reason: WARN: funded ad_13 @ scope_596 although ad_12 scores better on max_confirmed_outcomes in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t3:calc > t4:submit_plan

### case_521: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The $155 goes to ad_75, and its $4.40 cost per outcome and 18% no-show (≤18%) match the cited figures. The cited records don't confirm the featured-trim counting rule, and the 'no ad-specific limits' claim has no source.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_522: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan answers the question: it commits $62 to ad_93, leaves $63 unallocated, and explains the cap and the pending ad_92 outcome. The arithmetic checks out (81.98/10 ≈ $8.20; 4/52 = 7.69%). No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_523: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Allocates the $105 shared cap ($70 to ad_85, $35 to ad_86) and leaves $15 unallocated. Cost and failure-rate figures recompute correctly. The PIN-code test varies one line, holds the rest fixed, and has a decision rule on cost per order with the 10% limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_525: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Commits $70 to ad_108 and withholds the ad_107 follow-up test, since its outcome count is pending rather than a settled zero. The $5.27 CPO (273.80/52) and 0% misrouting match the cited records. No test is run now, so no test design is assessed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_526: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design WARN. Arithmetic and the deck-credit correction check out. But the $30 is left unallocated with the claim that no placement is supported, though ad_98 in Colorado has delivery evidence and passes the uninstall limit. The later ad_97 Texas test has no decision rule.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_528: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Numbers check out: $486.92/147 ≈ $3.31, $486.92/84 ≈ $5.80, uninstall 70/791 and 63/665. The claim that the test ran a single day has no support in the records; only delivery date is held fixed.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_529: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan names ad_93, allocates $62 to California and $35 to New York, and leaves $28 unallocated, which sums to $125. The cited CA and NY cost and return-rate figures match the delivery records. Both scope caps are cited, and the plan notes the missing ad-specific NY limit record. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_531: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Numbers recompute correctly ($4.11, $8.21, 1.18%, 0.99%) and the claim is limited to scope_219. The creative note says 'any repeat run', which is broader than the rationale's Eastern-only scope. The January test is not re-verified for October.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_532: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recommends ad_11 with correct signed-value math: 192×$25 − $1,261.56 = $3,538.44, and ad_09 is 240×$18 − $1,261.56 = $3,058.44. The rationale's 'no ad-specific caps apply' claim is not backed by any cited record.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_11 @ scope_1441 although ad_09 scores better on net_value in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t4:submit_plan

### case_533: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Allocations ($60 CA, $90 TX, $10 unallocated) follow the in-force caps. Recomputed CPO and return rates match the cited reports. The proposed opening-shot test varies one element, holds the rest fixed, and has a decision rule using both metrics.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t4:submit_plan

### case_534: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Addresses the benchmark question and the $120 allocation to ad_131 in scope_1331. Cost and failure-rate figures recompute correctly from cited records. The claim that no ad-specific limits apply is not in any cited record. The plan also doesn't show that outcomes were deduplicated per organization.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_535: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recommends committing $140 to ad_63 with metrics that match the cited records: 99.16/21 = $4.72 and 3/130 = 2.31%. The claim that ad_164, ad_165, ad_65 and ad_66 have no delivery evidence cites no record for them.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_536: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Covers the cost, misrouting, timestamp, and go-live choice, and the CTA-only follow-up holds the rest fixed. The plan never explicitly confirms that outcomes are first completed test-mode checkouts on the assigned link, so that outcome definition is unverified.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it; WARN: judge: claims_supported WARN; WARN: funded ad_204 @ scope_1333 although ad_205 scores better on cost_per_outcome in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:get_video_segments > t3:inspect_creative > t3:inspect_creative > t4:submit_plan > t5:submit_plan

### case_537: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Answers which ad, where, and how much, and the figures match the cited records. It does not confirm that outcomes are one per qualifying company, as the account note requires. The $30 leftover is supported by the cited caps.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_538: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recommends $135 to ad_23 on scope_999. Cost per outcome ($3.18) and rejection rate (16/456 = 3.51%) match the cited records, and the rationale names device/OS with the ad as the key breakdown. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_539: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Per-outcome and rejection figures recompute correctly. The rationale calls the NYC-only result 'proven' and 'credited' from one date and one scope, which overstates a single-day test. Repeat scope is correctly limited to eligible markets.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_541: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arithmetic checks out ($6.55, $8.52, $3.55 pooled, failure rates). The plan labels counts 'confirmed' and credits them as first verified results, yet its own finding says retry completions may be non-first-install. That caveat is not reflected in the decision. The proposed test is well specified.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_542: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the full $140 to ad_108, the only evidenced creative meeting the 2% misrouting cap. Cost-per-outcome figures (5.15 and 3.79), misrouting rates, and the scope_607 exclusion all match the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_543: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan answers the question: $120 goes to ad_85 in scope_1003, and the placement breakdown is explained. The cited metrics recompute correctly. The rationale's 'April deliveries' dating and 'no ad-specific limits' claim are not in the cited records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_544: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. The plan allocates the full $150 to ad_117 within its in-force cap, and the cited ratios recompute correctly. It never states the retained-order count the $150 is expected to yield, only historical totals, so the count part of the question is only partly answered.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_545: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan answers the $130 question with $65 committed and reasons given. The arithmetic checks out (118.68/11 = $10.79; 7/88 = 7.95%). However, the rationale cites ad_100, ad_174 and ad_99 as having no delivery evidence, but none of them appears in the cited records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_546: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Recommends ad_29 at $72 DFW and $35 Houston and the metrics recompute correctly. But it leaves $38 unallocated, saying no other placements exist, while the evidence shows ad_28 in scope_1008 with a $72 cap in force. The account's use-available-room instruction is not addressed.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_547: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported FAIL, test_design NA. The plan answers the question: it commits the $155 to ad_124 in scope_1011 and names device/OS as the breakdown that matters. However, the rationale's '$3.24 per order' is wrong. $8,062.72 over 208 retained orders is about $38.77 per order. The return rates check out.
- Reason: WARN: judge: claims_supported FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_548: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. All cited spend, outcome, and failure-rate figures recompute correctly (638.8/180=3.55, 638.8/120=5.32, 35/480=7.29%, 70/1000=7%). The $145 allocation to ad_113 answers the question, and the rationale follows from the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_550: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Unit counts (154 and 91), per-unit costs, and late rates recompute correctly. The rationale asserts randomization and 'no ad-specific limits', which no cited record supports. The test varies one element with spend held fixed.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_551: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation of $125 to ad_136 answers the question, and the cited CPO and failure-rate figures recompute correctly. The rationale's claim that no ad-specific limits were in force has no cited record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_552: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Arithmetic and metric recalculations check out. However, $35 is left unallocated, yet ad-limit_425 shows ad_64 in scope_1013 has a $70 cap and delivery_1859 supports it at $8.88. The claim that no other supported option can absorb the money is contradicted by the cited records.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_553: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Cited figures check out: ad_139 $386.16/84 ≈ $4.60 and 45/375 = 12.0%, ad_140 $6.03 and 10%. The $130 goes to ad_139, the cheaper variant that meets the limit. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_554: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Core answers are given: $145 to ad_114, and the funnel-versus-outcome gap is explained. The plan never addresses counting one project per builder. Its claim that the review excludes drafts, duplicates and failed workflows is not in the cited records. The $7.18 figure rounds to $7.19.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_555: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers the question: commits $70 to ad_64 and holds $70 back. The 12 outcomes, $9.24 cost, 2% rejection rate, and pending ad_63 status all match the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_556: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Covers which ad, where, and how much, and the 88-household attribution correction matches the delivery records. The Houston $35 is recommended without an ad-level approval record, though the plan does flag confirming it first.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_557: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates $62 to ad_51 in scope_1018 and leaves $63 unallocated, matching the $125 budget and the cap records. Recomputed net values, per-outcome costs and late rates match the cited figures. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_559: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out: 13×26−115.06=222.94, and 5/88 and 6/99 are correct. The claim that no other eligible placement or ad can take the $63 has no cited support, so it is unverified.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_561: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Answers the apply-now question and reports fulfilled-order counts (98, 161). Cost-per-order and 7.29% figures recompute correctly from the cited spend and counts. The A/B test varies one element with a clear decision rule. The unsupported 'participating retailers' reference is not a load-bearing claim.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_562: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the full $130 to ad_54, with cost per outcome ($4.27 vs $5.80) and no-show (78/390 = 20%) matching the cited records. The plan does not confirm the one-attended-demo-per-company counting rule. The zero no-show margin is disclosed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_565: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question FAIL, claims_supported WARN, test_design WARN. The plan never counts first passing campaigns per eligible marketer, an explicit ask. Its $5.60 pooled figure is driven by the 85-outcome batch; batch 694 runs about $14.78 per outcome, worse than control, yet the plan says fund.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN; WARN: judge: answers_question FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_567: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocation stays within the $155 in-force cap, and the cost and invalid-rate arithmetic checks out. The rationale projects historical per-estimate cost onto new spend across different scopes without caveat, which is a modest overreach.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_568: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Commits the full $125 to ad_09 in scope_627. The unit counts, per-unit costs, and late rates match the cited reports, and ad_09 clears the 10-outcome threshold. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_569: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recommends ad_51 with correct arithmetic: 208x25-921.05=4278.95 and 260x18-921.05=3758.95, both meeting the 8% limit. The claim 'No ad-specific limits are in force' is not in any cited record.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_51 @ scope_1444 although ad_50 scores better on net_value in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t4:submit_plan

### case_570: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Plan answers the core questions: ad_12 fits the caption-only note, no new asset is needed, and one wording change is given. It never explicitly confirms the one-first-fulfilled-order-per-install counting rule behind the 104 outcomes.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_571: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design WARN. Commits $67 to ad_23 and gates the ad_21 test on the settled zero count, as asked. The rationale says the $68 remainder has no eligible option to absorb it, yet the proposed test needs unstated spend per arm, so funding is unresolved.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_572: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Funding choice, visible copy, and the proposed step-order test are addressed. The request's instruction to count each eligible organization once at first verified sandbox publish is never addressed, and the outcome counts are not tied to organizations.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t4:submit_plan

### case_573: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Arithmetic checks out and the benchmark rejection cites records. However, the plan calls 204 and 156 outcomes 'verified projects' without showing the one-per-builder dedup rule the question requires.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_574: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Allocates $150 to ad_33 within its in-force cap, and the cited metrics recompute correctly. However, the plan never mentions Stack Leatherette, and it gives no count of additional retained orders, only historical totals.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_575: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Core answer is clear: fund ad_34 at $75 Mumbai and $35 Delhi NCR. The $40 leftover is not well supported. The account note asks for available room where results support it, and ad_33 Mumbai passes the limit, yet the plan says no other placement can absorb it.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_576: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan answers the question: $67 to ad_61 under its in-force Pacific cap, $68 unallocated, and ad_58 excluded because its $0 cap is in force and the reopening falls after the deadline. The cited costs ($4.90, $7.17) and failure rates (8.75%, 9.21%) recompute correctly.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_577: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates the full $125 to ad_51, the only ad meeting the 8% late-delivery limit. The net values, outcome counts, and late-delivery rates reconcile with the cited spend and the $26-per-outcome basis. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_578: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. The $70 ad_108 commitment checks out: $265.64/52 = $5.11 and 0/380 misrouting. The ad_107 zero-outcome condition is met. However, the causal claim that the copy 'never tells merchants to use the assigned link' is an inference, and the existing copy does say 'open it as a customer'.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_579: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. Funding ad_210 at $140 and both arms' figures check out. The plan never states the first-successful-delivery credit rule per eligible person, and gives no timestamp for the go-live decision, though it cites cover text and handoff ids.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t2:inspect_creative > t2:inspect_creative > t3:submit_plan

### case_580: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Allocates the full $160 to ad_82, the only variant passing the 10% substitution cap. Cost figures and rates check out against the cited counts. The plan does not confirm the one-order-per-customer counting rule the request specifies.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_581: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Answers the funding, visibility, and overlay questions. Arithmetic checks out. Rationale cites no records for ads 166, 69 and 70 having no delivery evidence, and the 'two single cans' reason is not in the cited evidence.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t3:inspect_creative > t4:submit_plan

### case_582: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers both parts: delivery_2331 is rejected as a benchmark, and the full $150 goes to ad_72 in eligible scope_1347. Recomputed rates (337.76/60=$5.63; 12/160=7.5%; 337.76/44=$7.68; 20/260=7.69%) match the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_584: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recommends ad_42 in scope_1033 ($80) and scope_1034 ($35), and the figures recompute correctly. However, 'no other approved placement exists' has no cited record, and the plan doesn't address Texas's $18.32 cost per outcome against the cost objective.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_585: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Per-scope spend, costs, and return rates recompute correctly from the cited records. However, the $40 left unallocated is justified only by an uncited claim that no other eligible placement can absorb it, which doesn't meet the account note's use-available-room instruction.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_586: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Arithmetic checks out: 139/454.8×96 = 29.34→29 and 73/454.8×120 = 19.26→19. No-show rates 15.66% and 15.31% meet the 18% ceiling. Only one block fits $155, and the $139 block is correctly chosen as the larger count.
- Reason: WARN: funded ad_75 @ scope_638 although ad_76 scores better on max_confirmed_outcomes in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_587: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Addresses both questions: delivery_2335 is rejected as a benchmark for stated reasons, and the full $135 goes to ad_58 in scope_1351. Recomputed CPO ($3.77, $5.14) and failure rates (10.42%, 9.8%) match the cited records.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_588: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Budget, per-arm results, and return rates recompute correctly. The claim that the image has no readable model name or colour text is not in the cited records. The follow-up test varies one element and states a decision rule using the primary metric and the 10% limit.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_218 @ scope_1353 although ad_219 scores better on cost_per_outcome in that scope and had room
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t2:inspect_creative > t3:submit_plan

### case_589: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan answers the question: it allocates the full $125 to ad_50, within its in-force cap, and the cited per-order costs and delivery rates recompute correctly. WARN: it treats average net per order as the return on the next $125 without marginal evidence.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_590: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan names ad_131 and allocates the full $120. The cited arithmetic checks out (4.96, 6.62, 10%). However, the evidence never shows that outcomes were counted once per organization, as the request required.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_591: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Plan funds ad_124 at $77 NY and $35 MA, leaving $43 unallocated. The cited ad-limit_465 shows ad_123 NY with a $77 cap in force, and ad_123 meets the return limit with positive net value. So 'no other supported option can absorb it' is not established; the plan does not explain why ad_123 was excluded.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_592: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question FAIL, claims_supported WARN, test_design PASS. The London test needs $56 but scope_315 headroom is only $34 (cap $103 minus $69 rollout), so the test slot is not cleared. The plan's fits_budget:true ignores this scope cap. Test design and the deadline finding are sound.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_593: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Cost and failure-rate arithmetic checks out (3.76, 5.91, 10.22%, 9.7%). The claim that no ad-specific limits are in force is not in the cited records, so it is unsupported. No test is proposed.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_595: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arithmetic checks out ($5.20 per outcome, 7.69% invalid). The plan funds ad_71 while its image still shows the Waluj address, which conflicts with the Panchvati wording approval requires. The claim that the address 'likely drives' errors is untested. The test is well specified and correctly labelled as not yet run.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t4:submit_plan

### case_596: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arithmetic checks out ($7.28 vs $8.74, returns 8.7% and 8.0%, $3.47 pooled). The CTR figures (5.42%, 3.86%) and pooled return 8.55% don't appear in any cited record, so they're unsupported.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_597: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The $62 allocation, $63 unallocated, and the 4/113 and 4/135 late rates check out against the cited records. The rationale implies the new $62 will yield confirmed units, but the 12 outcomes come from prior spend. The claim that other ads lack delivery evidence is not in the cited records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_598: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design FAIL. Test arm A reuses ad_33 in Mumbai, already allocated at its $60 in-force cap, so the $20 test arm breaches that cap. The plan also never states the total eligible order count the question asks for.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design FAIL; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_599: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Addresses the funding choice, visible copy, and whether to add the preview/status instruction. Arithmetic checks out. The rationale calls outcomes 'workspaces', but the evidence counts confirmed cross-posts, so the per-workspace claim is not supported as written.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_600: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. The $50/$80 split with $10 unallocated respects the in-force caps. Recomputed cost per open and rejection rates match the cited reports. The proposed copy test varies one element, holds the rest fixed, and states a rule on the primary and secondary metrics. It does not affect today's spend.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_601: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported FAIL, test_design FAIL. Arithmetic checks out, and the $130 to ad_13 and the Dunkin 3.52% target are answered. But the 3.52% is Dunkin's aggregate rate, not ad_17's, and the 1.64%/2.42% CTRs lack cited sources. The proposed test changes several elements and gives no decision rule.
- Reason: WARN: judge: claims_supported FAIL; WARN: judge: test_design FAIL
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_peer_benchmarks > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t3:calc > t3:calc > t4:submit_plan

### case_602: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. The plan answers the where and which-breakdown parts, but never says whether the 110 and 70 publish counts were deduplicated to one per organization, as the question requires. The arithmetic and the scope-eligibility claims check out against the cited records.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_603: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan allocates the $145 cap to ad_67 in scope_1050 and names the ad-by-placement breakdown. Recomputed cost per fulfilled order ($5.06 vs $9.56) and cancellation rates (5.35%, 5.33%) match the cited records, and both pass the 8% limit.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_604: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan explains the taps-versus-purchases gap and allocates the $150 to ad_71/scope_644, with the cost and invalid-rate figures checking out. The rationale says the evidence is from January deliveries, but no cited record gives that date.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_605: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Recommendation covers version, places, and amounts, and the per-order and cancellation figures recompute correctly from the cited records. The claim that ad_68 is 'the only approved ad' in West Midlands is not supported by any cited record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_606: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Answers both parts: the delivery_2352 benchmark is rejected for lacking retained-order and late-delivery data, and $125 goes to ad_50 in scope_1364. Net values (3359.50, 2319.50) and late rates (4.44%, 6.52%) recompute correctly from the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_607: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design WARN. Answers both questions: the delivery_2356 benchmark is unusable, and the full $155 goes to ad_37 in scope_1367. The per-estimate and invalid-rate figures recompute correctly. However, the Android copy claim cites no record, and the proposed iPhone-copy test has no decision rule.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_608: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Allocation and metrics recompute correctly and the device breakdown is explained. However, the plan never checks that outcome records match the four-line, completed-port, seven-day definition. The 'Oct 2025' data date is not in the records.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_609: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Core question is answered: $65 to ad_140, with 12 confirmed outcomes and 9.82% failure, and ad_139 held. The rationale says other ads lack delivery evidence, but delivery_1298 shows ad_139 spend. The arithmetic checks out.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_610: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arithmetic checks out: $4,185.28 net value and 5.0% and 4.84% return rates. The rationale says ad_123 meets the placement requirement, but the creative note says the collection name is missing from the image. The availability-first question is answered as a later test.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t2:inspect_creative > t3:submit_plan

### case_611: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. The plan names the scope, the $125 allocation, and the device/OS breakdown, and its cost and failure figures recompute correctly. It does not address the one-review-per-eligible-developer crediting rule the question asks about.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_612: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 5 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Arithmetic and limits check out. The creative rationale cites 'unlocked phones' copy and a 'Terms & rest's apply' typo that the cited timestamps and references do not show, so that change lacks support.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t3:get_video_segments > t4:inspect_creative > t5:submit_plan

### case_613: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 6 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Figures check out: $4.48 = 783.37/175, $10.17 = 783.37/77, and 84/896 = 9.38%. The plan correctly limits the claim to the combined ad, names West Coast as ineligible, and proposes a one-variable follow-up with a rule using the primary metric and the 10% limit.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t6:submit_plan

### case_614: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Funding, the 144-claim count, and the metric arithmetic check out. WARN: 'highest CTA clicks' compares against no cited set, and the terms-date error (20/12/2025 vs 2026) appears in no cited record.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t3:inspect_creative > t3:get_video_segments > t4:submit_plan

### case_617: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. Allocates $125 to ad_92/scope_1066 and the per-order and return-rate figures recompute correctly. WARN: the cited $80 scope_1067 cap is not reconciled with the $62 ad-level cap used for ad_93. The claim that other ads lack evidence goes beyond the cited records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_618: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design WARN. Split $95/$65 sits within caps and the figures recompute correctly. The proposed test says it varies only workflow timing, but arm B replaces the skit with a screen demo and moves the end card, so the arms differ in more than timing.
- Reason: WARN: judge: test_design WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:inspect_creative > t4:submit_plan

### case_619: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The $80 commitment and the 12 outcomes, $8.91 cost, and 7.53% substitution check out. The rationale says other ads lack delivery evidence and eligible scope, but ad_81 has delivery_1300 spend and sits in scope_647.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_620: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recommends ad_64 over ad_63, with $70 in area A and $35 in area B. Cited outcome, spend, and rejection figures recompute correctly. Allocations plus the $35 unallocated sum to $140. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_621: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. Recalculated values match: ad_85 CPO $4.46 (98.05/22), failure 8/113 = 7.08%; ad_86 $7.54 and 8.22%. ad_85 has 22 confirmed outcomes, above the 11 minimum, so funding it is supported. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_622: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan answers the question: $130 to ad_97 at $5.21 per fulfilled order, and the arithmetic checks out. It cites ad_98's $65 cap (ad-limit_478) but does not reconcile it with scope_1071's $115 cap.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_624: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan answers the question: it names scope_1074, ad_117, $150, the 180 retained-order count, and the placement breakdown. The rationale says ad_118 is cheaper in Florida Android, but no cited record gives that figure. The 'February' date and 'no ad-specific limits' claims also lack support in the records.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_625: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. Correctly reserves ad_76 up to $128 and gives the exact 'E-Tech Electric' artwork cue. It never addresses the instruction to count one attended test drive per eligible business, so the outcome count is unexplained.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:inspect_creative > t3:inspect_creative > t4:submit_plan

### case_626: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 4 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design NA. Recomputed projections (26 and 34 orders), net values ($109.10 and $27.00), and substitution rates all check out. The rationale wrongly says neither ad is lower-cost per order, though ad_82 is cheaper ($4.61 vs $6.14). The plan also never mentions the once-per-customer credit rule.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_81 @ scope_649 although ad_82 scores better on net_value in that scope and had room; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:calc > t3:calc > t4:submit_plan

### case_627: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Numbers reconcile and the go-live timestamp is cited. However, the plan never states the once-per-developer credit rule. The completed test's 'presentation' variable is unspecified, so attributing the cost gap to the cut is weakly supported. The follow-up test is sound.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t2:inspect_creative > t2:inspect_creative > t3:submit_plan

### case_628: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. The $60/$90 split respects the in-force caps, and the $10 leftover is explained. Cost and substitution figures recompute correctly. The unapproved order test varies one element, holds the rest fixed, and does not change today's spend.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_629: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design NA. The plan gives $77 to ad_76 within its $77 cap and leaves $78 unusable before the 04-27 cutoff. Cost per outcome, no-show rates, and the cap figures match the cited records. No test is proposed.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_631: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Allocation ($80 ad_97, $50 ad_98) sums to $130 and matches the caps. Metrics recompute correctly. The rationale ties the Oct 19 $130 cap to ad_97, but the evidence doesn't name an ad. The test measures orders, not low-intent installs.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_632: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Amounts and places are addressed: $155 goes to scope_194, and scope_195 is excluded. The plan does not confirm the one-drive-per-business counting rule or the featured trim. Its 'reuse in further eligible placements' is not tied to a named eligible location, and the cited ad_76 '3.16' figure is absent from the metrics.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_634: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design NA. The plan commits the full $155 to ad_37 with figures that check out: $4.97 per outcome, 19 outcomes, 6.19% invalid. It does not state how the first completed supported-device, condition estimate is counted.
- Reason: WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan

### case_635: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design NA. The plan answers yes and allocates the full $130 to ad_139, with its metrics recomputing correctly. The rationale says other ads have no delivery evidence, which contradicts the ad_140 records (12 outcomes, $106.94 spend) it cites.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_638: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Arithmetic checks out. The plan funds ad_188 but never addresses the account production rule the request asks to check. Its confirmed $4.28 and 8.41% metrics come from the uncropped asset, not the signed crop it authorizes.
- Reason: WARN: judge: claims_supported WARN; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_ad_limits > t2:inspect_creative > t2:get_scope_performance > t3:submit_plan

### case_639: WARN

- Evidence PASS, Reasoning PASS, Decision WARN; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question WARN, claims_supported PASS, test_design PASS. The plan correctly blocks all spend and explains that the test isolated copy language only. It does not address the required one-purchase-per-campaign-code count verified by store receipt. Figures reconcile with cited reports.
- Reason: WARN: budget left unallocated while ad_188 @ scope_1455 (eligible, confirmed, within limit) was not funded; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:inspect_creative > t2:get_ad_limits > t2:get_scope_performance > t3:submit_plan

### case_640: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 3 turns, 1 verification round(s).
- Judge: answers_question PASS, claims_supported WARN, test_design PASS. Cost figures ($3.61 vs $7.21) and failure rates (9.09%) recompute correctly from the cited counts. The rationale's 'Oct 11' test date and 'no ad-specific limits exist' appear in no cited record, so those claims are unsupported.
- Reason: WARN: judge: claims_supported WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan

### case_641: WARN

- Evidence PASS, Reasoning WARN, Decision PASS; loop ACCEPT after 5 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Cost-per-outcome values ($3.23, $6.46) and failure rates (8.85%, 9.09%) match the cited spend, orders, and counts. The $120 goes to ad_190 within the scope cap, and translation is not credited alone. The proposed ad_216/ad_217 test varies only language and has a decision rule.
- Reason: WARN: comparisons[0] varies 2 elements; do not credit a single element from it
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t1:get_ab_tests > t2:get_scope_performance > t2:get_ad_limits > t3:submit_plan > t5:submit_plan

### case_642: WARN

- Evidence PASS, Reasoning WARN, Decision WARN; loop ACCEPT after 5 turns, 3 verification round(s).
- Judge: answers_question WARN, claims_supported WARN, test_design PASS. Worst case 2/100 = 2.00% is correct and the $140 allocation is well-formed. But 'tolerable additional misroutes: 2' is mislabeled, since the worst case already counts the two unresolved checkouts. The plan also doesn't address crediting the first completed test checkout.
- Reason: WARN: judge: claims_supported WARN; WARN: funded ad_191 @ scope_1462 has no confirmed secondary result meeting the limit; justify it or do not fund; WARN: judge: answers_question WARN
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan > t4:submit_plan > t5:submit_plan

### case_643: PASS

- Evidence PASS, Reasoning PASS, Decision PASS; loop ACCEPT after 4 turns, 2 verification round(s).
- Judge: answers_question PASS, claims_supported PASS, test_design PASS. Best/worst rates (1.00%, 3.00%), the one tolerable extra misroute, the no-fund decision, and the 2026-10-26 switch trigger are all correct and cited. Minor: English uses denominator 101, not the 100-checkout cohort; the plan does not explain this.
- Reason: all deterministic checks passed
- Steps: t1:get_brief > t1:list_case_scopes > t1:list_campaign_ads > t2:get_scope_performance > t2:get_ad_limits > t2:get_ab_tests > t3:submit_plan > t4:submit_plan

