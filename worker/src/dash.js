// Owner dashboard (10 Dec 2026): private installable PWA at /app/<token>/ — leads CRM, every alert, today's numbers,
// reports and tests. Works offline: the app shell and last data are cached; actions made offline wait in an outbox and
// are sent when the network is back (each action carries a client id, so a retry never applies twice).

export const DASH_MANIFEST = (base) => JSON.stringify({
  name: "RL Kerala CRM", short_name: "RL CRM", start_url: base, scope: base, display: "standalone",
  background_color: "#f5f5f7", theme_color: "#0f766e",
  icons: [{ src: base + "icon.svg", sizes: "any", type: "image/svg+xml", purpose: "any maskable" }]
});

export const DASH_ICON = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" rx="112" fill="#0f766e"/><text x="256" y="318" font-family="system-ui,sans-serif" font-size="190" font-weight="700" fill="#fff" text-anchor="middle">RL</text></svg>`;

export const DASH_SW = (base) => `
const C = "rlcrm-v1", SHELL = ["${base}", "${base}manifest.webmanifest", "${base}icon.svg"];
self.addEventListener("install", e => { e.waitUntil(caches.open(C).then(c => c.addAll(SHELL))); self.skipWaiting(); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x !== C).map(x => caches.delete(x))))); self.clients.claim(); });
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || !u.pathname.startsWith("${base}")) return;
  if (u.pathname.endsWith("/data")) return;   // data is cached by the page itself (localStorage)
  e.respondWith(fetch(e.request).then(r => { const cp = r.clone(); caches.open(C).then(c => c.put(e.request, cp)); return r; }).catch(() => caches.match(e.request).then(r => r || caches.match("${base}"))));
});`;

export const DASH_HTML = (base, target) => `<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#0f766e"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="manifest" href="${base}manifest.webmanifest"><link rel="icon" href="${base}icon.svg"><link rel="apple-touch-icon" href="${base}icon.svg">
<title>RL Kerala CRM</title>
<style>
:root{--bg:#f5f5f7;--card:#fff;--ink:#1d1d1f;--mute:#6b7280;--line:#e5e7eb;--acc:#0f766e;--acc2:#ccfbf1;--warn:#b45309;--bad:#b91c1c;--good:#15803d}
@media (prefers-color-scheme:dark){:root{--bg:#0b0d10;--card:#16191d;--ink:#e8eaed;--mute:#9aa0a6;--line:#2a2f35;--acc:#2dd4bf;--acc2:#123a36}}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;-webkit-tap-highlight-color:transparent}
header{position:sticky;top:0;z-index:5;background:var(--bg);padding:calc(10px + env(safe-area-inset-top)) 16px 8px;display:flex;align-items:center;gap:10px;border-bottom:1px solid var(--line)}
header h1{font-size:18px;margin:0;flex:1}.pill{font-size:12px;padding:3px 9px;border-radius:99px;background:var(--acc2);color:var(--acc);white-space:nowrap}.pill.off{background:#fde68a;color:#78350f}
main{padding:12px 14px calc(84px + env(safe-area-inset-bottom));max-width:760px;margin:0 auto}
nav{position:fixed;bottom:0;left:0;right:0;z-index:6;display:flex;background:var(--card);border-top:1px solid var(--line);padding-bottom:env(safe-area-inset-bottom)}
nav button{flex:1;min-width:0;border:0;background:none;color:var(--mute);padding:9px 0 8px;font-size:11px;display:flex;flex-direction:column;align-items:center;gap:2px}
nav button b{font-size:20px;line-height:1}nav button.on{color:var(--acc);font-weight:600}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin:10px 0}
.kpis{display:grid;grid-template-columns:1fr 1fr;gap:10px}.kpi{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px}
.kpi small{color:var(--mute);display:block}.kpi b{font-size:22px}.kpi[onclick]{cursor:pointer}.bar{height:8px;background:var(--line);border-radius:9px;overflow:hidden;margin-top:6px}.bar i{display:block;height:100%;background:var(--acc)}
.row{display:flex;align-items:center;gap:8px}.grow{flex:1;min-width:0}.mute{color:var(--mute);font-size:13px}.tag{font-size:12px;padding:2px 8px;border-radius:99px;border:1px solid var(--line);white-space:nowrap}
.lead{cursor:pointer}.lead h3{margin:0;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.chips{display:flex;gap:6px;overflow-x:auto;padding:2px 0 6px}.chips button{border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:99px;padding:6px 12px;font-size:13px;white-space:nowrap}.chips button.on{background:var(--acc);border-color:var(--acc);color:#fff}
input,textarea,select{width:100%;font:inherit;padding:11px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);margin:4px 0 8px}
.btn{display:block;width:100%;border:1px solid var(--line);background:var(--card);color:var(--ink);font:inherit;padding:12px;border-radius:12px;margin:6px 0;text-align:left}
.btn.p{background:var(--acc);border-color:var(--acc);color:#fff;text-align:center;font-weight:600}.acts{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin:8px 0}
.acts a{display:block;text-align:center;padding:10px 4px;border-radius:12px;background:var(--acc2);color:var(--acc);text-decoration:none;font-weight:600;font-size:14px}
.feed{white-space:pre-wrap;word-break:break-word;font-size:14px}.feed time{display:block;color:var(--mute);font-size:12px;margin-bottom:3px}
.sheet{position:fixed;inset:0;z-index:9;background:rgba(0,0,0,.45);display:none;align-items:flex-end;justify-content:center}.sheet.show{display:flex}
.sheet>div{background:var(--bg);width:100%;max-width:760px;max-height:92vh;overflow:auto;border-radius:18px 18px 0 0;padding:14px 16px calc(18px + env(safe-area-inset-bottom))}
.x{float:right;border:0;background:var(--card);border-radius:99px;width:34px;height:34px;font-size:18px;color:var(--ink)}
.toast{position:fixed;left:50%;bottom:90px;transform:translateX(-50%);background:#111;color:#fff;padding:10px 14px;border-radius:12px;font-size:14px;z-index:20;display:none;max-width:90%}
table{width:100%;border-collapse:collapse;font-size:12px}td,th{border-bottom:1px solid var(--line);padding:5px 4px;text-align:left;vertical-align:top}.scroll{overflow-x:auto}
.empty{text-align:center;color:var(--mute);padding:30px 10px}
</style></head><body>
<header><h1 id="ttl">Today</h1><span id="net" class="pill">Online</span><span id="sync" class="pill" style="display:none"></span></header>
<main id="main"></main>
<nav><button data-t="home" class="on"><b>◉</b>Today</button><button data-t="leads"><b>☎</b>Leads</button><button data-t="fun"><b>⏬</b>Funnel</button><button data-t="top"><b>🏆</b>Top fans</button><button data-t="feed"><b>🔔</b>Alerts</button><button data-t="rep"><b>📊</b>Reports</button></nav>
<div class="sheet" id="sheet"><div id="sheetBody"></div></div><div class="toast" id="toast"></div>
<script>
const BASE=${JSON.stringify(base)}, TARGET=${target};
const ST={meeting:"📅 Meeting set",noanswer:"📵 No answer",later:"💬 Follow up later",closed:"🤝 Client",lost:"❌ Not interested",replied:"🔁 Replied on IG",talked:"☎️ Talked",new:"🆕 New"};
let D=JSON.parse(localStorage.getItem("d")||"null"), tab="home", filt="open", q="";
const out=()=>JSON.parse(localStorage.getItem("outbox")||"[]"), setOut=o=>{localStorage.setItem("outbox",JSON.stringify(o));paint()};
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const rs=n=>"₹"+Number(n||0).toLocaleString("en-IN"), ago=t=>{if(!t)return"";const m=(Date.now()-(typeof t==="number"?t:Date.parse(t)))/6e4;return m<60?Math.max(1,Math.round(m))+" min ago":m<1440?Math.round(m/60)+" h ago":Math.round(m/1440)+" d ago"};
function toast(m){const t=document.getElementById("toast");t.textContent=m;t.style.display="block";clearTimeout(toast.h);toast.h=setTimeout(()=>t.style.display="none",Math.min(6000,1800+m.length*40))}
function leadsArr(){if(!D)return[];const o=out();return Object.entries(D.leads||{}).map(([id,L])=>{const p=o.filter(a=>a.id===id).pop();return{id,...L,...(p?{status:p.a==="meetdone"?p.outcome:p.a,_pending:1,...((p.a==="closed"||p.outcome==="closed")?{amount:+p.amount,service:p.service,closed_month:new Date(Date.now()+19800e3).toISOString().slice(0,7)}:{})}:{})}}).sort((a,b)=>String(b.updated||b.t||"").localeCompare(String(a.updated||a.t||"")))}
function monthRev(){const mon=new Date(Date.now()+19800e3).toISOString().slice(0,7);return leadsArr().filter(L=>L.status==="closed"&&(L.closed_month===mon||L._pending)).reduce((a,L)=>a+(+L.amount||0),0)}
function paint(){
  const on=navigator.onLine, n=document.getElementById("net"); n.textContent=on?"Online":"Offline";n.className="pill"+(on?"":" off");
  const ob=out().length, s=document.getElementById("sync"); s.style.display=ob?"":"none"; s.textContent=ob+" to sync";
  document.querySelectorAll("nav button").forEach(b=>b.classList.toggle("on",b.dataset.t===tab));
  document.getElementById("ttl").textContent={home:"Today",leads:"Leads",fun:"Funnel",top:"Top fans",feed:"Alerts",rep:"Reports"}[tab];
  const M=document.getElementById("main");
  if(!D){M.innerHTML='<div class="empty">Loading… (needs the internet the first time)</div>';return}
  const upd='<div class="mute" style="text-align:center;margin-top:6px">Updated '+ago(D.at)+(on?"":" · showing saved data")+'</div>';
  if(tab==="home"){
    const L=leadsArr(), rev=monthRev(), pct=Math.min(100,Math.round(rev/TARGET*100)), open=L.filter(x=>x.has_phone!==false&&x.phone&&!["closed","lost"].includes(x.status));
    const fresh=L.filter(x=>x.phone&&(x.status||"new")==="new"), due=(D.fu||[]).filter(f=>f.at&&f.at<Date.now()+864e5).sort((a,b)=>a.at-b.at);
    M.innerHTML=\`<div class="kpis">
      <div class="kpi" style="grid-column:1/-1"><small>This month</small><b>\${rs(rev)}</b> <span class="mute">of \${rs(TARGET)} · \${pct}%</span><div class="bar"><i style="width:\${pct}%"></i></div></div>
      <div class="kpi" onclick="filt='new';go('leads')"><small>Pending to act (call)</small><b>\${fresh.length}</b></div><div class="kpi" onclick="filt='open';go('leads')"><small>Open leads</small><b>\${open.length}</b></div>
      <div class="kpi"><small>Followers</small><b>\${(D.stats?.followers??"–").toLocaleString?.("en-IN")??D.stats?.followers}</b></div><div class="kpi"><small>Posts today</small><b>\${D.stats?.posts_today??"–"}</b></div></div>
      \${monthCard(L)}
      \${D.stats?.exp?'<div class="card">🧪 <b>Posting test:</b> '+esc(D.stats.exp)+'</div>':""}
      \${staleCard(L)}
      \${meetCard(L)}
      <div class="card"><b>Call next</b>\${fresh.slice(0,6).map(leadRow).join("")||'<div class="mute">No new leads waiting 🎉</div>'}</div>
      \${due.length?'<div class="card"><b>Due in the next 24 h</b>'+due.map(f=>'<div class="row lead" onclick="openLead(\\''+f.id+'\\')"><span class="grow">'+esc(f.kind==="meeting"?"📅 Meeting":f.kind==="later"?"💬 Follow-up":"📵 Follow-up step")+' · '+esc((D.leads[f.id]?.business)||D.leads[f.id]?.topic||"")+'</span><span class="mute">'+new Date(f.at).toLocaleString("en-IN",{day:"numeric",month:"short",hour:"2-digit",minute:"2-digit"})+'</span></div>').join("")+'</div>':""}
      <div class="card"><b>Latest alerts</b>\${(D.feed||[]).slice(0,4).map(f=>'<div class="feed" style="margin-top:8px"><time>'+ago(f.t)+'</time>'+linkify(f.x.slice(0,220))+'</div>').join("")}<button class="btn" onclick="go('feed')">All alerts →</button></div>\`+upd;
  } else if(tab==="leads"){
    const C={stale:x=>x.phone&&!["closed","lost"].includes(x.status)&&staleOf(x),open:x=>x.phone&&!["closed","lost"].includes(x.status),meeting:x=>x.status==="meeting",new:x=>x.phone&&(x.status||"new")==="new",follow:x=>["noanswer","later","meeting","talked","replied"].includes(x.status),closed:x=>x.status==="closed",lost:x=>x.status==="lost",all:x=>1};
    let L=leadsArr().filter(C[filt]); if(q) L=L.filter(x=>JSON.stringify(x).toLowerCase().includes(q.toLowerCase()));
    M.innerHTML='<input id="q" placeholder="Search name, business, phone, topic…" value="'+esc(q)+'"><div class="chips">'+[["open","Open"],["stale","No update 24h"],["new","To call"],["follow","Follow-up"],["meeting","Meetings"],["closed","Clients"],["lost","Lost"],["all","All"]].map(([k,t])=>'<button class="'+(filt===k?"on":"")+'" onclick="filt=\\''+k+'\\';paint()">'+t+'</button>').join("")+'</div>'+(L.map(x=>'<div class="card">'+leadRow(x)+'</div>').join("")||'<div class="empty">No leads here</div>')+upd;
    const qi=document.getElementById("q"); qi.oninput=e=>{q=e.target.value;clearTimeout(qi.h);qi.h=setTimeout(()=>{paint();const n=document.getElementById("q");n.focus();n.setSelectionRange(q.length,q.length)},250)};
  } else if(tab==="fun"){ M.innerHTML=funnel()+upd;
  } else if(tab==="top"){ M.innerHTML=leaders()+upd;
  } else if(tab==="feed"){
    M.innerHTML=(D.feed||[]).map((f,i)=>'<div class="card feed"><div class="row"><time class="grow">'+new Date(f.t).toLocaleString("en-IN",{day:"numeric",month:"short",hour:"2-digit",minute:"2-digit"})+' · '+ago(f.t)+'</time><button class="tag" style="background:none;color:var(--ink)" onclick="copyTxt('+i+')">Copy</button></div>'+linkify(f.x)+'</div>').join("")||'<div class="empty">No alerts yet. New Discord alerts show here too.</div>';
  } else {
    M.innerHTML='<div class="card"><b>Daily report</b><div class="feed" style="margin-top:6px">'+esc(D.report||"Not available yet")+'</div></div><div class="card"><b>Posting tests</b><div class="scroll">'+md(D.experiments||"Starts 14 Dec.")+'</div></div>'+upd;
  }
}
function monthCard(L){
  const mon=new Date(Date.now()+19800e3).toISOString().slice(0,7), inMon=x=>String(x||"").slice(0,7)===mon||(typeof x==="number"&&new Date(x+19800e3).toISOString().slice(0,7)===mon);
  const got=L.filter(x=>x.phone&&inMon(x.phone_at||x.t||x.updated)).length;
  const called=L.filter(x=>inMon(x.outcome_at)&&!["new",undefined].includes(x.status)).length;
  const won=L.filter(x=>x.status==="closed"&&(x.closed_month===mon||x._pending)), lost=L.filter(x=>x.status==="lost"&&inMon(x.outcome_at)).length;
  const fol=L.filter(x=>["noanswer","later","meeting","talked","replied"].includes(x.status)).length, pend=L.filter(x=>x.phone&&(x.status||"new")==="new").length;
  const meet=L.filter(x=>x.status==="meeting").length, earned=won.reduce((a,x)=>a+(+x.amount||0),0), conv=called?Math.round(won.length/called*100):0;
  const t=(lbl,v,f)=>'<div class="kpi" '+(f?'data-f="'+f+'" onclick="filt=this.dataset.f;go(&quot;leads&quot;)"':'')+'><small>'+lbl+'</small><b>'+v+'</b></div>';
  return '<div class="card"><b>This month ('+new Date(Date.now()+19800e3).toLocaleString("en-IN",{month:"long"})+')</b><div class="kpis" style="margin-top:8px">'
   +t("Leads with a number",got,"all")+t("Calls done (updated)",called,"follow")+t("Closed (clients)",won.length,"closed")+t("Earned",rs(earned),"closed")
   +t("Pending to act",pend,"new")+t("In follow-up",fol,"follow")+t("Meetings set",meet,"meeting")+t("Not interested",lost,"lost")+'</div>'
   +'<div class="mute" style="margin-top:8px">Calls → clients: '+conv+'% · Average deal: '+(won.length?rs(Math.round(earned/won.length)):"–")+' · Still needed: '+rs(Math.max(0,TARGET-earned))+'</div></div>'}
function funnel(){
  const ist=t=>{if(!t)return"";if(typeof t==="number")return new Date(t+19800e3).toISOString().slice(0,10);return String(t).slice(0,10)};
  const L=leadsArr(), DS=(D.dmstats&&D.dmstats.days)||{}, today=new Date(Date.now()+19800e3).toISOString().slice(0,10), mon=today.slice(0,7);
  const leadsOn=d=>L.filter(x=>x.phone&&ist(x.phone_at||x.t||x.updated)===d).length, wonOn=d=>L.filter(x=>x.status==="closed"&&ist(x.outcome_at)===d).length;
  const mDays=Object.keys(DS).filter(d=>d.startsWith(mon)), sum=k=>mDays.reduce((a,d)=>a+(DS[d][k]||0),0);
  const mLeads=L.filter(x=>x.phone&&ist(x.phone_at||x.t||x.updated).startsWith(mon));
  const stages=[["new","🆕 To call"],["noanswer","📵 No answer"],["later","💬 Follow up later"],["talked","☎️ Talked"],["replied","🔁 Replied on IG"],["meeting","📅 Meeting set"],["closed","🤝 Client"],["lost","❌ Not interested"]];
  const cnt=(arr,k)=>arr.filter(x=>(x.status||"new")===k).length;
  const row=(a,b,c)=>'<div class="row" style="padding:5px 0;border-bottom:1px solid var(--line)"><span class="grow">'+a+'</span><b style="width:64px;text-align:right">'+b+'</b>'+(c!==undefined?'<b style="width:64px;text-align:right">'+c+'</b>':'')+'</div>';
  let h='<div class="card"><b>This month</b><div class="mute">Messages are counted from 10 Dec.</div>'
   +row("Messages received",sum("msgs"))+row("Chats (one person on one day)",sum("people"))+row("New people",sum("new"))+row("Returning people (2+ days)",(D.dmstats&&D.dmstats.returning)||0)+row("Became leads (gave a number)",mLeads.length)
   +row("Clients",L.filter(x=>x.status==="closed"&&x.closed_month===mon).length)+'</div>';
  h+='<div class="card"><b>Where the leads are now</b><div class="row mute" style="padding-top:6px"><span class="grow">Stage</span><span style="width:64px;text-align:right">This month</span><span style="width:64px;text-align:right">All time</span></div>'
   +stages.map(([k,t])=>row(t,cnt(mLeads,k),cnt(L.filter(x=>x.phone),k))).join("")+row("<b>Total leads</b>",mLeads.length,L.filter(x=>x.phone).length)+'</div>';
  const days=[...new Set([...Object.keys(DS),...L.map(x=>ist(x.phone_at||x.t||x.updated)).filter(Boolean)])].filter(d=>d<=today).sort().reverse().slice(0,21);
  h+='<div class="card"><b>Day by day</b><div class="scroll"><table><tr><th>Date</th><th>Messages</th><th>People</th><th>New</th><th>Leads</th><th>Clients</th></tr>'
   +days.map(d=>'<tr><td>'+new Date(d+"T00:00:00Z").toLocaleDateString("en-IN",{day:"numeric",month:"short"})+'</td><td>'+(DS[d]?DS[d].msgs:"–")+'</td><td>'+(DS[d]?DS[d].people:"–")+'</td><td>'+(DS[d]?DS[d].new:"–")+'</td><td>'+leadsOn(d)+'</td><td>'+wonOn(d)+'</td></tr>').join("")+'</table></div><div class="mute" style="margin-top:6px">"–" = before message counting started. Leads are counted on the day they were recorded.</div></div>';
  const months=[...new Set([...Object.keys(DS).map(d=>d.slice(0,7)),...L.map(x=>ist(x.phone_at||x.t||x.updated).slice(0,7)).filter(Boolean)])].sort().reverse().slice(0,12);
  h+='<div class="card"><b>Month by month</b><div class="scroll"><table><tr><th>Month</th><th>Messages</th><th>New people</th><th>Leads</th><th>Clients</th><th>Earned</th></tr>'
   +months.map(m=>{const ds=Object.keys(DS).filter(d=>d.startsWith(m)),cl=L.filter(x=>x.status==="closed"&&x.closed_month===m);return '<tr><td>'+new Date(m+"-01T00:00:00Z").toLocaleDateString("en-IN",{month:"short",year:"numeric"})+'</td><td>'+(ds.length?ds.reduce((a,d)=>a+DS[d].msgs,0):"–")+'</td><td>'+(ds.length?ds.reduce((a,d)=>a+DS[d].new,0):"–")+'</td><td>'+L.filter(x=>x.phone&&ist(x.phone_at||x.t||x.updated).startsWith(m)).length+'</td><td>'+cl.length+'</td><td>'+rs(cl.reduce((a,x)=>a+(+x.amount||0),0))+'</td></tr>'}).join("")+'</table></div></div>';
  return h}
function leaders(){
  const Ls=(D.dmstats&&D.dmstats.leaders)||[]; if(!Ls.length) return '<div class="empty">The leaderboard fills in within an hour as people comment and message.</div>';
  const medal=i=>["🥇","🥈","🥉"][i]||(i+1)+".";
  return '<div class="card"><b>Most active this month</b><div class="mute">Active days (comments or messages) count most, then comments, messages and story shares. Instagram does not tell anyone who liked a post, so likes cannot be counted.</div></div>'
   +Ls.map((w,i)=>'<div class="card"><div class="row"><span style="width:34px;font-size:18px">'+medal(i)+'</span><div class="grow"><a href="https://instagram.com/'+encodeURIComponent(w.u)+'" style="color:var(--acc);font-weight:600;text-decoration:none;font-size:16px">@'+esc(w.u)+'</a><div class="mute">'+w.days+' active day'+(w.days===1?"":"s")+' · '+w.comments+' comment'+(w.comments===1?"":"s")+' · '+w.msgs+' message'+(w.msgs===1?"":"s")+(w.share?' · shared a reel':'')+'</div></div><a href="https://ig.me/m/'+encodeURIComponent(w.u)+'" class="tag" style="text-decoration:none;color:var(--ink)">💬 DM</a></div></div>').join("")}
function staleOf(x){const v=x.outcome_at||x.updated||x.t;if(!v)return true;const ms=typeof v==="number"?v:Date.parse(String(v).replace(" ","T")+(/T\d\d:\d\d$/.test(String(v).replace(" ","T"))?":00+05:30":""));return !ms||Date.now()-ms>864e5}
function staleCard(L){
  const st=L.filter(x=>x.phone&&!["closed","lost"].includes(x.status)&&staleOf(x));
  if(!st.length) return "";
  return '<div class="card" style="border-color:#f59e0b"><b>📋 No update for 24 h ('+st.length+')</b><div class="mute">Tap to record what happened, so follow-ups can start.</div>'+st.slice(0,10).map(leadRow).join("")+(st.length>10?'<button class="btn" onclick="filt=&quot;stale&quot;;go(&quot;leads&quot;)">See all '+st.length+' →</button>':'')+'</div>'}
function linkify(t){return esc(t).replace(/https?:\\/\\/[^\\s<]+/g,u=>{const m=u.match(/\\/lead\\/([^?\\s]+)\\?/);return m?'<a href="#" onclick="openLead(&quot;'+decodeURIComponent(m[1])+'&quot;);return false" style="color:var(--acc)">open lead</a>':'<a href="'+u+'" target="_blank" rel="noopener" style="color:var(--acc);word-break:break-all">'+u+'</a>'})}
function copyTxt(i){const f=(D.feed||[])[i];if(!f)return;navigator.clipboard?.writeText(f.x).then(()=>toast("Copied"),()=>toast("Copy failed"))}
function meetAt(x){const m=x.meeting||"";return m?Date.parse(m.replace(" ","T")+":00+05:30"):0}
function gcal(x){const t=meetAt(x);if(!t)return"";const f=d=>new Date(d).toISOString().replace(/[-:]/g,"").slice(0,15)+"Z";return "https://calendar.google.com/calendar/render?action=TEMPLATE&text="+encodeURIComponent("Call: "+(x.business||x.need||("@"+(x.username||"lead"))))+"&dates="+f(t)+"/"+f(t+30*6e4)+"&details="+encodeURIComponent([x.phone,x.need,x.username?"https://instagram.com/"+x.username:""].filter(Boolean).join(" · "))}
function meetCard(L){
  const up=L.filter(x=>x.status==="meeting"&&meetAt(x)).sort((a,b)=>meetAt(a)-meetAt(b)); if(!up.length) return "";
  const day=t=>new Date(t+19800e3).toISOString().slice(0,10), today=day(Date.now()), tmr=day(Date.now()+864e5);
  let h='<div class="card"><b>📅 Meetings</b>', last="";
  for(const x of up){const t=meetAt(x),d=day(t),past=t<Date.now()-30*6e4;
    if(d!==last){h+='<div class="mute" style="margin-top:10px;font-weight:600">'+(d===today?"Today":d===tmr?"Tomorrow":new Date(t).toLocaleDateString("en-IN",{weekday:"short",day:"numeric",month:"short"}))+'</div>';last=d}
    h+='<div class="row" style="padding:6px 0"><b style="width:62px">'+new Date(t).toLocaleTimeString("en-IN",{hour:"2-digit",minute:"2-digit"})+'</b><span class="grow lead" onclick="openLead(&quot;'+x.id+'&quot;)">'+esc(x.business||x.need||("@"+(x.username||"lead")))+(past?' <span class="tag" style="border-color:#f59e0b">update</span>':'')+'</span><a class="tag" style="text-decoration:none;color:var(--ink)" href="'+gcal(x)+'" target="_blank" rel="noopener">+ Calendar</a></div>'}
  return h+'<div class="mute" style="margin-top:6px">Reminders come on Discord the morning of the meeting and 1 hour before. After it, tap the lead → "Meeting done".</div></div>'}
function md(s){const L=s.split("\\n");let h="",tb=[];const flush=()=>{if(tb.length){h+="<table>"+tb.filter(r=>!/^\\|[-| ]+\\|$/.test(r)).map((r,i)=>"<tr>"+r.split("|").slice(1,-1).map(c=>(i?"<td>":"<th>")+esc(c.trim())+(i?"</td>":"</th>")).join("")+"</tr>").join("")+"</table>";tb=[]}};
  for(const l of L){if(l.startsWith("|")){tb.push(l);continue}flush();if(l.startsWith("# "))h+="<p><b>"+esc(l.slice(2))+"</b></p>";else if(l.trim())h+="<p class='mute'>"+esc(l)+"</p>"}flush();return h}
function leadRow(x){return '<div class="row lead" onclick="openLead(\\''+x.id+'\\')"><div class="grow"><h3>'+esc(x.business||x.need||(x.username?"@"+x.username:"Lead"))+'</h3><div class="mute">'+esc([x.username&&(x.business||x.need)?"@"+x.username:"",x.topic_label||x.topic,x.language,x.phone,x.location].filter(Boolean).join(" · "))+'</div></div><span class="tag">'+(x._pending?"⏳ ":"")+esc(ST[x.status||"new"]||x.status)+'</span></div>'}
function openLead(id){
  const L=leadsArr().find(x=>x.id===id); if(!L) return; const ph=String(L.phone||"").replace(/\\D/g,""), wa=ph?(ph.length===10?"91"+ph:ph):"";
  const today=new Date(Date.now()+19800e3).toISOString().slice(0,10);
  document.getElementById("sheetBody").innerHTML='<button class="x" onclick="closeSheet()">✕</button><h2 style="margin:4px 0 2px;font-size:19px">'+esc(L.business||L.need||"Lead")+'</h2><div class="mute">'+esc(ST[L.status||"new"])+(L._pending?" · waiting to sync":"")+'</div>'
   +(()=>{const A=[];if(ph){A.push('<a href="tel:+'+wa+'">📞 Call</a>','<a href="https://wa.me/'+wa+'">💬 WhatsApp</a>')}if(L.username)A.push('<a href="https://ig.me/m/'+esc(L.username)+'">📷 Instagram</a>');return A.length?'<div class="acts" style="grid-template-columns:repeat('+A.length+',1fr)">'+A.join("")+'</div>':''})()
   +(L.best_time?'<div class="card" style="border-color:var(--acc)">🕑 <b>Best time to call:</b> '+esc(L.best_time)+'</div>':'')
   +'<div class="card">'+[["Name",L.name],["Instagram",L.username?"@"+L.username:""],["Phone",L.phone],["Language",L.language],["Location",L.location||L.where],["Need",L.need],["Role",L.role],["Founders",L.founders],["NRI",L.nri===true?"Yes":L.nri===false?"No":L.nri],["Sells to other states",L.interstate===true?"Yes":L.interstate===false?"No":L.interstate],["Budget fit",L.can_afford_30k],["Reason",L.reason],["Business",L.business],["Team",L.team],["Traction",L.traction],["Timeline",L.timeline],["Other needs",(L.other_needs||[]).join(", ")],["Intent",L.intent],["Came from",[L.source_item,L.source_keyword].filter(Boolean).join(" · ")],["Meeting",(L.meeting||"").replace("T"," ")],["Client",L.status==="closed"?rs(L.amount)+" · "+(L.service||""):""]].filter(r=>r[1]).map(r=>'<div class="row" style="padding:3px 0"><span class="mute" style="width:96px">'+r[0]+'</span><span class="grow">'+esc(r[1])+'</span></div>').join("")+'</div>'
   +'<div class="card"><b>What happened?</b>'
   +'<button class="btn'+(L.status==="meeting"?' p':'')+'" onclick="tog(\\'md\\')">✅ Meeting done: how did it go?</button><div id="md" style="display:none"><select id="mo"><option value="">How did it end?</option><option value="closed">Became a client</option><option value="later">Follow up later</option><option value="talked">Talked, no decision yet</option><option value="lost">Not interested</option><option value="noanswer">They didn\\'t join / no answer</option></select><input id="mn" placeholder="What they need (e.g. Pvt Ltd + GST)"><input id="mj" placeholder="Concerns / objections (e.g. price, timing)"><input id="mx" placeholder="Next step"><input type="number" id="ma" placeholder="If client: amount (₹)" inputmode="numeric"><input id="ms" placeholder="If client: service(s)"><input type="date" id="mw2" min="'+today+'"><div class="mute">Date only if follow-up later</div><textarea id="mnt" rows="2" placeholder="Anything else"></textarea><button class="btn p" onclick="act(\\''+id+'\\',\\'meetdone\\',{outcome:val(\\'mo\\'),needs:val(\\'mn\\'),objections:val(\\'mj\\'),next:val(\\'mx\\'),amount:val(\\'ma\\'),service:val(\\'ms\\'),when:val(\\'mw2\\'),note:val(\\'mnt\\')})">Save meeting report</button></div>'
   +'<button class="btn" onclick="tog(\\'m\\')">📅 Talked, meeting set</button><div id="m" style="display:none"><input type="datetime-local" id="mw"><button class="btn p" onclick="act(\\''+id+'\\',\\'meeting\\',{when:val(\\'mw\\')})">Save meeting</button></div>'
   +'<button class="btn" onclick="act(\\''+id+'\\',\\'noanswer\\')">📵 No answer / not replying</button>'
   +'<button class="btn" onclick="tog(\\'l\\')">💬 Talked, follow up later</button><div id="l" style="display:none"><input type="date" id="lw" min="'+today+'"><button class="btn p" onclick="act(\\''+id+'\\',\\'later\\',{when:val(\\'lw\\')})">Save reminder</button></div>'
   +'<button class="btn" onclick="tog(\\'c\\')">🤝 Closed, became a client</button><div id="c" style="display:none"><input type="number" id="ca" placeholder="Amount agreed (₹)" inputmode="numeric"><input id="cs" placeholder="Service(s), e.g. Pvt Ltd + GST"><button class="btn p" onclick="act(\\''+id+'\\',\\'closed\\',{amount:val(\\'ca\\'),service:val(\\'cs\\')})">Save client</button></div>'
   +'<button class="btn" onclick="act(\\''+id+'\\',\\'lost\\')">❌ Not interested</button>'
   +'<textarea id="nt" rows="2" placeholder="Note (optional)"></textarea><button class="btn" onclick="act(\\''+id+'\\',\\'talked\\',{note:val(\\'nt\\')})">☎️ Save note only</button></div>'
   +((L.history||[]).length?'<div class="card"><b>Earlier needs</b>'+L.history.map(h=>'<div class="mute" style="margin-top:4px">'+esc([h.topic,ST[h.status]||h.status,h.amount?rs(h.amount):"",h.service||"",(h.at||"").slice(0,10)].filter(Boolean).join(" · "))+'</div>').join("")+'</div>':"")
   +((L.meetings||[]).length?'<div class="card"><b>Meeting reports</b>'+L.meetings.slice().reverse().map(m=>'<div class="mute" style="margin-top:6px">'+esc((m.at||"").replace("T"," "))+' · '+esc(ST[m.outcome]||m.outcome)+'</div><div>'+esc([m.needs&&"Needs: "+m.needs,m.objections&&"Concerns: "+m.objections,m.next&&"Next: "+m.next,m.note].filter(Boolean).join(" · "))+'</div>').join("")+'</div>':"")
   +((L.notes||[]).length?'<div class="card"><b>History</b>'+L.notes.slice().reverse().map(n=>'<div class="mute" style="margin-top:6px">'+esc(n.t?.replace("T"," "))+'</div><div>'+esc(n.note)+'</div>').join("")+'</div>':"");
  document.getElementById("sheet").classList.add("show");
}
const val=i=>document.getElementById(i).value, tog=i=>{const e=document.getElementById(i);e.style.display=e.style.display==="none"?"block":"none"};
function result(j){
  if(!j.links||!j.links.length){ toast(j.msg.split(String.fromCharCode(10))[0].slice(0,140)); return }
  document.getElementById("sheetBody").innerHTML='<button class="x" onclick="closeSheet()">✕</button><h2 style="margin:4px 0 8px;font-size:18px">'+(j.ok?"✅ Saved":"⚠️ Not saved")+'</h2><div class="card" style="white-space:pre-wrap">'+esc(j.msg)+'</div>'+j.links.map(l=>'<a class="btn p" style="text-decoration:none" target="_blank" rel="noopener" href="'+esc(l.href)+'">'+esc(l.text.charAt(0).toUpperCase()+l.text.slice(1))+'</a>').join("");
  document.getElementById("sheet").classList.add("show") }
function closeSheet(){document.getElementById("sheet").classList.remove("show")}
document.getElementById("sheet").onclick=e=>{if(e.target.id==="sheet")closeSheet()};
function act(id,a,f={}){
  if(a==="meeting"&&!f.when) return toast("Pick the meeting date and time");
  if(a==="later"&&!f.when) return toast("Pick a date");
  if(a==="closed"&&(!f.amount||!f.service)) return toast("Add the amount and the service");
  if(a==="meetdone"){ if(!f.outcome) return toast("Pick how the meeting ended"); if(f.outcome==="closed"&&(!f.amount||!f.service)) return toast("Add the amount and the service"); if(f.outcome==="later"&&!f.when) return toast("Pick the follow-up date") }
  const o=out(); o.push({cid:Date.now().toString(36)+Math.random().toString(36).slice(2,7),id,a,...f,at:Date.now()}); setOut(o);
  closeSheet(); toast(navigator.onLine?"Saving…":"Saved offline. It will sync when you're back online."); flush();
}
async function flush(){
  if(flush.busy||!navigator.onLine) return; flush.busy=1;
  try{ for(const x of out()){ const r=await fetch(BASE+"act",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify(x)}); if(!r.ok&&r.status!==409) throw 0; const j=await r.json().catch(()=>({})); setOut(out().filter(y=>y.cid!==x.cid)); if(j.msg) result(j) } await load() }
  catch(e){} finally{flush.busy=0}
}
async function load(){ try{ const r=await fetch(BASE+"data",{cache:"no-store"}); if(r.ok){ D=await r.json(); localStorage.setItem("d",JSON.stringify(D)) } }catch(e){} paint() }
function go(t){tab=t;window.scrollTo(0,0);paint()}
document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>go(b.dataset.t));
addEventListener("online",()=>{paint();flush()}); addEventListener("offline",paint);
document.addEventListener("visibilitychange",()=>{if(!document.hidden){flush();load()}});
if("serviceWorker" in navigator) navigator.serviceWorker.register(BASE+"sw.js",{scope:BASE});
paint(); flush(); load(); setInterval(()=>{if(!document.hidden){flush();load()}},60000);
</script></body></html>`;
