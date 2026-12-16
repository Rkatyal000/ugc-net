/* UGC-NET practice test — single-page app, no dependencies.
   State lives in localStorage so a refresh never loses answers or time. */
(function () {
  "use strict";

  const TESTS = window.TESTS;               // newest first; each has papers {paper1, paper2}
  // all days are open now. Set LOCK_BY_DATE = true to unlock each day only on its own date again.
  const LOCK_BY_DATE = false;
  const PREVIEW = !LOCK_BY_DATE || /[?&]preview=all\b/.test(location.search);
  function todayISO() { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; }
  function isOpen(t) { return isPYQ(t) || PREVIEW || t.date <= todayISO(); }
  // the featured paper: today's day if there is one, else the latest day already reached, else the newest
  const isPYQ = t => t && t.kind === "pyq";
  const DAILY = TESTS.filter(t => !isPYQ(t)), PYQS = TESTS.filter(isPYQ);
  function currentTest() { const t = todayISO(); return DAILY.find(x => x.date === t) || DAILY.find(x => x.date <= t) || DAILY[0] || TESTS[0]; }
  let TEST = currentTest();
  let PAPERS = TEST.papers;
  function useTest(id) { TEST = TESTS.find(t => t.id === id) || TESTS.find(t => t.id === "day1") || TESTS[0]; PAPERS = TEST.papers; return TEST; }
  function testName(t) { return isPYQ(t) ? t.label : `${t.label} · ${fmtDay(t.date)}`; }
  function fmtDay(iso) { return new Date(iso + "T00:00:00").toLocaleDateString([], { weekday: "short", day: "numeric", month: "short" }); }
  function relDay(iso) {
    const d = Math.round((new Date(iso + "T00:00:00") - new Date(new Date().toDateString())) / 86400000);
    return d === 0 ? "Today" : d === -1 ? "Yesterday" : d === 1 ? "Tomorrow" : "";
  }
  const SESSION_KEY = "ugcnet.session.v3"; // v3: syllabus-blueprint paper (Dec 2026); older in-progress tests are discarded
  const HISTORY_KEY = "ugcnet.history.v1";
  const ATTEMPTS_KEY = "ugcnet.attempts.v1";   // full snapshots of submitted attempts, so old results/reports can be reopened
  const MAX_SAVED_ATTEMPTS = 25;
  const QUALIFY_PCT = 40; // NTA minimum aggregate for General/EWS (35% for reserved categories)
  const LETTERS = ["A", "B", "C", "D"];

  const TIPS = {
    "Teaching Aptitude": "Revise formative vs summative vs diagnostic assessment, Bloom's revised taxonomy, and learner-centred methods (inquiry-based learning, authentic assessment).",
    "Research Aptitude": "Revise research designs, sampling types, variables, literature review and research ethics.",
    "Comprehension": "Practise one unseen passage a day. Find the central idea first, then the author's attitude, then the details. Answer only from the passage, not from what you already know.",
    "Communication": "Revise feedback, types of noise (semantic, physical, psychological), barriers to listening and the limits of text-only media.",
    "Mathematical Reasoning": "Practise number series, ratios, successive percentage changes and averages under time pressure, aiming for under 60 seconds per question.",
    "Logical Reasoning": "Practise syllogisms with Venn diagrams, fallacies (affirming the consequent), letter coding and the Indian pramanas (pratyaksha, anumana, upamana, shabda).",
    "Data Interpretation": "Do one table or chart set daily: totals, percentage change, averages and ratios. Simplify before you calculate.",
    "ICT": "Revise operating systems vs languages, HTTPS/HTTP/FTP/SMTP, phishing and bandwidth.",
    "People, Development & Environment": "Revise renewable energy, eutrophication, polluter-pays, greenhouse gases, the SDGs (2015) and Article 48A.",
    "Higher Education System": "Revise the roles of UGC and NAAC, NEP 2020 (GER 50% by 2035, ABC, multiple entry–exit), SWAYAM and inclusive access.",
    "IR Theories, Concepts & Approaches": "Compare realism (classical, structural, defensive), liberalism, constructivism, the English School and dependency theory on anarchy, institutions and key thinkers.",
    "International History & Chronology": "Build a single timeline (1648 → today) of treaties, wars, doctrines and summits, and revise it daily.",
    "Strategic Studies, Conflict & Security": "Revise Clausewitz, Mahan, Liddell Hart and Kautilya's mandala, plus deterrence, MAD, minimum credible deterrence, CBMs and hybrid warfare.",
    "UN, International Organisations & Global Governance": "Revise UN Charter articles, UN organs and the veto, ICJ vs ICC, Bretton Woods/WTO, R2P, NPT and the idea of global governance.",
    "India's Foreign Policy & Bilateral Relations": "Revise Panchsheel, Look → Act East, Connect Central Asia, the Gujral Doctrine, Neighbourhood First, strategic autonomy, Simla, the India–US nuclear deal, IPOI and the Quad.",
    "South Asia": "Revise SAARC and BIMSTEC, the Indus Waters Treaty, the India–Bangladesh land boundary, the Kartarpur Corridor and China's port projects in the region.",
    "Southeast Asia & Indo-Pacific": "Revise ASEAN (Bangkok Declaration 1967, Jakarta secretariat, members), the TAC, RCEP, UNCLOS and the 2016 South China Sea award.",
    "West Asia": "Revise the GCC, Camp David, Oslo, the Abraham Accords, the JCPOA and Chabahar.",
    "Africa": "Revise OAU (1963) → AU (2002, Addis Ababa), AfCFTA and the end of apartheid (1994).",
    "Europe, Russia & Former Soviet Region": "Revise EU milestones (Maastricht, the euro), NATO Article 5, the CIS, the Two Plus Four Treaty and the SCO.",
    "Americas": "Revise the Monroe Doctrine, the OAS, NAFTA → USMCA (2020) and Mercosur (1991).",
    "Thinkers, Books & Authors": "Make flashcards of author → book → core idea (Waltz, Bull, Keohane, Huntington, Said, Wallerstein, Cox).",
    "Political Theory & Thought": "Revise liberty, equality, justice (Rawls, Nozick, Sen), rights, democracy and power, plus the key Western (Plato to Rawls) and Indian (Kautilya to Ambedkar) thinkers with their main works.",
    "Comparative Politics & Political Analysis": "Revise approaches (systems, structural-functional, political economy), party and electoral systems, political culture, development and democratisation, with the thinkers associated with each.",
    "Indian Government & Politics": "Revise the Constitution's key articles and amendments, Parliament, the executive, the judiciary, federalism, the Election Commission, and the important court cases.",
    "Public Administration & Governance": "Revise administrative theories (Weber, Taylor, Simon, New Public Management), Indian administration, local governance (73rd/74th Amendments), RTI and accountability.",
    "Contemporary International Developments": "Read a monthly current-affairs digest covering G20, BRICS and NATO membership changes and new connectivity corridors (e.g. IMEC).",
  };



  const app = document.getElementById("app");
  let session = load(SESSION_KEY);
  if (session) useTest(session.testId || "day1");
  let tickHandle = null;
  let lastTick = 0;
  let reviewFilter = { paper: "all", status: "all", section: "all" };

  // ---------- utils ----------
  function load(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function save() { localStorage.setItem(SESSION_KEY, JSON.stringify(session)); }
  function esc(s) { return String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }
  function fmtClock(ms) {
    const t = Math.max(0, Math.ceil(ms / 1000));
    const h = Math.floor(t / 3600), m = Math.floor((t % 3600) / 60), s = t % 60;
    return (h ? h + ":" : "") + String(m).padStart(2, "0") + ":" + String(s).padStart(2, "0");
  }
  function fmtDur(sec) {
    sec = Math.round(sec);
    const m = Math.floor(sec / 60), s = sec % 60;
    return m ? `${m}m ${String(s).padStart(2, "0")}s` : `${s}s`;
  }
  function pct(a, b) { return b ? Math.round((a / b) * 1000) / 10 : 0; }
  function mulberry32(a) {
    return function () {
      a |= 0; a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function shuffle(a, rand) {
    for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rand() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
  }
  function shuffledIdx(rand) { return shuffle([0, 1, 2, 3], rand); }
  // passage / table sets stay together (in their own order); everything else is shuffled freely
  function shuffleBlocks(qs, rand) {
    const blocks = [];
    qs.forEach((q, i) => {
      const last = blocks[blocks.length - 1];
      if (q.group && last && last.group === q.group) last.idx.push(i);
      else blocks.push({ group: q.group, idx: [i] });
    });
    return shuffle(blocks, rand).flatMap(b => b.idx);
  }
  function partsHTML(q) {
    let h = "";
    if (q.items) {
      const plain = q.items.every(([k]) => k.length === 1);
      h += `<div class="q-items ${plain ? "lettered" : "labelled"}">${q.items.map(([k, t]) =>
        `<div class="q-item"><span class="q-key">${esc(k)}${plain ? "." : ":"}</span><span>${esc(t)}</span></div>`).join("")}</div>`;
    }
    if (q.lists) {
      const L = q.lists, roman = ["I", "II", "III", "IV", "V"];
      h += `<div class="tbl-wrap"><table class="tbl match-tbl"><thead><tr><th colspan="2">${esc(L.heads[0])}</th><th colspan="2">${esc(L.heads[1])}</th></tr></thead><tbody>
        ${L.left.map((x, i) => `<tr><td class="mk">${String.fromCharCode(65 + i)}.</td><td>${esc(x)}</td><td class="mk">${roman[i]}.</td><td>${esc(L.right[i])}</td></tr>`).join("")}
        </tbody></table></div>`;
    }
    if ((q.items || q.lists) && !/choose the correct answer/i.test(q.q)) h += `<div class="q-ask">Choose the correct answer from the options given below:</div>`;
    return h;
  }
  function passageHTML(P, q, compact) {
    const g = q.group && P.groups && P.groups[q.group];
    if (!g) return "";
    const body = (g.text ? `<p>${esc(g.text)}</p>` : "") + (g.table ? `<div class="tbl-wrap"><table class="tbl passage-tbl"><thead><tr>${g.table.headers.map((h, i) => `<th${i ? ' class="num"' : ""}>${esc(h)}</th>`).join("")}</tr></thead>
      <tbody>${g.table.rows.map(r => `<tr>${r.map((c, i) => `<td${i ? ' class="num"' : ""}>${esc(c)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>` : "");
    return compact
      ? `<details class="passage"><summary>${g.table ? "Show the data table" : "Show the passage"}</summary><div class="passage-title">${esc(g.title)}</div>${body}</details>`
      : `<div class="passage"><div class="passage-title">${esc(g.title)}</div>${body}</div>`;
  }
  // durations come from the data (90 min per paper); these format them for display
  const P1MIN = TESTS[0].papers.paper1.minutes, P2MIN = TESTS[0].papers.paper2.minutes, TOTALMIN = P1MIN + P2MIN;
  function fmtMin(m) { return m % 60 === 0 ? `${m / 60} hr${m > 60 ? "s" : ""}` : `${m} min`; }
  function isRight(q, a) { return a !== undefined && (a === q.answer || (q.accept || []).includes(a) || !!q.dropped); }
  function isKey(q, orig) { return orig === q.answer || (q.accept || []).includes(orig); }
  function sectionsOf(paper) {
    const seen = [];
    paper.questions.forEach(q => { if (!seen.includes(q.section)) seen.push(q.section); });
    return seen;
  }
  function level(p) { return p >= 75 ? "strong" : p >= 50 ? "moderate" : "weak"; }
  const LEVEL_LABEL = { strong: "Strong", moderate: "Average", weak: "Needs work" };
  const LEVEL_COLOR = { strong: "var(--ok)", moderate: "#d98a00", weak: "var(--bad)" };

  // ---------- session lifecycle ----------
  function newSession(name, mode, testId) {
    useTest(testId);
    const order = mode === "full" ? ["paper1", "paper2"] : [mode];
    const rand = mulberry32((Date.now() ^ (Math.random() * 1e9)) >>> 0);
    const papers = {};
    order.forEach(id => {
      const perm = {};
      PAPERS[id].questions.forEach(q => { perm[q.n] = q.fixed ? [0, 1, 2, 3] : shuffledIdx(rand); });   // "all of the above"-type options keep NTA's order
      const order = shuffleBlocks(PAPERS[id].questions, rand);
      papers[id] = { status: "pending", answers: {}, marked: {}, visited: {}, time: {}, cur: 0, perm, order };
    });
    session = { name, mode, testId: TEST.id, order, idx: 0, papers, createdAt: Date.now(), phase: "ready" };
    save();
  }

  function curId() { return session.order[session.idx]; }
  // order[pos] = index into P.questions; older saved sessions have no order → natural order
  function orderOf(st, P) { return st.order || P.questions.map((_, i) => i); }
  function curQ() { const st = curState(), P = curPaper(); return P.questions[orderOf(st, P)[st.cur]]; }
  function curPaper() { return PAPERS[curId()]; }
  function curState() { return session.papers[curId()]; }

  function startPaper() {
    const st = curState();
    st.status = "running";
    st.startedAt = Date.now();
    st.endsAt = st.startedAt + curPaper().minutes * 60 * 1000;
    st.visited[curQ().n] = true;
    session.phase = "exam";
    save();
    render();
  }

  function submitPaper(auto) {
    const st = curState();
    if (st.status !== "running") return;
    const title = curPaper().title;
    st.status = "done";
    st.submittedAt = Math.min(Date.now(), st.endsAt);
    st.auto = !!auto;
    stopTick();
    if (session.idx < session.order.length - 1) {
      session.idx++;
      session.phase = "between";
    } else {
      session.phase = "result";
      session.finishedAt = Date.now();
      recordHistory();
      sendToTeacher();
    }
    save();
    closeModal();
    render();
    if (auto) toast(`Time is up — ${title} was submitted automatically.`);
  }

  // ---------- timer ----------
  function startTick() {
    stopTick();
    lastTick = lastTick || Date.now();
    tickHandle = setInterval(tick, 250);
    tick();
  }
  function stopTick() { if (tickHandle) clearInterval(tickHandle); tickHandle = null; }
  function tick() {
    const st = curState();
    if (!st || st.status !== "running") return stopTick();
    const now = Date.now();
    const q = curQ();
    // per-question time tracking (capped so a sleeping laptop doesn't inflate it)
    const dt = Math.min(now - lastTick, 5000) / 1000;
    lastTick = now;
    st.time[q.n] = (st.time[q.n] || 0) + dt;
    const left = st.endsAt - now;
    const el = document.getElementById("timer");
    if (el) {
      document.getElementById("timer-txt").textContent = fmtClock(left);
      el.className = "timer" + (left <= 60000 ? " crit" : left <= 10 * 60000 ? " low" : "");
    }
    if (!st.warned10 && left <= 10 * 60000 && left > 60000) { st.warned10 = true; toast("10 minutes left for this paper."); }
    if (!st.warned1 && left <= 60000 && left > 0 && curPaper().minutes > 1) { st.warned1 = true; toast("1 minute left — the paper will submit automatically."); }
    if (left <= 0) return submitPaper(true);
    if (Math.floor(now / 1000) % 3 === 0) save();
  }

  // ---------- scoring ----------
  function scorePaper(id) {
    const P = PAPERS[id], st = session.papers[id];
    const bySec = {};
    sectionsOf(P).forEach(s => (bySec[s] = { name: s, total: 0, correct: 0, wrong: 0, skipped: 0, time: 0 }));
    let correct = 0, wrong = 0, skipped = 0, time = 0;
    const pos = {};
    orderOf(st, P).forEach((qi, p) => (pos[P.questions[qi].n] = p + 1));
    const items = P.questions.map(q => {
      const a = st.answers[q.n];
      const status = a === undefined ? "s" : isRight(q, a) ? "c" : "w";
      const s = bySec[q.section];
      s.total++; s.time += st.time[q.n] || 0; time += st.time[q.n] || 0;
      if (status === "c") { correct++; s.correct++; } else if (status === "w") { wrong++; s.wrong++; } else { skipped++; s.skipped++; }
      return { q, a, status, marked: !!st.marked[q.n], t: st.time[q.n] || 0, pos: pos[q.n] };
    }).sort((x, y) => x.pos - y.pos);
    const sections = Object.values(bySec).map(s => ({ ...s, pct: pct(s.correct, s.total), attempted: s.correct + s.wrong,
      acc: pct(s.correct, s.correct + s.wrong), avgT: s.total ? s.time / s.total : 0 }));
    return {
      id, P, st, items, sections, correct, wrong, skipped, total: P.questions.length,
      marks: correct * P.marksPerQ, maxMarks: P.questions.length * P.marksPerQ,
      used: ((st.submittedAt || Date.now()) - (st.startedAt || Date.now())) / 1000,
    };
  }

  function recordHistory() {
    const h = load(HISTORY_KEY) || [];
    const res = session.order.map(scorePaper);
    const marks = res.reduce((a, r) => a + r.marks, 0), max = res.reduce((a, r) => a + r.maxMarks, 0);
    const aid = "a" + Date.now();
    session.aid = aid;
    h.push({
      at: Date.now(), aid, name: session.name, mode: session.mode, testId: TEST.id, marks, max,
      papers: res.map(r => ({ id: r.id, marks: r.marks, max: r.maxMarks })),
    });
    localStorage.setItem(HISTORY_KEY, JSON.stringify(h.slice(-30)));
    saveAttempt(aid, session);
  }

  function saveAttempt(aid, snap) {
    const all = load(ATTEMPTS_KEY) || {};
    all[aid] = JSON.parse(JSON.stringify({ ...snap, phase: "result" }));
    const keys = Object.keys(all).sort();              // ids are time-ordered
    while (keys.length > MAX_SAVED_ATTEMPTS) delete all[keys.shift()];
    try { localStorage.setItem(ATTEMPTS_KEY, JSON.stringify(all)); }
    catch (e) {                                          // storage full: keep the newest half
      keys.slice(0, Math.floor(keys.length / 2)).forEach(k => delete all[k]);
      try { localStorage.setItem(ATTEMPTS_KEY, JSON.stringify(all)); } catch (e2) {}
    }
  }
  function getAttempt(aid) { const all = load(ATTEMPTS_KEY) || {}; return all[aid] || null; }
  // run fn with a saved attempt temporarily loaded as the session (for downloading old reports)
  function withAttempt(snap, fn) {
    const keep = session, keepTest = TEST;
    session = snap; useTest(snap.testId || "day1");
    try { return fn(); } finally { session = keep; TEST = keepTest; PAPERS = TEST.papers; }
  }

  // ---------- rendering ----------
  function render() {
    stopTick();
    window.onbeforeunload = null;
    if (!session || session.phase === "home") return renderHome();
    if (session.phase === "ready" || session.phase === "between") return renderReady();
    if (session.phase === "exam") {
      // resumed after the deadline (tab closed / laptop slept) → submit now
      if (Date.now() >= curState().endsAt) return submitPaper(true);
      return renderExam();
    }
    if (session.phase === "result") return renderResult();
    renderHome();
  }

  function renderHome() {
    const h = (load(HISTORY_KEY) || []).slice().reverse();
    const inProgress = session && session.phase !== "result" && session.phase !== "home";
    const latest = currentTest();
    const open = DAILY.filter(isOpen).sort((x, y) => (y === latest) - (x === latest) || x.day - y.day);
    const upcoming = DAILY.filter(t => !isOpen(t)).reverse();
    const best = h.length ? Math.max(...h.map(r => pct(r.marks, r.max))) : null;
    app.innerHTML = `
    ${navbar()}
    <header class="hero-band">
      <div class="hero-inner">
        <div class="hero-copy">
          <span class="eyebrow"><span class="dot"></span>${relDay(latest.date) === "Today" ? "Today's paper" : "Latest paper"}: ${esc(testName(latest))} · ${esc(latest.level)}</span>
          <h1>Practise UGC-NET the way the <em>real exam</em> feels.</h1>
          <p class="lead">Paper I and Paper II (Code 90 — Political Science) on a real exam clock. The paper submits automatically when time runs out, and you get a section-by-section report on what to work on next.</p>
          <div class="hero-stats">
            <div><b>150</b><span>Questions</span></div>
            <div><b>300</b><span>Marks</span></div>
            <div><b>${fmtMin(TOTALMIN)}</b><span>Duration</span></div>
            <div><b>0</b><span>Negative marking</span></div>
          </div>
        </div>
        <div class="hero-panel">
          ${inProgress ? `
            <div class="panel-ico warn">${ICON.clock}</div>
            <h3>Test in progress</h3>
            <p class="muted">${esc(session.name)} · ${esc(testName(TEST))} · ${esc(curPaper().title)} · ${session.phase === "exam" ? "the timer is still running" : "not started yet"}</p>
            <button class="btn primary lg block" data-act="resume">Resume test</button>
            <button class="btn ghost block" data-act="abandon">Discard and start over</button>
          ` : `
            <h3>Start your mock test</h3>
            <p class="muted small">Enter your name. It appears on your result.</p>
            <label class="field" for="nm">Your name</label>
            <input id="nm" class="text" placeholder="e.g. Priya Sharma" maxlength="60" autocomplete="name" value="${esc((h[0] && h[0].name) || "")}" />
            <button class="btn primary lg block" data-act="start" data-mode="full" data-test="${latest.id}">${ICON.play} Start ${esc(latest.label)} full test · ${fmtMin(TOTALMIN)}</button>
            <div class="split">
              <button class="btn soft" data-act="start" data-mode="paper1" data-test="${latest.id}">Paper I · ${fmtMin(P1MIN)}</button>
              <button class="btn soft" data-act="start" data-mode="paper2" data-test="${latest.id}">Paper II · ${fmtMin(P2MIN)}</button>
            </div>
            <p class="small muted center" style="margin:10px 0 0">Earlier days are listed below.</p>
            <p class="share-note">ⓘ When you submit, your name, answers and full report are shared with your teacher.</p>
            ${best !== null ? `<p class="small muted center" style="margin:12px 0 0">Your best so far: <b>${best}%</b> across ${h.length} attempt${h.length > 1 ? "s" : ""}</p>` : ""}
          `}
        </div>
      </div>
    </header>

    <main class="wrap stack">
      <section>
        <div class="sec-title"><h2>Daily test series</h2><p class="muted">${DAILY.length} full-length papers, all open now. Each day has Paper I (50 questions, ${fmtMin(P1MIN)}) and Paper II (100 questions, ${fmtMin(P2MIN)}).</p></div>
        <div class="day-list">
          ${open.map(t => {
            const rel = relDay(t.date), mine = h.filter(r => (r.testId || "day1") === t.id);
            const top = mine.length ? Math.max(...mine.map(r => pct(r.marks, r.max))) : null;
            return `
          <article class="day-card ${rel === "Today" ? "is-today" : ""}">
            <div class="day-head">
              <div class="day-badge"><span>${esc(t.label.replace("Day ", "DAY"))}</span><b>${new Date(t.date + "T00:00:00").getDate()}</b><i>${new Date(t.date + "T00:00:00").toLocaleDateString([], { month: "short" })}</i></div>
              <div class="day-meta">
                <div class="day-tags">${rel ? `<span class="tag ${rel === "Today" ? "strong" : "moderate"}">${rel}</span>` : ""}<span class="tag level-${esc(t.level.toLowerCase())}">${esc(t.level)}</span>${top !== null ? `<span class="tag">Your best ${top}%</span>` : ""}</div>
                <h3>${esc(t.label)} · ${esc(fmtDay(t.date))}</h3>
                <p class="muted small">${esc(t.blurb)}</p>
              </div>
            </div>
            <details class="day-areas"><summary>See the syllabus areas covered</summary>
              ${["paper1", "paper2"].map(pid => { const p = t.papers[pid]; return `<div class="pc-label" style="margin-top:10px">${esc(p.title)} · ${p.questions.length} questions</div>
              <div class="chips">${sectionsOf(p).map(sx => `<span class="chip">${esc(sx)} <b>${p.questions.filter(q => q.section === sx).length}</b></span>`).join("")}</div>`; }).join("")}
            </details>
            ${inProgress ? "" : `<div class="day-actions">
              <button class="btn ${rel === "Today" ? "primary" : ""}" data-act="start" data-mode="full" data-test="${t.id}">${ICON.play} Full test · ${fmtMin(TOTALMIN)}</button>
              <button class="btn soft" data-act="start" data-mode="paper1" data-test="${t.id}">Paper I</button>
              <button class="btn soft" data-act="start" data-mode="paper2" data-test="${t.id}">Paper II</button>
            </div>`}
          </article>`; }).join("")}
        </div>
        ${upcoming.length ? `<div class="upcoming"><div class="pc-label">Coming up</div><div class="up-list">${upcoming.map(t => `
          <div class="up-item"><span class="up-day">${esc(t.label)}</span><span class="up-date">${esc(fmtDay(t.date))}</span><span class="up-lock">Opens ${relDay(t.date) === "Tomorrow" ? "tomorrow" : "on " + esc(fmtDay(t.date))}</span></div>`).join("")}</div></div>` : ""}
      </section>

      ${PYQS.length ? `<section>
        <div class="sec-title"><h2>Previous-year papers <span class="badge" style="vertical-align:middle">Real exams</span></h2>
        <p class="muted">The actual UGC-NET Politics incl. IR (090) papers exactly as set by NTA: same questions, same order, same topic mix. Answers are from NTA's official final answer key.</p></div>
        ${[...new Set(PYQS.map(t => t.date.slice(0, 4)))].sort().reverse().map(yr => `
        <div class="pyq-year"><span>${yr}</span><i></i><em>${PYQS.filter(t => t.date.startsWith(yr)).length} paper${PYQS.filter(t => t.date.startsWith(yr)).length > 1 ? "s" : ""}</em></div>
        <div class="day-list">
          ${PYQS.filter(t => t.date.startsWith(yr)).map(t => {
            const mine = h.filter(r => r.testId === t.id), top = mine.length ? Math.max(...mine.map(r => pct(r.marks, r.max))) : null;
            const d = new Date(t.date + "T00:00:00");
            return `
          <article class="day-card pyq-card">
            <div class="day-head">
              <div class="day-badge pyq"><span>PYQ</span><b>${d.getDate()}</b><i>${d.toLocaleDateString([], { month: "short", year: "2-digit" })}</i></div>
              <div class="day-meta">
                <div class="day-tags"><span class="tag level-real">Real paper</span><span class="tag">${esc(t.exam.shift)}</span>${top !== null ? `<span class="tag">Your best ${top}%</span>` : ""}</div>
                <h3>${esc(t.exam.exam)} · ${esc(d.toLocaleDateString([], { day: "numeric", month: "long", year: "numeric" }))}</h3>
                <p class="muted small">${esc(t.blurb)}</p>
              </div>
            </div>
            <details class="day-areas"><summary>See the topic mix of this paper</summary>
              ${["paper1", "paper2"].map(pid => { const p = t.papers[pid]; return `<div class="pc-label" style="margin-top:10px">${esc(p.title)} · ${p.questions.length} questions</div>
              <div class="chips">${sectionsOf(p).map(sx => `<span class="chip">${esc(sx)} <b>${p.questions.filter(q => q.section === sx).length}</b></span>`).join("")}</div>`; }).join("")}
            </details>
            ${inProgress ? "" : `<div class="day-actions">
              <button class="btn" data-act="start" data-mode="full" data-test="${t.id}">${ICON.play} Full paper · ${fmtMin(TOTALMIN)}</button>
              <button class="btn soft" data-act="start" data-mode="paper1" data-test="${t.id}">Paper I</button>
              <button class="btn soft" data-act="start" data-mode="paper2" data-test="${t.id}">Paper II</button>
            </div>`}
          </article>`; }).join("")}
        </div>`).join("")}
      </section>` : ""}

      <section>
        <div class="sec-title"><h2>How it works</h2></div>
        <div class="steps">
          <div class="step"><span class="step-ico">${ICON.clock}</span><h4>Timed like the real exam</h4><p>Paper I gets ${P1MIN} minutes and Paper II gets ${P2MIN} minutes (${TOTALMIN} in all). You get warnings at 10 minutes and at 1 minute left, and the paper submits automatically at zero.</p></div>
          <div class="step"><span class="step-ico">${ICON.flag}</span><h4>Mark &amp; revisit</h4><p>The question palette shows what you've answered, skipped and marked for review. Answers are saved as you go, even if the page is refreshed.</p></div>
          <div class="step"><span class="step-ico">${ICON.chart}</span><h4>Know where to improve</h4><p>See your score for every section, your strong and weak areas, time per question, and a review of every answer with its explanation.</p></div>
        </div>
      </section>

      <section class="card">
        <h3>${ICON.info} Exam rules</h3>
        <ul class="rules">
          <li>Every question carries <b>2 marks</b>. There is <b>no negative marking</b>, so answer every question.</li>
          <li>Paper II starts when Paper I is submitted. You can't go back to a paper after submitting it.</li>
          <li>Answered questions that are also marked for review are still counted.</li>
          <li>Progress is saved in this browser. If the page is closed, the timer keeps running.</li>
          <li>Questions and options are shuffled on every attempt, so a retake is a fresh test.</li>
        </ul>
      </section>

      ${h.length ? `
      <section class="card">
        <h3>${ICON.chart} Your previous attempts</h3>
        ${historyTable(h)}
      </section>` : ""}
    </main>
    ${footer()}`;
    bindCommon();
    const nm = document.getElementById("nm");
    if (nm) nm.onkeydown = e => { if (e.key === "Enter") act("start", { dataset: { mode: "full", test: currentTest().id } }); };
  }

  function navbar(right) {
    return `<nav class="nav"><div class="nav-inner">
      <a class="logo" href="#" data-act="${session && session.phase === "exam" ? "" : "home"}"><span class="logo-mark">N</span><span>NET<b>Prep</b></span></a>
      <div class="nav-right">${right || `<span class="small muted hide-sm">UGC-NET · Paper I + Code 90</span>`}</div>
    </div></nav>`;
  }
  function footer() {
    return `<footer class="foot no-print">Practice material for UGC-NET preparation. This is not an official NTA paper. Your answers stay in your own browser.</footer>`;
  }

  const ICON = {
    clock: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    flag: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 21V4h11l-2 4 2 4H5"/></svg>',
    chart: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
    info: '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg>',
    play: '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>',
    grid: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>',
  };

  function historyTable(h) {
    return `<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Date</th><th>Name</th><th>Day</th><th>Test</th>
      <th class="num">Paper I</th><th class="num">Paper II</th><th class="num">Total</th><th class="num">%</th><th class="no-print">Report</th></tr></thead><tbody>
      ${h.map(r => {
        const g = id => { const p = r.papers.find(x => x.id === id); return p ? `${p.marks}/${p.max}` : "—"; };
        const t = TESTS.find(x => x.id === (r.testId || "day1"));
        return `<tr><td>${new Date(r.at).toLocaleString([], { dateStyle: "medium", timeStyle: "short" })}</td><td>${esc(r.name)}</td>
          <td>${t ? esc(testName(t)) : "—"}</td>
          <td>${r.mode === "full" ? "Full test" : r.mode === "paper1" ? "Paper I" : "Paper II"}</td>
          <td class="num">${g("paper1")}</td><td class="num">${g("paper2")}</td><td class="num"><b>${r.marks}/${r.max}</b></td>
          <td class="num">${pct(r.marks, r.max)}%</td>
          <td class="no-print">${r.aid && getAttempt(r.aid) ? `<div class="hist-acts"><button class="btn soft sm" data-act="open-attempt" data-aid="${r.aid}">View</button><button class="btn sm" data-act="dl-attempt" data-aid="${r.aid}">⬇ Report</button></div>` : `<span class="muted small">—</span>`}</td></tr>`;
      }).join("")}</tbody></table></div>`;
  }

  function renderReady() {
    const P = curPaper();
    const between = session.phase === "between";
    const prev = between ? scorePaper(session.order[session.idx - 1]) : null;
    const stepper = session.order.length > 1 ? `<div class="stepper">${session.order.map((id, i) => `
      <div class="stp ${i < session.idx ? "done" : i === session.idx ? "now" : ""}"><span>${i < session.idx ? "✓" : i + 1}</span>${esc(PAPERS[id].title)} · ${fmtMin(PAPERS[id].minutes)}</div>`).join('<i class="stp-line"></i>')}
      <i class="stp-line"></i><div class="stp"><span>★</span>Result</div></div>` : "";
    app.innerHTML = `
    ${navbar(`<span class="small muted">${esc(session.name)}</span>`)}
    <div class="wrap stack narrow">
      ${stepper}
      ${between ? `<div class="notice ok">
        <b>${esc(prev.P.title)} submitted${prev.st.auto ? " automatically (time up)" : ""}.</b>
        You answered ${prev.correct + prev.wrong} of ${prev.total} questions. Your full result will be shown after ${esc(P.title)}.
      </div>` : ""}
      <div class="card ready-card">
        <span class="badge">${esc(testName(TEST))} · ${esc(P.title)}${session.order.length > 1 ? ` · part ${session.idx + 1} of ${session.order.length}` : ""}</span>
        <h2 style="margin-top:.6em">${esc(P.subtitle)}</h2>
        ${isPYQ(TEST) ? `<p class="pyq-source">📄 Real UGC-NET paper: <b>${esc(TEST.exam.exam)}</b>, held on ${esc(TEST.exam.dateText)} (${esc(TEST.exam.shift)}). The questions and option order are exactly as set by NTA; answers are from NTA's official final answer key.</p>` : ""}
        <div class="facts">
          <div><b>${P.questions.length}</b><span>Questions</span></div>
          <div><b>${P.questions.length * P.marksPerQ}</b><span>Marks</span></div>
          <div><b>${P.minutes} min</b><span>Time limit</span></div>
        </div>
        <p class="muted">The timer starts when you press the button below. The paper submits automatically when the time is over.</p>
        <p class="small muted kbd-line">Shortcuts: <b>1–4</b> or <b>A–D</b> to choose an option · <b>→</b>/<b>N</b> save &amp; next · <b>←</b>/<b>P</b> previous · <b>M</b> mark for review</p>
        <div class="actions-row" style="margin-top:16px">
          <button class="btn primary lg" data-act="begin">${ICON.play} Start ${esc(P.title)} now</button>
          ${between ? "" : `<button class="btn" data-act="home">Back</button>`}
        </div>
      </div>
    </div>`;
    bindCommon();
  }

  function qStatus(st, n) {
    const a = st.answers[n] !== undefined, m = !!st.marked[n];
    if (a && m) return "am";
    if (m) return "m";
    if (a) return "a";
    if (st.visited[n]) return "na";
    return "nv";
  }

  function renderExam() {
    const P = curPaper(), st = curState();
    const q = curQ();
    st.visited[q.n] = true;
    const perm = st.perm[q.n];
    const counts = { a: 0, na: 0, m: 0, am: 0, nv: 0 };
    P.questions.forEach(x => counts[qStatus(st, x.n)]++);
    app.innerHTML = `
    <div class="exam" id="exam">
      <div class="topbar">
        <div class="tb-left">
          <span class="logo-mark sm">N</span>
          <div><div class="title">${esc(P.title)} <span class="hide-sm">· ${esc(P.subtitle)}</span></div><div class="who">${esc(session.name)} · ${esc(testName(TEST))}</div></div>
        </div>
        <div class="tb-right">
          <button class="btn pal-toggle" data-act="toggle-pal" aria-label="Show question palette">${ICON.grid}<span>${counts.a + counts.am}/${P.questions.length}</span></button>
          <span id="timer" class="timer">${ICON.clock}<span id="timer-txt">${fmtClock(st.endsAt - Date.now())}</span></span>
        </div>
        <div class="tb-progress" title="${counts.a + counts.am} of ${P.questions.length} answered"><i style="width:${pct(counts.a + counts.am, P.questions.length)}%"></i></div>
      </div>
      <div class="exam-body">
        <div class="card qpanel">
          <div class="qhead">
            <span class="qno"><span class="qno-big">Q${st.cur + 1}</span><span class="muted small"> of ${P.questions.length}</span></span>
            <span class="badge">${esc(q.section)}</span>
            <span class="marks-pill">+${P.marksPerQ} · no negative</span>
          </div>
          ${passageHTML(P, q)}
          <div class="qtext">${esc(q.q)}</div>
          ${partsHTML(q)}
          <div role="radiogroup" aria-label="Options">
            ${perm.map((orig, i) => `
              <button class="opt ${st.answers[q.n] === orig ? "sel" : ""}" role="radio" aria-checked="${st.answers[q.n] === orig}" aria-label="Option ${LETTERS[i]}: ${esc(q.options[orig])}" data-act="pick" data-orig="${orig}">
                <span class="key">${LETTERS[i]}</span><span>${esc(q.options[orig])}</span>
              </button>`).join("")}
          </div>
          <div class="qactions">
            <div class="grp">
              <button class="btn mark" data-act="mark">${ICON.flag}<span>${st.marked[q.n] ? "Unmark review" : "Mark & next"}</span></button>
              <button class="btn" data-act="clear" ${st.answers[q.n] === undefined ? "disabled" : ""}>Clear response</button>
            </div>
            <div class="grp">
              <button class="btn" data-act="prev" ${st.cur === 0 ? "disabled" : ""}>← Prev</button>
              <button class="btn primary" data-act="next">${st.cur === P.questions.length - 1 ? "Save" : "Save & next →"}</button>
            </div>
          </div>
          <div class="kbd-hint hide-sm">Keys: 1–4 / A–D choose · → or N next · ← or P previous · M mark</div>
        </div>
        <div class="pal-backdrop" data-act="toggle-pal"></div>
        <div class="side" id="side">
          <div class="card" style="padding:16px">
            <div class="counts">
              <div><b>${counts.a + counts.am}</b>Answered</div>
              <div><b>${counts.na}</b>Not answered</div>
              <div><b>${counts.m + counts.am}</b>Marked</div>
              <div><b>${counts.nv}</b>Not visited</div>
            </div>
          </div>
          <div class="card" style="padding:16px">
            <div class="legend">
              <span><i class="st-a">✓</i>Answered</span>
              <span><i class="st-na">!</i>Not answered</span>
              <span><i class="st-m">?</i>Marked</span>
              <span><i class="st-am" style="position:relative">✓</i>Answered + marked</span>
              <span><i class="st-nv" style="border:1px solid var(--line)"></i>Not visited</span>
            </div>
            <div class="palette-scroll">
              <div class="palette-sec">Questions (shuffled order)</div>
              <div class="palette">
                ${orderOf(st, P).map((qi, pos) => { const x = P.questions[qi];
                  return `<button class="pbtn st-${qStatus(st, x.n)} ${pos === st.cur ? "cur" : ""}" data-act="goto" data-i="${pos}" title="Q${pos + 1} · ${esc(x.section)}">${pos + 1}</button>`; }).join("")}
              </div>
            </div>
          </div>
          <button class="btn danger lg" data-act="ask-submit">Submit ${esc(P.title)}</button>
        </div>
      </div>
    </div>`;
    bindCommon();
    window.onbeforeunload = e => { e.preventDefault(); e.returnValue = ""; };
    startTick();
  }

  function go(i) {
    const P = curPaper(), st = curState();
    st.cur = Math.max(0, Math.min(P.questions.length - 1, i));
    save();
    renderExam();
    // on phones the action buttons sit below the fold; bring the new question into view
    if (window.scrollY > 0) window.scrollTo(0, 0);
  }

  function askSubmit() {
    const P = curPaper(), st = curState();
    let ans = 0, mk = 0;
    P.questions.forEach(q => { if (st.answers[q.n] !== undefined) ans++; if (st.marked[q.n]) mk++; });
    const left = P.questions.length - ans;
    modal(`
      <h3>Submit ${esc(P.title)}?</h3>
      <p>You have answered <b>${ans}</b> of ${P.questions.length} questions${mk ? ` and marked <b>${mk}</b> for review` : ""}.</p>
      ${left ? `<p style="color:var(--bad)"><b>${left} question${left > 1 ? "s are" : " is"} unanswered.</b> There is no negative marking, so it is better to attempt them.</p>` : ""}
      <p class="muted small">Time remaining: ${fmtClock(st.endsAt - Date.now())}. You cannot return to this paper after submitting.</p>
      <div class="btns"><button class="btn" data-act="close-modal">Keep working</button>
      <button class="btn danger" data-act="submit">Yes, submit</button></div>`);
  }

  // ---------- results ----------
  function renderResult() {
    const res = session.order.map(scorePaper);
    const marks = res.reduce((a, r) => a + r.marks, 0);
    const max = res.reduce((a, r) => a + r.maxMarks, 0);
    const P = pct(marks, max);
    const pass = P >= QUALIFY_PCT;
    const correct = res.reduce((a, r) => a + r.correct, 0);
    const wrong = res.reduce((a, r) => a + r.wrong, 0);
    const skipped = res.reduce((a, r) => a + r.skipped, 0);
    const allSecs = res.flatMap(r => r.sections.map(s => ({ ...s, paper: r.P.title })));
    const ranked = allSecs.slice().sort((a, b) => a.pct - b.pct);
    const weak = ranked.filter(s => level(s.pct) === "weak");
    const mid = ranked.filter(s => level(s.pct) === "moderate");
    const strong = ranked.filter(s => level(s.pct) === "strong").reverse();
    const h = (load(HISTORY_KEY) || []).slice().reverse();

    app.innerHTML = `
    ${navbar(`<div class="actions-row no-print"><button class="btn ghost" data-act="home">Home</button><button class="btn ghost hide-sm" data-act="report-pdf">Save as PDF</button><button class="btn soft" data-act="report">⬇ Report</button>
        <button class="btn primary" data-act="retake">New attempt</button></div>`)}
    <div class="wrap stack">
      <div class="card result-hero">
        <div class="score-hero">
          <div class="ring" style="--p:${P};--ring:${pass ? "var(--ok)" : "var(--bad)"}"><div><div><b>${marks}</b><span>out of ${max}</span></div></div></div>
          <div>
            <span class="badge">Result · ${esc(isPYQ(TEST) ? `${TEST.exam.exam} · ${TEST.exam.dateText}` : testName(TEST))} · ${new Date(session.finishedAt || Date.now()).toLocaleString([], { dateStyle: "medium", timeStyle: "short" })}</span>
            <h1 style="margin:.4em 0 .2em">${esc(session.name)}, you scored ${P}%</h1>
            <span class="verdict ${pass ? "pass" : "fail"}">${pass ? "Above" : "Below"} the ${QUALIFY_PCT}% qualifying mark</span>
            <p class="small muted" style="margin:.6em 0 0">UGC-NET minimum aggregate: ${QUALIFY_PCT}% for General/EWS, 35% for reserved categories. Final cut-offs for JRF and Assistant Professor are higher and vary each cycle.</p>
            <div class="kpis">
              <div class="kpi"><b style="color:var(--ok)">${correct}</b><span>Correct</span></div>
              <div class="kpi"><b style="color:var(--bad)">${wrong}</b><span>Wrong</span></div>
              <div class="kpi"><b style="color:var(--skip)">${skipped}</b><span>Not attempted</span></div>
              <div class="kpi"><b>${pct(correct, correct + wrong)}%</b><span>Accuracy (of attempted)</span></div>
            </div>
          </div>
        </div>
      </div>

      <div class="card report-cta no-print">
        <div><h3>Get your full detailed report</h3>
        <p class="muted small" style="margin:0">Every mistake with the correct answer and explanation, area-by-area and question-type analysis, a ranked practice plan with the exact questions to revisit, and time analysis. The file opens on any phone or computer, even offline.</p></div>
        <div class="actions-row"><button class="btn primary" data-act="report">⬇ Download full report</button><button class="btn" data-act="report-pdf">Save as PDF</button></div>
      </div>

      <div class="grid2">
        ${res.map(r => `
        <div class="card">
          <div style="display:flex;justify-content:space-between;align-items:baseline;gap:8px">
            <h3>${esc(r.P.title)}</h3><span class="tag ${level(pct(r.marks, r.maxMarks))}">${LEVEL_LABEL[level(pct(r.marks, r.maxMarks))]}</span>
          </div>
          <div style="font-size:2rem;font-weight:800">${r.marks}<span class="muted" style="font-size:1rem;font-weight:500"> / ${r.maxMarks} · ${pct(r.marks, r.maxMarks)}%</span></div>
          <div class="bar" style="margin:8px 0 12px"><i style="width:${pct(r.marks, r.maxMarks)}%;background:${LEVEL_COLOR[level(pct(r.marks, r.maxMarks))]}"></i></div>
          <table class="tbl"><tbody>
            <tr><td>Correct / Wrong / Not attempted</td><td class="num">${r.correct} / ${r.wrong} / ${r.skipped}</td></tr>
            <tr><td>Accuracy on attempted</td><td class="num">${pct(r.correct, r.correct + r.wrong)}%</td></tr>
            <tr><td>Time used</td><td class="num">${fmtDur(r.used)} of ${r.P.minutes} min${r.st.auto ? " (auto-submitted)" : ""}</td></tr>
            <tr><td>Average time per question</td><td class="num">${fmtDur(r.used / r.total)}</td></tr>
          </tbody></table>
        </div>`).join("")}
      </div>

      <div class="card">
        <h2>Section-wise analysis</h2>
        <p class="muted small">Strong is 75% or more, Average is 50–74%, and Needs work is below 50%.</p>
        ${res.map(r => `
          <h3 style="margin-top:1.2em">${esc(r.P.title)}</h3>
          <div style="overflow-x:auto"><table class="tbl">
            <thead><tr><th>Section</th><th class="num">Qs</th><th class="num">Correct</th><th class="num">Wrong</th><th class="num">Skipped</th>
            <th style="min-width:140px">Score</th><th class="num">Avg time/Q</th><th>Level</th></tr></thead>
            <tbody>${r.sections.map(s => `
              <tr><td><b>${esc(s.name)}</b></td><td class="num">${s.total}</td><td class="num">${s.correct}</td><td class="num">${s.wrong}</td><td class="num">${s.skipped}</td>
              <td><div style="display:flex;align-items:center;gap:8px"><div class="bar" style="flex:1"><i style="width:${s.pct}%;background:${LEVEL_COLOR[level(s.pct)]}"></i></div><span class="small" style="width:44px;text-align:right">${s.pct}%</span></div></td>
              <td class="num">${fmtDur(s.avgT)}</td><td><span class="tag ${level(s.pct)}">${LEVEL_LABEL[level(s.pct)]}</span></td></tr>`).join("")}
            </tbody></table></div>`).join("")}
      </div>

      <div class="card">
        <h2>Question-type analysis</h2>
        <p class="muted small">How you handle each NTA question format, weakest first.</p>
        <div style="overflow-x:auto"><table class="tbl fmt-tbl">
          <thead><tr><th>Format</th><th class="num">Qs</th><th class="num">Correct</th><th class="num">Wrong</th><th class="num">Skipped</th><th style="min-width:140px">Score</th><th class="num">Avg time/Q</th><th>Level</th></tr></thead>
          <tbody>${formatStats(res).map(s => `<tr><td><b>${esc(s.name)}</b></td><td class="num">${s.total}</td><td class="num">${s.correct}</td><td class="num">${s.wrong}</td><td class="num">${s.skipped}</td>
            <td><div style="display:flex;align-items:center;gap:8px"><div class="bar" style="flex:1"><i style="width:${s.pct}%;background:${LEVEL_COLOR[level(s.pct)]}"></i></div><span class="small" style="width:44px;text-align:right">${s.pct}%</span></div></td>
            <td class="num">${fmtDur(s.avgT)}</td><td><span class="tag ${level(s.pct)}">${LEVEL_LABEL[level(s.pct)]}</span></td></tr>`).join("")}</tbody></table></div>
        ${formatStats(res).filter(s => s.pct < 75 && s.total >= 3).slice(0, 3).map(s => `<p class="small" style="margin:.6em 0 0"><b>${esc(s.name)}:</b> ${esc(FORMAT_TIPS[s.name])}</p>`).join("")}
      </div>

      <div class="grid2">
        <div class="card">
          <h2>Where to work harder</h2>
          ${weak.length + mid.length ? `<ul class="focus-list">
            ${weak.concat(mid).map(s => `<li class="${level(s.pct)}"><b>${esc(s.name)} <span class="small muted">(${esc(s.paper)}) · ${s.correct}/${s.total} correct · ${s.pct}%</span></b>
              <span class="small">${esc(TIPS[s.name] || "Revise this unit and re-attempt the questions you got wrong.")}</span></li>`).join("")}
          </ul>` : `<p>No weak sections. Every section is at 75% or above. Keep practising with timed full-length papers.</p>`}
        </div>
        <div class="card">
          <h2>Your strengths</h2>
          ${strong.length ? `<ul class="focus-list">
            ${strong.map(s => `<li class="strong"><b>${esc(s.name)} <span class="small muted">(${esc(s.paper)}) · ${s.pct}%</span></b>
              <span class="small">Strong area. Keep it fresh with short weekly revision and spend more of your time on the weaker sections.</span></li>`).join("")}
          </ul>` : `<p class="muted">No section has reached 75% yet. Start with the sections at the top of the "work harder" list, where you lose the most marks.</p>`}
          <h3 style="margin-top:1em">Key insights</h3>
          <ul class="insights small">${insights(res).map(x => `<li>${x}</li>`).join("")}</ul>
        </div>
      </div>

      ${tutorHTML()}

      <div class="card">
        <h2>Detailed answer review</h2>
        <div id="review"></div>
      </div>

      ${h.length > 1 ? `<div class="card"><h2>Progress over attempts</h2>${historyTable(h)}</div>` : ""}
    </div>
    ${footer()}`;
    bindCommon();
    bindTutor();
    renderReview(res);
  }

  // ---------- question formats & downloadable report ----------
  const FORMAT_TIPS = {
    "Match the list": "Work by elimination: lock the one pair you are surest of, strike out every code that contradicts it, then check a second pair. Most wrong codes differ from the right one by just two swapped pairs.",
    "Multi-statement": "Judge each statement on its own as true or false before looking at the combinations. Hunt for the one detail that makes a statement false, such as a wrong year, country, author or HQ.",
    "Chronology": "Anchor the earliest and latest events first, then place the middle ones. Keep a running timeline sheet of treaties, wars and summits with years.",
    "Assertion–Reason": "First decide whether A and R are each true. Only if both are true, ask whether R actually explains why A is true. A true fact that is unrelated does not explain it.",
    "Statement I / II": "Treat the two statements as separate true/false questions. Watch for words such as 'only', 'always', 'first' and exact dates.",
    "Reading passage": "Answer only from the passage, not from what you already know. Find the central claim first, then the author's attitude, then the details.",
    "Data interpretation": "Write totals first, simplify ratios early, and check whether the question asks for % change, share or absolute difference. Traps usually use the wrong base year.",
    "Single answer": "Distractors come from the same family (sibling treaties, adjacent years, same school of thought). Revise with comparison tables rather than isolated facts.",
  };
  function qFormat(q) {
    if (q.lists) return "Match the list";
    if (q.items && /^Assertion/.test(q.items[0][0])) return "Assertion–Reason";
    if (q.items && q.items[0][0] === "Statement I") return "Statement I / II";
    if (q.items && /^Arrange/i.test(q.q)) return "Chronology";
    if (q.items) return "Multi-statement";
    if (q.group === "di") return "Data interpretation";
    if (q.group) return "Reading passage";
    return "Single answer";
  }
  function formatStats(res) {
    const m = {};
    res.forEach(r => r.items.forEach(i => {
      const f = qFormat(i.q), s = (m[f] = m[f] || { name: f, total: 0, correct: 0, wrong: 0, skipped: 0, time: 0 });
      s.total++; s.time += i.t;
      s[i.status === "c" ? "correct" : i.status === "w" ? "wrong" : "skipped"]++;
    }));
    return Object.values(m).map(s => ({ ...s, pct: pct(s.correct, s.total), acc: pct(s.correct, s.correct + s.wrong), avgT: s.total ? s.time / s.total : 0 }))
      .sort((a, b) => a.pct - b.pct);
  }
  function practicePlan(res) {
    const secs = res.flatMap(r => r.sections.map(s => ({ ...s, paper: r.P.title, items: r.items.filter(i => i.q.section === s.name).map(i => ({ ...i, paper: r })) })));
    return secs.map(s => ({ ...s, lost: (s.wrong + s.skipped) * 2 }))
      .filter(s => s.lost > 0 && s.pct < 75)
      .sort((a, b) => b.lost - a.lost || a.pct - b.pct);
  }

  function reportHTML() {
    const res = session.order.map(scorePaper);
    const marks = res.reduce((a, r) => a + r.marks, 0), max = res.reduce((a, r) => a + r.maxMarks, 0);
    const P = pct(marks, max), pass = P >= QUALIFY_PCT;
    const C = res.reduce((a, r) => a + r.correct, 0), W = res.reduce((a, r) => a + r.wrong, 0), S = res.reduce((a, r) => a + r.skipped, 0);
    const when = new Date(session.finishedAt || Date.now()).toLocaleString([], { dateStyle: "long", timeStyle: "short" });
    const fmts = formatStats(res), plan = practicePlan(res);
    const strong = res.flatMap(r => r.sections.map(s => ({ ...s, paper: r.P.title }))).filter(s => level(s.pct) === "strong").sort((a, b) => b.pct - a.pct);
    const hist = (load(HISTORY_KEY) || []).slice(-10).reverse();
    const lvl = p => `<span class="tag ${level(p)}">${LEVEL_LABEL[level(p)]}</span>`;
    const bar = p => `<span class="bar"><i style="width:${p}%;background:${LEVEL_COLOR[level(p)].replace("var(--ok)", "#15803d").replace("var(--bad)", "#dc2626")}"></i></span>`;
    const qref = i => `${i.paper.id === "paper1" ? "P1" : "P2"}-Q${i.pos}`;
    const all = res.flatMap(r => r.items.map(i => ({ ...i, paper: r })));
    const slow = res.flatMap(r => { const avg = r.used / r.total; return r.items.filter(i => i.t > Math.max(2 * avg, 90)).map(i => ({ ...i, paper: r })); })
      .sort((a, b) => b.t - a.t).slice(0, 12);
    const rushed = all.filter(i => i.status === "w" && i.t > 0 && i.t < 20);
    const marked = all.filter(i => i.marked);

    const partsHTMLr = q => {
      let h = "";
      if (q.items) h += `<div class="items">${q.items.map(([k, t]) => `<div><b>${esc(k)}${k.length === 1 ? "." : ":"}</b> ${esc(t)}</div>`).join("")}</div>`;
      if (q.lists) {
        const L = q.lists, ro = ["I", "II", "III", "IV", "V"];
        h += `<table class="mt"><tr><th colspan="2">${esc(L.heads[0])}</th><th colspan="2">${esc(L.heads[1])}</th></tr>${L.left.map((x, k) =>
          `<tr><td>${String.fromCharCode(65 + k)}.</td><td>${esc(x)}</td><td>${ro[k]}.</td><td>${esc(L.right[k])}</td></tr>`).join("")}</table>`;
      }
      return h;
    };
    const qCard = i => {
      const perm = i.paper.st.perm[i.q.n], yourK = i.a === undefined ? -1 : perm.indexOf(i.a);
      const rightLetters = perm.map((orig, k) => isKey(i.q, orig) ? LETTERS[k] : null).filter(Boolean).join(" or ");
      const G = i.q.group && (i.paper.P.groups || {})[i.q.group];
      return `<div class="q ${i.status}">
        <div class="qh"><b>${esc(qref(i))}</b> · ${esc(i.q.section)} · ${esc(qFormat(i.q))}${i.marked ? " · marked for review" : ""}
          <span class="st">${i.status === "c" ? "✓ Correct (+2)" : i.status === "w" ? "✗ Wrong (0)" : "– Not attempted (0)"} · ${fmtDur(i.t)}</span></div>
        ${G ? `<div class="muted">Based on: ${G.table ? "the data table" : "the passage"} (see Appendix)</div>` : ""}
        ${i.q.dropped ? `<div class="muted"><b>NTA dropped this question</b> in the final key: any attempted answer gets the marks.</div>` : ""}
        <div class="qt">${esc(i.q.q)}</div>${partsHTMLr(i.q)}
        <ol class="opts">${perm.map((orig, k) => `<li class="${isKey(i.q, orig) ? "right" : orig === i.a ? "wrongpick" : ""}"><b>${LETTERS[k]}.</b> ${esc(i.q.options[orig])}${isKey(i.q, orig) ? " <em>← correct answer</em>" : ""}${orig === i.a && !isKey(i.q, orig) ? " <em>← your answer</em>" : ""}</li>`).join("")}</ol>
        <div class="ans">Your answer: <b>${yourK < 0 ? "Not attempted" : LETTERS[yourK]}</b> · Correct answer: <b>${rightLetters}</b>${i.q.accept && i.q.accept.length ? " (NTA accepted both)" : ""}${i.q.qid ? ` · <span class="muted">NTA Question ID ${esc(i.q.qid)}</span>` : ""}</div>
        <div class="ex"><b>Explanation:</b> ${esc(i.q.explanation)}</div>
      </div>`;
    };
    const groups = res.flatMap(r => Object.entries(r.P.groups || {}).filter(([g]) => r.items.some(i => i.q.group === g)).map(([g, G]) => ({ g, G, paper: r.P.title })));
    const css = `body{font:15px/1.55 -apple-system,Segoe UI,Roboto,Arial,sans-serif;color:#141a2e;margin:0;background:#f5f6fb}
      .page{max-width:900px;margin:0 auto;padding:28px 22px 60px;background:#fff}
      h1{font-size:26px;margin:0 0 4px}h2{font-size:20px;margin:34px 0 10px;padding-bottom:6px;border-bottom:2px solid #eef0ff;color:#2e2a8f}h3{font-size:16px;margin:18px 0 6px}
      .muted{color:#646d86;font-size:13px}.hero{display:flex;gap:22px;align-items:center;background:linear-gradient(135deg,#1e1b4b,#4c1d95);color:#fff;border-radius:16px;padding:22px 24px}
      .big{font-size:44px;font-weight:800;line-height:1}.hero .muted{color:#d6d3ff}.pill{display:inline-block;padding:3px 10px;border-radius:999px;font-weight:700;font-size:12px}
      .pass{background:#dcfce7;color:#15803d}.fail{background:#fee2e2;color:#b91c1c}
      .kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:16px 0}.kpi{background:#f5f6fb;border-radius:10px;padding:10px 12px}.kpi b{display:block;font-size:22px}
      table{width:100%;border-collapse:collapse;font-size:13.5px;margin:6px 0}th,td{padding:7px 8px;border-bottom:1px solid #eef0f6;text-align:left;vertical-align:top}th{background:#f7f8fd;font-size:11.5px;text-transform:uppercase;letter-spacing:.04em;color:#646d86}
      td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}.bar{display:inline-block;width:90px;height:8px;background:#ebedf5;border-radius:9px;overflow:hidden;vertical-align:middle;margin-right:6px}.bar i{display:block;height:100%}
      .tag{display:inline-block;font-size:11px;font-weight:700;padding:2px 8px;border-radius:999px}.tag.strong{background:#e6f6ec;color:#15803d}.tag.moderate{background:#fff4e0;color:#b45309}.tag.weak{background:#fdecec;color:#dc2626}
      .plan{border-left:4px solid #dc2626;background:#fdf3f3;border-radius:10px;padding:12px 14px;margin:10px 0}.plan.moderate{border-color:#f59e0b;background:#fff8ea}
      .plan .refs{font-size:12.5px;color:#5b2121;margin-top:6px}.box{background:#f7f8fd;border-radius:10px;padding:12px 14px;margin:8px 0}
      .q{border:1px solid #e4e7f0;border-left:4px solid #94a3b8;border-radius:10px;padding:12px 14px;margin:10px 0;page-break-inside:avoid}.q.w{border-left-color:#dc2626}.q.c{border-left-color:#15803d}
      .qh{font-size:12.5px;color:#646d86;display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap}.st{font-weight:700}.q.w .st{color:#dc2626}.q.c .st{color:#15803d}
      .qt{font-weight:600;margin:6px 0}.items div{background:#fafbfe;border:1px solid #eef0f6;border-radius:6px;padding:4px 8px;margin:3px 0;font-size:13.5px}
      .mt td,.mt th{font-size:13px}.opts{list-style:none;padding:0;margin:8px 0}.opts li{padding:5px 9px;border-radius:6px;margin:2px 0;font-size:14px}
      .opts li.right{background:#e6f6ec;color:#0f5a2b;font-weight:600}.opts li.wrongpick{background:#fdecec;color:#8f1d1d;text-decoration:line-through}
      .opts em{font-style:normal;font-size:12px;text-decoration:none}.ans{font-size:13px}.ex{font-size:13.5px;background:#f5f6fb;border-radius:8px;padding:8px 10px;margin-top:6px}
      .toc a{color:#4f46e5}.foot{margin-top:40px;font-size:12px;color:#646d86;text-align:center}
      @media print{body{background:#fff}.page{padding:0}.noprint{display:none}h2{page-break-after:avoid}}
      @media (max-width:640px){.kpis{grid-template-columns:repeat(2,1fr)}.hero{flex-direction:column;align-items:flex-start}}`;
    return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>NETPrep report · ${esc(session.name)} · ${esc(testName(TEST))}</title><style>${css}</style></head><body><div class="page">
<p class="noprint muted" style="text-align:right">Tip: use your browser's Print → "Save as PDF" to keep a PDF copy.</p>
<div class="hero"><div><div class="big">${marks}<span style="font-size:20px;opacity:.8"> / ${max}</span></div><div style="font-size:20px;font-weight:700">${P}%</div></div>
<div><h1>${esc(session.name)} · Detailed performance report</h1>
<div class="muted">${isPYQ(TEST) ? `Real previous-year paper · ${esc(TEST.exam.exam)} · exam held ${esc(TEST.exam.dateText)} (${esc(TEST.exam.shift)}) · answers per NTA's official final answer key` : `UGC-NET practice · ${esc(testName(TEST))} (${esc(TEST.level)})`} · ${res.map(r => esc(r.P.title)).join(" + ")} · submitted ${esc(when)}</div>
<div style="margin-top:8px"><span class="pill ${pass ? "pass" : "fail"}">${pass ? "Above" : "Below"} the ${QUALIFY_PCT}% qualifying mark</span></div></div></div>

<div class="kpis"><div class="kpi"><b style="color:#15803d">${C}</b>Correct</div><div class="kpi"><b style="color:#dc2626">${W}</b>Wrong</div>
<div class="kpi"><b style="color:#64748b">${S}</b>Not attempted</div><div class="kpi"><b>${pct(C, C + W)}%</b>Accuracy on attempted</div></div>

<div class="box toc"><b>Contents:</b> 1. Score by paper · 2. Area-by-area analysis · 3. Question-type analysis · 4. Your practice plan · 5. Strengths · 6. Time &amp; habits · 7. Every mistake explained · 8. Skipped questions · 9. Correct answers · 10. Progress · Appendix: passages and tables</div>

<h2>1. Score by paper</h2>
<table><tr><th>Paper</th><th class="n">Marks</th><th class="n">%</th><th class="n">Correct</th><th class="n">Wrong</th><th class="n">Skipped</th><th class="n">Accuracy</th><th class="n">Time used</th><th class="n">Avg / Q</th></tr>
${res.map(r => `<tr><td><b>${esc(r.P.title)}</b>${r.st.auto ? " <span class='muted'>(auto-submitted)</span>" : ""}</td><td class="n">${r.marks}/${r.maxMarks}</td><td class="n">${pct(r.marks, r.maxMarks)}%</td><td class="n">${r.correct}</td><td class="n">${r.wrong}</td><td class="n">${r.skipped}</td><td class="n">${pct(r.correct, r.correct + r.wrong)}%</td><td class="n">${fmtDur(r.used)} of ${r.P.minutes}m</td><td class="n">${fmtDur(r.used / r.total)}</td></tr>`).join("")}</table>
<p class="muted">UGC-NET minimum aggregate: ${QUALIFY_PCT}% (General/EWS), 35% (reserved categories). JRF and Assistant Professor cut-offs are higher and change every cycle.</p>

<h2>2. Area-by-area analysis</h2>
<p class="muted">Strong = 75% or more · Average = 50–74% · Needs work = below 50%. "Marks lost" counts wrong and skipped questions.</p>
${res.map(r => `<h3>${esc(r.P.title)}</h3><table><tr><th>Area</th><th class="n">Qs</th><th class="n">✓</th><th class="n">✗</th><th class="n">–</th><th>Score</th><th class="n">Accuracy</th><th class="n">Marks lost</th><th class="n">Avg time</th><th>Level</th></tr>
${r.sections.map(s => `<tr><td><b>${esc(s.name)}</b></td><td class="n">${s.total}</td><td class="n">${s.correct}</td><td class="n">${s.wrong}</td><td class="n">${s.skipped}</td><td>${bar(s.pct)}${s.pct}%</td><td class="n">${s.attempted ? s.acc + "%" : "—"}</td><td class="n">${(s.wrong + s.skipped) * 2}</td><td class="n">${fmtDur(s.avgT)}</td><td>${lvl(s.pct)}</td></tr>`).join("")}</table>`).join("")}

<h2>3. Question-type analysis</h2>
<p class="muted">How you handle each NTA question format, weakest first.</p>
<table><tr><th>Format</th><th class="n">Qs</th><th class="n">✓</th><th class="n">✗</th><th class="n">–</th><th>Score</th><th class="n">Avg time</th><th>Level</th></tr>
${fmts.map(s => `<tr><td><b>${esc(s.name)}</b></td><td class="n">${s.total}</td><td class="n">${s.correct}</td><td class="n">${s.wrong}</td><td class="n">${s.skipped}</td><td>${bar(s.pct)}${s.pct}%</td><td class="n">${fmtDur(s.avgT)}</td><td>${lvl(s.pct)}</td></tr>`).join("")}</table>
${fmts.filter(s => s.pct < 75).map(s => `<div class="box"><b>${esc(s.name)} (${s.pct}%):</b> ${esc(FORMAT_TIPS[s.name] || "")}</div>`).join("")}

<h2>4. Your practice plan</h2>
${plan.length ? `<p>Ranked by marks lost, so working through it from the top gains you the most.</p>${plan.map((s, k) => `<div class="plan ${level(s.pct) === "moderate" ? "moderate" : ""}">
  <b>${k + 1}. ${esc(s.name)}</b> <span class="muted">(${esc(s.paper)})</span> · ${s.correct}/${s.total} correct (${s.pct}%) · <b>${s.lost} marks lost</b> (${s.wrong} wrong, ${s.skipped} skipped)
  <div style="margin-top:4px">${esc(TIPS[s.name] || "Revise this unit and re-attempt the questions you got wrong.")}</div>
  <div class="refs">Revisit: ${s.items.filter(i => i.status !== "c").map(i => `${esc(qref(i))}${i.status === "s" ? " (skipped)" : ""}`).join(", ")}</div></div>`).join("")}` : `<p>Every area is at 75% or above. Keep taking full timed papers and revise your mistakes below.</p>`}

<h2>5. Strengths</h2>
${strong.length ? `<p>${strong.map(s => `<b>${esc(s.name)}</b> (${esc(s.paper)}, ${s.pct}%)`).join(" · ")}</p><p class="muted">Keep these fresh with a short weekly revision, and give most of your time to the practice plan above.</p>` : `<p class="muted">No area has reached 75% yet. Start at the top of the practice plan.</p>`}

<h2>6. Time &amp; habits</h2>
<ul>${insights(res).map(x => `<li>${x}</li>`).join("")}</ul>
${slow.length ? `<h3>Questions that took the longest</h3><table><tr><th>Question</th><th>Area</th><th>Format</th><th class="n">Time</th><th>Result</th></tr>${slow.map(i => `<tr><td>${esc(qref(i))}</td><td>${esc(i.q.section)}</td><td>${esc(qFormat(i.q))}</td><td class="n">${fmtDur(i.t)}</td><td>${i.status === "c" ? "✓" : i.status === "w" ? "✗" : "–"}</td></tr>`).join("")}</table>` : ""}
${rushed.length ? `<p><b>Rushed and wrong (under 20 seconds):</b> ${rushed.map(i => esc(qref(i))).join(", ")}. Slow down on these question types and read every option.</p>` : ""}
${marked.length ? `<p><b>Marked for review:</b> ${marked.filter(i => i.status === "c").length} right, ${marked.filter(i => i.status === "w").length} wrong, ${marked.filter(i => i.status === "s").length} left blank.</p>` : ""}

<h2>7. Every mistake explained (${W})</h2>
${W ? all.filter(i => i.status === "w").map(qCard).join("") : "<p>No wrong answers.</p>"}

<h2>8. Skipped questions (${S})</h2>
${S ? all.filter(i => i.status === "s").map(qCard).join("") : "<p>You attempted every question.</p>"}

<h2>9. Correct answers (${C})</h2>
<p class="muted">Included so you can confirm the reasoning even where you were right.</p>
${all.filter(i => i.status === "c").map(qCard).join("")}

${(session.chat || []).length ? `<h2>Tutor conversation</h2>${session.chat.map(m => `<div class="box" style="${m.role === "user" ? "background:#eef0ff" : ""}"><b>${m.role === "user" ? "You" : "Tutor"}:</b> ${m.role === "user" ? esc(m.content) : mdLite(m.content)}</div>`).join("")}` : ""}

<h2>10. Progress</h2>
${hist.length ? `<table><tr><th>Date</th><th>Day</th><th>Test</th><th class="n">Score</th><th class="n">%</th></tr>${hist.map(x => { const t = TESTS.find(y => y.id === (x.testId || "day1")); return `<tr><td>${new Date(x.at).toLocaleString([], { dateStyle: "medium", timeStyle: "short" })}</td><td>${t ? esc(testName(t)) : "—"}</td><td>${x.mode === "full" ? "Full test" : x.mode === "paper1" ? "Paper I" : "Paper II"}</td><td class="n">${x.marks}/${x.max}</td><td class="n">${pct(x.marks, x.max)}%</td></tr>`; }).join("")}</table>` : "<p class='muted'>This is your first recorded attempt.</p>"}

${groups.length ? `<h2>Appendix: passages and tables</h2>${groups.map(({ G, paper }) => `<h3>${esc(paper)} · ${esc(G.title)}</h3>${G.text ? `<p>${esc(G.text)}</p>` : ""}${G.table ? `<table><tr>${G.table.headers.map(x => `<th>${esc(x)}</th>`).join("")}</tr>${G.table.rows.map(r => `<tr>${r.map(c => `<td>${esc(c)}</td>`).join("")}</tr>`).join("")}</table>` : ""}`).join("")}` : ""}

<div class="foot">Generated by NETPrep · practice material, not an official NTA paper · question numbers (P1-Q12, P2-Q45) follow the order in which you saw the questions</div>
</div></body></html>`;
  }
  function reportFileName() {
    const d = new Date(session.finishedAt || Date.now());
    const clean = x => String(x).replace(/[^A-Za-z0-9]+/g, "-").replace(/^-|-$/g, "");
    return `NETPrep-Report_${clean(TEST.label)}_${clean(session.name) || "student"}_${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}.html`;
  }
  function downloadReport() {
    const blob = new Blob([reportHTML()], { type: "text/html;charset=utf-8" });
    const url = URL.createObjectURL(blob), a = document.createElement("a");
    a.href = url; a.download = reportFileName(); document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 4000);
    toast("Report downloaded. Open it any time, even offline.");
  }
  function pdfReport() {
    const w = window.open("", "_blank");
    if (!w) return toast("Please allow pop-ups to save the PDF, or use Download report.");
    w.document.open(); w.document.write(reportHTML()); w.document.close();
    w.document.title = reportFileName().replace(/\.html$/, "");
    setTimeout(() => { try { w.focus(); w.print(); } catch (e) {} }, 400);
  }

  // ---------- send every submitted report to the teacher (private store + optional email) ----------
  const SUBMIT_URL = (/github\.io$/.test(location.hostname) || location.protocol === "file:") ? "https://ugc-net-one.vercel.app/api/submit" : "/api/submit";
  const OUTBOX_KEY = "ugcnet.outbox.v1";
  function sendToTeacher() {
    try {
      const res = session.order.map(scorePaper);
      const marks = res.reduce((a, r) => a + r.marks, 0), max = res.reduce((a, r) => a + r.maxMarks, 0);
      const item = {
        meta: { aid: session.aid, at: session.finishedAt || Date.now(), name: session.name, testId: TEST.id, testLabel: testName(TEST), mode: session.mode,
                modeLabel: session.mode === "full" ? "Full test" : session.mode === "paper1" ? "Paper I" : "Paper II", marks, max, fileName: reportFileName() },
        html: reportHTML(),
      };
      const box = load(OUTBOX_KEY) || [];
      box.push(item);
      try { localStorage.setItem(OUTBOX_KEY, JSON.stringify(box.slice(-10))); } catch (e) {}
    } catch (e) { /* never block the student's result screen */ }
    flushOutbox();
  }
  let flushing = false;
  async function flushOutbox() {
    if (flushing || typeof fetch !== "function") return;
    let box = load(OUTBOX_KEY) || [];
    if (!box.length) return;
    flushing = true;
    for (const item of box.slice()) {
      try {
        const r = await fetch(SUBMIT_URL, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(item) });
        if (r.ok || r.status === 400) box = box.filter(x => x.meta.aid !== item.meta.aid);   // 400 = will never succeed; drop it
        else break;
      } catch (e) { break; }                                                                 // offline: try again next visit
    }
    try { localStorage.setItem(OUTBOX_KEY, JSON.stringify(box)); } catch (e) {}
    flushing = false;
  }

  // ---------- NETPrep Tutor (available only after submission) ----------
  const TUTOR_URL = (/github\.io$/.test(location.hostname) || location.protocol === "file:") ? "https://ugc-net-one.vercel.app/api/tutor" : "/api/tutor";
  const TUTOR_MAX_QUESTIONS = 25;      // per attempt
  let tutorBusy = false;
  function tutorContext() {
    const res = session.order.map(scorePaper);
    const ref = (r, i) => `${r.id === "paper1" ? "P1" : "P2"}-Q${i.pos}`;
    const qText = q => [q.q, ...(q.items || []).map(([k, t]) => `${k}${k.length === 1 ? "." : ":"} ${t}`),
      ...(q.lists ? q.lists.left.map((x, k) => `${String.fromCharCode(65 + k)}. ${x}  |  ${["I", "II", "III", "IV", "V"][k]}. ${q.lists.right[k]}`) : [])].join("\n");
    const opts = (r, i) => Object.fromEntries(r.st.perm[i.q.n].map((orig, k) => [LETTERS[k], i.q.options[orig]]));
    const letter = (r, i, orig) => orig === undefined ? "not attempted" : LETTERS[r.st.perm[i.q.n].indexOf(orig)];
    const passages = {};
    res.forEach(r => r.items.forEach(i => { if (i.q.group && r.P.groups[i.q.group]) passages[`${r.id}:${i.q.group}`] = r.P.groups[i.q.group]; }));
    return JSON.stringify({
      submitted: true, student: session.name, test: testName(TEST), level: TEST.level,
      scores: res.map(r => ({ paper: r.P.title, marks: `${r.marks}/${r.maxMarks}`, correct: r.correct, wrong: r.wrong, skipped: r.skipped, timeUsed: fmtDur(r.used) })),
      areas: res.flatMap(r => r.sections.map(s => ({ paper: r.P.title, area: s.name, score: `${s.correct}/${s.total}`, pct: s.pct }))),
      questionTypes: formatStats(res).map(s => ({ type: s.name, score: `${s.correct}/${s.total}`, pct: s.pct })),
      mistakesAndSkipped: res.flatMap(r => r.items.filter(i => i.status !== "c").map(i => ({
        ref: ref(r, i), status: i.status === "w" ? "wrong" : "skipped", area: i.q.section, type: qFormat(i.q), passage: i.q.group ? `${r.id}:${i.q.group}` : undefined,
        question: qText(i.q), options: opts(r, i), yourAnswer: letter(r, i, i.a), correctAnswer: r.st.perm[i.q.n].map((orig, k) => isKey(i.q, orig) ? LETTERS[k] : null).filter(Boolean).join(" or ") + (i.q.dropped ? " (NTA dropped this question)" : ""), explanation: i.q.explanation }))),
      answeredCorrectly: res.flatMap(r => r.items.filter(i => i.status === "c").map(i => ({ ref: ref(r, i), area: i.q.section, question: i.q.q.slice(0, 140), correctAnswer: i.q.options[i.q.answer].slice(0, 120) }))),
      passages,
    });
  }
  function mdLite(t) {
    return esc(t).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/^#{1,4}\s*(.+)$/gm, "<b>$1</b>")
      .replace(/^\s*[-*•]\s+/gm, "• ").replace(/\n/g, "<br>");
  }
  function tutorSuggestions() {
    const res = session.order.map(scorePaper);
    const weakest = res.flatMap(r => r.sections).sort((a, b) => a.pct - b.pct)[0];
    const firstWrong = res.flatMap(r => r.items.filter(i => i.status === "w").map(i => `${r.id === "paper1" ? "P1" : "P2"}-Q${i.pos}`))[0];
    const weakFmt = formatStats(res)[0];
    return [
      "Make me a 7-day study plan from my weak areas",
      weakest ? `Explain my mistakes in ${weakest.name}` : null,
      firstWrong ? `Why is my answer to ${firstWrong} wrong?` : null,
      weakFmt ? `How do I get better at ${weakFmt.name.toLowerCase()} questions?` : null,
    ].filter(Boolean);
  }
  function tutorHTML() {
    const chat = session.chat || [], used = chat.filter(m => m.role === "user").length;
    return `<div class="card tutor no-print" id="tutor">
      <div class="tutor-head"><span class="tutor-ico">✦</span><div><h2 style="margin:0">Ask the NETPrep Tutor</h2>
      <p class="muted small" style="margin:.2em 0 0">Your tutor has read this attempt: your scores, weak areas and every question you got wrong. Ask about any question (for example "P2-Q14"), a concept or a study plan.</p></div></div>
      <div class="tutor-log" id="tutor-log">${chat.length ? chat.map(m => `<div class="msg ${m.role}">${m.role === "user" ? esc(m.content) : mdLite(m.content)}</div>`).join("")
        : `<div class="msg assistant">Hi ${esc(session.name)}! I've gone through your ${esc(testName(TEST))} attempt. What would you like to work on first?</div>`}</div>
      <div class="tutor-sugg">${used < TUTOR_MAX_QUESTIONS ? tutorSuggestions().map(s => `<button class="chip-btn" data-act="tutor-sugg" data-q="${esc(s)}">${esc(s)}</button>`).join("") : ""}</div>
      ${used < TUTOR_MAX_QUESTIONS ? `<form class="tutor-form" id="tutor-form"><input id="tutor-in" class="text" maxlength="1500" placeholder="Ask about a question, a topic or your plan…" autocomplete="off" />
        <button class="btn primary" type="submit">Ask</button></form>
        <p class="muted small" style="margin:.5em 0 0">${TUTOR_MAX_QUESTIONS - used} questions left for this attempt. The tutor can make mistakes, so check important facts against your textbook.</p>`
        : `<p class="muted small">You've used all ${TUTOR_MAX_QUESTIONS} tutor questions for this attempt. Take a new attempt to ask more.</p>`}
    </div>`;
  }
  function bindTutor() {
    const f = document.getElementById("tutor-form");
    if (f) f.onsubmit = e => { e.preventDefault(); const v = document.getElementById("tutor-in").value.trim(); if (v) askTutor(v); };
    document.querySelectorAll("[data-act=tutor-sugg]").forEach(b => b.onclick = () => askTutor(b.dataset.q));
    const log = document.getElementById("tutor-log"); if (log) log.scrollTop = log.scrollHeight;
  }
  function refreshTutor() {
    const box = document.getElementById("tutor"); if (!box) return;
    box.outerHTML = tutorHTML(); bindTutor();
  }
  async function askTutor(text) {
    if (tutorBusy || session.phase !== "result") return;
    session.chat = session.chat || [];
    if (session.chat.filter(m => m.role === "user").length >= TUTOR_MAX_QUESTIONS) return;
    tutorBusy = true;
    session.chat.push({ role: "user", content: text.slice(0, 1500) });
    refreshTutor();
    const log = document.getElementById("tutor-log");
    if (log) { log.insertAdjacentHTML("beforeend", `<div class="msg assistant typing">Thinking…</div>`); log.scrollTop = log.scrollHeight; }
    let reply;
    try {
      const r = await fetch(TUTOR_URL, { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ messages: session.chat.slice(-14), context: tutorContext() }) });
      const data = await r.json().catch(() => ({}));
      reply = r.ok ? data.reply : null;
      if (!reply) { session.chat.pop(); toast(data.error || "The tutor could not answer right now. Please try again."); }
    } catch (e) { session.chat.pop(); toast("No connection to the tutor. Check your internet and try again."); }
    if (reply) session.chat.push({ role: "assistant", content: reply });
    tutorBusy = false;
    save(); if (session.aid) saveAttempt(session.aid, session);
    refreshTutor();
  }

  function insights(res) {
    const out = [];
    const skipped = res.reduce((a, r) => a + r.skipped, 0);
    if (skipped) out.push(`You left <b>${skipped}</b> question${skipped > 1 ? "s" : ""} unanswered, which is up to <b>${skipped * 2} marks</b> lost. There is no negative marking, so always attempt every question.`);
    res.forEach(r => {
      const usedPct = pct(r.used, r.P.minutes * 60);
      if (r.st.auto && r.skipped) out.push(`${esc(r.P.title)}: the time ran out before you finished. Aim for about <b>${fmtDur((r.P.minutes * 60 * 0.85) / r.total)}</b> per question so you have time left to review.`);
      else if (usedPct < 50 && pct(r.correct, r.correct + r.wrong) < 70) out.push(`${esc(r.P.title)}: you used only ${Math.round(usedPct)}% of the time but accuracy was ${pct(r.correct, r.correct + r.wrong)}%. Slow down and read each option carefully.`);
      const slow = r.sections.slice().sort((a, b) => b.avgT - a.avgT)[0];
      if (slow && slow.avgT >= 1) out.push(`${esc(r.P.title)}: you spent the most time per question on <b>${esc(slow.name)}</b> (${fmtDur(slow.avgT)} per question).`);
      const markedWrong = r.items.filter(i => i.marked && i.status === "w").length;
      const markedRight = r.items.filter(i => i.marked && i.status === "c").length;
      if (markedWrong + markedRight) out.push(`${esc(r.P.title)}: of the ${markedRight + markedWrong} question${markedRight + markedWrong > 1 ? "s" : ""} you marked for review, ${markedRight} turned out right and ${markedWrong} wrong.`);
    });
    const best = res.flatMap(r => r.sections).sort((a, b) => b.pct - a.pct)[0];
    if (best) out.push(`Best section: <b>${esc(best.name)}</b> (${best.pct}%).`);
    return out;
  }

  function renderReview(res) {
    const box = document.getElementById("review");
    if (!box) return;
    const secOpts = res.flatMap(r => r.sections.map(s => s.name));
    const f = reviewFilter;
    let items = res.flatMap(r => r.items.map(i => ({ ...i, paper: r }))).filter(i =>
      (f.paper === "all" || i.paper.id === f.paper) &&
      (f.section === "all" || i.q.section === f.section) &&
      (f.status === "all" || (f.status === "m" ? i.marked : i.status === f.status)));
    const count = st => res.flatMap(r => r.items).filter(i => st === "all" || (st === "m" ? i.marked : i.status === st)).length;
    box.innerHTML = `
      <div class="tabs no-print">
        ${[["all", "All"], ["w", "Wrong"], ["s", "Not attempted"], ["c", "Correct"], ["m", "Marked for review"]].map(([k, l]) =>
          `<button class="${f.status === k ? "on" : ""}" data-act="rf" data-k="status" data-v="${k}">${l} (${count(k)})</button>`).join("")}
      </div>
      <div class="actions-row no-print" style="margin-bottom:14px">
        ${res.length > 1 ? `<select class="sel" data-act="rfs" data-k="paper"><option value="all">Both papers</option>
          ${res.map(r => `<option value="${r.id}" ${f.paper === r.id ? "selected" : ""}>${esc(r.P.title)}</option>`).join("")}</select>` : ""}
        <select class="sel" data-act="rfs" data-k="section"><option value="all">All sections</option>
          ${secOpts.map(s => `<option ${f.section === s ? "selected" : ""}>${esc(s)}</option>`).join("")}</select>
        <span class="small muted" style="align-self:center">${items.length} question${items.length === 1 ? "" : "s"}</span>
      </div>
      ${items.length ? items.map(i => {
        const perm = i.paper.st.perm[i.q.n];
        return `<div class="rv">
          <div class="rvhead"><span><b>${esc(i.paper.P.title)} · Q${i.pos}</b> · ${esc(i.q.section)}${i.marked ? " · marked" : ""}</span>
          <span><span class="st-pill ${i.status}">${i.status === "c" ? "✓ Correct +2" : i.status === "w" ? "✗ Wrong 0" : "– Not attempted 0"}</span> · ${fmtDur(i.t)}</span></div>
          ${passageHTML(i.paper.P, i.q, true)}
          <div class="rvq">${esc(i.q.q)}</div>
          ${partsHTML(i.q)}
          ${perm.map((orig, k) => {
            const cls = isKey(i.q, orig) ? "correct" : orig === i.a ? "wrong" : "";
            const note = isKey(i.q, orig) ? (orig === i.a ? " — your answer" : " — correct answer") : orig === i.a ? " — your answer" : "";
            return `<div class="ro ${cls}"><b>${LETTERS[k]}.</b><span>${esc(i.q.options[orig])}${note}</span></div>`;
          }).join("")}
          <div class="expl"><b>Explanation:</b> ${esc(i.q.explanation)}</div>
        </div>`;
      }).join("") : `<p class="muted">No questions match this filter.</p>`}`;
    box.querySelectorAll("[data-act=rf]").forEach(b => b.onclick = () => { reviewFilter[b.dataset.k] = b.dataset.v; renderReview(res); });
    box.querySelectorAll("[data-act=rfs]").forEach(s => s.onchange = () => { reviewFilter[s.dataset.k] = s.value; renderReview(res); });
  }

  // ---------- modal / toast ----------
  function modal(html) {
    closeModal();
    const bg = document.createElement("div");
    bg.className = "modal-bg"; bg.id = "modal";
    bg.innerHTML = `<div class="modal" role="dialog" aria-modal="true">${html}</div>`;
    document.body.appendChild(bg);
    bindCommon(bg);
  }
  function closeModal() { const m = document.getElementById("modal"); if (m) m.remove(); }
  function toast(msg) {
    const t = document.createElement("div");
    t.className = "toast"; t.textContent = msg; t.setAttribute("role", "status");
    document.body.appendChild(t);
    setTimeout(() => t.remove(), 4500);
  }

  // ---------- events ----------
  function bindCommon(root) {
    (root || app).querySelectorAll("[data-act]").forEach(el => {
      if (el.tagName === "SELECT") return;
      el.onclick = () => act(el.dataset.act, el);
    });
  }

  function act(a, el) {
    const st = session && session.papers && curState();
    switch (a) {
      case "start": {
        const nm = document.getElementById("nm").value.trim();
        if (!nm) { document.getElementById("nm").focus(); return toast("Please enter your name first."); }
        const pick = TESTS.find(t => t.id === el.dataset.test) || currentTest();
        if (!isOpen(pick)) return toast(`${pick.label} opens on ${fmtDay(pick.date)}.`);
        newSession(nm, el.dataset.mode, pick.id); reviewFilter = { paper: "all", status: "all", section: "all" }; return render();
      }
      case "resume": return render();
      case "abandon":
        return modal(`<h3>Discard the current test?</h3><p>All answers in the test in progress will be lost.</p>
          <div class="btns"><button class="btn" data-act="close-modal">Cancel</button><button class="btn danger" data-act="abandon-yes">Discard</button></div>`);
      case "abandon-yes": localStorage.removeItem(SESSION_KEY); session = null; closeModal(); return renderHome();
      case "home":
        if (session && (session.phase === "ready" || session.phase === "result")) { localStorage.removeItem(SESSION_KEY); session = null; }
        return renderHome();
      case "begin": return startPaper();
      case "pick": {
        const q = curQ();
        st.answers[q.n] = +el.dataset.orig; save(); return renderExam();
      }
      case "clear": { const q = curQ(); delete st.answers[q.n]; save(); return renderExam(); }
      case "mark": {
        const q = curQ();
        if (st.marked[q.n]) { delete st.marked[q.n]; save(); return renderExam(); }
        st.marked[q.n] = true; return go(st.cur + 1);
      }
      case "next": return go(st.cur + 1);
      case "prev": return go(st.cur - 1);
      case "goto": return go(+el.dataset.i);
      case "toggle-pal": return document.getElementById("exam").classList.toggle("show-pal");
      case "ask-submit": return askSubmit();
      case "submit": return submitPaper(false);
      case "close-modal": return closeModal();
      case "print": return window.print();
      case "report": return downloadReport();
      case "open-attempt": {
        const snap = getAttempt(el.dataset.aid);
        if (!snap) return toast("That attempt is no longer saved on this device.");
        if (session && (session.phase === "exam" || session.phase === "between")) return toast("Finish or submit the test in progress first.");
        session = JSON.parse(JSON.stringify(snap)); useTest(session.testId || "day1"); save();
        reviewFilter = { paper: "all", status: "all", section: "all" }; window.scrollTo(0, 0); return render();
      }
      case "dl-attempt": {
        const snap = getAttempt(el.dataset.aid);
        if (!snap) return toast("That attempt is no longer saved on this device.");
        return withAttempt(snap, downloadReport);
      }
      case "report-pdf": return pdfReport();
      case "retake": {
        const { name, mode } = session;
        newSession(name, mode, TEST.id); reviewFilter = { paper: "all", status: "all", section: "all" }; return render();
      }
    }
  }

  document.addEventListener("keydown", e => {
    if (!session || session.phase !== "exam" || document.getElementById("modal")) return;
    if (e.target.tagName === "INPUT" || e.metaKey || e.ctrlKey || e.altKey) return;
    const k = e.key.toLowerCase();
    const st = curState(), q = curQ();
    const idx = "1234".indexOf(k) >= 0 ? "1234".indexOf(k) : "abcd".indexOf(k);
    if (k.length === 1 && idx >= 0) { st.answers[q.n] = st.perm[q.n][idx]; save(); renderExam(); }
    else if (k === "arrowright" || k === "n") go(st.cur + 1);
    else if (k === "arrowleft" || k === "p") go(st.cur - 1);
    else if (k === "m") act("mark");
  });

  // keep the clock honest if the tab was hidden
  document.addEventListener("visibilitychange", () => {
    if (!document.hidden && session && session.phase === "exam") { lastTick = Date.now(); tick(); }
  });

  render();
  setTimeout(flushOutbox, 1500);
})();
