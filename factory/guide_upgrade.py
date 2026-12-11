"""Upgrade every keyword DM guide from basic to expert (owner, 11 Dec 2026: "these are all basic knowledge").
For each guide: a free AI rewrites it with the specific things people don't know (exact rules, limits, deadlines, common rejection
reasons, traps, order of steps), using ONLY the topic's verified FACTS plus confirmed rule changes (bank/FACT_UPDATES.md).
Then TWO different free AIs must list every claim and quote the FACTS line behind it; the code checks each quote really is in FACTS
(desk_check.quote_ok). A guide that fails keeps its current text. Passed guides go to worker/src/guides_v2.json (English) and are
translated into spoken Malayalam in worker/src/guides_ml.json. The worker sends long guides as two messages.
Run by .github/workflows/guide-upgrade.yml (on demand and monthly; only guides not done yet, or older than 60 days, are redone)."""
import json, os, re, subprocess, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ai_router, ai_writer, desk_check
ROOT = ai_writer.ROOT
V2 = f"{ROOT}/worker/src/guides_v2.json"; ML = f"{ROOT}/worker/src/guides_ml.json"; LOG = f"{ROOT}/bank/GUIDE_UPGRADE_LOG.md"
MAX = int(os.environ.get("GUIDES_PER_RUN", "30"))

def load_guides():
    js = r'''
const fs=require("fs");let s=fs.readFileSync(process.argv[1],"utf8").replace(/^export default/m,"const __d =").replace(/^import .*$/mg,"");
s="const RECORDER='',GUIDES_ML={},COLLAB_TARGETS=[],GUIDES_V2={},DASH_HTML=()=>'',DASH_SW=()=>'',DASH_MANIFEST=()=>'{}',DASH_ICON='';\n"+s+"\nprocess.stdout.write(JSON.stringify({K:KEYWORD_REPLY,T:KW_TOPIC}));";fs.writeFileSync("/tmp/_kr2.cjs",s);'''
    subprocess.run(["node", "-e", js, f"{ROOT}/worker/src/index.js"], check=True)
    return json.loads(subprocess.run(["node", "/tmp/_kr2.cjs"], capture_output=True, text=True, check=True).stdout)

WRITE = """You write the Instagram DM guide a person gets after commenting a keyword under a reel of @rejectionlist.kerala
(Kerala business registration, compliance, HR and funding help). The current guide is too basic: people say "this is basic knowledge".
Rewrite it as an EXPERT guide a founder would save:
- Start with "Here you go!" and one line saying what this guide covers.
- 5-6 numbered points, each with an emoji, each a specific thing most people do NOT know: exact rules, limits, deadlines, forms,
  common rejection or penalty reasons, traps, the right order of steps, what officers actually check. No generic advice ("plan well").
- Use ONLY facts written in FACTS below (numbers, forms, sections, deadlines, words of the rule). If FACTS does not say it, leave it out.
  Never invent a number, form, section, date or fee. Prices and our fees are never mentioned.
- No selling, no promises, no "our team will", no guarantees. Plain, warm English for small business owners in Kerala.
- End with ONE short question that helps us understand their situation (like the old guide's last line).
- Total 900-1600 characters. Keep line breaks between points.
Return JSON {"guide": "..."}."""

CHECK = desk_check.STRICT.replace("short Malayalam business reels (a worried person W and a friend K who knows)", "an Instagram DM guide").replace(
    "in hook, lines, end and captions", "in the guide").replace("3. wrong_answer: true if K's answer to W's question disagrees with FACTS (e.g. says \"no, it is not late\" when FACTS says it is).",
    "3. wrong_answer: true if anything in the guide disagrees with FACTS.")

def verify(facts, text, writer=None):
    """two DIFFERENT providers (not the writer when possible) must each pass every claim with a real FACTS quote"""
    provs = [p for p in ai_router.available() if p != writer] + ([writer] if writer in ai_router.available() else [])
    passed = []
    for p in provs:
        if len(passed) == 2: break
        try: out, prov, _ = ai_router.chat([{"role": "system", "content": CHECK}, {"role": "user", "content": "FACTS:\n" + facts + "\n\nSCRIPTS (index order):\n" + json.dumps([{"i": 0, "guide": text}], ensure_ascii=False)}],
                                           only=[p], max_tokens=3000, temperature=0.1, validate=lambda o: o["results"])
        except Exception: continue
        r = (out.get("results") or [{}])[0]
        bad = [c for c in r.get("claims", []) if not desk_check.quote_ok(c.get("quote", ""), facts)]
        if bad or r.get("wrong_answer") or r.get("selling"):
            return False, f"{prov}: " + ("; ".join(c.get("claim", "")[:60] for c in bad[:2]) or ("disagrees with facts" if r.get("wrong_answer") else "selling"))
        passed.append(prov)
    return (len(passed) == 2), ("ok" if len(passed) == 2 else "needs 2 different checkers")

TR = ("Translate this Instagram DM message from a business-registration help page into natural, spoken-style Malayalam (Malayalam script), "
      "the way a friendly Kerala person writes on chat, not formal or literary. Keep every emoji, number, line break and numbering exactly. "
      "Keep official names, form names, abbreviations and numbers in English (ROC, MCA, GST, LLP, PAN, DIN, RUN, SPICe+, etc.). "
      "Start with 'ഇതാ!'. Do not add or remove any information. Return JSON {\"ml\": \"...\"}.\n\nMESSAGE:\n")

def main():
    g = load_guides(); K, T = g["K"], g["T"]
    v2 = json.load(open(V2)) if os.path.exists(V2) else {}; ml = json.load(open(ML)) if os.path.exists(ML) else {}
    today = datetime.date.today(); old = lambda k: k not in v2 or (today - datetime.date.fromisoformat(v2[k]["at"])).days > 60
    todo = [k for k in K if old(k)][:MAX]; log = []
    print(f"{len(K)} guides, {len(v2)} upgraded, doing {len(todo)}")
    for k in todo:
        topic = T.get(k) or "co"; facts = ai_writer.facts({"co": "inc"}.get(topic, topic))   # company-registration guides use the incorporation facts
        if len(facts) < 300: log.append(f"- {k}: skipped (topic {topic} has too few facts)"); continue
        ok, why, text = False, "", ""
        for attempt in range(2):
            try:
                out, prov, _ = ai_router.chat([{"role": "system", "content": WRITE}, {"role": "user", "content": f"KEYWORD: {k}\nTOPIC: {topic}\nCURRENT GUIDE:\n{K[k]}\n\nFACTS:\n{facts}"}], json_mode=True, max_tokens=2500, temperature=0.4)
                o = out if isinstance(out, dict) else json.loads(out); text = str(o.get("guide", "")).strip()
            except Exception as e: why = f"writer failed ({str(e)[:50]})"; continue
            if not (700 <= len(text) <= 1800) or re.search(r"₹|\bfee\b|our team|guarantee", text, re.I): why = f"length/forbidden ({len(text)})"; continue
            ok, why = verify(facts, text, prov)
            if ok: break
        if not ok: log.append(f"- {k}: kept old guide ({why})"); continue
        try:
            out, _, _ = ai_router.chat([{"role": "user", "content": TR + text}], json_mode=True, max_tokens=3500, temperature=0.2)
            o = out if isinstance(out, dict) else json.loads(out); m = str(o.get("ml", "")).strip()
            if len(re.findall(r"[ഀ-ൿ]", m)) > 100: ml[k] = m
        except Exception: pass
        v2[k] = {"en": text, "at": today.isoformat(), "topic": topic}; log.append(f"- {k}: upgraded ({len(text)} chars)")
        json.dump(v2, open(V2, "w"), ensure_ascii=False, indent=1); json.dump(ml, open(ML, "w"), ensure_ascii=False, indent=1)
    with open(LOG, "a") as f: f.write(f"\n## {today}\n" + "\n".join(log) + "\n")
    up = sum(1 for l in log if "upgraded" in l)
    try:
        from discord_send import send
        send(f"📘 Guide upgrade: {up} keyword guide(s) upgraded to expert level this run (fact-checked by two AIs), {len(log) - up} kept as they were. {len(v2)}/{len(K)} done in total.")
    except Exception: pass
    print("\n".join(log))

if __name__ == "__main__": main()
