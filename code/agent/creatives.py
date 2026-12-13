"""On-demand multimodal creative inspection, cached in code/cache/creatives.json.

The agent calls the inspect_creative tool; on a cache miss this module sends the
ad's image (or sampled video frames with timestamps) plus its copy to the vision
model once and stores the structured description. Per-ad locks stop two workers
from inspecting the same ad at once; the cache file is written atomically.
"""
import base64
import hashlib
import io
import json
import os
import re
import subprocess
import tempfile
import threading
from pathlib import Path

from PIL import Image

from . import config, llm

CACHE_PATH = config.CACHE_DIR / "creatives.json"

_file_lock = threading.Lock()
_ad_locks = {}
_ad_locks_guard = threading.Lock()
_cache = None


def _ad_lock(ad_id):
    with _ad_locks_guard:
        if ad_id not in _ad_locks:
            _ad_locks[ad_id] = threading.Lock()
        return _ad_locks[ad_id]


def _load_cache():
    global _cache
    with _file_lock:
        if _cache is None:
            if CACHE_PATH.exists():
                with open(CACHE_PATH, encoding="utf-8") as fh:
                    _cache = json.load(fh)
            else:
                _cache = {"version": 1, "entries": {}}
        return _cache


def _store(key, value):
    with _file_lock:
        _cache["entries"][key] = value
        CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=str(CACHE_PATH.parent), prefix=".creatives.", suffix=".tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(_cache, fh, indent=1, sort_keys=True, ensure_ascii=True)
            fh.write("\n")
        os.replace(tmp, CACHE_PATH)


def _file_hash(path):
    h = hashlib.sha1()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()[:12]


def _ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def video_duration_s(path):
    proc = subprocess.run([_ffmpeg(), "-hide_banner", "-i", str(path)], capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):(\d+(?:\.\d+)?)", proc.stderr)
    if not m:
        return None
    h, mi, s = m.groups()
    return int(h) * 3600 + int(mi) * 60 + float(s)


def fmt_ts(sec):
    sec = max(0.0, float(sec))
    m = int(sec // 60)
    s = sec - 60 * m
    return "%02d:%04.1f" % (m, s)


def _jpeg_b64(img):
    img = img.convert("RGB")
    w, h = img.size
    scale = min(1.0, float(config.FRAME_MAX_SIDE) / max(w, h))
    if scale < 1.0:
        img = img.resize((max(1, int(w * scale)), max(1, int(h * scale))))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=85)
    return base64.standard_b64encode(buf.getvalue()).decode("ascii")


def _frame_at(path, t):
    with tempfile.TemporaryDirectory() as td:
        out = os.path.join(td, "f.jpg")
        subprocess.run([_ffmpeg(), "-hide_banner", "-loglevel", "error", "-ss", "%.3f" % t, "-i", str(path),
                        "-frames:v", "1", "-q:v", "3", "-y", out], capture_output=True)
        if not os.path.exists(out):
            return None
        with Image.open(out) as im:
            return _jpeg_b64(im)


def _frame_times(duration, boundaries_ms, focus_window):
    fps = config.VIDEO_FPS_SHORT if duration <= 16 else config.VIDEO_FPS_LONG
    times = set()
    t = 0.0
    while t < duration - 0.05:
        times.add(round(t, 2))
        t += 1.0 / fps
    for ms in boundaries_ms:
        s = ms / 1000.0
        if 0 <= s < duration - 0.05:
            times.add(round(s, 2))
            if s + 0.3 < duration:
                times.add(round(s + 0.3, 2))
    if focus_window:
        a, b = focus_window
        t = max(0.0, a)
        while t <= min(b, duration - 0.05):
            times.add(round(t, 2))
            t += 0.25
    times = sorted(times)
    if len(times) > config.VIDEO_MAX_FRAMES:
        keep = set(round(ms / 1000.0, 2) for ms in boundaries_ms)
        step = len(times) / float(config.VIDEO_MAX_FRAMES)
        sampled = [times[int(i * step)] for i in range(config.VIDEO_MAX_FRAMES)]
        times = sorted(set(sampled) | (keep & set(times)))
    return times


VISION_INSTRUCTIONS = """You are inspecting one advertising creative for a media-buying analyst.
Describe only what is actually visible (and the ad copy supplied). Do not guess audio content; audio is not provided.
Return ONE JSON object, no prose, with these keys:
{
 "media_type": "image" | "video" | "none",
 "duration_s": number or null,
 "summary": "2-3 sentences",
 "copy_language": "BCP-47 guess for the supplied ad copy, or null",
 "on_screen_text_language": "BCP-47 guess for text visible in the media, or null",
 "timeline": [ {"start": "mm:ss.s", "end": "mm:ss.s", "scene": "...", "on_screen_text": "exact text or null",
                "people": "...", "objects": "...", "background": "...", "product_visible": true/false,
                "cta_or_app_ui_visible": true/false} ],
 "image_details": {"people": "...", "objects": "...", "background": "...", "text_in_image": "...", "layout": "..."} or null,
 "product_first_visible_at": "mm:ss.s or null",
 "cta_or_offer_first_visible_at": "mm:ss.s or null",
 "key_copy_lines": ["exact lines from the supplied copy that carry the offer / CTA / claim"],
 "market_or_audience_cues": "any city, store, language, currency, or audience named or shown",
 "possible_issues": ["mismatches a buyer should know: wrong market named, language mismatch, missing product, unreadable text, etc."]
}
For videos, timeline segments must use the frame timestamps given (measured from the start of the original video) and cover the whole clip.
For images use timeline [] and fill image_details. If a focus question is given, answer it in an extra key "focus_answer"."""


def _parse_json(text):
    text = text.strip()
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except ValueError:
        return None


def inspect(store, ad_id, focus=None, focus_window_s=None, case_id=None):
    """Return the cached (or freshly computed) creative description for one ad."""
    ad = store.ads.get(ad_id)
    if ad is None:
        return {"error": "unknown ad_id %s" % ad_id}
    media_rel = ad.get("media_path") or ""
    media_path = store.data_dir / media_rel if media_rel else None
    fhash = _file_hash(media_path) if media_path and media_path.exists() else "nomedia"
    focus_key = ""
    if focus or focus_window_s:
        focus_key = hashlib.sha1(json.dumps([focus, focus_window_s], sort_keys=True).encode("utf-8")).hexdigest()[:10]
    key = "%s|%s|%s" % (ad_id, fhash, focus_key or "full")

    cache = _load_cache()
    if key in cache["entries"]:
        hit = dict(cache["entries"][key])
        hit["cache"] = "hit"
        return hit

    with _ad_lock(ad_id):
        cache = _load_cache()
        if key in cache["entries"]:
            hit = dict(cache["entries"][key])
            hit["cache"] = "hit"
            return hit
        result = _inspect_uncached(store, ad, media_path, focus, focus_window_s, case_id)
        result["key"] = key
        _store(key, result)
        out = dict(result)
        out["cache"] = "miss"
        return out


def _inspect_uncached(store, ad, media_path, focus, focus_window_s, case_id):
    content = []
    meta = {"ad_id": ad["ad_id"], "brand": ad["brand"], "campaign_id": ad["campaign_id"],
            "ad_source": ad["ad_source"], "media_path": ad.get("media_path") or None,
            "ad_copy": ad.get("ad_copy"), "cta": ad.get("cta"), "model": config.VISION_MODEL}
    frames_used = []
    if media_path and media_path.exists() and media_path.suffix.lower() == ".mp4":
        dur = video_duration_s(media_path) or 0.0
        boundaries = set()
        for d in store.deliveries_by_ad.get(ad["ad_id"], []):
            for seg in store.segments_by_delivery.get(d["delivery_id"], []):
                boundaries.add(seg["segment_start_ms"])
                boundaries.add(seg["segment_end_ms"])
        fw = None
        if focus_window_s and len(focus_window_s) == 2:
            fw = (float(focus_window_s[0]), float(focus_window_s[1]))
        for t in _frame_times(dur, sorted(boundaries), fw):
            b64 = _frame_at(media_path, t)
            if b64 is None:
                continue
            content.append({"type": "text", "text": "Frame at %s (t=%.2fs)" % (fmt_ts(t), t)})
            content.append({"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": b64}})
            frames_used.append(round(t, 2))
        meta["duration_s"] = round(dur, 2)
        meta["frames_sampled_s"] = frames_used
    elif media_path and media_path.exists():
        with Image.open(media_path) as im:
            meta["image_size"] = list(im.size)
            content.append({"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": _jpeg_b64(im)}})
    text = ["Brand: %s" % ad["brand"],
            "Ad copy: %s" % (ad.get("ad_copy") or "(none)"),
            "CTA button: %s" % (ad.get("cta") or "(none)"),
            "Media file: %s" % (ad.get("media_path") or "(none)")]
    if focus:
        text.append("Focus question: %s" % focus)
    if focus_window_s:
        text.append("Focus window (seconds from video start): %s" % (focus_window_s,))
    content.append({"type": "text", "text": "\n".join(text)})
    resp = llm.create("creative_inspection", config.VISION_MODEL, case_id=case_id,
                      max_tokens=config.VISION_MAX_TOKENS,
                      thinking={"type": "adaptive"},
                      output_config={"effort": config.VISION_EFFORT},
                      system=VISION_INSTRUCTIONS,
                      messages=[{"role": "user", "content": content}])
    raw = llm.text_of(resp)
    parsed = _parse_json(raw)
    meta["description"] = parsed if parsed is not None else {"raw": raw}
    meta["audio_inspected"] = False
    if focus:
        meta["focus"] = focus
    if focus_window_s:
        meta["focus_window_s"] = focus_window_s
    return meta
