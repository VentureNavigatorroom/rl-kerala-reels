// DM conversation regression test (26 Dec, owner: "make sure this issue doesn't happen again").
// Runs the real worker code with fake KV / Instagram / AI and replays the cases that went wrong in real chats:
//  - jothishbaiju: "13", "130", "Wage register is mandatory?" in a burst got 3 replies, one per message
//  - jothishbaiju: "Can you text the msg" still got voice notes; "I will contact" / "Msg ayakaam ithil" still got asked for a number
//  - jothishbaiju: "What is your company name" switched payroll to company registration
//  - Mr.Butler: "Private ltd" (answering our question) was read as a keyword and got the START guide
// Run before every deploy (deploy-autopilot): node worker/test/dm.mjs
import fs from "fs";
const dir = new URL("../src/", import.meta.url);
let src = fs.readFileSync(new URL("index.js", dir), "utf8")
  .replace(/^import RECORDER from .*$/m, "const RECORDER = \"\";")
  .replace(/^import GUIDES_ML from .*$/m, "const GUIDES_ML = " + fs.readFileSync(new URL("../src/guides_ml.json", import.meta.url), "utf8") + ";").replace(/^import GUIDES_V2 from .*$/m, "const GUIDES_V2 = {};")
  .replace(/^import COLLAB_TARGETS from .*$/m, "const COLLAB_TARGETS = [];")
  .replace(/^import \{ DASH_HTML.*$/m, `import { DASH_HTML, DASH_SW, DASH_MANIFEST, DASH_ICON } from "${new URL("dash.js", dir).href}";`)
  .replace(/^export default/m, "const __d =") + "\nexport { __d };\n";
fs.writeFileSync("/tmp/_dmtest.mjs", src);
const sent = [], prompts = [], discordMsgs = [];
globalThis.fetch = async (url, opt = {}) => {
  const u = String(url), body = String(opt.body || "");
  if (u.includes("discord")) { try { discordMsgs.push(JSON.parse(body).content); } catch {} return { ok: true, json: async () => ({}), text: async () => "" }; }
  if (u.includes("/messages")) { const p = new URLSearchParams(body); const msg = p.get("message") || ""; sent.push(msg); return { ok: true, json: async () => ({ message_id: "m" + sent.length }), text: async () => "{}" }; }
  if (/generativelanguage|openrouter|groq|api\.mistral|integrate\.api\.nvidia/.test(u)) { return { ok: false, status: 503, json: async () => ({ error: { message: "test: no external AI" } }), text: async () => "no" }; }
  return { ok: true, json: async () => ({ username: "jo", name: "J_O", follower_count: 10, is_user_follow_business: true, data: [] }), text: async () => "{}" };
};
const store = new Map();
const KV = { get: async (k, t) => { const v = store.get(k); return v === undefined ? null : (t === "json" ? JSON.parse(v) : v); }, put: async (k, v) => { store.set(k, String(v)); }, delete: async k => { store.delete(k); },
  list: async ({ prefix = "" } = {}) => ({ keys: [...store.keys()].filter(k => k.startsWith(prefix)).map(name => ({ name })), list_complete: true }) };
const AI = { run: async (model, inp) => { prompts.push(inp.messages); const last = inp.messages[inp.messages.length - 1].content; return { response: `Got it. ${last.length > 3 ? "Here is the answer." : "Thanks."} Who handles salaries for your staff now?` }; } };
const env = { STATE: KV, AI, ADMIN_KEY: "test-admin", DISCORD_WEBHOOK: "https://discord.test/x", IG_USER_ID: "1", IG_TOKEN: "t", GRAPH: "https://graph.test/v21.0" };
const m = await import("/tmp/_dmtest.mjs");
const W = m.__d; const fails = []; const ok = (c, what) => { if (!c) fails.push(what); };
const kvj = k => JSON.parse(store.get(k) || "null");
let mid = 0;
async function dm(uid, text, extra = {}) {
  const jobs = [];
  const body = { object: "instagram", entry: [{ id: "1", time: Date.now(), messaging: [{ sender: { id: uid }, recipient: { id: "1" }, timestamp: Date.now(), message: { mid: "x" + (++mid), text, ...extra } }] }] };
  await W.fetch(new Request("https://w.test/webhook", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body) }), env, { waitUntil: p => jobs.push(p) });
  await Promise.all(jobs);
}
function seed(uid, topic, lastBot) {
  store.set(`m:${uid}`, JSON.stringify({ username: uid, topic, lang: "en", sources: [{ kind: "dm", t: Date.now() - 3600e3 }], last_in: Date.now() - 600e3, followed: true, first: Date.now() - 86400e3 }));
  store.set(`t:${uid}`, JSON.stringify([{ role: "user", content: "Payroll" }, { role: "assistant", content: lastBot }]));
}
const userMsgs = uid => (kvj(`t:${uid}`) || []).filter(x => x.role === "user").map(x => x.content);

// 1. burst: three messages two seconds apart get ONE reply that sees all three
seed("jo1", "pay", "To check your case, how many people work for you now?");
let before = sent.length, p0 = prompts.length;
await Promise.all([dm("jo1", "13"), new Promise(r => setTimeout(r, 1500)).then(() => dm("jo1", "130")), new Promise(r => setTimeout(r, 3000)).then(() => dm("jo1", "Wage register is mandatory ?"))]);
const burstReplies = sent.slice(before).filter(s => /Got it|Who handles|fallback|\?/.test(s)).length;
ok(burstReplies === 1, `burst of 3 messages got ${burstReplies} replies (want 1)`);
ok(prompts.length - p0 <= 1, `burst made ${prompts.length - p0} AI calls (want 1)`);
const lastPrompt = JSON.stringify(prompts[prompts.length - 1] || []);
ok(/130/.test(lastPrompt) && /Wage register/.test(lastPrompt), "the one reply sees 130 and the wage register question");
ok(/second one corrects the first/.test(lastPrompt), "bot is told that a second number corrects the first");
ok(/EPF is compulsory from 20/.test(lastPrompt), "bot knows EPF starts at 20 staff");

// 2. "Can you text the msg" -> no voice notes for this person
seed("jo2", "pay", "Can our team call you?");
await dm("jo2", "Can you text the msg");
ok(kvj("m:jo2")?.no_voice === true, "'Can you text the msg' turns voice notes off");
await dm("jo2", "Msg ayakaam ithil");
ok(kvj("m:jo2")?.no_voice === true, "'Msg ayakaam ithil' keeps voice off");

// 3. "I will contact" -> stop asking for the number, stop check-ins, owner told
seed("jo3", "pay", "Can you share your phone number?");
discordMsgs.length = 0;
await dm("jo3", "I will contact");
const m3 = kvj("m:jo3");
ok(m3?.chat_only === true && m3?.no_nudge === true, "'I will contact' = chat only, no check-ins");
ok(discordMsgs.some(x => /prefers to contact you themselves/.test(x)), "owner told on Discord");
await dm("jo3", "Wage register is mandatory?");
ok(/do NOT ask for a phone number/.test(JSON.stringify(prompts[prompts.length - 1] || [])), "next reply is told not to ask for the number");

// 4. "What is your company name" keeps the payroll topic
seed("jo4", "pay", "Who handles salaries now?");
await dm("jo4", "What is your company name");
ok(kvj("m:jo4")?.topic === "pay", `'What is your company name' changed topic to ${kvj("m:jo4")?.topic}`);
ok(/Rejectionlist Venture Private Limited/.test(JSON.stringify(prompts[prompts.length - 1] || [])), "bot knows our company name");

// 5. answer to our open question is never a keyword (Mr.Butler)
seed("bu1", "cfa", "Is the company registered yet (private limited, LLP or not yet)?");
const t5 = kvj("t:bu1"); t5.push({ role: "assistant", content: "Hi 🙂 no rush. Reply here whenever you have time." }); store.set("t:bu1", JSON.stringify(t5));
before = sent.length;
await dm("bu1", "Private ltd");
ok(!sent.slice(before).some(s => /Here you go!/.test(s)), "'Private ltd' answering our question did not send a keyword guide");
ok(kvj("m:bu1")?.topic === "cfa", `answer kept the topic (got ${kvj("m:bu1")?.topic})`);

// 6. a direct request ("please send the deck") is handled before any question of ours (Raeesa PC)
seed("ra1", "deck", "Could you share a phone number?");
await dm("ra1", "If you have any deck to get an idea about what a deck should look like, please send the deck. Thank you");
ok(/deal with that request first/.test(JSON.stringify(prompts[prompts.length - 1] || [])), "bot is told to deal with their request first");

// 7. one "Follow ചെയ്തു ✅" tap delivered twice (message + postback copy, different ids and times) gets the guide ONCE (27 Dec, 2 real chats)
for (const [u, gap] of [["fo1", 6500], ["fo2", 300], ["fo3", 0]]) {
  store.set(`m:${u}`, JSON.stringify({ username: u, topic: "acc", lang: "ml", pending_kw: "ACCOUNTS", follow_asks: 1, sources: [{ via: "comment", keyword: "ACCOUNTS", t: Date.now() - 600e3 }], last_in: Date.now() - 300e3, first: Date.now() - 900e3 }));
  store.set(`t:${u}`, JSON.stringify([{ role: "assistant", content: "Follow ചെയ്യൂ" }]));
  before = sent.length;
  await Promise.all([dm(u, "Follow ചെയ്തു ✅", { quick_reply: { payload: "F" } }), new Promise(r => setTimeout(r, gap)).then(() => dm(u, "Follow ചെയ്തു ✅"))]);
  const guides = sent.slice(before).filter(s => /ഇതാ|Here you go/.test(s)).length;
  ok(guides === 1, `one follow tap (copy ${gap} ms later) sent the guide ${guides} times`);
}

// 8. both copies LOSE the claim (Cloudflare KV can show each copy the other's token): the guide must still go, once (27 Dec, thetravelerabode)
{ const realGet = KV.get; KV.get = async (k, ty) => (String(k).startsWith("rep:") ? "someone-else" : realGet(k, ty));
  store.set("m:tr1", JSON.stringify({ username: "tr1", topic: "kit", lang: "en", pending_kw: "SHOPKIT", follow_asks: 1, sources: [{ via: "comment", keyword: "SHOPKIT", t: Date.now() - 600e3 }], last_in: Date.now() - 300e3, first: Date.now() - 900e3 }));
  store.set("t:tr1", JSON.stringify([{ role: "assistant", content: "English or Malayalam?" }]));
  before = sent.length;
  await Promise.all([dm("tr1", "English", { quick_reply: { payload: "E" } }), dm("tr1", "English")]);
  const g = sent.slice(before).filter(s => /Here you go|checklist/i.test(s)).length;
  ok(g >= 1, `guide never sent when both copies lost the claim (sent ${g})`);
  KV.get = realGet; }

// 9. typed "മലയാളം" (not the button) after the SHOPKIT language question gets the Malayalam guide; also when the keyword was lost (31 Dec, real chat got nothing)
for (const [u, pk] of [["ml1", "SHOPKIT"], ["ml2", null]]) {
  store.set(`m:${u}`, JSON.stringify({ username: u, topic: "kit", ...(pk ? { pending_kw: pk } : {}), follow_asks: 1, sources: [{ via: "comment", keyword: "SHOPKIT", t: Date.now() - 600e3 }], last_in: Date.now() - 300e3, first: Date.now() - 900e3 }));
  store.set(`t:${u}`, JSON.stringify([{ role: "assistant", content: "Hi! 👋 Thanks for your comment. Want the complete start-up checklist for a retail shop or store? Tap the button below.\n\nEnglish or Malayalam? 👇\nഇംഗ്ലീഷ് വേണോ മലയാളം വേണോ?" }]));
  before = sent.length;
  await dm(u, "മലയാളം");
  const out = sent.slice(before); ok(out.length >= 1, `typed മലയാളം (${pk || "keyword lost"}) got no reply`);
  ok(!pk || out.some(s => /[\u0D00-\u0D7F]/.test(s) && /ലൈസൻസ്|licence|GST|Udyam/i.test(s)), `typed മലയാളം did not get the Malayalam SHOPKIT guide: ${JSON.stringify(out).slice(0, 200)}`);
}

if (fails.length) { console.error("DM test FAILED:\n - " + fails.join("\n - ")); process.exit(1); }
console.log("DM test OK: burst = 1 reply, text preference, 'I will contact', topic kept on questions about us, answers not keywords, one tap = one guide");
