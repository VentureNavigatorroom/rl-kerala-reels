# All-India plan (owner, 30 Nov 2026 ~03:00 IST)

Owner's decisions:
- Content in EVERY Indian language; ONE Instagram account per language (Instagram only, connected through the Instagram-login app, no new Meta business portfolios).
- The owner creates and connects the accounts one after another; each one goes live as soon as it is connected and its first content is ready.
- Every customer call is in ENGLISH. Content, captions and bot replies are in the account's language; the bot says early and plainly that our team calls in English, asks "Is a call in English okay?", and still takes the lead if they prefer to chat.

## Languages (22 scheduled languages)
Voice: the factory already uses Parler-TTS; ai4bharat/indic-parler-tts officially speaks Assamese, Bengali, Bodo, Dogri, Gujarati, Hindi, Kannada, Konkani,
Maithili, Malayalam, Manipuri, Marathi, Nepali, Odia, Sanskrit, Santali, Sindhi, Tamil, Telugu, Urdu (+ English); Punjabi and Kashmiri only unofficially:
test them first, and if the voice is poor, post those two as text-led reels with music until a good voice exists.
Script/font check per language (Devanagari, Bengali-Assamese, Gurmukhi, Gujarati, Odia, Tamil, Telugu, Kannada, Malayalam, Ol Chiki, Meetei Mayek, Perso-Arabic for Urdu / Kashmiri / Sindhi).

## What changes in the system
1. FREE-AI WRITERS FIRST (HANDOVER_2026-11-29 section 6a): 22 accounts x ~50 posts a day is far beyond Claude usage. Scripts are written by free AI APIs
   (Gemini, Groq, OpenRouter free models, Cloudflare Workers AI, ...) through factory/ai_writer.py + GitHub Actions; Claude reviews weekly.
2. Language as a dimension: every script gets lang=<code>; bank/<lang>/<topic>/...; check_bank gets per-language rules (price words, voice words,
   names) for each language; captions per language (+ English line); hashtags per language and state.
3. Topics per language: national topics are shared (facts identical, translated): co, gst, inv, sui, ud, tm, roc, fssai, iec, nda, cfa, fp, val, pg, web,
   acc (central parts), pay (central Labour Codes), dr, idea, dpr, deck, cap, esop, contract, clause, sweat, staff, raise, fundfit, gtm, lean.
   State topics need that state's verified facts before they go live: sk (state startup body: KSUM in Kerala; e.g. StartupTN, Startup Karnataka, others),
   kl (Shops Act / trade licence / professional tax of that state), nri (state schemes for returnees, where they exist), inc (state incubators and grants).
   Until verified, a language account runs only the national topics.
4. Worker: one config per account (IG user id, token in KV, language, state topics on/off, its own daily plan inside its own 50-post limit, its own
   follower report); the keyword map and the bot work per account; Discord alerts say which language account the lead came from and "call in English".
5. Voice and toon names per language (voice.py name lists per language; series heroes with local names).

## Owner's steps per account (repeat for each language)
1. Create the Instagram account (professional / business), name and bio in that language (we will give the text).
2. Connect it to the Instagram-login app (the same way @rejectionlist.kerala's DM login was connected) and tell Claude "<language> account connected".
3. Claude stores its token, turns on its plan, and posts its first content once the bank for it passes check_bank.

## Order of work
A) free-AI writer working for Malayalam (proves quality and volume) -> B) language dimension in bank / factory / check_bank / captions
-> C) worker multi-account -> D) first new language account live with national topics -> E) each further account as the owner connects it
-> F) state topics per state after fact checks.
