# Token usage and cost report

Run `final` over 500 requests (the run that produced the submitted CSV, plus its evaluation). Provider: Anthropic (Claude API). Costs are estimates from list prices per million tokens in `agent/config.py`: input / output / cache write (5 min) / cache read.

| Model | Role | Calls | Input (uncached) | Cache write | Cache read | Output | Total tokens | Est. cost USD |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claude-sonnet-5-5 | agent loop + creative inspection (on demand, cached) | 1813 | 419197 | 2925946 | 19112456 | 1310603 | 23768202 | 23.17 |
| claude-haiku-5-5 | evaluator judge | 1000 | 2453594 | 0 | 0 | 1016967 | 3470561 | 0.75 |
| **All models** | | 2813 | 2872791 | 2925946 | 19112456 | 2327570 | 27238763 | 23.92 |

## Totals

- Total tokens (input incl. cache write/read + output): 27238763
- Average tokens per request: 54478
- Estimated total cost: $23.92
- Estimated cost per request: $0.0478
- Model calls per request: 5.63

## By phase

| Phase | Model | Calls | Input | Cache write | Cache read | Output | Est. cost USD |
| --- | --- | --- | --- | --- | --- | --- | --- |
| agent | claude-sonnet-5-5 | 1717 | 4542 | 2925946 | 19112456 | 1177973 | 21.01 |
| creative_inspection | claude-sonnet-5-5 | 96 | 414655 | 0 | 0 | 132630 | 2.16 |
| judge | claude-haiku-5-5 | 1000 | 2453594 | 0 | 0 | 1016967 | 0.75 |

## Creative-cache provenance

`inspect_creative` results are cached in `cache/creatives.json` and reused across runs, so vision calls made in earlier runs are not repeated here. Vision usage recorded in other runs:

- run `sample`: 15 claude-sonnet-5-5 calls, 43145 input + 18159 output tokens, $0.27
- run `sample_v2`: 5 claude-sonnet-5-5 calls, 10460 input + 4776 output tokens, $0.07
- run `smoke`: 1 claude-sonnet-5-5 calls, 6581 input + 1482 output tokens, $0.03

## Reproducibility notes

- Agent and creative-inspection calls (`claude-sonnet-5-5`) use adaptive thinking, which cannot be turned off, and these models do not accept sampling parameters. Reruns can therefore differ in wording and occasionally in a decision. The deterministic verifier keeps every written plan within eligibility, caps, budget and the secondary limit.
- Prompt caching: the tools and system prompt form a shared cached prefix; the growing turn history uses automatic caching.
- Server-side refusal fallback (`fallbacks: "default"`) was enabled for `claude-sonnet-5-5`. No call in this run was served by a different model.
- Totals cover every call recorded under this run id, including calls for cases that were later re-run and calls made before an interrupted attempt.
- Evaluator judge (`claude-haiku-5-5`): 1000 calls over 500 requests (2 evaluation passes), all counted above.
