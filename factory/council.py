"""JUDGMENT DAY COUNCIL (owner, 12 Dec 2026). One Sunday a month (the first that is not a posting-test day) the page posts nothing and the free AIs stop writing scripts.
Instead they sit as a council: each AI (a different provider where possible) holds one seat with one job, reads the week's
evidence, proposes changes, argues for and against each other's proposals, and votes. Motions that pass are carried out
by this script, within safe limits. Anything outside those limits (prices, DM wording, turning features on or off,
anything with money or people) is never executed: it goes to the owner on Discord as a question.

Order of the day:
  0. Evidence pack: last 7 days per post (reach, watch, saves, shares, leads, keyword comments), day by day followers and
     leads, DM themes, sales-call learnings, follower requests, the weekly review, rule changes, guide and voice checks,
     and LAST WEEK'S COUNCIL DECISIONS with what happened after them (each decision named its own success measure).
  1. Opening statements: each seat analyses the evidence from its job and tables up to 2 motions, with the numbers.
  2. Evidence check (code, not AI): a motion whose numbers are not in the evidence pack is struck out.
  3. Debate: every seat argues for or against every motion.
  4. Vote, after reading the debate. A motion passes with a majority of the seats and at least 3 yes votes.
     The Guardian seat can veto on fact or risk grounds (wrong law, harm to people, selling, promises).
  5. Execution: passed motions are carried out (max 6). Minutes to bank/COUNCIL_LOG.md, orders to bank/COUNCIL_ORDERS.md,
     a short report to Discord. Next Sunday starts by judging these decisions against their success measures.

What the council can do by itself (motion types):
  SHIFT     move one step (0.5 pt) of posting share from one topic to another (once per council, floor 1%)
  PRIORITY  topics the writers fill first this month (max 3)
  ORDER     an instruction to the script writers for the week (e.g. "answer the 3 most asked DM questions on GST as reels")
  BAN       a pattern the writers must stop using (a hook style, a phrase, a format) with the evidence
  GUIDE     send a keyword guide back for a rewrite (the guide upgrade job redoes it)
  ASK_OWNER a question or proposal only the owner can decide (sent to Discord, never executed)
"""
import os, re, sys, json, time, datetime, collections, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ai_router, topics
from common import ROOT
B = "https://rl-kerala-autopilot.venturenavigatorworkshop.workers.dev"; UA = {"User-Agent": "Mozilla/5.0 (rl-kerala-reels council)"}
LOG, ORDERS = f"{ROOT}/bank/COUNCIL_LOG.md", f"{ROOT}/bank/COUNCIL_ORDERS.md"
TODAY = (datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)).date()
FLOOR, STEP = 0.01, 0.005
TESTS = [("2026-12-14", "2026-12-20", lambda d: (d - datetime.date(2026, 12, 14)).days % 2 == 0), ("2026-12-28", "2027-01-03", lambda d: True), ("2027-01-11", "2027-01-24", lambda d: True)]   # same as EXPERIMENTS in the worker
def is_test(d): return any(a <= str(d) <= b and f(d) for a, b, f in TESTS if f)
def judgment_day(d):
    """owner, 12 Dec: once a month. The first Sunday of the month that is not a test day (December: 13 Dec). Same rule as JUDGMENT in the worker."""
    if d < datetime.date(2026, 12, 13) or d.weekday() != 6 or is_test(d): return False
    if (d.year, d.month) == (2026, 12): return d == datetime.date(2026, 12, 13)
    e = d - datetime.timedelta(days=7)
    while e.month == d.month:
        if not is_test(e): return False
        e -= datetime.timedelta(days=7)
    return True
FORBID = re.compile(r"₹|\brs\.?\s*\d|price|fee|discount|offer|guarantee|promise|free consult|delete|unfollow|spam|mass dm|buy followers", re.I)

SEATS = [
    ("Growth", "You hold the GROWTH seat. Your job: reach, watch time, shares, saves, follower growth. Which topics, hooks, formats and post types grow the page, which waste slots."),
    ("Leads", "You hold the LEADS seat. Your job: money. Keyword comments, DMs, phone numbers, calls, meetings, closed deals against the monthly target. Reach that brings no leads is worth little to you."),
    ("Craft", "You hold the CRAFT seat. Your job: the reels themselves. Hooks in the first 2 seconds, story, Malayalam that sounds human, which formats people finish, what comments say they liked or didn't understand."),
    ("Guardian", "You hold the GUARDIAN seat. Your job: trust and safety. Facts must be right and current (rule changes, outdated reels, guide checks, voice quality), no selling, no promises, no prices, no harm to anyone's privacy. You may VETO a motion only on these grounds."),
    ("Skeptic", "You hold the SKEPTIC seat. Your job: stop bad decisions. Small samples, one lucky reel, numbers that don't support the claim, changes that undo last week's decision before it had time to work. Support only what the evidence carries."),
]
RULES = """Council rules: speak only from the EVIDENCE below; quote the exact numbers you rely on. Judge the month, not one lucky reel:
say when a sample is small. Never propose prices, fees, offers, promises, deleting anything, or automatic DMs. Business is a Kerala
page (@rejectionlist.kerala) making Malayalam reels on registration, GST, compliance, HR and funding, to get leads (people who
share a phone number for a call). Monthly target: Rs 1 lakh revenue."""
MOTION_SPEC = """Motion types (use exactly these):
{"type":"SHIFT","from":"<topic>","to":"<topic>"}            one step of posting share
{"type":"PRIORITY","topics":["<topic>",...]}                writers fill these first this month (max 3)
{"type":"ORDER","text":"<instruction to the script writers>"}
{"type":"BAN","text":"<pattern to stop using>"}
{"type":"GUIDE","keyword":"<KEYWORD>"}                       redo that DM guide
{"type":"ASK_OWNER","text":"<question/proposal for the owner>"}
Every motion also needs "why" (2 lines), "evidence" (the exact numbers from the evidence) and "measure" (how next month's council
will know if it worked, with a number)."""

def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))

def read(p, n=3000, tail=True):
    try: s = open(p).read()
    except Exception: return ""
    return s[-n:] if tail else s[:n]

def evidence():
    parts = []
    try:
        ins = get(B + "/public/insights"); posts = [p for p in ins.get("posts", []) if p.get("kind") != "story"]
        now = time.time()
        def age(p):
            try: return now - datetime.datetime.fromisoformat(p["posted_at"].replace("Z", "+00:00")).timestamp()
            except Exception: return 1e12
        wk = [p for p in posts if age(p) < 31 * 86400]   # monthly council: the last 30 days
        g = collections.defaultdict(lambda: [0, 0, 0, 0, 0])
        for p in wk:
            x = g[p.get("topic") or "co"]; x[0] += 1; x[1] += p.get("reach") or 0; x[2] += p.get("leads") or 0; x[3] += p.get("keyword_comments") or 0; x[4] += (p.get("shares") or 0) + (p.get("saved") or 0)
        parts.append("TOPICS, last 30 days (topic: reels / total reach / leads / keyword comments / shares+saves):\n" + "\n".join(f"{t}: {v[0]} / {v[1]} / {v[2]} / {v[3]} / {v[4]}" for t, v in sorted(g.items(), key=lambda kv: -kv[1][1])))
        best = sorted(wk, key=lambda p: -(p.get("reach") or 0))
        fmt = lambda p: f"{p.get('id')} [{p.get('topic')}, {p.get('kind')}/{p.get('layout') or p.get('scene') or '-'}{', trial' if p.get('trial') else ''}] reach {p.get('reach')}, watch {p.get('avg_watch_s')} s, shares {p.get('shares') or 0}, saves {p.get('saved') or 0}, DMs {p.get('dms') or 0}, leads {p.get('leads') or 0}, keyword comments {p.get('keyword_comments') or 0}"
        parts.append("BEST 8 POSTS OF THE MONTH:\n" + "\n".join(fmt(p) for p in best[:8]))
        parts.append("WORST 8 POSTS OF THE MONTH:\n" + "\n".join(fmt(p) for p in best[-8:]))
        kinds = collections.Counter(); kr = collections.Counter()
        for p in wk: k = (p.get("kind") or "?") + "/" + str(p.get("layout") or p.get("scene") or "-"); kinds[k] += 1; kr[k] += p.get("reach") or 0
        parts.append("BY FORMAT (format: posts / average reach): " + ", ".join(f"{k}: {kinds[k]} / {kr[k] // max(1, kinds[k])}" for k in kinds))
    except Exception as e: parts.append(f"(post numbers unavailable: {str(e)[:80]})")
    try:
        rows = [json.loads(x) for x in open(f"{ROOT}/ops/logs/daily.jsonl")][-31:]
        parts.append("DAY BY DAY (date: leads / keyword comments / median reach / followers):\n" + "\n".join(f"{r['date']}: {r.get('leads_1d')} / {r.get('keyword_comments_1d', 0)} / {r.get('median_reach')} / {r.get('followers')}" for r in rows))
    except Exception: pass
    for title, path, n in (("WEEKLY REVIEW (this morning)", "bank/INSIGHTS.md", 2200), ("TARGET / PRIORITY", "bank/PRIORITY.json", 600), ("DM THEMES", "bank/DM_INSIGHTS.md", 1800),
                           ("SALES CALL LEARNINGS", "bank/MEETING_LEARNINGS.md", 1200), ("FOLLOWER REQUESTS", "bank/FOLLOWER_REQUESTS.md", 1000),
                           ("RULE CHANGES", "bank/FACT_UPDATES.md", 1200), ("GUIDE UPGRADE LOG", "bank/GUIDE_UPGRADE_LOG.md", 1000),
                           ("POSTING EXPERIMENTS", "bank/EXPERIMENTS.md", 1200), ("CURRENT LESSONS", "bank/LESSONS.md", 1200)):
        t = read(f"{ROOT}/{path}", n)
        if t.strip(): parts.append(f"{title}:\n{t}")
    try:
        cr = get(B + "/public/content_requests")[-10:]
        if cr: parts.append("CONTENT REQUESTS FROM COMMENTS/DMS:\n" + "\n".join("- " + c["text"][:160] for c in cr))
    except Exception: pass
    last = read(LOG, 3500)
    parts.append("LAST MONTH'S COUNCIL (judge these decisions against their measures):\n" + (last if last.strip() else "none: this is the first council"))
    return "\n\n".join(parts)

def seat_providers():
    av = ai_router.available(); out = []
    for k, seat in enumerate(SEATS): out.append((seat, av[k % len(av)] if av else None))
    return out

def ask(prov, system, user, tokens=2500):
    tries = ([prov] if prov else []) + [p for p in ai_router.available() if p != prov]
    for p in tries[:3]:
        try:
            out, used, _ = ai_router.chat([{"role": "system", "content": system}, {"role": "user", "content": user}], only=[p], max_tokens=tokens, temperature=0.5)
            return (out if isinstance(out, dict) else json.loads(out)), used
        except Exception: continue
    return None, None

NUM = re.compile(r"\d[\d,.]*")
def evidence_ok(m, ev):
    """every number a motion relies on must appear in the evidence pack (nobody argues from invented numbers).
    SHIFT and PRIORITY must rest on numbers; ORDER / BAN / GUIDE may rest on what people said (DM themes, comments)."""
    ev_n = set(x.replace(",", "").rstrip(".") for x in NUM.findall(ev))
    nums = [x.replace(",", "").rstrip(".") for x in NUM.findall(str(m.get("evidence", "")))]
    if not nums: return m["type"] in ("ORDER", "BAN", "GUIDE") and len(str(m.get("evidence", ""))) >= 15
    return all(x in ev_n for x in nums)

def valid(m):
    t = m.get("type")
    if t == "SHIFT": return m.get("from") in topics.SHARE and m.get("to") in topics.SHARE and m["from"] != m["to"]
    if t == "PRIORITY": return isinstance(m.get("topics"), list) and 0 < len(m["topics"]) <= 3 and all(x in topics.SHARE for x in m["topics"])
    if t in ("ORDER", "BAN"): return 15 <= len(str(m.get("text", ""))) <= 400 and not FORBID.search(m["text"])
    if t == "GUIDE": return bool(re.fullmatch(r"[A-Z0-9]{2,20}", str(m.get("keyword", ""))))
    if t == "ASK_OWNER": return 10 <= len(str(m.get("text", ""))) <= 500
    return False

def label(m):
    t = m["type"]
    return {"SHIFT": lambda: f"Move posting share {m['from']} → {m['to']}", "PRIORITY": lambda: "Writers first: " + ", ".join(m["topics"]),
            "ORDER": lambda: "Order to writers: " + m["text"], "BAN": lambda: "Stop: " + m["text"], "GUIDE": lambda: f"Rewrite DM guide {m['keyword']}",
            "ASK_OWNER": lambda: "Ask the owner: " + m["text"]}[t]()

def execute(passed):
    done = []; orders = []; shifted = False
    for m in passed:
        t = m["type"]
        try:
            if t == "SHIFT" and not shifted:
                sh = dict(topics.SHARE)
                if sh[m["from"]] - STEP < FLOOR: done.append(f"not done ({m['from']} already at the floor)"); continue
                sh[m["from"]] = round(sh[m["from"]] - STEP, 4); sh[m["to"]] = round(sh[m["to"]] + STEP, 4)
                tp = f"{ROOT}/factory/topics.py"; s = open(tp).read()
                s = re.sub(r"SHARE = \{[^}]*\}", "SHARE = {" + ", ".join(f'"{k}": {v}' for k, v in sh.items()) + "}", s, count=1); open(tp, "w").write(s)
                wp = f"{ROOT}/worker/src/index.js"; w = open(wp).read()
                w = re.sub(r"const REEL_SHARE = \{[^}]*\}", "const REEL_SHARE = { " + ", ".join(f"{k}: {v}" for k, v in sh.items()) + " }", w, count=1); open(wp, "w").write(w)
                shifted = True; done.append("done")
            elif t == "PRIORITY":
                p = f"{ROOT}/bank/PRIORITY.json"
                try: P = json.load(open(p))
                except Exception: P = {}
                P["behind"] = m["topics"] + [x for x in P.get("behind", []) if x not in m["topics"]]; P["council"] = {"topics": m["topics"], "date": str(TODAY)}
                json.dump(P, open(p, "w"), ensure_ascii=False, indent=1); done.append("done")
            elif t in ("ORDER", "BAN"):
                orders.append(("DO: " if t == "ORDER" else "STOP: ") + m["text"]); done.append("done")
            elif t == "GUIDE":
                p = f"{ROOT}/worker/src/guides_v2.json"; g = json.load(open(p)) if os.path.exists(p) else {}
                if m["keyword"] in g and g[m["keyword"]].get("topic") != "co":
                    g[m["keyword"]]["at"] = "2000-01-01"; json.dump(g, open(p, "w"), ensure_ascii=False, indent=1); done.append("done (redone in the next guide run)")
                else: done.append("not done (hand-written guide or not upgraded yet)")
            elif t == "ASK_OWNER": done.append("sent to the owner")
            else: done.append("not done")
        except Exception as e: done.append(f"failed: {str(e)[:60]}")
    if orders:
        open(ORDERS, "w").write(f"# Council orders, Judgment Day {TODAY} (valid until the next council)\n" + "\n".join("- " + o for o in orders) + "\n")
    elif os.path.exists(ORDERS) and f"{TODAY}" not in open(ORDERS).read():
        open(ORDERS, "w").write("")   # last week's orders expire
    return done

# 18 Dec (owner): "the council must never skip; if it takes long let it take longer, continue after a break or the next day,
# but reach a decision before the week is over". So:
#  - Any run (Sunday schedule, the 3-hourly catch-up schedule, a self-restart, a manual run) first looks for a PENDING council:
#    the latest Judgment Day of the last 7 days that has no minutes yet (minutes of a later council also count).
#  - Every step is saved to bank/COUNCIL_STATE.json right after each AI answer (the workflow commits it even when the run
#    fails or times out), so the next run continues exactly where the last one stopped. The evidence is frozen on the first run.
#  - A run stops itself after COUNCIL_BUDGET_MIN minutes (default 300; GitHub's hard job limit is 360) and the workflow
#    starts the next run after a 10-minute break. Seats that failed are asked again in the next run.
#  - Inside a run, absent seats are asked again up to 4 times, 2.5 min apart. A stage moves on without a seat only when at
#    least 3 seats answered (quorum) and the stage was tried in 3 runs or it is day 5+. A motion passes with 3+ votes, 3+ yes
#    and a majority. Day 6 is final: the council concludes with whatever it has (fewer than 3 voters: majority with 2+ yes),
#    and if no AI answered at all the minutes record "no changes this month" and the owner is told on Discord.
STATE = f"{ROOT}/bank/COUNCIL_STATE.json"
BUDGET = float(os.environ.get("COUNCIL_BUDGET_MIN", "300")) * 60
T0 = time.time()
class OutOfTime(Exception): pass

def held(d):
    """minutes exist for Judgment Day d or for any later council"""
    log = open(LOG).read() if os.path.exists(LOG) else ""
    return any(x >= str(d) for x in re.findall(r"^## Judgment Day (\d{4}-\d{2}-\d{2})", log, re.M))

def pending(today):
    for k in range(0, 7):
        d = today - datetime.timedelta(days=k)
        if judgment_day(d): return None if held(d) else d
    return None

def load_state(jday):
    try:
        st = json.load(open(STATE))
        if st.get("jday") == str(jday) and not st.get("done"): return st
    except Exception: pass
    return {"jday": str(jday), "runs": 0, "started": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), "stage": "statements",
            "speeches": {}, "motions": [], "debate": {}, "votes": {}, "vetoes": {}, "tries": {}}

def save(st):
    json.dump(st, open(STATE, "w"), ensure_ascii=False, indent=1)

def out(**kw):   # tells the workflow whether another run is needed
    f = os.environ.get("GITHUB_OUTPUT")
    if f:
        with open(f, "a") as h:
            for k, v in kw.items(): h.write(f"{k}={v}\n")

def main():
    global TODAY
    jday = pending(TODAY)
    if not jday and os.environ.get("FORCE_COUNCIL"):   # owner's manual run: continue an unfinished forced council, else hold one today
        try:
            st0 = json.load(open(STATE)); jday = datetime.date.fromisoformat(st0["jday"]) if not st0.get("done") else TODAY
        except Exception: jday = TODAY
        if held(jday) and jday == TODAY: print(f"a council was already held on {jday}"); out(more="false"); return
    if not jday: print(f"{TODAY}: no council pending (last 7 days)"); out(more="false"); return
    age = (TODAY - jday).days
    relaxed, final = age >= 5, age >= 6
    TODAY = jday
    st = load_state(jday); st["runs"] += 1; save(st)
    print(f"council of Judgment Day {jday}: run {st['runs']}, stage {st['stage']}, day {age} of 6" + (" (FINAL: must conclude)" if final else " (deadline mode)" if relaxed else ""), flush=True)
    if "ev" not in st: st["ev"] = evidence(); save(st)
    ev = st["ev"]
    seats = seat_providers()
    try:
        finish = run_stages(st, ev, seats, relaxed, final)
    except OutOfTime:
        save(st); print(f"time budget used: saved at stage {st['stage']}; the next run continues", flush=True); out(more="true"); return
    if not finish:
        save(st); print(f"stage {st['stage']} still has absent seats; the next run asks them again", flush=True); out(more="true"); return
    conclude(st, seats)
    st["done"] = True; save(st); out(more="false")

def tick():
    if time.time() - T0 > BUDGET: raise OutOfTime()

QUORUM = 3
def stage_done(st, stage, answered, seats, relaxed, final=False):
    """a stage is complete when every seat answered. Seats that keep failing are let go only when at least 3 seats (the
    quorum) answered AND (3 runs tried that stage, or deadline mode from day 5). On the final day any answer is enough."""
    st["tries"][stage] = st["tries"].get(stage, 0) + 1
    if len(answered) == len(seats): return True
    if final: return True
    if (relaxed or st["tries"][stage] >= 3) and len(answered) >= QUORUM: return True
    return False

ROUNDS, PAUSE = 4, 150   # 18 Dec: inside one run, absent seats are asked again up to 4 times, 2.5 min apart (rate limits clear)
def rounds(seats, have, ask_seat):
    """ask every seat that has not answered yet; repeat for absent seats after a pause, within the time budget"""
    for r in range(ROUNDS):
        todo = [(sj, p) for sj, p in seats if sj[0] not in have]
        if not todo: return
        if r:
            if time.time() - T0 + PAUSE > BUDGET: raise OutOfTime()
            print(f"  {len(todo)} seat(s) absent; asking again in {PAUSE} s", flush=True); time.sleep(PAUSE)
        for (name, job), prov in todo:
            tick(); ask_seat(name, job, prov)

def run_stages(st, ev, seats, relaxed, final):
    if not seats or not seats[0][1]:
        if final: st["stage"] = "conclude"; st["no_ai"] = True; return True
        print("no AI available right now", flush=True); return False
    print(f"council of {len(seats)}: " + ", ".join(f"{s[0]}={p}" for s, p in seats), flush=True)
    if st["stage"] == "statements":   # 1. opening statements + motions
        def seat_statement(name, job, prov):
            o, used = ask(prov, f"{job}\n{RULES}\n{MOTION_SPEC}", f"EVIDENCE:\n{ev}\n\nGive your opening statement: 3-5 lines of analysis from your seat (exact numbers), then table at most 2 motions. "
                          'Return JSON {"statement":"...","motions":[...]}')
            if not o: return
            st["speeches"][name] = [used, str(o.get("statement", ""))[:900]]
            for m in (o.get("motions") or [])[:2]:
                if isinstance(m, dict) and valid(m): m["by"] = name; st["motions"].append(m)
            save(st)
        rounds(seats, st["speeches"], seat_statement)
        if not stage_done(st, "statements", st["speeches"], seats, relaxed, final): return False
        # 2. evidence check + de-duplication (code, instant)
        seen, table, struck = set(), [], []
        for m in st["motions"]:
            key = (m["type"], json.dumps({k: v for k, v in m.items() if k in ("from", "to", "topics", "keyword")}, sort_keys=True), str(m.get("text", ""))[:40].lower())
            if key in seen: continue
            seen.add(key)
            if m["type"] != "ASK_OWNER" and not evidence_ok(m, ev): struck.append(m); continue
            table.append(m)
        for k, m in enumerate(table, 1): m["n"] = k
        st["table"], st["struck"] = table, struck; st["stage"] = "debate" if table else "conclude"; save(st)
        print(f"{len(table)} motion(s) on the table, {len(struck)} struck for numbers not in the evidence", flush=True)
    table = st.get("table", [])
    listing = "\n".join(f"#{m['n']} ({m['by']}) {label(m)} | why: {m.get('why','')} | evidence: {m.get('evidence','')} | measure: {m.get('measure','')}" for m in table)
    stxt = "\n".join(f"{n} ({p}): {s}" for n, (p, s) in st["speeches"].items())
    if st["stage"] == "debate":   # 3. debate
        def seat_debate(name, job, prov):
            o, _ = ask(prov, f"{job}\n{RULES}", f"EVIDENCE:\n{ev}\n\nOPENING STATEMENTS:\n{stxt}\n\nMOTIONS:\n{listing}\n\nArgue for or against EVERY motion from your seat, 1-2 lines each, with numbers. "
                        'Return JSON {"positions":[{"motion":1,"stance":"support|oppose","argument":"..."}]}')
            if not o: return
            st["debate"][name] = [[x.get("motion"), x.get("stance"), str(x.get("argument", ""))[:300]] for x in (o.get("positions") or []) if isinstance(x, dict)]
            save(st)
        rounds(seats, st["debate"], seat_debate)
        if not stage_done(st, "debate", st["debate"], seats, relaxed, final): return False
        st["stage"] = "vote"; save(st)
    if st["stage"] == "vote":   # 4. vote
        dtxt = "\n".join(f"{n} on #{mn}: {s} - {a}" for n, xs in st["debate"].items() for mn, s, a in xs)
        def seat_vote(name, job, prov):
            extra = ' You may also veto: "veto":[{"motion":n,"reason":"..."}] (fact or risk grounds only).' if name == "Guardian" else ""
            o, _ = ask(prov, f"{job}\n{RULES}", f"MOTIONS:\n{listing}\n\nDEBATE:\n{dtxt}\n\nNow vote yes or no on every motion, after weighing the debate.{extra} "
                        'Return JSON {"votes":[{"motion":1,"vote":"yes|no"}]' + (',"veto":[]' if name == "Guardian" else "") + "}", tokens=1200)
            v_ok = o and any(isinstance(v, dict) and str(v.get("vote", "")).lower() in ("yes", "no") for v in (o.get("votes") or []))
            if not v_ok: return   # an answer without a single valid vote counts as absent
            st["votes"][name] = {str(v.get("motion")).lstrip("#"): v["vote"].lower() for v in (o.get("votes") or []) if isinstance(v, dict) and str(v.get("vote", "")).lower() in ("yes", "no")}
            if name == "Guardian":
                for v in (o.get("veto") or []):
                    if isinstance(v, dict): st["vetoes"][str(v.get("motion")).lstrip("#")] = str(v.get("reason", ""))[:200]
            save(st)
        rounds(seats, st["votes"], seat_vote)
        if not stage_done(st, "vote", st["votes"], seats, relaxed, final): return False
        st["stage"] = "conclude"; save(st)
    return True

def conclude(st, seats):
    table, struck = st.get("table", []), st.get("struck", [])
    relaxed = (TODAY_REAL() - TODAY).days >= 5
    passed, results = [], []
    for m in table:
        vs = {name: v[str(m["n"])] for name, v in st["votes"].items() if str(m["n"]) in v}
        yes = sum(1 for x in vs.values() if x == "yes"); n = len(vs)
        # normal: at least 3 votes and 3 yes; deadline mode (absent seats let go): majority of the votes cast and at least 2 yes
        # normal: at least 3 votes, at least 3 yes and a majority. Only when the final day came with fewer than 3 voters:
        # a majority of the votes cast with at least 2 yes (1 voter alone never passes anything)
        ok = (n >= 3 and yes >= 3 and yes * 2 > n) or (relaxed and n < 3 and yes >= 2 and yes * 2 > n)
        ok = ok and str(m["n"]) not in st["vetoes"]
        why = f"{yes}/{n} yes" + (f", VETO: {st['vetoes'][str(m['n'])]}" if str(m["n"]) in st["vetoes"] else "")
        results.append((m, ok, why))
        if ok and len(passed) < 6: passed.append(m)
    done = execute(passed)   # 5. execute
    asks = [m for m in passed if m["type"] == "ASK_OWNER"]
    speeches = [(n, p, s) for n, (p, s) in st["speeches"].items()] + [(name, None, "(absent)") for (name, _), _ in seats if name not in st["speeches"]]
    stxt = "\n".join(f"{n} ({p}): {s}" for n, p, s in speeches)
    summary = ""
    if not st.get("no_ai") and seats and seats[0][1]:
        try:
            o, _ = ask(seats[0][1], "You are the council's clerk. Plain English for a busy business owner.",
                       f"STATEMENTS:\n{stxt}\n\nRESULTS:\n" + "\n".join(f"#{m['n']} {label(m)}: {'PASSED' if ok else 'REJECTED'} ({w})" for m, ok, w in results) +
                       '\n\nWrite 4-6 lines: what the council saw this month, what it decided and why, and the main disagreement. Return JSON {"summary":"..."}', tokens=800)
            summary = str((o or {}).get("summary", "")).strip()
        except Exception: summary = ""
    if st.get("no_ai"): summary = "No AI provider answered for 6 days, so the council could not debate. Decision: no changes this month; everything stays as it is."
    late = f"Held {st['started']} to {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())} in {st['runs']} run(s)" + (f" (Judgment Day was {TODAY})" if TODAY_REAL() != TODAY else "")
    lines = [f"\n## Judgment Day {TODAY}", late, f"Seats: " + ", ".join(f"{n} ({p or 'absent'})" for n, p, _ in speeches), "", summary, "", "### Statements"] + [f"- **{n}**: {s}" for n, _, s in speeches]
    lines += ["", "### Motions"]
    for m, ok, w in results:
        res = "PASSED" if ok else "REJECTED"
        if ok and m in passed: res += f" → {done[passed.index(m)]}"
        lines.append(f"- #{m['n']} {label(m)} — {res} ({w}). Measure: {m.get('measure', '')}")
    if struck: lines.append("- Struck (numbers not in the evidence): " + "; ".join(label(m) for m in struck))
    with open(LOG, "a") as f: f.write("\n".join(lines) + "\n")
    msg = f"⚖️ **Judgment Day {TODAY}: the AI council met** ({sum(1 for x in speeches if x[1])} of {len(speeches)} seats, {len(table)} motions; {st['runs']} run(s))\n" + (summary + "\n\n" if summary else "")
    msg += "\n".join(f"{'✅' if ok else '❌'} {label(m)[:160]} ({w})" for m, ok, w in results) or ("" if st.get("no_ai") else "No motion survived the evidence check: no changes this month.")
    if asks: msg += "\n\n🙋 **The council needs your decision:**\n" + "\n".join("• " + m["text"] for m in asks)
    msg += "\n\nFull minutes: bank/COUNCIL_LOG.md"
    print(msg)
    try:
        from discord_send import send
        send(msg[:1990])
    except Exception as e: print("discord:", e)

def TODAY_REAL():
    return (datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)).date()

if __name__ == "__main__":
    main()
