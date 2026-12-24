"""Clear openings (13 Dec, owner: "people listen but miss what the reel is about; some openings nobody understands").
Every reel that is not posted yet is checked: a free AI sees ONLY the on-screen hook and the first spoken line, the way a
scrolling or listening person does, and must say what the reel is about. A second AI compares that with what the reel is
really about (its caption). If the opening doesn't name the subject, an AI rewrites just the hook and the first line so
they name it (same meaning, same speaker names, no new facts or numbers), and a third AI must then understand it from
those two alone. Fixes go to bank/CLARITY.json; build.py applies them and rebuilds affected reels that are already made.
New scripts follow the same rule in ai_writer.py ("CLEAR FROM SECOND ONE")."""
import os, re, sys, json, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ai_router, build
from common import ROOT
OUT = f"{ROOT}/bank/CLARITY.json"; MAX = int(os.environ.get("CLARITY_PER_RUN", "250"))
B = "https://rl-kerala-autopilot.venturenavigatorworkshop.workers.dev"

def text_of(x): return x if isinstance(x, str) else (x[-1] if isinstance(x, (list, tuple)) else str(x))

def ask(msgs, avoid=None, tokens=600):
    order = [p for p in ai_router.available() if p not in (avoid or [])] + list(avoid or [])
    for p in order[:5]:
        try:
            o, used, _ = ai_router.chat(msgs, only=[p], max_tokens=tokens, temperature=0.2)
            return (o if isinstance(o, dict) else json.loads(o)), used
        except Exception: continue
    return None, None

def judge(hook, l0, l1, truth, avoid=None):
    o, p1 = ask([{"role": "user", "content": f"A Malayalam Instagram reel opens like this.\nON SCREEN: {hook}\nFIRST SPOKEN LINE: {l0}\nSECOND LINE: {l1}\n\n"
                 "From the on-screen text and the FIRST line only (the second line is only context), what exact subject is this reel about? "
                 'If a viewer cannot tell which law, filing, registration, document or business problem it is about, say unclear. '
                 'Return JSON {"subject": "<max 8 words, English>", "clear": true/false}'}], avoid)
    if not o or not o.get("clear"): return False, (o or {}).get("subject", ""), p1
    m, p2 = ask([{"role": "user", "content": f'Is "{o.get("subject")}" the same subject as this reel is really about?\nREEL CAPTION: {truth}\n'
                  'Return JSON {"same": true/false}'}], [p1] + (avoid or []))
    return bool(m and m.get("same")), o.get("subject", ""), p1

FIX = """You fix the opening of a Malayalam Instagram reel so a person who only LISTENS to the first line, or only READS the
on-screen hook, knows exactly what the reel is about. Change only these two, keep everything else as it is:
- "line0": keep the speaker's name call at the start (e.g. "രാഹുലേ,"), keep its meaning and who-says-what, but name the subject
  plainly (e.g. "കമ്പനിയുടെ ROC ഫയലിംഗ്" not just "ഫയലിംഗ്"). Natural spoken Kerala Malayalam, max 18 words.
- "hook": max 7 words, may use \\n, names the subject and keeps the curiosity.
Malayalam script only; English words written in Malayalam letters, except capital abbreviations (GST, ROC, MCA, PF, ESI, LLP, OPC, KSUM, DPIIT, PAN, TAN, FSSAI).
Do NOT add any number, date, amount, law or fact that is not already in the reel below. Return JSON {"hook": "...", "line0": "..."}"""

def nums(t): return set(re.findall(r"\d+", t))

def main():
    S = build.load_bank(); have = json.load(open(OUT)) if os.path.exists(OUT) else {}
    try: posted = set(json.load(urllib.request.urlopen(urllib.request.Request(B + "/public/posted", headers={"User-Agent": "Mozilla/5.0"}), timeout=60)))
    except Exception: posted = set()
    try: built = {i["id"] for i in json.load(urllib.request.urlopen("https://raw.githubusercontent.com/VentureNavigatorroom/rl-kerala-reels/library/manifest.json", timeout=60))["items"] if not i.get("posted")}
    except Exception: built = set()
    todo = [s for s in S if s["id"] not in posted and s["id"] not in have and s.get("kind") != "list"]
    if not todo: print("all unposted reels checked"); return
    todo.sort(key=lambda s: s["id"] not in built)   # reels already made and waiting to post go first
    fixed = okc = failed = 0; t0 = time.time(); budget = float(os.environ.get("CLARITY_BUDGET_MIN", "70")) * 60
    for s in todo[:MAX]:
        if time.time() - t0 > budget: print("time budget reached, the rest go in the next run"); break
        L = s.get("lines") or []
        if not L: continue
        hook = s["hook"].replace("\n", " "); l0 = text_of(L[0]); l1 = text_of(L[1]) if len(L) > 1 else ""
        truth = s.get("cap_ml") or s.get("cap_en") or s.get("end", "")
        ok, subj, p1 = judge(hook, l0, l1, truth)
        if ok: have[s["id"]] = {"ok": 1}; okc += 1; print(f"{s['id']}: clear ({subj})", flush=True)
        else:
            full = "\n".join(text_of(x) for x in L) + "\n" + truth
            o, pw = ask([{"role": "system", "content": FIX}, {"role": "user", "content": f"REEL (all lines):\n{full}\n\nHOOK: {s['hook']}\nFIRST LINE: {l0}"}], [p1], tokens=700)
            h2, n2 = str((o or {}).get("hook", "")).strip(), str((o or {}).get("line0", "")).strip()
            good = bool(h2 and n2) and len(h2.split()) <= 9 and len(n2.split()) <= 22 and nums(h2 + n2) <= nums(full + s["hook"]) \
                   and not re.search(r"[A-Za-z]{2,}", re.sub(r"\b(GST|ROC|MCA|PF|EPF|ESI|ESIC|LLP|OPC|KSUM|DPIIT|PAN|TAN|FSSAI|DIN|DSC|NOC|ITR|TDS|CA|CS|MSME|UDYAM|IEC|RBI|SEBI|NRI|POSH|HR|KYC|AOC|MGT|INC|DIR|ADT|IT)\b[-\w]*", "", h2 + " " + n2))
            if good: good, subj2, _ = judge(h2, n2, l1, truth, [p1, pw])
            print(f"{s['id']}: {'fixed' if good else 'not fixed'}: {n2[:70]}", flush=True)
            if good: have[s["id"]] = {"hook": h2.replace("\\n", "\n"), "line0": n2, "was": {"hook": s["hook"], "line0": l0}}; fixed += 1
            else: failed += 1
        json.dump(have, open(OUT, "w"), ensure_ascii=False, indent=1)
    # 14 Dec: a new hook must pass the same cover rules as any hook (check_bank), or it is dropped (the clearer first line stays).
    # Before this, 4 new hooks broke check_bank and stopped the reel factory.
    import subprocess
    for _ in range(4):
        r = subprocess.run([sys.executable, f"{ROOT}/factory/check_bank.py"], capture_output=True, text=True).stdout
        hb = {m for m in re.findall(r"- (\w+): hook", r) + re.findall(r"nearly repeats (\w+)", r) if m in have and have[m].get("hook")}
        lb = {m for m in re.findall(r"^ - (\w+): ", r, re.M) if m in have and have[m].get("line0") and m not in hb}   # 24 Dec: a rewritten first line broke a script rule (d1011: speaker named herself)
        if not hb and not lb: break
        for k in hb: have[k].pop("hook", None); print("hook dropped (cover rules):", k)
        for k in lb: have[k] = {"skip": 1, "why": "rewrite failed check_bank"}; print("rewrite dropped (script rules):", k)
        json.dump(have, open(OUT, "w"), ensure_ascii=False, indent=1)
    msg = f"🎯 Clear openings: checked {okc + fixed + failed} unposted reels. {okc} already clear, {fixed} openings rewritten to name the subject, {failed} could not be fixed safely (left for the next run). {len(todo) - okc - fixed} still to check."
    print(msg)
    try:
        from discord_send import send
        if fixed: send(msg)
    except Exception: pass

if __name__ == "__main__": main()
