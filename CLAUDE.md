@AGENTS.md

# Working notes for this checkout

- Challenge: "Are the Campaigns Working?" (HackerRank Orchestrate, December 2026).
  Submission closes 2026-12-13T12:30:00Z; AI interview closes 2026-12-13T13:30:00Z.
- Append one entry per user turn to `log.txt` (format in AGENTS.md). Never rewrite earlier entries.
- Output header (authoritative, from `dataset/output.csv`):
  `case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale`
- `output.csv` at the repo root is produced only by running the solution. Never hand-edit or post-process it; fix the code and rerun.
- `as_of` is the evidence cutoff. All cutoff filtering lives in `code/agent/data.py`.
- Decisions (what to fund, where, how much, what to test) are made by the LLM agent loop. `calc.py` and `verifier.py` hold atomic formulas and constraint checks only, never allocation heuristics.
- Models: agent `claude-sonnet-5-5` (effort `medium`; switched from `claude-opus-5-5` high to keep the 500-case run under $25), creative vision `claude-sonnet-5-5`, evaluator judge `claude-haiku-5-5`. Auth: `ANTHROPIC_API_KEY` from the environment (or the untracked `.env`) only.
- Python sources stay pure ASCII.

## Commands

```bash
python3 -m venv .venv && .venv/bin/pip install -r code/requirements.txt
# sample calibration
.venv/bin/python code/main.py --requests dataset/sample_marketing_requests.csv --out code/runs/sample_output.csv --run-id sample
.venv/bin/python code/evaluation/main.py --run-id sample --output code/runs/sample_output.csv --requests dataset/sample_marketing_requests.csv --compare dataset/sample_output.csv
# full scored run
.venv/bin/python code/main.py --requests dataset/marketing_requests.csv --out output.csv --run-id final
.venv/bin/python code/evaluation/main.py --run-id final --output output.csv --requests dataset/marketing_requests.csv
```

## Packaging (only when asked)

`submission-stage/` holds the contents of `code/` (so `evaluation/evaluation.md` sits at the zip root). Build with `cd submission-stage && zip -r ../code.zip .`. Exclude the dataset, venvs and caches.
The solution README now lives at the repository root (`README.md`, commands relative to the root; the challenge's original README is `CHALLENGE.md`). `code/` has no README of its own, so a new `code.zip` needs a README added to `submission-stage/`, with commands relative to the zip layout (`main.py --data-dir ../dataset ...`).
