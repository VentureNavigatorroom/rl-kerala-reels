"""Best posting hour for the test reels (owner, 14 Dec: "check the data from the beginning, decide the timing and fix it;
before the second test do this again with the new and old data together").
Uses every reel ever posted with reach numbers (from the first post, 12 Nov). Each reel is compared with the other reels
posted the SAME day (reach / that day's median), so a strong or weak day doesn't decide the hour. An hour needs at least
MIN_N reels to be chosen. The winner is written into the worker (EXP_TIME) and to bank/BEST_TIME.md with the full table,
and Discord is told. Runs on 27 Dec before test 2 and on 10 Jan before tests 3-4 (workflow best-time.yml); can be run any time.
It also picks the 4 best days of the week for test 3."""
import os, re, sys, json, statistics as S, collections, urllib.request, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT
B = "https://rl-kerala-autopilot.venturenavigatorworkshop.workers.dev"; MIN_N = int(os.environ.get("BEST_TIME_MIN_N", "60"))

def main():
    d = json.load(urllib.request.urlopen(urllib.request.Request(B + "/public/insights", headers={"User-Agent": "Mozilla/5.0"}), timeout=90))
    P = [p for p in d["posts"] if p.get("posted_at") and p.get("reach") is not None and p.get("kind") not in ("story", "shoutout")]
    day = collections.defaultdict(list)
    for p in P: day[p["posted_at"][:10]].append(p["reach"])   # posted_at is already India time
    med = {k: S.median(v) for k, v in day.items() if len(v) >= 3}
    rel, raw, sh = collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(list)
    for p in P:
        k = p["posted_at"][:10]
        if med.get(k): h = int(p["posted_at"][11:13]); rel[h].append(p["reach"] / med[k]); raw[h].append(p["reach"]); sh[h].append((p.get("shares") or 0) + (p.get("saved") or 0))
    rows = [(h, len(rel[h]), S.median(rel[h]), S.median(raw[h]), sum(sh[h]) / len(sh[h])) for h in sorted(rel)]
    ok = [r for r in rows if r[1] >= MIN_N]
    best = max(ok, key=lambda r: (round(r[2], 2), r[4]))
    first, last = min(p["posted_at"] for p in P)[:10], max(p["posted_at"] for p in P)[:10]
    wp = f"{ROOT}/worker/src/index.js"; w = open(wp).read()
    old = re.search(r"EXP_TIME = \[(\d+), (\d+)\]", w); old_h = int(old.group(1))
    if best[0] != old_h:
        w = re.sub(r"EXP_TIME = \[\d+, \d+\]", f"EXP_TIME = [{best[0]}, 10]", w, count=1)
        w = re.sub(r'one " \+ t \+ " reel at \d\d:10"', f'one " + t + " reel at {best[0]:02d}:10"', w, count=1); open(wp, "w").write(w)
    tab = "\n".join(f"| {h:02d}:00 | {n} | {r:.2f}x | {int(m)} | {s:.1f} |{' **chosen**' if h == best[0] else ''}{' (too few reels)' if n < MIN_N else ''}" for h, n, r, m, s in rows)
    md = (f"# Best posting hour ({datetime.date.today()})\nData: {len(P)} reels, {first} to {last} (every reel with reach numbers since the first post).\n"
          f"Each reel's reach is compared with the median of the reels posted the same day. Hours need {MIN_N}+ reels.\n\n"
          f"| Hour (IST) | Reels | Reach vs same day | Median reach | Shares+saves |\n|---|---|---|---|---|\n{tab}\n\n"
          f"Chosen: {best[0]:02d}:10 (was {old_h:02d}:10).\n")
    # 14 Dec (owner): the data also picks the DAYS for test 3 (1 reel on 4 days of 11-17 Jan). Each normal day (20+ reels) is
    # compared with the median day of its own week, so growth over the weeks doesn't favour later days.
    dd = {k: (S.median(v), len(v), datetime.date.fromisoformat(k)) for k, v in day.items() if len(v) >= 20}
    wk = collections.defaultdict(list)
    for k, (m, n, dt) in dd.items(): wk[dt.isocalendar()[:2]].append(m)
    wmed = {w: S.median(v) for w, v in wk.items() if len(v) >= 3}
    dow = collections.defaultdict(list)
    for k, (m, n, dt) in dd.items():
        w = dt.isocalendar()[:2]
        if w in wmed: dow[dt.weekday()].append(m / wmed[w])
    NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    drows = sorted(((d_, len(v), S.median(v)) for d_, v in dow.items()), key=lambda r: -r[2])
    best4 = sorted(r[0] for r in drows[:4]) if len(drows) >= 4 else [0, 2, 4, 6]
    js = [(d_ + 1) % 7 for d_ in best4]   # Python Mon=0 -> JS Sun=0
    w = open(wp).read(); w = re.sub(r"const EXP3_DAYS = \[[^\]]*\];", f"const EXP3_DAYS = {json.dumps(js)};", w, count=1); open(wp, "w").write(w)
    md += ("\n## Best days (for test 3)\nEach day with 20+ reels, compared with the median day of the same week.\n\n| Day | Days in data | Reach vs same week |\n|---|---|---|\n" +
           "\n".join(f"| {NAMES[d_]} | {n} | {r:.2f}x |{' **chosen**' if d_ in best4 else ''}" for d_, n, r in drows) +
           f"\n\nTest 3 posting days: {', '.join(NAMES[d_] for d_ in best4)}.\n")
    open(f"{ROOT}/bank/BEST_TIME.md", "w").write(md); print(md)
    top = sorted(ok, key=lambda r: -r[2])[:3]
    msg = (f"⏰ Best posting hour from {len(P)} reels ({first} to {last}): **{best[0]:02d}:10** "
           f"({'unchanged' if best[0] == old_h else f'changed from {old_h:02d}:10'}). Top hours: " + ", ".join(f"{h:02d}:00 {r:.2f}x ({n} reels)" for h, n, r, _, _ in top) + ". Test 3 days: " + ", ".join(NAMES[d_] for d_ in best4) + ". Table: bank/BEST_TIME.md")
    try:
        from discord_send import send
        send(msg)
    except Exception: pass

if __name__ == "__main__": main()
