"""Upgrade every keyword DM guide from basic to expert (owner, 11 Dec 2026: "these are all basic knowledge").
For each guide: a free AI rewrites it with the specific things people don't know (exact rules, limits, deadlines, common rejection
reasons, traps, order of steps), using ONLY the topic's verified FACTS plus confirmed rule changes (bank/FACT_UPDATES.md).
Then TWO different free AIs must list every claim and quote the FACTS line behind it; the code checks each quote really is in FACTS
(desk_check.quote_ok). A guide that fails keeps its current text. Passed guides go to worker/src/guides_v2.json (English) and are
translated into spoken Malayalam in worker/src/guides_ml.json. The worker sends long guides as two messages.
Run by .github/workflows/guide-upgrade.yml (on demand and monthly; only guides not done yet, or older than 60 days, are redone)."""
import json, os, re, subprocess, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ai_router, ai_writer, desk_check, rules_watch
ROOT = ai_writer.ROOT
V2 = f"{ROOT}/worker/src/guides_v2.json"; ML = f"{ROOT}/worker/src/guides_ml.json"; LOG = f"{ROOT}/bank/GUIDE_UPGRADE_LOG.md"
MAX = int(os.environ.get("GUIDES_PER_RUN", "30"))
VER = 2   # 11 Dec: v2 = researched, plan-doc-level guides (official pages fetched, every fact quote-checked)

SRC = {}
def load_guides():
    js = r'''
const fs=require("fs");let s=fs.readFileSync(process.argv[1],"utf8").replace(/^export default/m,"const __d =").replace(/^import .*$/mg,"");
s="const RECORDER='',GUIDES_ML={},COLLAB_TARGETS=[],GUIDES_V2={},DASH_HTML=()=>'',DASH_SW=()=>'',DASH_MANIFEST=()=>'{}',DASH_ICON='';\n"+s+"\nprocess.stdout.write(JSON.stringify({K:KEYWORD_REPLY,T:KW_TOPIC,S:SOURCES}));";fs.writeFileSync("/tmp/_kr2.cjs",s);'''
    subprocess.run(["node", "-e", js, f"{ROOT}/worker/src/index.js"], check=True)
    return json.loads(subprocess.run(["node", "/tmp/_kr2.cjs"], capture_output=True, text=True, check=True).stdout)

WRITE = """You write the Instagram DM guide a person gets after commenting a keyword under a reel of @rejectionlist.kerala
(Kerala business registration, compliance, HR and funding help). People called the old guides "basic knowledge".
This one must be worth saving, like a paid consultant's one-page brief. Structure (plain text, short lines, emojis as markers):
1. "Here you go!" then ONE line naming the real-life moment this guide is for (the situation that made them comment).
2. "What most people get wrong" — 2-3 specific mistakes, each with its real consequence (penalty, rejection, delay, lost money) and the exact number/rule.
3. "The rules that actually decide it" — 3-4 points with exact thresholds, deadlines, forms, sections, who it applies to and who it does NOT.
4. "Which one is you?" — 2-3 short "If you ... → ..." lines so the reader places themselves.
5. One line on what changed recently or what "depends", only if FACTS has it.
6. "Source:" then the official link(s) given in SOURCES (only those).
7. End with ONE short question that tells us their situation.
HARD RULES: stay strictly on the keyword's subject. Use ONLY facts written in FACTS (numbers, forms, sections, dates, words of the rule).
If FACTS does not say it, leave it out; never invent. No prices or our fees, no selling, no promises, no "our team". Simple English.
Total 1300-2600 characters. Return JSON {"guide": "..."}."""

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
        r = (out.get("results") or [{}])[0] if isinstance(out, dict) else {}
        if not isinstance(r, dict): continue
        cl = [c for c in (r.get("claims") or []) if isinstance(c, dict)]
        if not cl and not r.get("ok", False): continue   # a checker that returns no usable claims does not count as a pass
        bad = [c for c in cl if not desk_check.quote_ok(str(c.get("quote", "")), facts)]
        if bad or r.get("wrong_answer") or r.get("selling"):
            return False, f"{prov}: " + ("; ".join(c.get("claim", "")[:60] for c in bad[:2]) or ("disagrees with facts" if r.get("wrong_answer") else "selling"))
        passed.append(prov)
    return (len(passed) == 2), ("ok" if len(passed) == 2 else "needs 2 different checkers")

TR = ("Translate this Instagram DM message from a business-registration help page into natural, spoken-style Malayalam (Malayalam script), "
      "the way a friendly Kerala person writes on chat, not formal or literary. Keep every emoji, number, line break and numbering exactly. "
      "Keep official names, form names, abbreviations and numbers in English (ROC, MCA, GST, LLP, PAN, DIN, RUN, SPICe+, etc.). "
      "Start with 'ഇതാ!'. Do not add or remove any information. Return JSON {\"ml\": \"...\"}.\n\nMESSAGE:\n")

RX = """From this official page text, list the facts useful for a business owner on the subject given. Each fact must carry an EXACT
quote (8-40 words, copied character for character) from the page that proves it. Only rules, numbers, deadlines, thresholds, forms,
penalties, exemptions. Return JSON {"facts":[{"fact":"...","quote":"..."}]} (max 12)."""

OFFICIAL = re.compile(r"(\.gov\.in|\.nic\.in|rbi\.org\.in|sebi\.gov\.in|epfindia|esic\.gov|startupindia|fssai|ipindia|mca\.gov|cbic|incometax|indiacode)")
def find_pages(q):
    """official pages only. DuckDuckGo first, Bing RSS as fallback (DDG often answers runners with an empty page)."""
    urls = [u for u in rules_watch.search(q) if OFFICIAL.search(u)]
    if len(urls) < 2:
        try:
            import urllib.request, urllib.parse, html as H
            t = urllib.request.urlopen(urllib.request.Request("https://www.bing.com/search?format=rss&q=" + urllib.parse.quote(q + " site:gov.in OR site:nic.in"), headers=rules_watch.UA), timeout=30).read().decode("utf-8", "ignore")
            urls += [H.unescape(u) for u in re.findall(r"<link>(https?://[^<]+)</link>", t) if OFFICIAL.search(u)]
        except Exception as e: print("bing failed", str(e)[:80])
    urls = list(dict.fromkeys(urls))[:3]; print(f"research '{q}': {len(urls)} official page(s)"); return urls

def research(k, guide):
    """official pages (gov / regulator sites only, via rules_watch.search) -> facts whose quote is really on the page"""
    subj = guide.split("\n")[0][:140]
    try: q, _, _ = ai_router.chat([{"role": "user", "content": f'Write one web search query (max 8 words) to find the OFFICIAL Indian government rules for this guide subject. Keyword: {k}. Guide starts: {subj}. Return JSON {{"q":"..."}}'}], json_mode=True, max_tokens=200, temperature=0.2); q = q["q"] if isinstance(q, dict) else json.loads(q)["q"]
    except Exception: q = f"{k} rules India official"
    out, srcs = [], []
    for url in find_pages(q):
        try: txt = rules_watch.page(url)
        except Exception: txt = None
        if not txt or len(txt) < 800: continue
        try:
            o, _, _ = ai_router.chat([{"role": "system", "content": RX}, {"role": "user", "content": f"SUBJECT: {k} — {subj}\nPAGE ({url}):\n{txt}"}], json_mode=True, max_tokens=2500, temperature=0.1)
            o = o if isinstance(o, dict) else json.loads(o)
        except Exception: continue
        good = [f for f in (o.get("facts") or []) if isinstance(f, dict) and f.get("fact") and desk_check.quote_ok(str(f.get("quote", "")), txt)]
        if good: srcs.append(url); out += [f"- {f['fact']} (\"{f['quote']}\" — {url})" for f in good]
    return out, srcs

def main():
    g = load_guides(); K, T = g["K"], g["T"]; SRC.update(g.get("S", {}))
    v2 = json.load(open(V2)) if os.path.exists(V2) else {}; ml = json.load(open(ML)) if os.path.exists(ML) else {}
    today = datetime.date.today(); old = lambda k: k not in v2 or v2[k].get("v", 1) < VER or (today - datetime.date.fromisoformat(v2[k]["at"])).days > 60
    todo = [k for k in K if old(k)][:MAX]; log = []
    print(f"{len(K)} guides, {len(v2)} upgraded, doing {len(todo)}")
    for k in todo:
      try:
        topic = T.get(k) or "co"
        if topic == "co": log.append(f"- {k}: skipped (company-registration guides are written by hand from MCA rules)"); continue
        facts = ai_writer.facts(topic)
        rf, srcs = research(k, K[k])
        if rf: facts += "\nRESEARCHED FROM OFFICIAL PAGES TODAY (each quote checked on the page):\n" + "\n".join(rf)
        if len(facts) < 300: log.append(f"- {k}: skipped (topic {topic} has too few facts)"); continue
        srcl = "\n".join(dict.fromkeys(srcs + ([SRC[topic]] if topic in SRC else []))) or "none"
        ok, why, text = False, "", ""
        for attempt in range(2):
            try:
                out, prov, _ = ai_router.chat([{"role": "system", "content": WRITE}, {"role": "user", "content": f"KEYWORD: {k}\nTOPIC: {topic}\nCURRENT GUIDE:\n{K[k]}\n\nSOURCES:\n{srcl}\n\nFACTS:\n{facts}"}], json_mode=True, max_tokens=2500, temperature=0.4)
                o = out if isinstance(out, dict) else json.loads(out); text = str(o.get("guide", "")).strip()
            except Exception as e: why = f"writer failed ({str(e)[:50]})"; continue
            if not (1000 <= len(text) <= 2800) or re.search(r"our (team|fee|charge|price)|guarantee|we (will|can) (file|register|do)", text, re.I): why = f"length/forbidden ({len(text)})"; continue
            try:
                j, _, _ = ai_router.chat([{"role": "user", "content": f'Keyword: {k}. OLD guide:\n{K[k][:900]}\n\nNEW guide:\n{text[:1500]}\n\nIs the NEW guide mainly about the same subject a person commenting this keyword wanted (as the OLD guide shows), without drifting into other topics for more than one point? Return JSON {{"same": true/false, "why": "..."}}'}], json_mode=True, max_tokens=300, temperature=0)
                j = j if isinstance(j, dict) else json.loads(j)
                if not j.get("same"): why = "off subject: " + str(j.get("why", ""))[:60]; continue
            except Exception: pass
            ok, why = verify(facts, text, prov)
            if ok: break
        if not ok: log.append(f"- {k}: kept old guide ({why})"); continue
        try:
            out, _, _ = ai_router.chat([{"role": "user", "content": TR + text}], json_mode=True, max_tokens=3500, temperature=0.2)
            o = out if isinstance(out, dict) else json.loads(out); m = str(o.get("ml", "")).strip()
            if len(re.findall(r"[ഀ-ൿ]", m)) > 100: ml[k] = m
        except Exception: pass
        v2[k] = {"en": text, "at": today.isoformat(), "topic": topic, "v": VER, "sources": srcs}; log.append(f"- {k}: upgraded ({len(text)} chars)")
        json.dump(v2, open(V2, "w"), ensure_ascii=False, indent=1); json.dump(ml, open(ML, "w"), ensure_ascii=False, indent=1)
      except Exception as e: log.append(f"- {k}: kept old guide (error {str(e)[:60]})")
    with open(LOG, "a") as f: f.write(f"\n## {today}\n" + "\n".join(log) + "\n")
    up = sum(1 for l in log if "upgraded" in l)
    try:
        from discord_send import send
        send(f"📘 Guide upgrade: {up} keyword guide(s) upgraded to expert level this run (fact-checked by two AIs), {len(log) - up} kept as they were. {len(v2)}/{len(K)} done in total.")
    except Exception: pass
    print("\n".join(log))

if __name__ == "__main__": main()
