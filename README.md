# Campaign allocation agent ("Are the Campaigns Working?")


![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg?style=flat-square&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic%20Framework-FF6F61?style=flat-square)
![Claude / Gemini Vision](https://img.shields.io/badge/Claude%20%7C%20Gemini-Multimodal%20Vision-8A2BE2?style=flat-square)
![Pydantic](https://img.shields.io/badge/Pydantic-Data%20Validation-e92063?style=flat-square)
![HackerRank](https://img.shields.io/badge/HackerRank-Bronze%20Medal-CD7F32?style=flat-square&logo=hackerrank&logoColor=white)

My solution to the HackerRank Orchestrate December 2026 challenge "Are the Campaigns Working?". The original challenge brief is in [`CHALLENGE.md`](CHALLENGE.md) and the full contract in [`problem_statement.md`](problem_statement.md). The supplied synthetic dataset is in `dataset/`.

---

<p align="center">
  <img src="./assets/hackerrank_certificate.png" alt="HackerRank Orchestrate Certificate" width="600"/>
</p>
*HackerRank Orchestrate Hackathon (December 2026) - Bronze Medal (Ranked 542 / 4.448)*

---

This is an LLM tool-use agent. For each marketing request it:
- retrieves the client's brief, case scopes, delivery and outcome reports, ad limits, completed A/B comparisons, video segment metrics and creatives, all filtered to the request's `as_of` cutoff;
- decides which ads to fund, where and how much;
- writes one row per request to `output.csv`.

A deterministic verifier checks every submitted plan and sends violations back to the agent until the plan is valid. An evaluator then grades every case and writes [`code/evaluation/evaluation.md`](code/evaluation/evaluation.md) and [`code/evaluation/usage_report.md`](code/evaluation/usage_report.md).

## Repository layout

| Path | Contents |
| --- | --- |
| `code/main.py` | Entry point: runs the agent over a request file and writes `output.csv` |
| `code/agent/` | Agent loop, tools, cutoff filtering, formulas, verifier, creative inspection, CSV writer, telemetry, system prompt |
| `code/evaluation/` | Evaluator (`main.py`) and the final-run reports `evaluation.md` and `usage_report.md` |
| `code/tests/` | Offline unit tests |
| `code/validate_output.py` | Output-contract checker |
| `code/cache/creatives.json` | Cached creative descriptions, so re-runs make no vision calls |
| `code/requirements.txt`, `code/.env.example` | Dependencies and runtime configuration template |
| `dataset/` | Supplied challenge inputs (synthetic) |
| `CHALLENGE.md`, `problem_statement.md`, `SUBMISSION.md`, `AGENTS.md` | Challenge brief, contract and submission rules |

Not committed (git-ignored): `.env`, `output.csv`, `log.txt`, the submission archives and `code/runs/`, which holds the per-case agent traces. The traces for the scored run were submitted inside `code.zip` under `runs/final/`.

## Setup

Python 3.10+.

```bash
python3 -m venv .venv
.venv/bin/pip install -r code/requirements.txt
cp code/.env.example .env           # then set ANTHROPIC_API_KEY in it, or export ANTHROPIC_API_KEY instead
```

- `code/.env.example` lists every variable the code reads.
- Only `ANTHROPIC_API_KEY` is required. The model, effort and limit overrides are commented out with their defaults. Leave them commented out: an empty value would replace the default with an empty string.
- Variables exported in the shell take precedence over `.env`.
- `.env` is loaded from the repository root, `code/` or the current directory.
- Never commit or package a filled-in `.env`.
- `imageio-ffmpeg` ships its own ffmpeg binary (used to sample video frames), so no system ffmpeg is needed.

## Reproduce output.csv

Run every command below from the repository root. The agent reads `dataset/` by default; pass `--data-dir` to use another copy of the kickoff inputs.

```bash
.venv/bin/python code/main.py --requests dataset/marketing_requests.csv --out output.csv --run-id final
```

Then validate the CSV and build the reports:

```bash
.venv/bin/python code/validate_output.py output.csv --requests dataset/marketing_requests.csv
.venv/bin/python code/evaluation/main.py --run-id final --output output.csv --requests dataset/marketing_requests.csv
```

`code/validate_output.py` checks that `output.csv`:
- is UTF-8 with LF line endings;
- has the exact header, one record per request and unique case ids that match the request file;
- has JSON cells that are compact, single-line arrays of objects;
- has a numeric unallocated amount and a non-empty rationale on every row;
- satisfies `unallocated = budget - allocations`, with allocations within budget.

It exits 0 when the file is clean.

`code/evaluation/main.py` options:
- `--no-judge` skips the Haiku judge and makes no API calls.
- `--compare dataset/sample_output.csv` adds a calibration section against the worked sample plans. Use it with the sample request file.
- `--usage-only` rebuilds only `code/evaluation/usage_report.md` from `code/runs/<run-id>/usage.jsonl`. It skips the evaluation, leaves `evaluation.md` untouched and makes no API calls.

### Checkpoints, resume and partial runs

- **Checkpoints:** each finished case is saved to `code/runs/<run-id>/cases/<case_id>.json`, the full agent trace (messages, tool calls, verifier rounds, final plan). An interrupted run resumes where it stopped.
- **API failures:** an API or network failure before a plan is accepted is saved as `<case_id>.failed.json` and re-run on the next invocation. Such cases are not checkpointed.
- **When the CSV is written:** `output.csv` is written only when every request has a result. Running `code/main.py` again once all cases are checkpointed rebuilds the full CSV from the checkpoints, with no API calls.
- **Partial runs:** runs with `--cases` or `--limit` write `code/runs/<run-id>/subset_output.csv`, never the root `output.csv`.
- **Superseded traces:** when a single case is re-run after a fix, its earlier traces are kept in `code/runs/<run-id>/superseded/`.

## Offline tests

```bash
.venv/bin/python -m unittest discover -s code/tests -t code -v
```

There are 68 standard-library `unittest` tests in `code/tests/`.
- **No model calls:** the API client is replaced with an object that raises if used, and the agent-loop tests feed the loop a scripted sequence of model turns.
- **Data:** they read the kickoff dataset read-only from `dataset/`, or from `TEST_DATA_DIR`, and skip when it is absent.
- **Runtime:** about 0.2 s.

| File | Covers |
| --- | --- |
| `test_data_filters.py` | Delivery, report, ad-limit and A/B visibility at the cutoff; the latest snapshot wins; pending values are null; in-force and future ad limits |
| `test_tools.py` | `get_video_segments` refuses other campaigns' deliveries, deliveries after the cutoff and late segments; tools refuse scopes, briefs and creatives outside the case or campaign; `perf_scopes` tracking |
| `test_verifier.py` | All 37 worked sample plans pass. Each constraint is broken once and must produce its error (budget identity, caps, eligibility, peer and other-campaign ads, decision-metric fields, comparisons, evidence ids and cutoff) |
| `test_writer.py` | `plan_for_output` fallback for every non-clean ending; compact single-line rows; header and LF |
| `test_loop_coverage.py` | Coverage warning is raised, delivered and cleared; no warning when every eligible scope was examined; acceptance once warnings are acknowledged; errors returned as error results; refusal retry |
| `test_evaluator.py` | Quote pairing, timestamps inside quotes ignored, quotes found in any ad of the campaign, invented quotes still flagged; usage-report notes name the models actually called, with fallback and judge-pass counts |

## Models and settings

| Role | Model | Setting |
| --- | --- | --- |
| Agent loop | `claude-sonnet-5-5` | adaptive thinking, effort `medium`, 6 parallel workers |
| Creative inspection (on demand, cached) | `claude-sonnet-5-5` | adaptive thinking, effort `medium` |
| Evaluator judge | `claude-haiku-5-5` | effort `low` |

- **Overrides:** every value can be overridden through the environment (see `code/.env.example` and `code/agent/config.py`).
- **Calibration history:** the agent was first calibrated with `claude-opus-5-5` at effort `high`, which matched 34/35 non-example sample allocation sets. It was then switched to Sonnet 5.5 at medium to keep the 500-case run near $25. On the re-run sample cases, Sonnet matched 25/25 allocation sets.

## How it works

- **`code/agent/data.py`:** read-only, in-memory access to the SQLite files and briefs. **All cutoff logic lives here.**
  - Deliveries are visible when `delivery_date <= as_of`.
  - Outcome and secondary reports are visible when `reported_on <= as_of`; the latest snapshot per (delivery, event or metric) is used. The dataset has no same-date ties; if there were one, the lowest report id would be kept.
  - A NULL count with `settles_on` is `pending`, and its value stays null rather than 0. A zero denominator is `unavailable`.
  - Ad limits are visible once reported, and the one in force at the cutoff is flagged. A limit whose `effective_on` is after the cutoff is marked `effective_after_cutoff`.
  - An A/B comparison is visible only when every one of its rows was reported by the cutoff. Video segments are visible once reported.
- **`code/agent/tools.py`:** the agent's tools: `get_brief`, `list_case_scopes`, `list_campaign_ads`, `get_scope_performance`, `get_ad_limits`, `get_ab_tests`, `get_video_segments`, `get_peer_benchmarks`, `inspect_creative`, `calc` and `submit_plan`.
  - They retrieve evidence and do atomic arithmetic; none ranks or allocates.
  - Each tool is bound to one request:
    - scope tools accept only the case's own scopes;
    - `get_brief`, `list_campaign_ads`, `get_peer_benchmarks` and `inspect_creative` accept only the request's campaign;
    - `get_video_segments` accepts only visible deliveries of the request's campaign.
  - The toolbox records every record id returned to the agent, for the evaluator's citation check, and the scopes whose performance was requested.
- **`code/agent/calc.py`:** atomic formulas: cost per outcome, rates, per-100, net value, pooling, limit checks, tolerable counts, test cost and date math. A missing input or zero denominator returns null.
- **`code/agent/creatives.py`:** `inspect_creative` runs one vision call per ad and caches the structured description in `code/cache/creatives.json`.
  - **Input:** the image, or video frames with their timestamps, together with the ad copy.
  - **Frame sampling:** 2 fps for clips up to 16 s and 1 fps for longer ones, plus every segment boundary and 4 fps inside an optional focus window, at most 48 frames.
  - **Description:** timeline, on-screen text, people/objects/background, product and CTA timing, copy language, market cues and possible issues.
  - **Cache key:** the ad, a hash of the media file and the focus, so a changed file is re-inspected.
  - **Concurrency:** per-ad locks and atomic file replacement make the cache safe with parallel workers.
  - Audio is not analyzed.
- **`code/agent/loop.py`:** a manual Messages-API tool loop with an append-only history (thinking blocks are passed back unchanged) and a per-case state machine:
  - **States:** RETRIEVE, ANALYZE, DRAFT (`submit_plan`), VERIFY, then REVISE, ACCEPT, or EXHAUSTED when the turn or verification limit runs out (30 turns; 4 verification rounds that still have errors).
  - **Errors** come back as an error tool result, and the agent must resubmit.
  - **New warnings** are shown once with "NOT accepted yet". After that, a resubmission, or ending the turn without one, accepts the plan.
  - **Refusals:** a turn the API refuses is retried up to `AGENT_REFUSAL_RETRIES` times (default 2) and is not kept in the history. Server-side refusal fallback (`fallbacks: "default"`) is also enabled for Sonnet calls.
  - **Prompt caching:** the tools and system prompt form a cached prefix; the growing turn history uses automatic prompt caching.
  - **Evidence coverage warning:** in VERIFY the loop adds a warning for every eligible case scope whose performance the agent never requested with `get_scope_performance`. The agent must then retrieve those scopes and record them in `decision_metrics` before ruling them in or out. The check only makes the agent look; it never says what to fund. It was added after the full run, for case_452, where the agent skipped an eligible scope. That was the only case in the final run where it would have fired, so the other 499 traces still match the current code.
- **`code/agent/verifier.py`:** atomic constraint and consistency checks.
  - **Errors (block acceptance):**
    - JSON shape;
    - the scope belongs to the case and is eligible;
    - the ad is a campaign ad of the request's campaign;
    - scope caps, in-force ad limits, and no spend where `remaining_capacity` is 0;
    - `unallocated_budget_usd = budget - rollout allocations` (test costs never enter it);
    - statuses and nulls; `meets_limit` matches the value, operator and limit;
    - funded placements have a decision-metrics entry and meet the secondary limit;
    - "confirmed" is claimed only when the evidence at the cutoff is confirmed;
    - analyzed comparisons use real, visible ids and their recorded arms;
    - proposed tests have `comparison_id: null` and a decision rule;
    - `available_for_test_usd` and `fits_budget` arithmetic;
    - every cited `source_id` exists, belongs to the case or campaign, and was reported by the cutoff.
  - **Warnings (shown once):**
    - metrics that differ from the values recomputed from the visible records;
    - funded placements without confirmed outcomes or a confirmed secondary result;
    - spend beyond remaining capacity;
    - comparisons that vary several elements;
    - missing citations.
- **`code/agent/writer.py`:** builds the CSV rows.
  - `plan_for_output` writes the agent's plan only if the case ended ACCEPT with no verifier errors. Any other ending gets an empty allocation with the full budget unallocated and a rationale naming the end state; the rejected plan stays only in the trace.
  - Rows use the exact header, compact single-line JSON, a one-line rationale, UTF-8 and LF line endings.
- **`code/agent/prompts/system.md`:** domain rules and the output contract, with two worked examples taken from `dataset/sample_output.csv` (case_01 and case_636; these are excluded from calibration rates).
- **`code/agent/telemetry.py`, `code/agent/llm.py`:** every model call goes through `llm.create`, which records phase, model, tokens and estimated cost to `code/runs/<run-id>/usage.jsonl` under a lock, so it is safe with parallel workers.

### How comparison results are used

`get_ab_tests` returns each completed comparison visible at the cutoff. Each comes with its design text (assignment, changed element, held-fixed list) and, for each arm, its deliveries and pooled primary and secondary numbers. An arm counts as confirmed only if all its deliveries are confirmed.

- **Reporting:** the agent reports both arms, what varied and what was held fixed, and whether each arm met the limit.
- **Crediting an element:** it credits a single creative element only when the test isolates it. When several elements changed, it compares the full ads and can propose a follow-up test that isolates the element.
- **Proposed tests:** they state the arms, the one varied element, what is held fixed, and a decision rule on the primary metric and the secondary limit. When the request prices a test, they add cost, the budget available after rollout and budget fit. When the request gives a date for using the result, they add deadline fit.
- Today's allocation is always based on evidence available at the cutoff.

### How the evaluator reviews decisions

`code/evaluation/main.py` re-runs the verifier independently on each output row and reads the agent trace:
- **Evidence:**
  - Were the brief, the case scopes, performance for every eligible scope, ad limits and, when present, A/B tests retrieved?
  - Does every cited record exist, belong to the case, fall within the cutoff and come back from a tool?
- **Reasoning:**
  - Do metrics recompute from the records?
  - Are comparisons valid, and is a single element credited only from an isolated test?
  - Are test cost and budget fields present when the request prices a test?
  - Do creative timestamps fall inside the clip? Quoted on-screen text, such as a clock time, is not read as a timestamp.
  - Does quoted copy exist in the copy, CTA or inspected media of any ad in the campaign? Quotes are paired in order, so text between two separate quotations is never treated as a quotation.
- **Decision:** eligibility, caps, budget identity and the secondary limit for funded placements. There is also an evaluator-only objective-fit check: is a better eligible, confirmed, within-limit option left unfunded while budget remains?
- **Judge:** an optional Haiku judge grades whether the plan answers the specific question and whether its claims and test design hold up.

Each case gets PASS / WARN / FAIL per axis and overall, with a reason and the tool-call steps.

**Known limits of the evaluator:**
- **Objective-fit check:** it ranks options on the numbers only. It cannot apply a request's own projection formula, read artwork or wording rules in limit reasons, or see what a creative shows. For example, three of the four zero-allocation cases (case_470, case_513, case_639) carry an "unfunded better option" warning, but each zero allocation follows from a hard requirement in the request.
- **Judge:** most WARN verdicts come from the Haiku judge, which proved noisy during calibration.

## Final run results

- **Run state:** 500/500 cases accepted with no verifier errors.
- **Validation:** `code/validate_output.py` reports 0 problems.
- **Spend:** $63,054 of the $70,136 total budget is allocated (89.9%).
  - 351 cases are fully allocated and 145 partly, mostly where scope and ad caps sum to less than the budget.
  - 4 cases allocate nothing: a secondary-limit miss, an artwork rule, a negative projected net value, and an address mismatch in a locked creative.
- **Evaluation:** 154 PASS, 346 WARN, 0 FAIL. Evidence passes on all 500; mean 1.07 verification rounds.
- **Sample calibration (35 non-example cases):** allocation sets 35/35, amounts 34/35, unallocated 35/35, metric values on every listed pair 252/252.
- **Remaining gaps against the worked plans:**
  - fewer cited reports than the worked plans (66% of their citations are present);
  - `$0`-cap eligible scopes sometimes left out of `decision_metrics`;
  - extra creative suggestions;
  - rationales about 3x longer.
- **How the final run was produced:**
  - The first attempt stopped at 397 cases when API credits ran out; the remaining 103 were resumed.
  - 11 cases were then re-run after two loop fixes (refusal retry, acceptance after acknowledged warnings).
  - case_452 was re-run once more after the coverage warning was added.
  - All earlier traces are kept locally under `code/runs/final/superseded/` and as `.failed.json` files (not committed).

## Cost and nondeterminism

[`code/evaluation/usage_report.md`](code/evaluation/usage_report.md) lists calls, tokens and estimated cost per model and phase for the run that produced the submitted CSV:

| | |
| --- | --- |
| Total estimated cost | $23.92 |
| Sonnet (agent and creative inspection) | $23.17 |
| Haiku (judge) | $0.75 |
| Per request | $0.0478 |
| Tokens per request | about 54,500 |

The totals include the re-run cases, the calls made before the credit outage, and two judge passes over the final run.

- **Nondeterminism:** adaptive thinking cannot be turned off, and these models do not accept sampling parameters. Re-runs can therefore differ in wording and occasionally in a decision. The verifier keeps every written plan within eligibility, caps, budget and the secondary limit.
- **Vision calls:** creative descriptions are cached, so a re-run repeats no vision calls.
