"""Thin wrapper around the Anthropic Messages API with telemetry."""
import threading
import time

import anthropic

from . import config, telemetry

_client = None
_client_lock = threading.Lock()


def client():
    global _client
    with _client_lock:
        if _client is None:
            # Credentials come from the environment (ANTHROPIC_API_KEY); never hardcoded.
            _client = anthropic.Anthropic(max_retries=6, timeout=600.0)
        return _client


def create(phase, model, case_id=None, use_fallbacks=None, **params):
    """Call messages.create (beta surface so server-side fallbacks can be used)."""
    if use_fallbacks is None:
        use_fallbacks = config.USE_FALLBACKS and not model.startswith("claude-haiku")
    kwargs = dict(params)
    kwargs["model"] = model
    betas = list(kwargs.pop("betas", []) or [])
    if use_fallbacks:
        betas.append(config.FALLBACK_BETA)
        kwargs["fallbacks"] = "default"
    t0 = time.time()
    if betas:
        resp = client().beta.messages.create(betas=betas, **kwargs)
    else:
        resp = client().beta.messages.create(**kwargs)
    telemetry.record(phase, model, resp, case_id=case_id, duration_s=time.time() - t0)
    return resp


def text_of(resp):
    return "".join(getattr(b, "text", "") for b in resp.content if getattr(b, "type", "") == "text")
