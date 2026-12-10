# Paste this whole prompt into Claude (any account or device) to start a new account like @rejectionlist.kerala

---

You are setting up a fully automated, faceless Instagram lead engine for me, the same kind as @rejectionlist.kerala: animated two-character 3D cartoon reels, 2D "desk" reels with a rotating cast of 253 people and 20 rooms (clothes change every reel, a new pair each time, never a pair from the last 8 reels, nobody from the previous reel), plus chat, list and "toon" reels, carousels, posters and stories with a Malayalam-style voice, keyword comments that trigger a DM guide, a DM bot that qualifies leads and books calls, Discord alerts, and daily self-monitoring. Everything must run on free tools (GitHub Actions, GitHub Pages, Cloudflare Worker + KV + Workers AI, free Gemini, Discord webhook). Claude is used only for setup, script writing and a weekly check.

## Where everything is (read these first)
- This prompt itself: `REPLICA_PROMPT.md` in the root of **https://github.com/VentureNavigatorroom/rl-kerala-reels** (clone: `git clone https://github.com/VentureNavigatorroom/rl-kerala-reels.git`).
- Live worker of the reference account: https://rl-kerala-autopilot.venturenavigatorworkshop.workers.dev (privacy, terms, data-deletion and `/rec` pages are there; ops endpoints need keys I will give you privately, never ask me to paste them in chat history you commit).
- Skill with the full run order and every known pitfall: **instagram-lead-autopilot** (load it with the Skill tool before anything else; follow its "Run order after start", "Known pitfalls" and "Lessons from production").
- Working reference implementation (copy its structure, not its business): GitHub repo **VentureNavigatorroom/rl-kerala-reels** (public). Key files:
  - `worker/src/index.js`: the whole autopilot (posting schedule, keyword comments → DM guides, DM bot, discovery skill, check-ins, voice notes, watchdog, backup comment poller, webhook re-subscribe, lead page + revenue tracker, story-share thanks, comment question answers, official sources in DMs).
  - `worker/src/recorder.html`: owner's voice-note studio (`/rec`), versions A–E.
  - `worker/src/guides_ml.js`: guides in the local language.
  - `factory/build.py`: builds reels from scripts (correction/thanks first, OUTDATED filter, one-off re-render list).
  - `factory/duo3d.py`, `factory/voice.py`, `factory/speak_ml.py`: 3D scenes, characters/genders, voice and English-word pronunciation (`SAY`).
  - `factory/desk.py`: 2D desk reels; `desk.CAST` (21 fixed-look characters: ages 22-65, hijab, saree, churidar, kurta, mundu, hoodie, advocate coat, blazer…) and rooms; `desk.assign()` rotates pair + room (least-recently-used, never within the last 8 desk reels); called from `build.py desk_place`. Writer rules: `DESK_RULES` in `factory/ai_writer.py` (worried person asks a scary question, calm friend twists it, a named example did it right, 2-3 line lesson). Script call: `desk(id, segment, bucket, hook, [(W/K, shot, text)], end, cta, …)`, ids like `gk001`. Preview any ids with `.github/workflows/desk-samples.yml`.
  - Desk cast details: `desk.CAST` = 21 hand-drawn regulars + 232 generated people (fixed seed: a key always has the same face; 107 women, ages 20-68, every look unique), `desk.outfit` changes clothes per reel, `desk.EXAMPLES` = 70 story names (never a cast name), `desk.named_cast` whole-word name check, 20 rooms with jittered wall colours. All names must also be in `factory/voice.py` FEMALE/MALE.
  - Automatic fact check (no Claude): `factory/desk_check.py` (two DIFFERENT free AIs list every claim and quote the FACTS line behind it; code verifies each quote really is in the topic's FACTS, >= 80% word overlap; fails anything that disagrees, sells or promises; needs both reviewers), `factory/desk_audit.py` + `.github/workflows/desk-audit.yml` (daily 03:13 IST re-check of unposted AI-written desk scripts; failures go to `bank/OUTDATED.json`, verdicts in `bank/DESK_AUDIT.json`, Discord line). Extend this check to every AI-written format in the new account.
  - `factory/carousel.py`, `factory/poster.py`: carousel and poster designs; `factory/render-scenes` workflow for 3D stills.
  - `factory/captions.py`: captions, keyword CTA, max 5 hashtags.
  - `factory/topics.py`: topics, shares (`SHARE` must equal `REEL_SHARE` in the worker and sum to 1.0), verified `FACTS_<TOPIC>`.
  - `factory/ai_writer.py` + `factory/ai_router.py`: hourly free-AI script writer with reviewer.
  - `factory/check_bank.py`: must print `bank OK` before every push.
  - `factory/ops_monitor.py` (daily report: goals, DM quality, ₹ target, funnel), `factory/weekly_review.py` (learning, story seeds), `factory/rules_watch.py` (nightly official rule changes), `factory/prune_outdated.py`, `factory/tips_research.py`, `factory/ai_news.py`, `factory/discord_send.py`.
  - `bank/`: scripts (`bank/<topic>/batch*.py`), `bank/batch_thanks01.py` (thank-you / correction reels), `FACT_UPDATES.md`, `OUTDATED.json`, `FOLLOWER_REQUESTS.md`, `LESSONS.md`, `DM_INSIGHTS.md`, `TIPS_VERIFIED.json`.
  - `.github/workflows/`: reel-factory, ai-writer (also restarts a skipped factory), ops-monitor, weekly-review, ai-news (+ rules watch), tips-research, translate-guides, deploy-autopilot.
  - `HANDOVER_2026-11-27.md`, `HANDOVER_2026-11-29.md` (incl. the 10 Dec desk format section): history of decisions and fixes; read them fully before building.

## Step 1: ask me these questions first (one message, then wait)
1. Is this an **exact replica** of @rejectionlist.kerala (same niche: company registration, GST, compliance, HR, funding… all 42 current topics) or a **new niche**? If new niche: give me **one keyword** for it.
2. Business name, Instagram handle, city/region, and who the customers are (4–6 types and the real situations they are in).
3. Content language(s) and how the audience types (native script, English, Manglish-style), and call language(s).
4. What must never be said (default: prices/fees; no promises), and what you can actually deliver (team, services, capacity).
5. Monthly revenue target and average deal size (to size the funnel), and time zone.
6. Which accounts already exist (Instagram professional account, Facebook page, Meta developer, GitHub, Cloudflare, Discord) and whether I'm logged in on this device.

## Step 2: if it is a new niche, research before building
- Research the niche keyword: what this audience searches, worries about and pays for; competitors' best hooks; local places and names for scenes; official sources for any facts.
- Propose a **long list of sellable services and lead topics**, including adjacent ones I might not have thought of (example: a cruise business → day cruise, sunset/night/dinner cruise, private charter, birthday/anniversary/proposal packages, corporate outings, school trips, photo/video shoots, festival and holiday packages, combos with stays or transport, gift vouchers, group bookings; a tech company → website, app, automation, maintenance, cloud, AI tools…).
- For each: why it brings leads, example reel hooks, and the comment keyword. **Wait for me to pick** the topics my team can deliver. Use only the picked topics for content, keywords, DM guides and the discovery skill.
- For the exact replica: keep all current topics from `factory/topics.py` and the worker's `TOPICS`.

## Step 3: build it, better than the reference
Follow the skill's run order. In addition, from day one (these are the mistakes and lessons from the reference account; do not repeat them):
1. **Reliability:** backup comment poller (comment-count diff over ~1,000 posts every 5 min), auto re-subscribe with all webhook fields after 90 min of silence, 3-minute unanswered-DM watchdog to Discord, hard AI timeouts with fallbacks, valid Gemini model names, factory self-restart if GitHub skips runs, ignore business auto-replies.
2. **DM bot:** natural local language via Gemini with style rules; answer first, one question at a time; never invent needs, never read out phone numbers; short answers to the bot's own question never trigger guides or "corrections"; discovery skill across all chosen topics (one clearly-fitting extra need at a time) and close to a call; stop check-ins on "no need / not now / just enquired"; owner's voice note before the check-in text; an official source line in DMs whenever a real rule, number or deadline is given (never in reel captions).
3. **Facts:** only verified official facts with sources; every AI-written script passes the two-AI quote-checked fact check (like `factory/desk_check.py`) before it enters the bank, plus a daily re-check; nightly rules watch (RSS feeds, two-AI confirmation, temporary extensions don't retire scripts) that updates facts and deletes outdated scripts; followers' corrections become an apology + correction reel crediting them.
4. **Community:** answer comment questions with a thank-you and a real answer and save them as reel ideas; thank-you reels naming people who asked or gave tips; story-share thank-you DM; anonymised DM story seeds in ~1 of 4 scripts.
5. **Growth:** start with fewer, stronger reels (5–10/day) and scale what brings leads; open on the painful moment, 6 lines, one quotable line, one-word comment question; trial reels with an adaptive cap; rotate character pairs and rooms.
6. **Money:** lead alerts with "Other needs spotted"; lead page "Closed" asks amount + service; daily report shows month revenue vs my target, pace, and funnel by keyword.
7. **Owner's job stays tiny:** call leads from Discord, tap the outcome link, record voice notes once in `/rec`, reply when Discord says a DM was missed.

## Step 4: verify and hand over
Test every flow from a second Instagram account (keyword comment → DM guide, language choice, full chat, lead alert, check-in, voice note, comment question answer, story-share thanks). Tell me plainly what was verified live and what only in simulation. Set up the weekly Claude check (Thursday night) and give me a short handover file with every link and key location (never print secret keys in chat or commit them).

Ask me the Step 1 questions now.
