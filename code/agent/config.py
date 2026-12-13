"""Runtime configuration. Every value can be overridden with an environment variable."""
import os
from pathlib import Path

CODE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DATA_DIR = (CODE_DIR.parent / "dataset").resolve()
CACHE_DIR = CODE_DIR / "cache"
RUNS_DIR = CODE_DIR / "runs"
PROMPTS_DIR = Path(__file__).resolve().parent / "prompts"

# Models (decided with the participant): agent loop, creative vision, evaluator judge.
# Agent switched from claude-opus-5-5 (effort high) to claude-sonnet-5-5 (effort medium) to keep
# the 500-case run under the participant's $25 budget.
AGENT_MODEL = os.environ.get("AGENT_MODEL", "claude-sonnet-5-5")
VISION_MODEL = os.environ.get("VISION_MODEL", "claude-sonnet-5-5")
JUDGE_MODEL = os.environ.get("JUDGE_MODEL", "claude-haiku-5-5")

AGENT_EFFORT = os.environ.get("AGENT_EFFORT", "medium")
VISION_EFFORT = os.environ.get("VISION_EFFORT", "medium")
JUDGE_EFFORT = os.environ.get("JUDGE_EFFORT", "low")

AGENT_MAX_TOKENS = int(os.environ.get("AGENT_MAX_TOKENS", "16000"))
VISION_MAX_TOKENS = int(os.environ.get("VISION_MAX_TOKENS", "8000"))
JUDGE_MAX_TOKENS = int(os.environ.get("JUDGE_MAX_TOKENS", "4000"))

MAX_TURNS = int(os.environ.get("AGENT_MAX_TURNS", "30"))
MAX_VERIFY_ROUNDS = int(os.environ.get("AGENT_MAX_VERIFY_ROUNDS", "4"))
MAX_NUDGES = int(os.environ.get("AGENT_MAX_NUDGES", "2"))
REFUSAL_RETRIES = int(os.environ.get("AGENT_REFUSAL_RETRIES", "2"))

# Server-side refusal fallback (Claude API only; Haiku has none).
USE_FALLBACKS = os.environ.get("USE_FALLBACKS", "1") == "1"
FALLBACK_BETA = "server-side-fallback-2026-07-01"

# Video frame sampling for creative inspection.
VIDEO_FPS_SHORT = 2.0      # clips up to 16 s
VIDEO_FPS_LONG = 1.0       # longer clips
VIDEO_MAX_FRAMES = 48
FRAME_MAX_SIDE = 480

# USD per million tokens (Anthropic first-party list prices, cached 2026-11).
PRICES = {
    "claude-opus-5-5": {"input": 4.00, "output": 20.00, "cache_read": 0.20, "cache_write_5m": 5.00},
    "claude-sonnet-5-5": {"input": 2.00, "output": 10.00, "cache_read": 0.10, "cache_write_5m": 2.50},
    "claude-haiku-5-5": {"input": 0.10, "output": 0.50, "cache_read": 0.01, "cache_write_5m": 0.125},
}

OUTPUT_HEADER = [
    "case_id",
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
    "rationale",
]
