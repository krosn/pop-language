/* ------------------------------------------------------------------
   Pop Language: static site, no build step, no accounts.
   content/languages.json            per-language settings (voices, hints)
   content/profiles/index.json       list of profile ids (drives the dropdown)
   content/profiles/<id>.json        a profile: interests, language, level, use cases, lesson list
   content/lessons/<lang>/<slug>/    lesson.json, audio.json, audio/*.mp3 (shared by any profile)
   Text markup: apostrophe after a stressed vowel -> combining accent.
   {{word}} = target-language word, {{word|p}} = word + play button, [[word]] = play button only.
   ------------------------------------------------------------------ */
const st = s => s.replace(/'/g, "́");
const $ = s => document.querySelector(s);
const esc = s => s.replace(/&/g,"&amp;").replace(/"/g,"&quot;").replace(/</g,"&lt;");
const ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9v6h4l5 4V5L7 9H3zm13.5 3A4.5 4.5 0 0 0 14 8v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z"/></svg>';

let LANGS = {}, PROFILES = [], P = null, LANG = null;       // all languages, all profiles, current profile, its language
const LCACHE = {};                                            // "ru/slug" -> lesson
let AUDIO = {};                                               // "voice|text" -> url (current lesson)

const voiceName = v => (LANG.voices && LANG.voices[v]) || v;
const play = (t, voice, cls="") => `<button class="play ${cls}" type="button" data-say="${esc(st(t))}" data-voice="${voice || LANG.defaultVoice}" aria-label="Listen">${ICON}</button>`;
const md = s => s.replace(/\{\{(.+?)\|p\}\}/g,(m,t)=>`<span class="ru">${st(t)}</span>${play(t)}`)
                 .replace(/\{\{(.+?)\}\}/g,(m,t)=>`<span class="ru">${st(t)}</span>`)
                 .replace(/\[\[(.+?)\]\]/g,(m,t)=>play(t));
const plain = s => s.normalize("NFC").replace(/[́']/g,"").replace(/ё/gi,"е").toLowerCase().replace(/[\s.!?,;:]+$/g,"").replace(/\s+/g," ").trim();
const getJSON = async u => { const r = await fetch(u); if(!r.ok) throw new Error(u + " " + r.status); return r.json(); };

/* ---- saved progress (this browser only, one bucket per profile) ---- */
const pkey = () => "pop-language:v1:" + P.id;
const load = () => { try { return JSON.parse(localStorage.getItem(pkey())) || {}; } catch(e){ return {}; } };
const save = s => { try { localStorage.setItem(pkey(), JSON.stringify(s)); } catch(e){} };
const isDone = ref => { const s = load(); return !!(s.done && s.done[ref]); };
function setDone(ref, v, score){ const s = load(); s.done = s.done || {}; s.done[ref] = v; if(score){ s.score = s.score||{}; s.score[ref] = score; } save(s); }
const lastProfile = () => { try { return localStorage.getItem("pop-language:profile"); } catch(e){ return null; } };

/* ---- audio ---- */
let cur = null, curBtn = null;
function stopAudio(){ if(cur){ cur.pause(); cur = null; } if("speechSynthesis" in window) speechSynthesis.cancel(); if(curBtn){ curBtn.classList.remove("on"); curBtn = null; } }
function ttsFallback(text, btn){
  if(!("speechSynthesis" in window)) return;
  const u = new SpeechSynthesisUtterance(text.replace(/́/g,"")); u.lang = LANG.tts || "en";
  u.onend = u.onerror = () => btn && btn.classList.remove("on"); speechSynthesis.speak(u);
}
function speak(text, voice, btn){
  stopAudio(); curBtn = btn || null; if(btn) btn.classList.add("on");
  const f = AUDIO[`${voice}|${text.normalize("NFC")}`];
  if(!f) return ttsFallback(text, btn);
  const a = new Audio(f); cur = a; a.preservesPitch = true; a.playbackRate = $("#slow").checked ? 0.7 : 1;
  const done = () => btn && btn.classList.remove("on");
  a.onended = done; a.onerror = () => { done(); ttsFallback(text, btn); };
  a.play().catch(() => { done(); ttsFallback(text, btn); });
}
document.addEventListener("click", e => { const b = e.target.closest("button.play"); if(b && b.dataset.say) speak(b.dataset.say, b.dataset.voice, b); });

/* ---- routing: #/<profile>  or  #/<profile>/<lang>/<slug> ---- */
async function lessonOf(ref){
  if(!LCACHE[ref]){ const [lang, slug] = ref.split("/"); LCACHE[ref] = getJSON(`content/lessons/${lang}/${slug}/lesson.json`); }
  return LCACHE[ref];
}
async function loadAudio(ref){
  /* audio.json maps "voice|text" to a path inside content/audio/<lang>/<voice>/ (a store shared by all lessons) */
  const [lang, slug] = ref.split("/");
  try { const m = await getJSON(`content/lessons/${lang}/${slug}/audio.json`); AUDIO = {}; for(const k in m) AUDIO[k] = "content/" + m[k]; } catch(e){ AUDIO = {}; }
  keepOffline(Object.values(AUDIO));
}

/* Offline use: once a lesson is open, quietly save its audio so the whole lesson also works without a connection.
   (The service worker, sw.js, also caches each clip the first time it plays.) */
const offlineDone = new Set();
async function keepOffline(urls){
  if(!("caches" in window) || !navigator.serviceWorker || !navigator.serviceWorker.controller) return;
  try {
    const cache = await caches.open("pop-language-audio-v1");
    const todo = [...new Set(urls)].filter(u => !offlineDone.has(u));
    for(let i = 0; i < todo.length; i += 4){
      await Promise.all(todo.slice(i, i + 4).map(async u => {
        const abs = new URL(u, location.href).href;
        if(!(await cache.match(abs))) { const r = await fetch(abs); if(r.ok) await cache.put(abs, r); }
        offlineDone.add(u);
      }));
    }
  } catch(e){ /* offline caching is a bonus, never an error */ }
}
async function route(){
  stopAudio();
  const parts = location.hash.replace(/^#\/?/, "").split("/").filter(Boolean);
  let prof = PROFILES.find(p => p.id === parts[0]) || PROFILES.find(p => p.id === lastProfile()) || PROFILES[0];
  P = prof; LANG = LANGS[P.language];
  try { localStorage.setItem("pop-language:profile", P.id); } catch(e){}
  $("#profile").value = P.id;
  const ref = parts.length >= 3 ? parts[1] + "/" + parts[2] : null;
  $("#home").style.visibility = ref ? "visible" : "hidden";
  $("#home").href = "#/" + P.id;
  if(ref && allRefs().includes(ref)) { const L = await lessonOf(ref); await loadAudio(ref); showLesson(ref, L); }
  else await showLanding();
  window.scrollTo(0, 0);
}
const allRefs = () => P.collections.flatMap(c => c.lessons);
window.addEventListener("hashchange", route);
$("#home").onclick = e => { e.preventDefault(); location.hash = "#/" + P.id; };

/* ---- landing ---- */
async function showLanding(){
  document.title = `Pop Language: ${P.name} ${P.flag}`;
  const refs = allRefs(), ls = await Promise.all(refs.map(lessonOf));
  const done = refs.filter(isDone).length, s = load();
  const next = refs.find(r => !isDone(r));
  const dl = (k, v) => v && v.length ? `<dt>${k}</dt><dd>${[].concat(v).join(", ")}</dd>` : "";
  let html = `<header><div class="kicker">${LANG.name} · ${P.dialect}</div><h1>One small pattern at a time</h1>
   <p class="sub">Short interactive lessons: learn it, hear it, practice it. About 10 minutes each.</p></header>
   <div class="card profilecard"><h2>${P.flag} ${P.name}</h2><p style="margin:0">${P.intro || ""}</p><dl>${dl("Level", P.level)}${dl("Learning for", P.useCases)}${dl("Into", P.interests)}</dl></div>
   <div class="card summary"><div><b>${done} of ${refs.length}</b> lessons complete</div><div class="meter"><i style="width:${refs.length ? Math.round(done/refs.length*100) : 0}%"></i></div></div>`;
  if(!refs.length) html += `<div class="card empty">Lessons for this profile are coming soon.</div>`;
  let n = 0;
  for(const w of P.collections){
    html += `<div class="collection">${w.title}</div>`;
    for(const ref of w.lessons){
      const L = ls[n++], d = isDone(ref), sc = s.score && s.score[ref];
      html += `<div class="card lcard ${d?"done":""}"><div class="num">${d?"✓":n}</div>
      <div><h3>${st(L.title)}</h3><div class="muted" style="font-size:.92rem">${st(L.pattern)}</div></div>
      <div class="lbody"><p style="margin:.4em 0">${st(L.blurb)}</p>
       <div>${(L.tags||[]).map(t=>`<span class="chip">${t}</span>`).join("")}</div>
       <div class="actions"><span class="status ${d?"done":""}">${d ? "Completed" + (sc ? ` · ${sc[0]}/${sc[1]} first try` : "") : "Not started"}</span>
        <label class="check"><input type="checkbox" data-done="${ref}" ${d?"checked":""}> Mark as done</label>
        <a class="btn ${d?"ghost":""}" href="#/${P.id}/${ref}">${d?"Review":(next===ref?"Start":"Open")}</a></div></div></div>`;
    }
  }
  $("#view").innerHTML = html;
  $("#view").querySelectorAll("[data-done]").forEach(c => c.onchange = () => { setDone(c.dataset.done, c.checked); showLanding(); });
}

/* ---- lesson ---- */
function showLesson(ref, L){
  document.title = `${LANG.name}: ` + plain(L.title);
  const n = allRefs().indexOf(ref) + 1;
  $("#view").innerHTML = `<header><div class="kicker">Lesson ${n} · ${st(L.pattern)}</div><h1>${st(L.title)}</h1><p class="sub">About 10 minutes. Tap ▶ anywhere to hear it.</p></header>
   <section>${L.learn.map(md).join("")}</section>
   <section id="hear"></section><section id="practice"></section>`;
  $("#hear").innerHTML = `<div class="card"><h2>${L.wordsTitle}</h2><p class="sub" style="margin-top:-.3em">${L.wordsSub}</p><table><tr><th>${L.wordCols[0]}</th><th>${L.wordCols[1]}</th><th></th></tr>` +
   L.words.map(([b,p,en]) => `<tr><td><div class="wordrow"><span class="ru">${st(b)}</span>${play(b)}</div></td><td><div class="wordrow"><span class="ru">${st(p)}</span>${play(p)}</div></td><td class="muted" style="font-size:.88rem">${en}</td></tr>`).join("") + `</table></div>`;
  practice(ref, L);
}

/* After feedback appears the card grows: scroll just enough that the whole card (and always the Next button) is on screen. */
function keepCardInView(){
  requestAnimationFrame(() => requestAnimationFrame(() => {
    const card = document.querySelector("#practice .card"), btn = document.querySelector("#next");
    if(!card || !btn) return;
    const nav = document.querySelector(".nav"), top = (nav ? nav.getBoundingClientRect().bottom : 0) + 8, bottom = window.innerHeight - 12;
    const c = card.getBoundingClientRect(), b = btn.getBoundingClientRect();
    let dy = 0;
    if(c.bottom > bottom) dy = c.bottom - bottom;          // bring the bottom of the card into view
    if(c.top - dy < top) dy = Math.max(c.top - top, 0);      // but never push the top of the card off screen...
    if(b.bottom - dy > bottom) dy = b.bottom - bottom;       // ...unless needed to keep the Next button visible
    if(dy > 0) window.scrollBy({top: dy, behavior: "smooth"});
  }));
}

function practice(ref, L){
  const Pn = $("#practice"); let queue = [], pos = 0, results = {}, total = 0, retries = {};
  const shuffle = a => { a = a.slice(); for(let i=a.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a; };
  const hintLabel = L.hintLabel || "Dictionary form";
  function start(ix){ queue = ix.slice(); total = ix.length; pos = 0; results = {}; retries = {}; renderQ(); }
  function renderQ(){
    stopAudio();
    if(pos >= queue.length) return renderDone();
    const i = queue[pos], q = L.ex[i], v = q.voice || LANG.defaultVoice;
    const full = q.say ? st(q.say) : st(q.s).replace("___", st(q.a));
    const hint = q.base ? `<div class="muted">${hintLabel}: <span class="ru">${st(q.base)}</span></div>` : "";
    let body = "";
    if(q.k === "listen") body = `<p style="margin:.2em 0 .6em"><b>${q.q}</b></p><div>${play(q.say, v, "lg")} <span class="muted" style="margin-left:8px">Tap to listen (as often as you like)</span></div>`;
    else if(q.k === "type"){ const p = st(q.s).split("___");
      body = `<div class="sent">${p[0]}<input class="ans" id="inp" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Your answer">${p[1]||""}</div>${hint}<p class="muted" style="margin:.4em 0 0;font-size:.9rem">${LANG.typeHint}</p>`; }
    else body = `<div class="sent">${st(q.s).replace("___",'<span class="blank" id="blank">&nbsp;&nbsp;&nbsp;</span>')}</div>${hint}`;
    body += q.k === "type" ? `<div class="actions"><button class="btn" id="check" type="button">Check</button><button class="btn ghost" id="skip" type="button">I don't know</button></div>`
      : `<div class="opts" id="opts">` + shuffle(q.opts).map(o => `<button class="opt" type="button" data-v="${esc(o)}">${st(o)}</button>`).join("") + `</div>`;
    Pn.innerHTML = `<div class="card"><div class="qhead"><span>Question ${pos+1} of ${queue.length}${retries[i] ? " · try again" : ""}</span>
      <span><span class="pill">${q.tag||""}</span> <span class="pill voice" title="Voice you will hear">🔊 ${voiceName(v)}</span></span></div>
      <div class="bar"><i style="width:${Math.round(pos/queue.length*100)}%"></i></div>${body}<div id="fb"></div></div>`;
    if(q.k === "type"){ const inp = $("#inp"); inp.focus({preventScroll:true});
      $("#check").onclick = () => inp.value.trim() ? answer(inp.value) : inp.focus(); $("#skip").onclick = () => answer("");
      inp.onkeydown = e => { if(e.key === "Enter" && inp.value.trim()) answer(inp.value); };
    } else $("#opts").onclick = e => { const b = e.target.closest(".opt"); if(b && !b.disabled) answer(b.dataset.v); };

    function answer(given){
      const ok = !!given && plain(given) === plain(q.a);
      if(!(i in results)) results[i] = ok;
      if(!ok){ retries[i] = (retries[i]||0)+1; queue.push(i); }
      if(q.k === "type"){ const inp = $("#inp"); inp.disabled = true; inp.style.borderColor = ok ? "var(--ok)" : "var(--bad)"; $("#check").disabled = $("#skip").disabled = true; }
      else { document.querySelectorAll("#opts .opt").forEach(b => { b.disabled = true; if(plain(b.dataset.v) === plain(q.a)) b.classList.add("ok"); else if(plain(b.dataset.v) === plain(given)) b.classList.add("bad"); });
        const bl = $("#blank"); if(bl){ bl.innerHTML = st(q.a); bl.classList.add(ok?"ok":"bad"); } }
      const last = pos === queue.length - 1 && ok;
      $("#fb").innerHTML = `<div class="fb ${ok?"ok":"bad"}"><b class="t">${ok ? "Correct!" : (given ? "Not quite." : "No problem.") + ` The answer is <span class="ru">${st(q.a.replace(/\.$/,""))}</span>. This one will come back at the end.`}</b>
        <div class="wordrow"><span class="ru big">${full}</span>${play(full, v)}</div><div class="muted">${q.en}</div><div style="margin-top:6px">${md(q.why)}</div></div>
        <div class="actions"><button class="btn" id="next" type="button">${last ? "See results" : "Next"}</button></div>`;
      $("#next").focus({preventScroll:true});
      keepCardInView();
      $("#next").onclick = () => { pos++; renderQ(); Pn.scrollIntoView({behavior:"smooth", block:"start"}); };
      if(ok) speak(full, v, document.querySelector("#fb .play"));
    }
  }
  async function renderDone(){
    const good = Object.values(results).filter(Boolean).length;
    const missed = Object.keys(results).filter(i => !results[i]).map(Number);
    setDone(ref, true, [good, total]);
    const refs = allRefs(), nextRef = refs.slice(refs.indexOf(ref) + 1).find(r => !isDone(r)) || refs.find(r => !isDone(r));
    const msg = good === total ? "Perfect on the first try. You have this pattern." : good/total >= .75 ? "Strong. The ones you missed came back and you got them." : "Good start. You worked through the misses, and that is how it sticks.";
    Pn.innerHTML = `<div class="card"><h2>Results</h2><div class="score">${good}<span class="muted" style="font-size:1.4rem"> / ${total}</span></div>
      <p class="muted" style="margin-top:0">right on the first try. Everything is correct now, including the retries.</p><p>${msg}</p>
      ${missed.length ? `<p><b>Worth another look:</b></p><ul class="missed">` + missed.map(i => { const q = L.ex[i], f = q.say ? st(q.say) : st(q.s).replace("___", st(q.a));
         return `<li><span class="ru">${f}</span> ${play(f, q.voice)}<br><span class="muted">${q.en}</span></li>`; }).join("") + `</ul>` : ""}
      <div class="note"><b>Lesson ${refs.indexOf(ref)+1} is marked complete.</b></div>
      <div class="actions"><a class="btn" href="#/${P.id}">Back to all lessons</a>
       ${nextRef ? `<a class="btn ghost" href="#/${P.id}/${nextRef}">Next lesson</a>` : ""}
       <button class="btn ghost" id="again" type="button">Practice again</button></div></div>`;
    $("#again").onclick = () => start(L.ex.map((_, i) => i));
  }
  Pn.innerHTML = `<div class="card"><h2>Practice</h2><p>${L.ex.length} quick questions: choose, listen and type. Each question has a voice badge so you know who you will hear. Any you miss come back at the end.</p><button class="btn" id="go" type="button">Start practice</button></div>`;
  $("#go").onclick = () => start(L.ex.map((_, i) => i));
}

if("serviceWorker" in navigator && /^https?:$/.test(location.protocol)) window.addEventListener("load", () => navigator.serviceWorker.register("sw.js").catch(() => {}));

(async function(){
  try {
    LANGS = await getJSON("content/languages.json");
    const ids = await getJSON("content/profiles/index.json");
    PROFILES = await Promise.all(ids.map(id => getJSON(`content/profiles/${id}.json`)));
  } catch(e){ $("#view").innerHTML = '<div class="card">Could not load the site content. If you opened this file directly, serve the site folder over http (see the README).</div>'; return; }
  $("#profile").innerHTML = PROFILES.map(p => `<option value="${p.id}">${p.name} ${p.flag}</option>`).join("");
  $("#profile").onchange = e => { location.hash = "#/" + e.target.value; };
  route();
})();
