"""Weekly growth review without Claude (4 Dec). Run Sundays by .github/workflows/weekly-review.yml.
Computes the last 7 days vs the 7 before from /public/insights, ranks topics by leads, then reach, per reel, moves posting share
from the two weakest to the two strongest topics (0.5 point each, never below the floor), keeps REEL_SHARE (worker) and SHARE
(topics.py) identical and summing to 1.0, writes the review into bank/INSIGHTS.md and sends a Discord summary. A free AI writes the
summary text; the numbers and the changes are plain code.
"""
import os, re, sys, json, time, datetime, urllib.request, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import topics
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
B = "https://rl-kerala-autopilot.venturenavigatorworkshop.workers.dev"
UA = {"User-Agent": "Mozilla/5.0 (rl-kerala-reels weekly)"}
FLOOR, STEP = 0.01, 0.005

def main():
    posts = json.load(urllib.request.urlopen(urllib.request.Request(B + "/public/insights", headers=UA), timeout=60)).get("posts", [])
    now = time.time(); day = 86400
    def age(p):
        try: return now - datetime.datetime.fromisoformat(p["posted_at"].replace("Z", "+00:00")).timestamp()
        except Exception: return 1e12
    wk = [p for p in posts if 2.5 * day < age(p) < 9.5 * day]; prev = [p for p in posts if 9.5 * day <= age(p) < 16.5 * day]
    def agg(L):
        g = collections.defaultdict(lambda: [0, 0, 0, 0])
        for p in L: x = g[p.get("topic") or "co"]; x[0] += 1; x[1] += p.get("reach") or 0; x[2] += p.get("leads") or 0; x[3] += p.get("keyword_comments") or 0
        return g
    A, P = agg(wk), agg(prev)
    tot = lambda g, i: sum(v[i] for v in g.values())
    lines = [f"Week reach {tot(A,1):,} vs {tot(P,1):,} before; reels {tot(A,0)} vs {tot(P,0)}; leads {tot(A,2)} vs {tot(P,2)}; keyword comments {tot(A,3)} vs {tot(P,3)}"]
    elig = {t: v for t, v in A.items() if v[0] >= 15 and t in topics.SHARE}
    score = {t: (v[2] / max(1, v[1]) * 1000 * 50 + v[1] / v[0]) for t, v in elig.items()}   # leads count far more than reach
    ranked = sorted(score, key=score.get)
    changes = []
    if len(ranked) >= 6:
        sh = dict(topics.SHARE)
        for weak, strong in zip(ranked[:2], ranked[::-1][:2]):
            if sh[weak] - STEP >= FLOOR: sh[weak] = round(sh[weak] - STEP, 4); sh[strong] = round(sh[strong] + STEP, 4); changes.append(f"{weak} → {strong}")
        d = round(1 - sum(sh.values()), 4); sh["co"] = round(sh["co"] + d, 4)
        if changes:
            tp = f"{ROOT}/factory/topics.py"; s = open(tp).read()
            s = re.sub(r"SHARE = \{[^}]*\}", "SHARE = {" + ", ".join(f'"{k}": {v}' for k, v in sh.items()) + "}", s, count=1); open(tp, "w").write(s)
            wp = f"{ROOT}/worker/src/index.js"; w = open(wp).read()
            w = re.sub(r"const REEL_SHARE = \{[^}]*\}", "const REEL_SHARE = { " + ", ".join(f"{k}: {v}" for k, v in sh.items()) + " }", w, count=1); open(wp, "w").write(w)
    best = sorted(wk, key=lambda p: -(p.get("reach") or 0))[:5]
    lines.append("Top topics: " + ", ".join(f"{t} ({A[t][1]//max(1,A[t][0])}/reel, {A[t][2]} leads)" for t in ranked[::-1][:5]))
    lines.append("Weakest: " + ", ".join(ranked[:3]))
    lines.append("Best reels: " + ", ".join(f"{p['id']} {p.get('reach')}" for p in best))
    lines.append("Share changes: " + (", ".join(changes) if changes else "none (not enough data)"))
    summary = "\n".join(lines)
    try:
        import ai_router
        out, _, _ = ai_router.chat([{"role": "user", "content": "Write a short, plain-English weekly summary (max 6 lines) for a busy business owner from these numbers. Be honest about drops. End with one suggested action for him (e.g. boost a named best reel, share on WhatsApp). Numbers:\n" + summary}], json_mode=False, max_tokens=600, temperature=0.4)
        summary_ai = out.strip()
    except Exception: summary_ai = ""
    with open(f"{ROOT}/bank/INSIGHTS.md", "a") as f:
        f.write(f"\n## Weekly review {datetime.date.today()} (free-AI, factory/weekly_review.py)\n" + summary + "\n")
    msg = "**Weekly review**\n" + (summary_ai + "\n\n" if summary_ai else "") + summary
    print(msg)
    hook = os.environ.get("DISCORD_WEBHOOK")
    if hook:
        try: urllib.request.urlopen(urllib.request.Request(hook, data=json.dumps({"content": msg[:1900]}).encode(), headers={"Content-Type": "application/json", **UA}), timeout=20)
        except Exception as e: print("discord failed", e)

if __name__ == "__main__": main()
