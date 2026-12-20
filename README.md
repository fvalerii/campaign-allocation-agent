# Campaign Allocation Agent — "Are the Campaigns Working?"

![HackerRank Orchestrate](https://img.shields.io/badge/HackerRank_Orchestrate-Dec_2026-00EA64?style=flat-square&logo=hackerrank&logoColor=white)
![Bronze Medal](https://img.shields.io/badge/Bronze_Medal-542_%2F_4%2C448-CD7F32?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Claude Sonnet 5.5](https://img.shields.io/badge/Claude-Sonnet_5.5-D97757?style=flat-square&logo=anthropic&logoColor=white)
![Verified Cases](https://img.shields.io/badge/Verified_Cases-500_%2F_500-22C55E?style=flat-square)
![Calibration](https://img.shields.io/badge/Calibration_Sets-35_%2F_35-2563EB?style=flat-square)
![Unit Tests](https://img.shields.io/badge/Unit_Tests-68_Passing-22C55E?style=flat-square)
![API Cost](https://img.shields.io/badge/Total_API_Cost-%2423.92-64748B?style=flat-square)

---

<p align="center">
  <img src="./assets/hackerrank-orchestratte-dec26.png" alt="HackerRank Orchestrate Certificate" width="600"/>
</p>
*HackerRank Orchestrate Hackathon (December 2026) - Bronze Medal (Ranked 542 / 4.448)*

---

My solution to the **HackerRank Orchestrate December 2026** challenge *"Are the Campaigns Working?"*. The original challenge brief is in [`CHALLENGE.md`](CHALLENGE.md), the full contract is in [`problem_statement.md`](problem_statement.md), and the supplied synthetic dataset is in `dataset/`.

This is an LLM tool-use agent. For each marketing request it:
- retrieves the client's brief, case scopes, delivery and outcome reports, ad limits, completed A/B comparisons, video segment metrics and creatives, all filtered to the request's `as_of` cutoff;
- decides which ads to fund, where and how much;
- writes one row per request to `output.csv`.

A deterministic verifier checks every submitted plan and sends violations back to the agent until the plan is valid. An evaluator then grades every case and writes [`code/evaluation/evaluation.md`](code/evaluation/evaluation.md) and [`code/evaluation/usage_report.md`](code/evaluation/usage_report.md).

## Final Run Results

| Measure | Value |
| --- | --- |
| **Run state** | **500 / 500** cases accepted with zero verifier errors |
| **CSV validation** | `code/validate_output.py` reports **0 problems** |
| **Budget allocated** | **\$63,054** of \$70,136 total (**89.9%**): 351 fully allocated, 145 partial, 4 zero-allocation |
| **Evaluation** | **154 PASS, 346 WARN, 0 FAIL**; evidence passes on all 500; mean **1.07** verification rounds |
| **Sample calibration (35 non-example cases)** | Allocation sets **35 / 35**, amounts **34 / 35**, unallocated **35 / 35**, metric values **252 / 252** |
| **Offline unit tests** | **68 passing** (~0.2 s, zero model calls) |
| **Total API cost** | **\$23.92** (\$23.17 Sonnet + \$0.75 Haiku judge; **\$0.0478 / request**) |

*Zero-allocation cases (4):* each follows from a hard constraint in the request — a secondary-limit miss, an artwork rule, a negative projected net value, and an address mismatch in a locked creative.

*Remaining gaps against worked plans:* fewer cited reports (66% of worked-plan citations present), `$0`-cap eligible scopes occasionally omitted from `decision_metrics`, extra creative suggestions, and rationales roughly 3x longer.

*How the final run was produced:* the first attempt paused at 397 cases due to API credits and resumed for the remaining 103; 11 cases were re-run after two loop fixes (refusal retry, acceptance after acknowledged warnings); `case_452` was re-run once more after the evidence coverage warning was added. Earlier traces are retained locally under `code/runs/final/superseded/` and as `.failed.json` files (git-ignored).

## Models & Settings

| Role | Model | Setting |
| --- | --- | --- |
| Agent loop | `claude-sonnet-5-5` | adaptive thinking, effort `medium`, 6 parallel workers |
| Creative inspection (on demand, cached) | `claude-sonnet-5-5` | adaptive thinking, effort `medium` |
| Evaluator judge | `claude-haiku-5-5` | effort `low` |

- **Overrides:** every value can be overridden via environment variables (`code/.env.example`, `code/agent/config.py`).
- **Calibration history:** initially calibrated with `claude-opus-5-5` at effort `high` (matched **34 / 35** non-example sample allocation sets). Switched to `claude-sonnet-5-5` at `medium` to keep the 500-case run near \$25; Sonnet matched **25 / 25** allocation sets on the re-run sample cases.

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

`code/validate_output.py` exits `0` when `output.csv`:
- is UTF-8 with LF line endings;
- has the exact header, one row per request, and unique case IDs matching the request file;
- has compact, single-line JSON arrays of objects in JSON cells;
- has a numeric unallocated amount and non-empty rationale on every row;
- satisfies `unallocated = budget - allocations`, with allocations within budget.

`code/evaluation/main.py` options:
- `--no-judge` — skips the Haiku judge (zero API calls).
- `--compare dataset/sample_output.csv` — adds a calibration section against worked sample plans (use with the sample request file).
- `--usage-only` — rebuilds only `code/evaluation/usage_report.md` from `code/runs/<run-id>/usage.jsonl` (zero API calls, leaves `evaluation.md` untouched).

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
68 standard-library `unittest` tests in `code/tests/` run in **~0.2 s** with **zero model calls** (the API client raises if invoked; loop tests replay scripted model turns). Tests read `dataset/` (or `TEST_DATA_DIR`) read-only and skip if absent.

| File | Covers |
| --- | --- |
| `test_data_filters.py` | Delivery, report, ad-limit and A/B visibility at the cutoff; the latest snapshot wins; pending values are null; in-force and future ad limits |
| `test_tools.py` | `get_video_segments` refuses other campaigns' deliveries, deliveries after the cutoff and late segments; tools refuse scopes, briefs and creatives outside the case or campaign; `perf_scopes` tracking |
| `test_verifier.py` | All 37 worked sample plans pass. Each constraint is broken once and must produce its error (budget identity, caps, eligibility, peer and other-campaign ads, decision-metric fields, comparisons, evidence ids and cutoff) |
| `test_writer.py` | `plan_for_output` fallback for every non-clean ending; compact single-line rows; header and LF |
| `test_loop_coverage.py` | Coverage warning is raised, delivered and cleared; no warning when every eligible scope was examined; acceptance once warnings are acknowledged; errors returned as error results; refusal retry |
| `test_evaluator.py` | Quote pairing, timestamps inside quotes ignored, quotes found in any ad of the campaign, invented quotes still flagged; usage-report notes name the models actually called, with fallback and judge-pass counts |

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

## Repository Layout

```text
README.md                            this file
CHALLENGE.md                         original challenge brief
problem_statement.md                 full task contract
SUBMISSION.md, AGENTS.md             submission and agent rules
dataset/                             supplied synthetic inputs
code/
  main.py                            entry point (writes output.csv)
  validate_output.py                 output-contract checker
  requirements.txt, .env.example     dependencies and runtime env template
  agent/                             loop, tools, data cutoffs, calc, verifier, creatives, writer, telemetry, system prompt
  evaluation/                        evaluator (main.py), evaluation.md, usage_report.md
  cache/creatives.json               cached creative descriptions
  tests/                             68 offline unittest tests
```

Not committed (git-ignored): `.env`, `output.csv`, `log.txt`, submission archives, and `code/runs/` (scored-run traces were submitted inside `code.zip` under `runs/final/`).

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
