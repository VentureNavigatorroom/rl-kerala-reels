// CRM end-to-end test (10 Dec): runs the real worker code with fake KV / Instagram / Discord and checks every dashboard
// and lead-page action, the data the app reads, offline retries (same action id twice), and the meeting reminders.
// Run: node worker/test/crm.mjs
import fs from "fs";
const dir = new URL("../src/", import.meta.url);
let src = fs.readFileSync(new URL("index.js", dir), "utf8")
  .replace(/^import RECORDER from .*$/m, "const RECORDER = \"\";")
  .replace(/^import GUIDES_ML from .*$/m, "const GUIDES_ML = {};").replace(/^import GUIDES_V2 from .*$/m, "const GUIDES_V2 = {};")
  .replace(/^import COLLAB_TARGETS from .*$/m, "const COLLAB_TARGETS = [];")
  .replace(/^import \{ DASH_HTML.*$/m, `import { DASH_HTML, DASH_SW, DASH_MANIFEST, DASH_ICON } from "${new URL("dash.js", dir).href}";`)
  .replace(/^export default/m, "const __d =") + "\nexport { __d, leadAction, leadReminders, dashData, leadToken, IST, teamCalledCheck, notYetReminders };\n";
fs.writeFileSync("/tmp/_crmtest.mjs", src);
let NOW = Date.parse("2026-12-11T03:30:00Z");   // 09:00 IST
const RealDate = Date; globalThis.Date = class extends RealDate { constructor(...a) { a.length ? super(...a) : super(NOW); } static now() { return NOW; } };   // the whole worker sees the fake clock
const discordMsgs = [];
globalThis.fetch = async (url, opt = {}) => {
  const u = String(url);
  if (u.includes("discord")) { discordMsgs.push(JSON.parse(opt.body).content); return { ok: true, json: async () => ({}), text: async () => "" }; }
  if (u.includes("raw.githubusercontent")) return { ok: true, text: async () => "## 11 Dec\n- report line", json: async () => ({}) };
  return { ok: true, json: async () => ({ followers_count: 1000, data: [] }), text: async () => "{}" };
};
const store = new Map();
const KV = { get: async (k, t) => { const v = store.get(k); return v === undefined ? null : (t === "json" ? JSON.parse(v) : v); }, put: async (k, v) => { store.set(k, String(v)); }, delete: async k => { store.delete(k); },
  list: async ({ prefix = "" } = {}) => ({ keys: [...store.keys()].filter(k => k.startsWith(prefix)).map(name => ({ name })), list_complete: true }) };
const env = { STATE: KV, ADMIN_KEY: "test-admin", DISCORD_WEBHOOK: "https://discord.test/x", IG_USER_ID: "1", IG_TOKEN: "t", GRAPH: "https://graph.test/v21.0" };
const m = await import("/tmp/_crmtest.mjs");
const W = m.__d; const fails = []; const ok = (c, what) => { if (!c) fails.push(what); };
const leads = { L1: { topic: "gst", phone: "9400958999", language: "Malayalam", business: "RR Fitness", intent: "high", status: "new", updated: "2026-12-09T10:00", location: "Kayamkulam", best_time: "tomorrow 10-11:30" },
  L2: { topic: "co", phone: "9876543210", business: "Kids wear", status: "new", updated: "2026-12-11T08:00" } };
await KV.put("leads", JSON.stringify(leads));
const tok = await m.leadToken(env, "dash"); const base = `https://w.test/app/${tok}/`;
const call = (path, init) => W.fetch(new Request(base + path, init), env, { waitUntil: p => p });
const act = async body => { const r = await call("act", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body) }); return { status: r.status, j: await r.json() }; };
const L = async id => JSON.parse(store.get("leads"))[id];
// pages and auth
ok((await call("")).status === 200, "app page 200");
ok((await call("sw.js")).status === 200 && (await call("manifest.webmanifest")).status === 200 && (await call("icon.svg")).status === 200, "sw / manifest / icon");
ok((await W.fetch(new Request("https://w.test/app/wrong/"), env, { waitUntil: () => {} })).status === 404, "wrong token is 404");
// data
const d = await (await call("data")).json();
ok(d.leads?.L1?.business === "RR Fitness" && Array.isArray(d.feed) && d.stats && typeof d.report === "string", "data has leads, feed, stats, report");
// every action
let r = await act({ cid: "a1", id: "L1", a: "talked", note: "first call" }); ok(r.j.ok && (await L("L1")).status === "talked", "talked");
r = await act({ cid: "a1", id: "L1", a: "talked", note: "first call" }); ok(r.status === 409, "same action id twice is applied once (offline retry)");
r = await act({ cid: "a2", id: "L1", a: "meeting", when: "2026-12-11T15:00" }); ok(r.j.ok && (await L("L1")).status === "meeting" && JSON.parse(store.get("lead_fu")).L1?.kind === "meeting", "meeting set + reminder scheduled");
r = await act({ cid: "a3", id: "L2", a: "noanswer" }); ok(r.j.ok && (await L("L2")).status === "noanswer", "no answer");
r = await act({ cid: "a4", id: "L2", a: "later", when: "2026-12-13" }); ok(r.j.ok && (await L("L2")).status === "later", "follow up later");
r = await act({ cid: "a5", id: "L2", a: "meeting", when: "" }); ok(!r.j.ok, "meeting without a time is refused");
// meeting reminders on a simulated clock (meeting 15:00 IST)
discordMsgs.length = 0;
NOW = Date.parse("2026-12-11T09:00:00+05:30"); await m.leadReminders(env);
ok(discordMsgs.some(x => /Meeting today/.test(x)), "morning reminder (9:00)");
NOW = Date.parse("2026-12-11T14:00:00+05:30"); await m.leadReminders(env);
ok(discordMsgs.some(x => /Meeting in 1 hour/.test(x)), "1 hour before reminder (14:00)");
NOW = Date.parse("2026-12-11T17:01:00+05:30"); await m.leadReminders(env);
ok(discordMsgs.some(x => /How did the meeting go/.test(x)), "after-meeting ask (17:00)");
ok(discordMsgs.filter(x => /Meeting in 1 hour/.test(x)).length === 1 && discordMsgs.filter(x => /Meeting today/.test(x)).length === 1, "each reminder only once");
// owner update stops the bot's own check-ins
await KV.put("m:L2", JSON.stringify({ username: "kids", last_in: NOW, lang: "ml" }));
r = await act({ cid: "b1", id: "L2", a: "talked", note: "x" }); ok(JSON.parse(store.get("m:L2")).no_nudge === true, "owner update stops bot check-ins");
// "did our team call you?" goes out ~20 h after the number when the lead is still not updated
const sent = []; const f0 = globalThis.fetch; globalThis.fetch = async (u, o = {}) => { if (String(u).includes("/messages")) sent.push(String(o.body)); return f0(u, o); };
const LDx = JSON.parse(store.get("leads")); LDx.L3 = { topic: "gst", phone: "9000000003", status: "new", alerted: true }; await KV.put("leads", JSON.stringify(LDx));
NOW = Date.parse("2026-12-12T11:00:00+05:30"); await KV.put("m:L3", JSON.stringify({ username: "l3", last_in: NOW - 21 * 36e5, lang: "ml" }));
await m.teamCalledCheck(env); ok(JSON.parse(store.get("m:L3")).tc_asked, "team-called question sent ~21 h after the number");
await m.teamCalledCheck(env); ok(sent.length === 1 && /team/.test(decodeURIComponent(sent[0])), "team-called question only once");
globalThis.fetch = f0;
// "No answer" keeps the missed-call follow-ups (bot must not be silenced)
await KV.put("m:L4", JSON.stringify({ username: "l4", last_in: NOW - 36e5 })); const LD4 = JSON.parse(store.get("leads")); LD4.L4 = { topic: "gst", phone: "9000000004", status: "new" }; await KV.put("leads", JSON.stringify(LD4));
r = await act({ cid: "c1", id: "L4", a: "noanswer" }); ok(r.j.ok && !JSON.parse(store.get("m:L4")).no_nudge && JSON.parse(store.get("lead_fu")).L4?.kind === "ghost", "No answer keeps follow-ups running");
// "Not yet" -> owner reminded every 3 h until updated
const LD5 = JSON.parse(store.get("leads")); LD5.L5 = { topic: "gst", phone: "9000000005", status: "new", notyet: NOW - 4 * 36e5 }; await KV.put("leads", JSON.stringify(LD5));
discordMsgs.length = 0; await m.notYetReminders(env); ok(discordMsgs.some(x => /Still waiting for a call/.test(x)), "Not-yet reminder to owner");
discordMsgs.length = 0; await m.notYetReminders(env); ok(!discordMsgs.length, "Not-yet reminder not repeated within 3 h");
r = await act({ cid: "c2", id: "L5", a: "talked" }); NOW += 4 * 36e5; discordMsgs.length = 0; await m.notYetReminders(env); ok(!discordMsgs.length, "Not-yet reminders stop after the owner updates");
// meeting done -> client
r = await act({ cid: "a6", id: "L1", a: "meetdone", outcome: "closed", needs: "IEC + GST", objections: "price", next: "send docs", amount: "30000", service: "IEC + GST" });
const l1 = await L("L1"); ok(r.j.ok && l1.status === "closed" && l1.amount === 30000 && l1.meetings?.[0]?.objections === "price", "meeting done -> client with report");
ok(discordMsgs.some(x => /New client/.test(x) && /30,000/.test(x)), "client alert with month total");
r = await act({ cid: "a7", id: "L2", a: "meetdone", outcome: "" }); ok(!r.j.ok, "meeting done needs an outcome");
r = await act({ cid: "a8", id: "L2", a: "lost" }); ok(r.j.ok && (await L("L2")).status === "lost", "not interested");
// lead page (Discord link) still works with the same actions
const lt = await m.leadToken(env, "L2"); const fd = new FormData(); fd.set("k", lt); fd.set("a", "talked"); fd.set("note", "from link");
const lp = await W.fetch(new Request(`https://w.test/lead/L2`, { method: "POST", body: fd }), env, { waitUntil: () => {} });
ok(lp.status === 200 && (await L("L2")).status === "talked", "Discord lead link action");
ok(/Meeting done/.test(await (await W.fetch(new Request(`https://w.test/lead/L2?k=${lt}`), env, { waitUntil: () => {} })).text()), "lead page shows Meeting done form");
// data reflects everything, feed captured the alerts
const d2 = await (await call("data")).json();
ok(d2.leads.L1.status === "closed" && d2.feed.length >= 3, "data + alerts feed updated");
globalThis.Date = RealDate;
if (fails.length) { console.log("CRM test FAILED:\n- " + fails.join("\n- ")); process.exit(1); }
console.log("CRM test OK: pages, auth, data, 7 actions, offline retry, meeting reminders (morning, 1 h before, after), meeting report, Discord link");
