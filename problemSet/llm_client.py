# ============================================================
# llm_client.py — Swappable, provider-agnostic LLM adapter
# ============================================================
# Keeps the API provider open while shopping for the best fit.
# All course weeks call ask_llm() here instead of a vendor SDK.
#
# Built on Python's standard library (urllib) so ANY OpenAI-
# compatible endpoint (Groq, OpenRouter, Together, OpenAI,
# local Ollama) or Google AI Studio (Gemini REST) works with
# zero extra packages.
#
# Configure via environment variables (no cloud console needed):
#   LLM_PROVIDER   = "openai_compat" | "gemini" | "mock"
#   LLM_API_KEY    = your key (also checks GEMINI_API_KEY / GROQ_API_KEY)
#   LLM_MODEL      = model id (e.g. "llama-3.1-8b-instant", "gemma-4-27b-it")
#   LLM_BASE_URL   = base URL for openai_compat
#                    (e.g. "https://api.groq.com/openai/v1",
#                          "https://openrouter.ai/api/v1",
#                          "http://localhost:11434/v1")
#
# Optional fallback (used only if primary fails after retries):
#   LLM_FALLBACK_PROVIDER / LLM_FALLBACK_API_KEY /
#   LLM_FALLBACK_MODEL    / LLM_FALLBACK_BASE_URL
# ============================================================

import json
import os
import re
import time
import urllib.error
import urllib.request
from typing import Any, Callable, Optional

# ── Global call counter (used in Week 5 & Eval cost plots) ────
_API_CALLS = 0
_CUSTOM_BACKEND: Optional[Callable[[str, float, bool], str]] = None


def get_api_calls() -> int:
    """Return total LLM API calls made so far."""
    return _API_CALLS


def reset_api_calls() -> None:
    """Reset the global LLM API call counter to zero."""
    global _API_CALLS
    _API_CALLS = 0


def set_backend(fn: Optional[Callable[[str, float, bool], str]]) -> None:
    """Plug in a custom callable(prompt, temperature, json_mode) -> str.

    Handy for offline tests, local wrappers, or trying a new SDK
    without touching any course pipeline code. Pass None to restore
    env-var routing.
    """
    global _CUSTOM_BACKEND
    _CUSTOM_BACKEND = fn


def _default_config() -> dict:
    """Read active primary provider settings from env vars."""
    provider = os.environ.get("LLM_PROVIDER", "").strip().lower()
    api_key = os.environ.get("LLM_API_KEY", "").strip()
    base_url = os.environ.get("LLM_BASE_URL", "").strip()
    model = os.environ.get("LLM_MODEL", "").strip()

    # Friendly auto-detection if a student only set a provider key
    if not provider:
        if os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY"):
            provider = "gemini"
            api_key = api_key or os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY", "")
            model = model or "gemma-4-27b-it"
        elif os.environ.get("GROQ_API_KEY"):
            provider = "openai_compat"
            api_key = api_key or os.environ.get("GROQ_API_KEY", "")
            base_url = base_url or "https://api.groq.com/openai/v1"
            model = model or "llama-3.1-8b-instant"
        else:
            provider = "openai_compat"
            base_url = base_url or "https://api.groq.com/openai/v1"
            model = model or "unset-model"

    return {
        "provider": provider,
        "api_key": api_key,
        "base_url": base_url.rstrip("/"),
        "model": model,
    }


def _fallback_config() -> Optional[dict]:
    """Read optional fallback provider settings, if configured."""
    fb_provider = os.environ.get("LLM_FALLBACK_PROVIDER", "").strip().lower()
    fb_key = os.environ.get("LLM_FALLBACK_API_KEY", "").strip()
    fb_url = os.environ.get("LLM_FALLBACK_BASE_URL", "").strip()
    fb_model = os.environ.get("LLM_FALLBACK_MODEL", "").strip()

    if not fb_provider and not fb_key:
        # Auto-fallback to Groq if primary is Gemini and GROQ_API_KEY is set
        primary = _default_config()
        if primary["provider"] == "gemini" and os.environ.get("GROQ_API_KEY"):
            return {
                "provider": "openai_compat",
                "api_key": os.environ["GROQ_API_KEY"].strip(),
                "base_url": "https://api.groq.com/openai/v1",
                "model": fb_model or "llama-3.1-8b-instant",
            }
        return None

    return {
        "provider": fb_provider or "openai_compat",
        "api_key": fb_key,
        "base_url": fb_url.rstrip("/"),
        "model": fb_model or "llama-3.1-8b-instant",
    }


def _http_post_json(url: str, payload: dict, headers: dict, timeout_s: int) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _call_provider(cfg: dict, prompt: str, temperature: float,
                   json_mode: bool, timeout_s: int) -> str:
    provider = cfg["provider"]

    if provider == "mock":
        return json.dumps({"note": "mock response", "prompt_preview": prompt[:60]})

    if provider == "gemini":
        if not cfg["api_key"]:
            raise RuntimeError("Missing API key for Gemini (set LLM_API_KEY or GEMINI_API_KEY).")
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{cfg['model']}:generateContent?key={cfg['api_key']}"
        )
        gen_cfg: dict[str, Any] = {"temperature": temperature}
        if json_mode:
            gen_cfg["responseMimeType"] = "application/json"
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": gen_cfg,
        }
        body = _http_post_json(url, payload, {"Content-Type": "application/json"}, timeout_s)
        candidates = body.get("candidates") or []
        parts = candidates[0].get("content", {}).get("parts", []) if candidates else []
        return "".join(p.get("text", "") for p in parts).strip()

    if provider == "openai_compat":
        if not cfg["base_url"]:
            raise RuntimeError("Missing LLM_BASE_URL for openai_compat provider.")
        url = f"{cfg['base_url']}/chat/completions"
        headers = {"Content-Type": "application/json"}
        if cfg["api_key"]:
            headers["Authorization"] = f"Bearer {cfg['api_key']}"
        payload = {
            "model": cfg["model"],
            "messages": [{"role": "user", "content": prompt}],
            "temperature": temperature,
        }
        if json_mode:
            payload["response_format"] = {"type": "json_object"}
        body = _http_post_json(url, payload, headers, timeout_s)
        choices = body.get("choices") or []
        if not choices:
            return ""
        return (choices[0].get("message", {}).get("content") or "").strip()

    raise ValueError(f"Unsupported LLM_PROVIDER: {provider!r}")


def parse_json_output(raw: str) -> Optional[Any]:
    """Best-effort JSON extractor (handles raw JSON or ```json fences)."""
    if not raw or not raw.strip():
        return None
    txt = raw.strip()
    fenced = re.search(r"```(?:json)?\s*([\s\S]*?)```", txt, flags=re.IGNORECASE)
    if fenced:
        txt = fenced.group(1).strip()
    try:
        return json.loads(txt)
    except Exception:
        pass
    # Fallback: locate outermost JSON object or array
    for open_ch, close_ch in (("{", "}"), ("[", "]")):
        start = txt.find(open_ch)
        end = txt.rfind(close_ch)
        if start != -1 and end > start:
            try:
                return json.loads(txt[start : end + 1])
            except Exception:
                continue
    return None


def ask_llm(
    prompt: str,
    *,
    temperature: float = 0.7,
    json_mode: bool = False,
    max_retries: int = 2,
    retry_wait_s: float = 3.0,
    timeout_s: int = 60,
    provider_cfg: Optional[dict] = None,
) -> dict:
    """Reliable, provider-agnostic model call: wait → retry → optional fallback.

    Returns:
        {
            "text": str,            # raw text returned by the model
            "parsed": Any | None,   # parsed JSON if json_mode=True (else None)
            "provider": str,        # provider that succeeded
            "model": str,           # model name used
            "latency_ms": int,      # round-trip latency
        }
    """
    global _API_CALLS

    if _CUSTOM_BACKEND is not None:
        t0 = time.perf_counter()
        _API_CALLS += 1
        text = _CUSTOM_BACKEND(prompt, temperature, json_mode) or ""
        return {
            "text": text,
            "parsed": parse_json_output(text) if json_mode else None,
            "provider": "custom",
            "model": "custom",
            "latency_ms": round((time.perf_counter() - t0) * 1000),
        }

    primary = provider_cfg or _default_config()
    fallback = None if provider_cfg else _fallback_config()
    providers = [primary] + ([fallback] if fallback else [])

    last_error = None
    for cfg in providers:
        for attempt in range(max_retries + 1):
            t0 = time.perf_counter()
            _API_CALLS += 1
            try:
                text = _call_provider(cfg, prompt, temperature, json_mode, timeout_s)
                if text:
                    return {
                        "text": text,
                        "parsed": parse_json_output(text) if json_mode else None,
                        "provider": cfg["provider"],
                        "model": cfg["model"],
                        "latency_ms": round((time.perf_counter() - t0) * 1000),
                    }
                last_error = RuntimeError("Empty response from model.")
            except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, Exception) as exc:
                last_error = exc

            if attempt < max_retries:
                time.sleep(retry_wait_s * (attempt + 1))

    raise RuntimeError(f"All configured LLM providers failed. Last error: {last_error}")


def active_model_label() -> str:
    """Human-readable label for reports (e.g. 'openai_compat/llama-3.1-8b-instant')."""
    if _CUSTOM_BACKEND is not None:
        return "custom"
    cfg = _default_config()
    return f"{cfg['provider']}/{cfg['model']}"
