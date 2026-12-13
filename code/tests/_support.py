"""Shared fixtures for the offline test suite.

- Puts code/ on sys.path so `agent` and `evaluation` import as in production.
- Replaces the Anthropic client with an object that raises on use, so no test can
  reach the API (tests that drive the agent loop patch llm.create with a script).
- Loads the kickoff dataset read-only once. Set TEST_DATA_DIR to point elsewhere;
  tests are skipped when the dataset is not present (e.g. inside code.zip alone).
"""
import copy
import csv
import importlib.util
import json
import os
import sys
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent.parent
if str(CODE_DIR) not in sys.path:
    sys.path.insert(0, str(CODE_DIR))

from agent import config, llm, telemetry  # noqa: E402
from agent.data import DataStore, load_requests, normalize_request  # noqa: E402


class _NoNetwork:
    def __getattr__(self, name):
        raise RuntimeError("offline test suite: model API access is disabled")


llm._client = _NoNetwork()          # llm.client() returns this instead of building a real client
telemetry._PATH = None               # never append usage records during tests

DATA_DIR = Path(os.environ.get("TEST_DATA_DIR") or config.DEFAULT_DATA_DIR)
HAVE_DATA = (DATA_DIR / "case_scopes.sqlite").exists() and (DATA_DIR / "marketing_requests.csv").exists()
SKIP_REASON = "kickoff dataset not found at %s (set TEST_DATA_DIR)" % DATA_DIR

_STORE = None


def store():
    global _STORE
    if _STORE is None:
        _STORE = DataStore(DATA_DIR)
    return _STORE


def requests(name="marketing_requests.csv"):
    return {r["case_id"]: normalize_request(r) for r in load_requests(DATA_DIR / name)}


def gold_plans():
    """Worked sample plans from sample_output.csv, as submit_plan dicts keyed by case_id."""
    out = {}
    with open(DATA_DIR / "sample_output.csv", encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            out[r["case_id"]] = {
                "allocations": json.loads(r["allocations_json"]),
                "unallocated_budget_usd": json.loads(r["unallocated_budget_usd"]),
                "decision_metrics": json.loads(r["decision_metrics_json"]),
                "creative_recommendations": json.loads(r["creative_recommendations_json"]),
                "comparisons": json.loads(r["comparisons_json"]),
                "evidence_refs": json.loads(r["evidence_refs_json"]),
                "rationale": r["rationale"],
            }
    return out


def synthetic_request(case_id, campaign_id, as_of, **extra):
    req = {"case_id": case_id, "campaign_id": campaign_id, "as_of": as_of, "budget_usd": 100,
           "objective": "cost_per_outcome", "success_event": None, "secondary_metric": None,
           "secondary_operator": "<=", "secondary_limit_pct": 10, "outcome_value_usd": None,
           "incentive_cost_usd": None, "decision_deadline": None, "question": "test"}
    req.update(extra)
    return req


def day_before(date_str):
    from agent import calc
    return calc.add_days(date_str, -1)


def clone(x):
    return copy.deepcopy(x)


def load_evaluator():
    """Import code/evaluation/main.py under a distinct module name (code/main.py is also 'main')."""
    name = "evaluation_main_under_test"
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, CODE_DIR / "evaluation" / "main.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod
