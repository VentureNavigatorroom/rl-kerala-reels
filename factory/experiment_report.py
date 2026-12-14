"""Posting-frequency tests (owner, 10 Dec 2026). Compares, period by period:
  baseline (normal, 7-13 Dec) | TEST 1 alternate days, 1 reel (14-20 Dec) | normal (21-27 Dec) | TEST 2 one reel a day (28 Dec-3 Jan) | normal after (4-10 Jan)
Per period: posts, total reach, reach per reel (median), watch time, likes, comments, shares + saves, keyword comments, DMs,
leads, and followers (start, end, gain per day). Post numbers come from the worker's judged insights (each post is measured
at 2+ days old, so the last days of a period fill in later); followers from ops/logs/daily.jsonl.
Writes bank/EXPERIMENTS.md (the analysis log in git) and posts a summary to Discord. Run daily by the ops-monitor workflow
from 14 Dec to 14 Jan."""
import os, json, datetime, statistics as S, urllib.request, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.environ.get("WORKER_URL", "https://rl-kerala-autopilot.venturenavigatorworkshop.workers.dev")
PERIODS = [("Baseline (normal)", "2026-12-07", "2026-12-13"), ("TEST 1: 1 reel, alternate days", "2026-12-14", "2026-12-20"),
           ("Normal week", "2026-12-21", "2026-12-27"), ("TEST 2: 1 reel every day", "2026-12-28", "2027-01-03"),
           ("Normal after", "2027-01-04", "2027-01-10"), ("TEST 3: 1 reel on the 4 best days (data)", "2027-01-11", "2027-01-17"),
           ("TEST 4: 1 reel every day at the best hour (data)", "2027-01-18", "2027-01-24"), ("Normal after tests 3-4", "2027-01-25", "2027-01-31")]

def run():
    today = datetime.date.today().isoformat()
    if not ("2026-12-14" <= today <= "2027-02-04"): return "experiments: not running today"
    ins = json.load(urllib.request.urlopen(urllib.request.Request(B + "/public/insights", headers={"User-Agent": "Mozilla/5.0"}), timeout=90))
    posts = ins.get("posts", [])
    days = [json.loads(l) for l in open(f"{ROOT}/ops/logs/daily.jsonl") if l.strip()]
    fol = {d["date"]: d.get("followers") for d in days if d.get("followers")}
    rows = []
    for name, a, b in PERIODS:
        if a > today: rows.append((name, a, b, None)); continue
        P = [p for p in posts if a <= (p.get("posted_at") or "")[:10] <= b]
        R = [p for p in P if p.get("reach") is not None]
        n_days = (min(datetime.date.fromisoformat(b), datetime.date.fromisoformat(today)) - datetime.date.fromisoformat(a)).days + 1
        f0 = fol.get((datetime.date.fromisoformat(a) - datetime.timedelta(days=1)).isoformat()) or fol.get(a)
        f1 = fol.get(b) or (fol.get(max(k for k in fol if k <= b)) if any(k <= b for k in fol) else None)
        sm = lambda k: sum(p.get(k) or 0 for p in R)
        rows.append((name, a, b, dict(posts=len(P), measured=len(R), reach=sm("reach"), reach_med=int(S.median([p["reach"] for p in R])) if R else 0,
                     watch=round(S.median([p["avg_watch_s"] for p in R if p.get("avg_watch_s")]), 1) if any(p.get("avg_watch_s") for p in R) else None,
                     likes=sm("likes"), comments=sm("comments"), shares_saves=sm("shares") + sm("saved"), kw=sm("keyword_comments"), dms=sm("dms"), leads=sm("leads"),
                     f0=f0, f1=f1, f_day=round((f1 - f0) / n_days, 1) if f0 and f1 else None, days=n_days)))
    L = [f"# Posting-frequency tests (updated {today})", "", "Owner's question: does posting 1 reel on alternate days, or 1 reel a day, change reach, engagement and follower growth compared with our normal volume? Reach and engagement are measured when each post is 2+ days old, so a period's last days fill in later. Decide after 12 Jan.", "",
         "| Period | Dates | Posts (measured) | Total reach | Reach per post (median) | Watch s | Likes | Comments | Shares+saves | Keyword comments | DMs | Leads | Followers start → end | Followers/day |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for name, a, b, r in rows:
        if not r: L.append(f"| {name} | {a} → {b} | not started | | | | | | | | | | | |"); continue
        L.append(f"| {name} | {a} → {b} | {r['posts']} ({r['measured']}) | {r['reach']:,} | {r['reach_med']:,} | {r['watch'] or '-'} | {r['likes']} | {r['comments']} | {r['shares_saves']} | {r['kw']} | {r['dms']} | {r['leads']} | {r['f0'] or '?'} → {r['f1'] or '?'} | {r['f_day'] if r['f_day'] is not None else '?'} |")
    L += ["", "How to read it: 'Total reach' shows what the account loses or keeps with far fewer posts; 'Reach per post' shows whether each reel does better when it is alone; 'Followers/day' is the growth comparison. Test reels: 21:10 IST, 3D two-person format, best-reach topics rotated, no trial reels, nothing else posted except thank-you / correction reels."]
    open(f"{ROOT}/bank/EXPERIMENTS.md", "w").write("\n".join(L) + "\n")
    msg = ["🧪 Posting test results so far (reach per post = median; numbers fill in as posts reach 2 days old):"]
    for name, a, b, r in rows:
        if r: msg.append(f"• {name} ({a[5:]}→{b[5:]}): {r['posts']} posts, reach {r['reach']:,} total / {r['reach_med']:,} per post, likes {r['likes']}, comments {r['comments']}, shares+saves {r['shares_saves']}, leads {r['leads']}, followers {r['f_day'] if r['f_day'] is not None else '?'}/day")
    msg.append("Full table: bank/EXPERIMENTS.md in the repo.")
    try:
        from discord_send import send; send("\n".join(msg))
    except Exception as e: print("discord failed", e)
    return f"experiments: report updated ({sum(1 for r in rows if r[3])} periods)"

if __name__ == "__main__": print(run())
