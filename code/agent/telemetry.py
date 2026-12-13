"""Thread-safe token/cost telemetry. One JSON line per model call."""
import json
import threading
import time
from pathlib import Path

from .config import PRICES

_LOCK = threading.Lock()
_PATH = None


def set_path(path):
    global _PATH
    _PATH = Path(path)
    _PATH.parent.mkdir(parents=True, exist_ok=True)


def _usage_dict(usage):
    if usage is None:
        return {}
    get = (lambda k: getattr(usage, k, None)) if not isinstance(usage, dict) else usage.get
    return {
        "input_tokens": get("input_tokens") or 0,
        "output_tokens": get("output_tokens") or 0,
        "cache_creation_input_tokens": get("cache_creation_input_tokens") or 0,
        "cache_read_input_tokens": get("cache_read_input_tokens") or 0,
    }


def cost_usd(model, u):
    p = PRICES.get(model)
    if not p:
        return 0.0
    return (u.get("input_tokens", 0) * p["input"]
            + u.get("output_tokens", 0) * p["output"]
            + u.get("cache_read_input_tokens", 0) * p["cache_read"]
            + u.get("cache_creation_input_tokens", 0) * p["cache_write_5m"]) / 1e6


def record(phase, model_requested, response, case_id=None, extra=None, duration_s=None):
    """Append one usage record. Safe to call from many threads."""
    u = _usage_dict(getattr(response, "usage", None))
    model_served = getattr(response, "model", None) or model_requested
    rec = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "phase": phase,
        "case_id": case_id,
        "model_requested": model_requested,
        "model": model_served,
        "stop_reason": getattr(response, "stop_reason", None),
        "duration_s": round(duration_s, 2) if duration_s is not None else None,
    }
    rec.update(u)
    rec["est_cost_usd"] = round(cost_usd(model_served if model_served in PRICES else model_requested, u), 6)
    if extra:
        rec.update(extra)
    if _PATH is None:
        return rec
    line = json.dumps(rec, sort_keys=True, ensure_ascii=True)
    with _LOCK:
        with open(_PATH, "a", encoding="utf-8") as fh:
            fh.write(line + "\n")
    return rec


def load(path):
    out = []
    p = Path(path)
    if not p.exists():
        return out
    with open(p, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out
