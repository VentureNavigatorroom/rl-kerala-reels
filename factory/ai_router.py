"""Free-AI router (4 Dec): one chat() call that tries free AI providers in order and moves to the next on any
error, rate limit, quota, timeout or unusable answer. Every provider is optional: it is used only when its key
(a GitHub secret, passed in as an environment variable) is present.

Order: AI_ORDER env (comma list of provider names) or DEFAULT_ORDER. Model per provider: <NAME>_MODEL env
overrides the default below (free model names change; update them here or via env without touching the code).
Usage today is counted in ai_usage.json (in the working dir) so a provider that hit its daily cap is skipped.
"""
import os, json, time, urllib.request, urllib.error, datetime

# name: (env key, OpenAI-compatible base URL, default model, extra headers)
PROVIDERS = {
    "gemini":     ("GEMINI_API_KEY", "https://generativelanguage.googleapis.com/v1beta/openai", "gemini-2.5-flash", {}),
    "groq":       ("GROQ_API_KEY", "https://api.groq.com/openai/v1", "openai/gpt-oss-120b", {}),
    "openrouter": ("OPENROUTER_API_KEY", "https://openrouter.ai/api/v1", "auto:free", {"HTTP-Referer": "https://github.com/VentureNavigatorroom/rl-kerala-reels", "X-Title": "rl-kerala-reels"}),
    "mistral":    ("MISTRAL_API_KEY", "https://api.mistral.ai/v1", "mistral-small-latest", {}),
    "nvidia":     ("NVIDIA_API_KEY", "https://integrate.api.nvidia.com/v1", "meta/llama-3.3-70b-instruct", {}),
    "cloudflare": ("CF_AI_TOKEN", "https://api.cloudflare.com/client/v4/accounts/{CF_ACCOUNT_ID}/ai/v1", "@cf/meta/llama-3.3-70b-instruct-fp8-fast", {}),
    "xai":        ("XAI_API_KEY", "https://api.x.ai/v1", "grok-3-mini", {}),
    "zai":        ("ZAI_API_KEY", "https://api.z.ai/api/paas/v4", "glm-4.5-flash", {}),
    "cohere":     ("COHERE_API_KEY", "https://api.cohere.ai/compatibility/v1", "command-a-03-2025", {}),
    "sambanova":  ("SAMBANOVA_API_KEY", "https://api.sambanova.ai/v1", "Meta-Llama-3.3-70B-Instruct", {}),
}
DEFAULT_ORDER = ["gemini", "openrouter", "groq", "mistral", "nvidia", "zai", "sambanova", "cohere", "xai", "cloudflare"]
USAGE = os.environ.get("AI_USAGE_FILE", "ai_usage.json")
DAILY_CAP = int(os.environ.get("AI_DAILY_CAP", "400"))   # calls per provider per day, a safety net under free limits

def available():
    order = [x.strip() for x in os.environ.get("AI_ORDER", ",".join(DEFAULT_ORDER)).split(",") if x.strip()]
    return [p for p in order if p in PROVIDERS and os.environ.get(PROVIDERS[p][0])]

def _usage():
    today = datetime.date.today().isoformat()
    try: u = json.load(open(USAGE))
    except Exception: u = {}
    if u.get("day") != today: u = {"day": today, "calls": {}, "fails": {}}
    return u

def _save(u):
    try: json.dump(u, open(USAGE, "w"))
    except Exception: pass

_or_free = None
def _openrouter_free(key):
    """pick a currently free OpenRouter model, largest context first"""
    global _or_free
    if _or_free: return _or_free
    req = urllib.request.Request("https://openrouter.ai/api/v1/models", headers={"Authorization": f"Bearer {key}"})
    data = json.load(urllib.request.urlopen(req, timeout=30)).get("data", [])
    free = [m for m in data if m.get("id", "").endswith(":free")]
    pref = ["deepseek", "qwen", "llama-3.3", "gemma", "mistral"]
    free.sort(key=lambda m: (next((i for i, p in enumerate(pref) if p in m["id"]), 99), -(m.get("context_length") or 0)))
    _or_free = [m["id"] for m in free[:3]]
    return _or_free

def _call(name, messages, json_mode, max_tokens, temperature, timeout):
    env, base, model, hdr = PROVIDERS[name]
    key = os.environ[env]
    model = os.environ.get(name.upper() + "_MODEL", model)
    base = base.replace("{CF_ACCOUNT_ID}", os.environ.get("CF_ACCOUNT_ID", ""))
    models = _openrouter_free(key) if model == "auto:free" else [model]
    last = None
    for m in models:
        body = {"model": m, "messages": messages, "max_tokens": max_tokens, "temperature": temperature}
        if json_mode and name not in ("cohere",): body["response_format"] = {"type": "json_object"}
        req = urllib.request.Request(base + "/chat/completions", data=json.dumps(body).encode(),
                                     headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", **hdr})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=timeout))
            txt = r["choices"][0]["message"]["content"] or ""
            if txt.strip(): return txt, m
            last = RuntimeError("empty answer")
        except urllib.error.HTTPError as e:
            last = RuntimeError(f"HTTP {e.code}: {e.read()[:300]!r}")
            if e.code == 400 and json_mode and "response_format" in body:   # some models refuse json mode: retry once without it
                body.pop("response_format")
                try:
                    r = json.load(urllib.request.urlopen(urllib.request.Request(req.full_url, data=json.dumps(body).encode(), headers=dict(req.header_items())), timeout=timeout))
                    txt = r["choices"][0]["message"]["content"] or ""
                    if txt.strip(): return txt, m
                except Exception as e2: last = e2
        except Exception as e: last = e
    raise last or RuntimeError("no model")

def parse_json(txt):
    t = txt.strip()
    if t.startswith("```"): t = t.split("\n", 1)[1].rsplit("```", 1)[0]
    a, b = t.find("{"), t.rfind("}")
    return json.loads(t[a:b + 1])

def chat(messages, json_mode=True, max_tokens=6000, temperature=0.8, timeout=180, validate=None, only=None):
    """Returns (answer, provider, model). answer is a dict when json_mode. Raises RuntimeError if every provider failed."""
    u = _usage(); errors = []
    for name in (only or available()):
        if u["calls"].get(name, 0) >= DAILY_CAP: errors.append(f"{name}: daily cap"); continue
        t0 = time.time()
        try:
            txt, model = _call(name, messages, json_mode, max_tokens, temperature, timeout)
            u["calls"][name] = u["calls"].get(name, 0) + 1; _save(u)
            out = parse_json(txt) if json_mode else txt
            if validate: validate(out)
            print(f"[ai] {name} ({model}) answered in {time.time() - t0:.0f}s", flush=True)
            return out, name, model
        except Exception as e:
            u["fails"][name] = u["fails"].get(name, 0) + 1; _save(u)
            errors.append(f"{name}: {str(e)[:200]}"); print(f"[ai] {name} failed: {str(e)[:200]}", flush=True)
    raise RuntimeError("all AI providers failed: " + " | ".join(errors))

if __name__ == "__main__":   # quick probe: python3 factory/ai_router.py
    print("providers with keys:", available())
    for p in available():
        try:
            out, name, model = chat([{"role": "user", "content": 'Reply as JSON {"ml": "<one short friendly Malayalam sentence telling a small business owner to register on Udyam>"}'}], only=[p], max_tokens=300)
            print(f"OK {name} {model}: {out}")
        except Exception as e: print(f"FAIL {p}: {e}")
