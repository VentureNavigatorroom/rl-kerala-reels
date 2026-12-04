"""Daily monitor without Claude (4 Dec): plain checks, a short Discord report, and an alert only when something needs action.
Run by .github/workflows/ops-monitor.yml. Uses OPS_KEY (secret) for the worker's /ops/status when present, the public endpoints,
the GitHub API (GITHUB_TOKEN) for workflow failures, and the manifest for stock runway.
"""
import os, json, time, datetime, urllib.request, collections
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
B = "https://rl-kerala-autopilot.venturenavigatorworkshop.workers.dev"
MAN = "https://venturenavigatorroom.github.io/rl-kerala-reels/manifest.json"
UA = {"User-Agent": "Mozilla/5.0 (rl-kerala-reels monitor)"}
def get(url, hdr=None, data=None):
    req = urllib.request.Request(url, headers={**UA, **(hdr or {})}, data=data)
    return json.load(urllib.request.urlopen(req, timeout=60))

def main():
    issues, notes = [], []
    now = time.time(); day = 86400
    ins = get(B + "/public/insights"); posts = ins.get("posts", [])
    def ts(p):
        try: return datetime.datetime.fromisoformat(p["posted_at"].replace("Z", "+00:00")).timestamp()
        except Exception: return 0
    last = [p for p in posts if now - ts(p) < day]
    kinds = collections.Counter(p.get("kind") for p in last)
    notes.append(f"Posts in the last 24 h: {len(last)} ({', '.join(f'{k} {v}' for k, v in kinds.most_common())})")
    if len(last) < 30: issues.append(f"only {len(last)} posts in the last 24 h (expected 40+)")
    judged = [p for p in posts if 2.5 * day < now - ts(p) < 5.5 * day and p.get("reach") is not None]
    if judged:
        r = sorted(p["reach"] or 0 for p in judged); w = [p["avg_watch_s"] for p in judged if p.get("avg_watch_s")]
        notes.append(f"Reels judged (posted 2.5-5.5 days ago): {len(judged)}, median reach {r[len(r)//2]}, best {r[-1]}, avg watch {sum(w)/len(w):.1f}s" if w else f"judged {len(judged)}")
    leads = [p for p in posts if now - ts(p) < day and (p.get("leads") or 0) > 0]
    notes.append(f"Leads credited to posts of the last 24 h: {sum(p.get('leads') or 0 for p in leads)}")
    # stock runway
    try:
        m = get(MAN); stock = sum(1 for i in m.get("items", []) if not i.get("posted"))
        left = 0
        for v in m.get("bank_left_by_topic", {}).values(): left += v.get("reel_scripts", 0) if isinstance(v, dict) else v
        days = (stock + left) / 90
        notes.append(f"Stock: {stock} built + {left} scripts to build ≈ {days:.0f} days")
        if days < 4: issues.append(f"stock runway only {days:.1f} days: check ai-writer and the factory")
    except Exception as e: issues.append(f"manifest unreadable: {e}")
    # workflow failures in the last 24 h
    tok, repo = os.environ.get("GITHUB_TOKEN"), os.environ.get("GITHUB_REPOSITORY")
    if tok and repo:
        try:
            runs = get(f"https://api.github.com/repos/{repo}/actions/runs?per_page=100", {"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json"})["workflow_runs"]
            recent = [r for r in runs if now - datetime.datetime.fromisoformat(r["created_at"].replace("Z", "+00:00")).timestamp() < day]
            # a failure only counts if that workflow has not succeeded since (runs are newest first)
            fails = collections.Counter()
            for name in {r["name"] for r in recent}:
                rs = [r for r in recent if r["name"] == name]
                for r in rs:
                    if r.get("conclusion") == "success": break
                    if r.get("conclusion") == "failure": fails[name] += 1
            writer = [r for r in recent if r["name"] == "ai-writer" and r.get("conclusion") == "success"]
            notes.append(f"ai-writer successful runs in 24 h: {len(writer)}")
            if fails: issues.append("failed workflows in 24 h: " + ", ".join(f"{k} ×{v}" for k, v in fails.items()))
            if not writer: issues.append("ai-writer did not succeed in the last 24 h")
        except Exception as e: notes.append(f"(GitHub API: {e})")
    # worker log and followers (needs the ops key)
    key = os.environ.get("OPS_KEY")
    if key:
        try:
            st = get(B + "/ops/status", {"x-ops-key": key}); lg = [str(x) for x in st.get("log", [])]
            bad = [l for l in lg if any(w in l.lower() for w in ("error", "failed", "crash", "limit", "blocked", "spam"))]
            if len(bad) >= 5: issues.append(f"{len(bad)} error lines in the worker log, e.g. {bad[0][:160]}")
            f = get(B + "/ops/graph", {"x-ops-key": key, "Content-Type": "application/json"}, json.dumps({"ig": True, "path": "me", "params": {"fields": "followers_count"}}).encode())
            notes.append(f"Followers: {f.get('followers_count')}")
        except Exception as e: issues.append(f"worker status unreadable: {e}")
    else: notes.append("(add the OPS_KEY secret for worker log and follower checks)")
    msg = ("🔴 Needs attention:\n- " + "\n- ".join(issues) + "\n\n" if issues else "🟢 All good.\n") + "\n".join(notes)
    print(msg)
    try:   # same text kept in git: ops/logs/YYYY-MM.md (read by the monthly Claude check)
        os.makedirs(os.path.join(ROOT, "ops/logs"), exist_ok=True); import datetime as _d
        with open(os.path.join(ROOT, "ops/logs", _d.date.today().strftime("%Y-%m") + ".md"), "a") as _f: _f.write(f"\n## {_d.datetime.utcnow():%Y-%m-%d %H:%M} UTC  daily check\n" + msg + "\n")
    except Exception as e: print("log save failed", e)
    hook = os.environ.get("DISCORD_WEBHOOK")
    if hook:
        try: urllib.request.urlopen(urllib.request.Request(hook, data=json.dumps({"content": ("**Daily check**\n" + msg)[:1900]}).encode(), headers={"Content-Type": "application/json", **UA}), timeout=20)
        except Exception as e: print("discord failed", e)

if __name__ == "__main__": main()
