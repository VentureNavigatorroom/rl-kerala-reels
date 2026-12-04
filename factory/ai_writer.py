"""Free-AI script writer (4 Dec): replaces the Claude refill runs. Run by .github/workflows/ai-writer.yml.
Picks the topics with the fewest days of scripts left, asks a free AI (factory/ai_router.py, automatic failover)
for short 3D reels and tips that follow the same rules as ops/scheduled_tasks/refill.md, writes them as
bank/<topic>/batch_aiNN.py, runs check_bank, and keeps only scripts that pass. Usage:
  python3 factory/ai_writer.py [--target 60] [--per-call 6] [--topics raise,deck] [--dry]
"""
import os, re, sys, json, glob, argparse, subprocess, random, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import topics, ai_router
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CB = ROOT + "/factory/check_bank.py"
PREFIX = dict(re.findall(r'"(\w+)": "(\w+)"', open(CB).read().split("PREFIX = {", 1)[1].split("}", 1)[0]))

# 3D scenes: who speaks first (A) addresses the second by name, and back (same map the Claude writers used)
SC = {"office": ("രാഹുലേ", "നേഹ"), "library": ("അനൂപേ", "ഗ്രീഷ്മേ"), "rooftop": ("ശ്യാമേ", "ആര്യേ"), "hospital": ("ജോസഫേ", "ലക്ഷ്മീ"),
      "beach": ("നിഖിലേ", "ദിവ്യേ"), "classroom": ("ആദർശേ", "നിമ്മീ"), "metro": ("കിരണേ", "അഞ്ജലീ"), "gym": ("ജസ്റ്റിനേ", "റിയാ"), "home": ("അരുണേ", "സ്നേഹേ")}
HDR = '''import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
'''

RULES = """You write short Instagram reel scripts in natural, casual spoken Malayalam (as people in Kerala really talk) for @rejectionlist.kerala,
an account that helps Kerala and Gulf Malayalis start and run businesses. Each script is a 2-person conversation in a 3D scene.
HARD RULES (a script that breaks any of them is thrown away):
- Facts ONLY from the FACTS block. If unsure, leave it out. Never invent numbers, dates, limits, sections or scheme names.
- Never state a price, fee, cost or instalment amount for our services. Never promise a loan, subsidy, grant, funding, investor, selection, valuation, sales, users, rankings or a timeline.
- Value first, no selling: never say "our team will do it for you", quote, package, offer, discount, hire us, our services, book now.
- Plain words: the first time an abbreviation or scheme name appears, explain it in a few plain words (GLOSSARY block).
- Malayalam script for the dialogue and hook. English words must be written in Malayalam letters (ബിസിനസ്, ഗിറ്റ്ഹബ്), except short abbreviations like GST, ROC, MCA, IEC, DPIIT, KSUM, ESOP, MVP, IP which stay in capitals.
- NEVER use the words "വില", "ഫീസ്", "ചാർജ്", "price", "fee", "fees", "cost", "charge" anywhere (not even for government fees: say "സർക്കാർ നിരക്ക്" is not allowed either; just leave money out),
- Never promise or guarantee: no "ഉറപ്പ്", "ഉറപ്പാക്കാം", "guaranteed", "sure success", "ലാഭം ഉറപ്പ്".
- Inside the Malayalam dialogue, hook and end, use NO English words at all except the allowed capital abbreviations; write every other English word in Malayalam letters (യൂണിക്ക് ഐഡി, ഫോം, പോർട്ടൽ). and avoid words containing "രൂപ" (write "തുടങ്ങി" for "formed"). No rupee amounts at all.
- SHORT: hook at most 7 words, max 3 short lines (use \\n between lines), naming the viewer's pain or a common myth, with a number if it comes from FACTS.
  Exactly 4 dialogue lines, each under 90 characters. Line 1: person A states the problem. Line 2: person B asks or reacts. Line 3: A or B gives the key fact or fix. Line 4: a short memorable takeaway.
  Do NOT put any names or greetings in the lines (names are added automatically).
- "end": a 2-line quotable takeaway (max 6 words, use \\n). Never repeat a hook or situation from the AVOID list.
- Captions: cap_ml (Malayalam), cap_en (English), cap_mg (Manglish: Malayalam in English letters). Each 2-3 specific sentences, the last one a short question to the viewer. No hashtags, no emojis, no prices.
- theme: "crm" (a real-life situation), "faq" (a common question or myth) or "new" (something people don't know yet). For a tip script use theme "tip" and a hook that starts with a number list like "3 കാര്യം:".
Return JSON only: {"scripts": [{"segment": <one of SEGMENTS>, "scene": <one of SCENES>, "theme": "...", "hook": "...", "lines": ["...","...","...","..."], "end": "...", "cta": 0 or 1, "cap_ml": "...", "cap_en": "...", "cap_mg": "..."}]}"""

def facts(t):
    return getattr(topics, "FACTS_" + t.upper(), "")

def curriculum(t):
    try: s = open(ROOT + "/bank/CURRICULUM.md").read()
    except Exception: return ""
    m = re.search(r"\n## " + re.escape(t) + r":.*?(?=\n## |\Z)", s, re.S)
    return m.group(0)[:2500] if m else ""

def glossary():
    try: return "\n".join(l for l in open(ROOT + "/bank/GLOSSARY.md").read().splitlines() if l.startswith("| ") and not l.startswith("| Term"))[:3500]
    except Exception: return ""

def existing(t):
    d = ROOT + "/" + topics.DIRS[t]
    txt = "".join(open(f).read() for f in glob.glob(d + "/*.py"))
    p = PREFIX.get(t, t[:2])
    nums = [int(n) for n in re.findall(r"['\"]" + re.escape(p) + r"[dt](\d+)['\"]", txt)]
    hooks = re.findall(r"duo\('[^']+', '[^']*', '[AB]', '[a-z]+', '([^']+)'", txt) + re.findall(r'duo\("[^"]+", "[^"]*", "[AB]", "[a-z]+", "([^"]+)"', txt)
    files = [int(x) for x in re.findall(r"batch_ai(\d+)\.py", " ".join(glob.glob(d + "/batch_ai*.py")))]
    return (max(nums) if nums else 0), [h.replace("\\n", " ") for h in hooks][-60:], (max(files) if files else 0)

def runway():
    try:
        m = json.load(urllib.request.urlopen("https://venturenavigatorroom.github.io/rl-kerala-reels/manifest.json", timeout=60))
        left = {t: (v.get("reel_scripts", 0) if isinstance(v, dict) else v) for t, v in m.get("bank_left_by_topic", {}).items()}
    except Exception: left = {}
    per_day = 85
    return sorted(((left.get(t, 0) / max(0.5, topics.SHARE.get(t, 0.02) * per_day), t) for t in topics.DIRS if t != "co" and t in PREFIX))

def ask(t, n, start):
    _, avoid, _ = existing(t)
    segs = topics.SEGMENTS.get(t, ["general"])
    ctas = topics.CTAS.get(t, [])
    user = (f"TOPIC: {t}\nWrite {n} scripts: {n - 1} reels (theme crm/faq/new, mixed) and 1 tip (theme tip).\n"
            f"SEGMENTS: {segs}\nSCENES: {list(SC)}\nCTA 0 = {ctas[0][0] if ctas else ''} ; CTA 1 = {ctas[1][0] if len(ctas) > 1 else ''}\n"
            f"FACTS:\n{facts(t)}\n\nCOVERAGE MAP (pick angles not yet covered, beginner basics first):\n{curriculum(t)}\n\n"
            f"GLOSSARY:\n{glossary()}\n\nAVOID (hooks already used):\n" + "\n".join(avoid[-40:]))
    def ok(o):
        s = o.get("scripts")
        if not isinstance(s, list) or not s: raise ValueError("no scripts")
        for x in s:
            for k in ("segment", "scene", "theme", "hook", "lines", "end", "cap_ml", "cap_en", "cap_mg"):
                if k not in x: raise ValueError("missing " + k)
    out, prov, model = ai_router.chat([{"role": "system", "content": RULES}, {"role": "user", "content": user}], validate=ok)
    return out["scripts"], prov, model

REVIEW = """You are a strict fact and rules checker for short Malayalam business reels. For each script, compare every claim with the FACTS block.
Reject a script if it: states anything not supported by FACTS (requirements, eligibility, numbers, dates, deadlines, schemes, sections), adds conditions FACTS doesn't give,
promises a result (loan, grant, funding, selection, registration approval, sales), mentions any price or fee for our services, sells ("our team will do it", offer, package),
mentions fee/fees/price/cost/charge (or ഫീസ്/വില) in any field, uses "ഉറപ്പ്"-style guarantees, has English words (other than capital abbreviations like GST, ROC, KSUM) inside the Malayalam hook, lines or end,
or has a hook longer than 8 words. Be strict: when unsure, reject.
Return JSON only: {"reject": [{"i": <index starting at 0>, "why": "<short reason>"}]}"""

def review(t, scripts, writer):
    """a second model (not the writer) checks facts and rules; returns the scripts that pass"""
    order = [p for p in ai_router.available() if p != writer] + [writer]
    body = json.dumps([{k: s.get(k) for k in ("hook", "lines", "end", "cap_ml", "cap_en", "cap_mg")} for s in scripts], ensure_ascii=False)
    try:
        out, prov, _ = ai_router.chat([{"role": "system", "content": REVIEW},
                                       {"role": "user", "content": f"FACTS:\n{facts(t)}\n\nSCRIPTS (index order):\n{body}"}],
                                      only=order, max_tokens=2000, temperature=0.1)
    except Exception as e:
        print(f"[writer] {t}: review failed ({str(e)[:100]}); keeping none to be safe"); return []
    bad = {}
    for r in out.get("reject", []) or []:
        try: bad[int(r.get("i"))] = r.get("why", "")
        except Exception: pass
    for i, why in sorted(bad.items()): print(f"[writer] {t}: reviewer ({prov}) rejected #{i}: {str(why)[:160]}")
    return [s for i, s in enumerate(scripts) if i not in bad]

def render(t, sc, i):
    p = PREFIX.get(t, t[:2]); theme = sc["theme"] if sc["theme"] in ("crm", "faq", "new", "tip") else "faq"
    sid = f"{p}{'t' if theme == 'tip' else 'd'}{i:03d}"
    scene = sc["scene"] if sc["scene"] in SC else random.choice(list(SC))
    segs = topics.SEGMENTS.get(t, ["general"]); seg = sc["segment"] if sc["segment"] in segs else segs[0]
    l = [str(x).strip() for x in sc["lines"]][:4]
    if len(l) < 4: raise ValueError("need 4 lines")
    a, v = SC[scene]
    lines = [("A", "wide", a + ", " + l[0]), ("V", "V", v + ", " + l[1]), ("A", "A", l[2]), ("V", "wide", l[3])]
    cta = f"topics.CTAS[{t!r}][{1 if sc.get('cta') == 1 and len(topics.CTAS.get(t, [])) > 1 else 0}]"
    return sid, (f"duo({sid!r}, {seg!r}, {random.choice('AB')!r}, {scene!r}, {sc['hook'].strip()!r}, {lines!r},\n {sc['end'].strip()!r}, {cta}, theme={theme!r},\n"
                 f" cap_ml={sc['cap_ml'].strip()!r},\n cap_en={sc['cap_en'].strip()!r},\n cap_mg={sc['cap_mg'].strip()!r})\n\n")

def check():
    r = subprocess.run([sys.executable, CB], capture_output=True, text=True, cwd=ROOT)
    return r.returncode == 0, r.stdout + r.stderr

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--target", type=int, default=60); ap.add_argument("--per-call", type=int, default=7)
    ap.add_argument("--topics", default=""); ap.add_argument("--dry", action="store_true"); a = ap.parse_args()
    if not ai_router.available(): print("No AI keys found: add at least one provider key as a GitHub secret."); sys.exit(2)
    order = [t for t in a.topics.split(",") if t] or [t for _, t in runway()]
    written, files, log = 0, [], []
    for t in order:
        if written >= a.target: break
        last, _, fno = existing(t)
        try: scripts, prov, model = ask(t, a.per_call, last + 1)
        except Exception as e: print(f"[writer] {t}: {e}"); log.append(f"{t}: failed ({str(e)[:120]})"); continue
        scripts = review(t, scripts, prov)
        body, ids, i = [], [], last + 1
        for sc in scripts:
            try: sid, code = render(t, sc, i); body.append(code); ids.append(sid); i += 1
            except Exception as e: print(f"[writer] {t}: dropped one ({e})")
        if not body: continue
        path = f"{ROOT}/{topics.DIRS[t]}/batch_ai{fno + 1:02d}.py"
        head = f"# {t}: written by a free AI ({prov} / {model}) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.\n" + HDR + "\n"
        open(path, "w").write(head + "".join(body)); files.append((path, ids, prov))
        written += len(ids); print(f"[writer] {t}: {len(ids)} scripts from {prov} -> {os.path.relpath(path, ROOT)}")
    # gate: drop every script check_bank complains about (errors name an id, or a file:line inside a script), then re-check
    def blocks(path):
        """(id, first line, last line) of each duo() block in a file"""
        out, cur = [], None
        for n, l in enumerate(open(path).read().split("\n"), 1):
            m = re.match(r"duo\('([a-z]+\d{3})'", l)
            if m:
                if cur: out.append((cur[0], cur[1], n - 1))
                cur = (m.group(1), n)
        if cur: out.append((cur[0], cur[1], 10 ** 9))
        return out
    mine = {i for _, ids, _ in files for i in ids}
    for _ in range(4):
        okk, out = check()
        if okk: break
        bad = set()
        for l in out.splitlines():
            if not l.startswith(" - "): continue
            hit = {i for i in mine if i in l}
            for path, ids, _ in files:
                if not os.path.exists(path): continue
                m = re.search(re.escape(os.path.basename(path)) + r":(\d+)", l)
                if m:
                    n = int(m.group(1)); hit |= {i for i, a, b in blocks(path) if a <= n <= b}
            if hit: print("[writer] rejected:", l[3:220]); bad |= hit
        if not bad: print(out[-3000:]); break
        for path, ids, prov in files:
            if not os.path.exists(path): continue
            src = open(path).read(); parts = src.split("\nduo(")
            keep = [parts[0]] + [p for p in parts[1:] if not any(p.startswith(repr(b)) for b in bad)]
            new = "\nduo(".join(keep)
            if new.count("\nduo(") == 0: os.remove(path)
            else: open(path, "w").write(new)
        mine -= bad; print(f"[writer] dropped {len(bad)} scripts that failed check_bank")
    okk, out = check()
    if not okk:
        for path, _, _ in files:
            if os.path.exists(path): os.remove(path)
        print("[writer] check_bank still failing; removed this run's files.\n" + out[-2000:]); sys.exit(1)
    kept = sum(open(p).read().count("\nduo(") for p, _, _ in files if os.path.exists(p))
    print(f"[writer] done: {kept} scripts kept in {sum(os.path.exists(p) for p, _, _ in files)} files; " + "; ".join(log))
    if a.dry:
        for p, _, _ in files:
            if os.path.exists(p): os.remove(p)

if __name__ == "__main__": main()
