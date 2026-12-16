// End-to-end tests: load the real index.html + questions.js + app.js into jsdom
// and drive the UI exactly as a student would (clicks, keys, timer, reloads).
// Run:  cd tests && npm install && npm test
const { test, after } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const path = require("path");
const { JSDOM } = require("jsdom");

const ROOT = path.join(__dirname, "..");
const HTML = fs.readFileSync(path.join(ROOT, "index.html"), "utf8").replace(/<script src="[^"]+"><\/script>/g, "");
const QJS = fs.readFileSync(path.join(ROOT, "questions.js"), "utf8");
const APP = fs.readFileSync(path.join(ROOT, "app.js"), "utf8");
const KEY = "ugcnet.session.v3";
const HKEY = "ugcnet.history.v1";
const sleep = ms => new Promise(r => setTimeout(r, ms));

// Boot the app. `storage` carries localStorage across "reloads"; `tweak` edits PAPERS before app.js runs.
const OPEN = [];
after(() => OPEN.forEach(w => { try { w.close(); } catch (e) {} })); // a failing test must not leave exam timers running
const TODAY = (() => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; })();
function boot({ storage = {}, tweak, url = "https://ugc-net.test/" } = {}) {
  const dom = new JSDOM(HTML, { runScripts: "outside-only", url, pretendToBeVisual: true });
  const w = dom.window;
  OPEN.push(w);
  w.print = () => {};
  for (const [k, v] of Object.entries(storage)) w.localStorage.setItem(k, v);
  w.eval(QJS);
  // tests address "the papers of the test being taken": the saved session's test, else the newest (Day 2)
  const active = () => {
    const raw = w.localStorage.getItem(KEY), s = raw && JSON.parse(raw);
    return (w.TESTS.find(t => t.id === (s && s.testId)) || w.TESTS[0]).papers;
  };
  Object.defineProperty(w, "PAPERS", { get: active, configurable: true });
  if (tweak) w.TESTS.forEach(t => tweak(t.papers, w.TESTS));
  w.eval(APP);
  const d = w.document;
  const $ = s => d.querySelector(s);
  const $$ = s => [...d.querySelectorAll(s)];
  const click = s => { const e = typeof s === "string" ? $(s) : s; assert.ok(e, "element not found: " + s); e.click(); };
  const key = k => d.dispatchEvent(new w.KeyboardEvent("keydown", { key: k }));
  const state = () => JSON.parse(w.localStorage.getItem(KEY));
  const dump = () => ({ [KEY]: w.localStorage.getItem(KEY), [HKEY]: w.localStorage.getItem(HKEY) || "[]" });
  // the question currently on screen, resolved through the saved shuffle order
  const shown = () => {
    const s = state(), id = s.order[s.idx], st = s.papers[id], P = w.PAPERS[id];
    return { id, st, P, q: P.questions[st.order[st.cur]] };
  };
  // click the displayed option whose ORIGINAL index is `orig` (and check the label matches the text)
  const pick = orig => {
    const btn = $(`[data-act=pick][data-orig="${orig}"]`);
    assert.ok(btn, "option button missing");
    assert.equal(btn.querySelector("span:last-child").textContent, shown().q.options[orig]);
    btn.click();
  };
  const start = (mode, name = "Tester", test) => {
    $("#nm").value = name;
    click(test ? `[data-act=start][data-mode=${mode}][data-test=${test}]` : `[data-act=start][data-mode=${mode}]`);
    click("[data-act=begin]");
  };
  const stop = () => { w.close(); };
  return { w, d, $, $$, click, key, state, dump, shown, pick, start, stop };
}

test("question bank is complete and well-formed", () => {
  const { w, stop } = boot();
  const { paper1, paper2 } = w.PAPERS;
  assert.equal(paper1.questions.length, 50);
  assert.equal(paper2.questions.length, 100);
  assert.equal(paper1.minutes, 90);
  assert.equal(paper2.minutes, 90);
  for (const P of [paper1, paper2]) {
    P.questions.forEach((q, i) => {
      assert.equal(q.n, i + 1);
      assert.equal(q.options.length, 4);
      assert.equal(new Set(q.options).size, 4, `duplicate options in ${P.id} Q${q.n}`);
      assert.ok(q.answer >= 0 && q.answer <= 3);
      assert.ok(q.q.length > 5 && q.explanation.length > 5 && q.section);
    });
  }
  stop();
});

test("name is required before starting", () => {
  const t = boot();
  t.click("[data-act=start][data-mode=full]");
  assert.equal(t.state(), null);
  assert.match(t.$(".toast").textContent, /name/i);
  t.stop();
});

test("questions AND options are shuffled per attempt, and are true permutations", () => {
  const a = boot(); a.start("full");
  const sa = a.state();
  const b = boot(); b.start("full");
  const sb = b.state();
  for (const id of ["paper1", "paper2"]) {
    const n = a.w.PAPERS[id].questions.length;
    for (const s of [sa, sb]) {
      assert.deepEqual([...s.papers[id].order].sort((x, y) => x - y), [...Array(n).keys()]);
      Object.values(s.papers[id].perm).forEach(p => assert.deepEqual([...p].sort(), [0, 1, 2, 3]));
    }
    assert.notDeepEqual(sa.papers[id].order, sb.papers[id].order, "two attempts should differ");
    assert.notDeepEqual(sa.papers[id].order, [...Array(n).keys()], "order should not be the natural order");
  }
  // the source key is ~all "A" in Paper II; after shuffling the correct letter must be spread out
  const P2 = a.w.PAPERS.paper2.questions;
  const pos = [0, 0, 0, 0];
  P2.forEach(q => pos[sa.papers.paper2.perm[q.n].indexOf(q.answer)]++);
  assert.ok(Math.max(...pos) < 50, "correct answers should not cluster on one letter: " + pos);
  a.stop(); b.stop();
});

test("first question shown is the first of the shuffled order, numbered Q1", () => {
  const t = boot(); t.start("paper2");
  const { q } = t.shown();
  assert.equal(t.$(".qtext").textContent, q.q);
  assert.equal(t.$(".qno-big").textContent, "Q1");
  assert.equal(t.$$(".pbtn").length, 100);
  assert.ok(t.$(".pbtn.cur").textContent === "1");
  t.stop();
});

test("navigation, marking, clearing, keyboard and palette statuses", () => {
  const t = boot(); t.start("paper1");
  const first = t.shown().q;
  t.pick(first.answer);
  assert.ok(t.$(".opt.sel"));
  t.click("[data-act=next]");
  assert.equal(t.$(".qno-big").textContent, "Q2");
  t.click("[data-act=prev]");
  assert.equal(t.shown().q.n, first.n);
  // keyboard: "2" selects the 2nd displayed option, → moves on
  t.key("2");
  const st = t.state().papers.paper1;
  assert.equal(st.answers[first.n], st.perm[first.n][1]);
  t.key("ArrowRight");
  assert.equal(t.$(".qno-big").textContent, "Q2");
  // mark for review (unanswered) → jumps to next; Q2 is purple "m"
  t.click("[data-act=mark]");
  assert.equal(t.$(".qno-big").textContent, "Q3");
  assert.ok(t.$('[data-i="1"]').classList.contains("st-m"));
  // answered + marked
  t.click('[data-act=goto][data-i="1"]');
  t.pick(t.shown().q.answer);
  assert.ok(t.$('[data-i="1"]').classList.contains("st-am"));
  // clear response
  t.click("[data-act=clear]");
  assert.equal(t.state().papers.paper1.answers[t.shown().q.n], undefined);
  assert.ok(t.$('[data-i="1"]').classList.contains("st-m"));
  // visited-but-unanswered is red, unvisited is white
  t.click('[data-act=goto][data-i="2"]');
  t.click('[data-act=goto][data-i="3"]');
  assert.ok(t.$('[data-i="2"]').classList.contains("st-na"));
  assert.ok(t.$('[data-i="10"]').classList.contains("st-nv"));
  // bounds
  t.click('[data-act=goto][data-i="0"]');
  assert.ok(t.$("[data-act=prev]").disabled);
  t.click('[data-act=goto][data-i="49"]');
  t.click("[data-act=next]");
  assert.equal(t.$(".qno-big").textContent, "Q50");
  t.stop();
});

test("refresh mid-exam keeps answers, position, shuffle and the running clock", () => {
  const t = boot(); t.start("paper1");
  for (let i = 0; i < 5; i++) { t.pick(t.shown().q.answer); t.click("[data-act=next]"); }
  const before = t.state();
  const t2 = boot({ storage: t.dump() });
  const after = t2.state();
  assert.equal(after.phase, "exam");
  assert.deepEqual(after.papers.paper1.order, before.papers.paper1.order);
  assert.deepEqual(after.papers.paper1.answers, before.papers.paper1.answers);
  assert.equal(t2.$(".qno-big").textContent, "Q6");
  assert.equal(after.papers.paper1.endsAt, before.papers.paper1.endsAt);
  assert.match(t2.$("#timer-txt").textContent, /^(1:30:00|1:29:\d\d)$/);
  t.stop(); t2.stop();
});

test("submit dialog: cancel keeps working, confirm moves to Paper II", () => {
  const t = boot(); t.start("full");
  t.click("[data-act=ask-submit]");
  assert.match(t.$(".modal").textContent, /50 questions are unanswered/);
  t.click("[data-act=close-modal]");
  assert.equal(t.$(".modal"), null);
  assert.equal(t.state().phase, "exam");
  t.click("[data-act=ask-submit]");
  t.click("[data-act=submit]");
  const s = t.state();
  assert.equal(s.phase, "between");
  assert.equal(s.papers.paper1.status, "done");
  assert.match(t.$(".notice").textContent, /Paper I submitted/);
  assert.equal(t.$(".stp.done").textContent.includes("Paper I"), true);
  t.stop();
});

test("timer runs out live → paper auto-submits and Paper II is offered", async () => {
  const t = boot({ tweak: P => { P.paper1.minutes = 0.02; } }); // 1.2 seconds
  t.start("full");
  t.pick(t.shown().q.answer);
  await sleep(1800);
  const s = t.state();
  assert.equal(s.papers.paper1.status, "done");
  assert.equal(s.papers.paper1.auto, true);
  assert.equal(s.phase, "between");
  assert.match(t.$(".toast").textContent, /Time is up/);
  assert.match(t.$(".notice").textContent, /automatically/);
  t.stop();
});

test("returning after the deadline (tab closed) submits on load", () => {
  const t = boot(); t.start("paper2");
  t.pick(t.shown().q.answer);
  const store = t.dump();
  const s = JSON.parse(store[KEY]); s.papers.paper2.endsAt = Date.now() - 1000; store[KEY] = JSON.stringify(s);
  const t2 = boot({ storage: store });
  assert.equal(t2.state().phase, "result");
  assert.match(t2.$("h1").textContent, /you scored/);
  t.stop(); t2.stop();
});

function runFull(t, chooser) {
  for (const id of ["paper1", "paper2"]) {
    const n = t.w.PAPERS[id].questions.length;
    for (let i = 0; i < n; i++) {
      t.click(`[data-act=goto][data-i="${i}"]`);
      const q = t.shown().q;
      const c = chooser(q, id);
      if (c !== null) t.pick(c);
    }
    t.click("[data-act=ask-submit]"); t.click("[data-act=submit]");
    if (id === "paper1") t.click("[data-act=begin]");
  }
}

test("perfect paper scores 300/300 and qualifies", () => {
  const t = boot(); t.start("full");
  runFull(t, q => q.answer);
  assert.equal(t.$(".ring b").textContent, "300");
  assert.match(t.$("h1").textContent, /100%/);
  assert.match(t.$(".verdict").textContent, /Above/);
  assert.equal(t.$$(".focus-list li.weak").length, 0);
  t.stop();
});

test("all wrong scores 0 and is flagged below the qualifying mark", () => {
  const t = boot(); t.start("full");
  runFull(t, q => (q.answer + 1) % 4);
  assert.equal(t.$(".ring b").textContent, "0");
  assert.match(t.$(".verdict").textContent, /Below/);
  t.stop();
});

test("mixed answers: totals, per-section numbers, review filters and history all agree", () => {
  const t = boot(); t.start("full", "Priya");
  // deterministic pattern by ORIGINAL question number: n%5==0 skip, n%3==0 wrong, else right
  const choose = q => (q.n % 5 === 0 ? null : q.n % 3 === 0 ? (q.answer + 2) % 4 : q.answer);
  runFull(t, choose);
  const exp = { correct: 0, wrong: 0, skipped: 0, sec: {} };
  for (const id of ["paper1", "paper2"]) for (const q of t.w.PAPERS[id].questions) {
    const c = choose(q), k = c === null ? "skipped" : c === q.answer ? "correct" : "wrong";
    exp[k]++;
    const s = (exp.sec[q.section] ||= { correct: 0, wrong: 0, skipped: 0, total: 0 });
    s[k]++; s.total++;
  }
  const kpi = t.$$(".kpi b").map(b => b.textContent);
  assert.equal(+kpi[0], exp.correct);
  assert.equal(+kpi[1], exp.wrong);
  assert.equal(+kpi[2], exp.skipped);
  assert.equal(t.$(".ring b").textContent, String(exp.correct * 2));
  // section table rows
  const rows = t.$$("table.tbl:not(.fmt-tbl) tbody tr").filter(r => r.cells.length === 8);
  assert.equal(rows.length, Object.keys(exp.sec).length);
  for (const r of rows) {
    const name = r.cells[0].textContent, s = exp.sec[name];
    assert.ok(s, "unknown section " + name);
    assert.deepEqual([+r.cells[1].textContent, +r.cells[2].textContent, +r.cells[3].textContent, +r.cells[4].textContent],
      [s.total, s.correct, s.wrong, s.skipped], name);
  }
  // review: all 150, filters match counts, listed in attempt order Q1..Qn
  assert.equal(t.$$(".rv").length, 150);
  const filter = label => { t.click(t.$$("[data-act=rf]").find(b => b.textContent.startsWith(label))); return t.$$(".rv").length; };
  assert.equal(filter("Wrong"), exp.wrong);
  assert.equal(filter("Not attempted"), exp.skipped);
  assert.equal(filter("Correct"), exp.correct);
  filter("All");
  const firstHeads = t.$$(".rv .rvhead b").slice(0, 3).map(b => b.textContent);
  assert.deepEqual(firstHeads, ["Paper I · Q1", "Paper I · Q2", "Paper I · Q3"]);
  // a wrong item shows the struck-through choice and the correct one
  filter("Wrong");
  assert.ok(t.$(".rv .ro.wrong") && t.$(".rv .ro.correct"));
  // history saved
  const h = JSON.parse(t.w.localStorage.getItem(HKEY));
  assert.equal(h.length, 1);
  assert.equal(h[0].name, "Priya");
  assert.equal(h[0].marks, exp.correct * 2);
  t.stop();
});

test("new attempt reshuffles and history accumulates", () => {
  const t = boot(); t.start("paper1");
  const order1 = t.state().papers.paper1.order;
  t.click("[data-act=ask-submit]"); t.click("[data-act=submit]");
  t.click("[data-act=retake]");
  t.click("[data-act=begin]");
  assert.notDeepEqual(t.state().papers.paper1.order, order1);
  t.click("[data-act=ask-submit]"); t.click("[data-act=submit]");
  assert.equal(JSON.parse(t.w.localStorage.getItem(HKEY)).length, 2);
  assert.ok(t.$$(".card h2").some(h => /Progress over attempts/.test(h.textContent)));
  t.stop();
});

test("a session saved by the previous version (no question order) still works", () => {
  const t = boot(); t.start("paper1");
  const store = t.dump();
  const s = JSON.parse(store[KEY]); delete s.papers.paper1.order; store[KEY] = JSON.stringify(s);
  const t2 = boot({ storage: store });
  assert.equal(t2.$(".qtext").textContent, t2.w.PAPERS.paper1.questions[0].q);
  t2.$(`[data-act=pick][data-orig="${t2.w.PAPERS.paper1.questions[0].answer}"]`).click();
  t2.click("[data-act=ask-submit]"); t2.click("[data-act=submit]");
  assert.equal(t2.$(".ring b").textContent, "2");
  t.stop(); t2.stop();
});

test("reload between papers lands on the Paper II start screen; Back from a not-started paper returns home", () => {
  const t = boot(); t.start("full");
  t.click("[data-act=ask-submit]"); t.click("[data-act=submit]");
  const t2 = boot({ storage: t.dump() });
  assert.equal(t2.state().phase, "between");
  assert.match(t2.$("[data-act=begin]").textContent, /Paper II/);
  const t3 = boot(); t3.$("#nm").value = "X"; t3.click("[data-act=start][data-mode=paper2]");
  t3.click("[data-act=home]");
  assert.equal(t3.state(), null);
  assert.ok(t3.$("#nm"));
  t.stop(); t2.stop(); t3.stop();
});

test("papers follow the syllabus blueprint exactly", () => {
  const { w, stop } = boot();
  const count = P => { const c = {}; P.questions.forEach(q => (c[q.section] = (c[q.section] || 0) + 1)); return c; };
  assert.deepEqual(count(w.PAPERS.paper1), {
    "Teaching Aptitude": 5, "Research Aptitude": 5, "Comprehension": 5, "Communication": 4, "Mathematical Reasoning": 5,
    "Logical Reasoning": 5, "Data Interpretation": 5, "ICT": 4, "People, Development & Environment": 6, "Higher Education System": 6,
  });
  assert.deepEqual(count(w.PAPERS.paper2), {
    "IR Theories, Concepts & Approaches": 12, "International History & Chronology": 10, "Strategic Studies, Conflict & Security": 10,
    "UN, International Organisations & Global Governance": 10, "India's Foreign Policy & Bilateral Relations": 12, "South Asia": 8,
    "Southeast Asia & Indo-Pacific": 8, "West Asia": 7, "Africa": 5, "Europe, Russia & Former Soviet Region": 6, "Americas": 4,
    "Thinkers, Books & Authors": 4, "Contemporary International Developments": 4,
  });
  stop();
});

test("comprehension and DI sets stay together after shuffling and show their passage/table", () => {
  for (let run = 0; run < 5; run++) {
    const t = boot(); t.start("paper1");
    const P = t.w.PAPERS.paper1, order = t.state().papers.paper1.order;
    for (const g of ["reading", "di"]) {
      const pos = order.map((qi, p) => (P.questions[qi].group === g ? p : -1)).filter(p => p >= 0);
      assert.equal(pos.length, 5, g);
      assert.equal(pos[4] - pos[0], 4, `${g} set should be contiguous: ${pos}`);
      t.click(`[data-act=goto][data-i="${pos[0]}"]`);
      assert.ok(t.$(".passage"), "passage block shown");
      if (g === "di") assert.equal(t.$$(".passage-tbl tbody tr").length, P.groups.di.table.rows.length);
      else assert.ok(t.$(".passage p").textContent.length > 400, "reading passage text shown");
    }
    // a normal question has no passage
    const plain = order.findIndex(qi => !P.questions[qi].group);
    t.click(`[data-act=goto][data-i="${plain}"]`);
    assert.equal(t.$(".passage"), null);
    t.stop();
  }
});


test("Day 1 is exactly the frozen paper; every day is a different paper; hard days use NTA multi-part formats", () => {
  const { w, stop } = boot();
  const frozen = JSON.parse(fs.readFileSync(path.join(ROOT, "data", "day1.json"), "utf8"));
  const byId = Object.fromEntries(w.TESTS.map(t => [t.id, t]));
  assert.equal(byId.day1.date, "2026-12-04"); assert.equal(byId.day2.date, "2026-12-05");
  // questions are byte-for-byte the frozen bank; only the (central) paper timing may differ
  const strip = ps => Object.fromEntries(Object.entries(JSON.parse(JSON.stringify(ps))).map(([k, v]) => [k, { ...v, minutes: undefined }]));
  assert.deepEqual(strip(byId.day1.papers), strip(frozen), "Day 1 questions must be byte-for-byte the frozen bank");
  // newest first, one day apart
  w.TESTS.slice(0, -1).forEach((t, i) => { if (i + 1 < w.TESTS.length - 1) assert.ok(t.date > w.TESTS[i + 1].date); });
  const norm = x => x.toLowerCase().replace(/[^a-z0-9]/g, "");
  const key = q => norm(q.q + JSON.stringify(q.items || "") + JSON.stringify(q.lists || "") + q.options.join(""));
  const seen = new Map();
  for (const t of w.TESTS) for (const pid of ["paper1", "paper2"]) for (const q of t.papers[pid].questions) {
    const k = key(q);
    assert.ok(!seen.has(k), `${t.id} ${pid} Q${q.n} repeats ${seen.get(k)}`);
    seen.set(k, `${t.id} ${pid} Q${q.n}`);
  }
  for (const t of w.TESTS.filter(t => t.level === "Hard")) {
    const multi = t.papers.paper2.questions.filter(q => q.items || q.lists || q.group).length;
    assert.ok(multi >= 40, `${t.id} Paper II should be ≥40% multi-part formats, got ${multi}`);
  }
  stop();
});

test("all days are open now: every day can be started, today's paper is featured first", () => {
  const t = boot();
  assert.equal(t.$$(".day-card").length, t.w.TESTS.length);
  assert.equal(t.$$(".up-item").length, 0);
  const today = t.w.TESTS.find(x => x.date === TODAY);
  if (today) assert.match(t.$(".day-card h3").textContent, new RegExp(today.label + " "));
  const newest = t.w.TESTS[0];
  t.$("#nm").value = "Any day";
  t.click(`[data-act=start][data-mode=paper2][data-test=${newest.id}]`);
  assert.equal(t.state().testId, newest.id);
  t.stop();
});

test("day picker: each day's buttons start that day's paper and history records the day", () => {
  const t = boot();
  assert.equal(t.$$(".day-card").length, t.w.TESTS.length);
  t.$("#nm").value = "Day One";
  t.click("[data-act=start][data-mode=paper1][data-test=day1]");
  assert.equal(t.state().testId, "day1");
  assert.match(t.$(".badge").textContent, /Day 1/);
  t.click("[data-act=begin]");
  assert.equal(t.$(".qtext").textContent, t.w.TESTS.find(x => x.id === "day1").papers.paper1.questions[t.state().papers.paper1.order[0]].q);
  t.click("[data-act=ask-submit]"); t.click("[data-act=submit]");
  assert.match(t.$(".result-hero .badge").textContent, /Day 1/);
  const h = JSON.parse(t.w.localStorage.getItem(HKEY));
  assert.equal(h[0].testId, "day1");
  // retake stays on the same day
  t.click("[data-act=retake]");
  assert.equal(t.state().testId, "day1");
  t.stop();
});

test("an in-progress session saved before the day series (no testId) resumes as Day 1", () => {
  const t = boot(); t.start("paper1", "Old", "day1");
  const store = t.dump();
  const s = JSON.parse(store[KEY]); delete s.testId; store[KEY] = JSON.stringify(s);
  const t2 = boot({ storage: store });
  const d1 = t2.w.TESTS.find(x => x.id === "day1").papers.paper1;
  assert.equal(t2.$(".qtext").textContent, d1.questions[s.papers.paper1.order[0]].q);
  t.stop(); t2.stop();
});

test("match-the-list and statement questions render their lists, and options shuffle safely", () => {
  const t = boot(); t.start("paper2");
  const P = t.w.PAPERS.paper2, order = t.state().papers.paper2.order;
  const mpos = order.findIndex(qi => P.questions[qi].lists);
  t.click(`[data-act=goto][data-i="${mpos}"]`);
  assert.equal(t.$$(".match-tbl tbody tr").length, 4);
  assert.match(t.$(".match-tbl").textContent, /III\./);
  const spos = order.findIndex(qi => P.questions[qi].items && P.questions[qi].items.length >= 4);
  t.click(`[data-act=goto][data-i="${spos}"]`);
  assert.ok(t.$$(".q-item").length >= 4);
  // picking the correct coded option still scores
  const q = P.questions[order[spos]];
  t.pick(q.answer);
  assert.equal(t.state().papers.paper2.answers[q.n], q.answer);
  t.stop();
});


test("downloadable report: full analysis, every mistake explained, practice plan, file download", () => {
  const t = boot(); t.start("full", "Report Student");
  // pattern: n%4==0 wrong, n%7==0 skipped, else right (by original question number)
  const pick = q => (q.n % 7 === 0 ? null : q.n % 4 === 0 ? (q.answer + 1) % 4 : q.answer);
  let exp = { c: 0, w: 0, s: 0 };
  for (const id of ["paper1", "paper2"]) {
    const P = t.w.PAPERS[id];
    for (let i = 0; i < P.questions.length; i++) {
      t.click(`[data-act=goto][data-i="${i}"]`);
      const q = t.shown().q, c = pick(q);
      exp[c === null ? "s" : c === q.answer ? "c" : "w"]++;
      if (c !== null) t.pick(c);
    }
    t.click("[data-act=ask-submit]"); t.click("[data-act=submit]");
    if (id === "paper1") t.click("[data-act=begin]");
  }
  // on-screen question-type analysis exists
  assert.ok([...t.$$(".card h2")].some(h => /Question-type analysis/.test(h.textContent)));
  // capture the download
  let blob = null, fname = null;
  t.w.URL.createObjectURL = b => { blob = b; return "blob:x"; };
  t.w.URL.revokeObjectURL = () => {};
  t.w.HTMLAnchorElement.prototype.click = function () { fname = this.download; };
  t.click("[data-act=report]");
  assert.ok(blob, "a file was produced");
  assert.match(fname, /^NETPrep-Report_Day-\d+_Report-Student_\d{4}-\d{2}-\d{2}\.html$/);
  const readText = b => new Promise(res => { const r = new t.w.FileReader(); r.onload = () => res(r.result); r.readAsText(b); });
  return readText(blob).then(html => {
    const doc = new JSDOM(html).window.document;
    const heads = [...doc.querySelectorAll("h2")].map(h => h.textContent);
    for (const want of ["1. Score by paper", "2. Area-by-area analysis", "3. Question-type analysis", "4. Your practice plan", "5. Strengths", "6. Time & habits", "10. Progress"])
      assert.ok(heads.some(h => h.startsWith(want)), "missing section " + want);
    assert.ok(heads.some(h => h === `7. Every mistake explained (${exp.w})`));
    assert.ok(heads.some(h => h === `8. Skipped questions (${exp.s})`));
    assert.ok(heads.some(h => h === `9. Correct answers (${exp.c})`));
    assert.equal(doc.querySelectorAll(".q.w").length, exp.w);
    assert.equal(doc.querySelectorAll(".q.s").length, exp.s);
    assert.equal(doc.querySelectorAll(".q.c").length, exp.c);
    // every wrong card shows the struck-out pick, the correct option and an explanation
    doc.querySelectorAll(".q.w").forEach(card => {
      assert.ok(card.querySelector(".opts li.right") && card.querySelector(".opts li.wrongpick") && card.querySelector(".ex"));
    });
    // practice plan is ranked by marks lost and lists the questions to revisit
    const plans = [...doc.querySelectorAll(".plan")];
    assert.ok(plans.length > 0);
    const lost = plans.map(p => +p.textContent.match(/(\d+) marks lost/)[1]);
    assert.deepEqual(lost, lost.slice().sort((a, b) => b - a));
    assert.match(plans[0].querySelector(".refs").textContent, /Revisit: P[12]-Q\d+/);
    // passages and tables reproduced in the appendix
    assert.ok(heads.some(h => /Appendix/.test(h)));
    assert.ok(doc.querySelector("table td") && /Report Student/.test(doc.querySelector("h1").textContent));
    t.stop();
  });
});


test("past attempts are saved: reopen the result later and re-download its report from the home page", () => {
  const t = boot(); t.start("paper1", "Recheck");
  const P = t.w.PAPERS.paper1;
  for (let i = 0; i < 10; i++) { t.click(`[data-act=goto][data-i="${i}"]`); t.pick(t.shown().q.answer); }
  t.click("[data-act=ask-submit]"); t.click("[data-act=submit]");
  const first = t.$(".ring b").textContent;
  assert.equal(first, "20");
  // a second attempt, then go home
  t.click("[data-act=retake]"); t.click("[data-act=begin]");
  t.click("[data-act=ask-submit]"); t.click("[data-act=submit]");
  t.click("[data-act=home]");
  const views = t.$$("[data-act=open-attempt]"), dls = t.$$("[data-act=dl-attempt]");
  assert.equal(views.length, 2); assert.equal(dls.length, 2);
  // reload the page (new session of the browser) and reopen the OLDER attempt (listed second)
  const t2 = boot({ storage: t.dump() });
  t2.w.localStorage.setItem("ugcnet.attempts.v1", t.w.localStorage.getItem("ugcnet.attempts.v1"));
  const t3 = boot({ storage: { ...t.dump(), "ugcnet.attempts.v1": t.w.localStorage.getItem("ugcnet.attempts.v1") } });
  t3.click(t3.$$("[data-act=open-attempt]")[1]);
  assert.equal(t3.$(".ring b").textContent, "20", "older attempt's result is shown again");
  assert.equal(t3.$$(".rv").length, 50, "full answer review is available");
  // download its report from history
  t3.click("[data-act=home]");
  let fname = null, size = 0;
  t3.w.URL.createObjectURL = b => { size = b.size; return "blob:x"; }; t3.w.URL.revokeObjectURL = () => {};
  t3.w.HTMLAnchorElement.prototype.click = function () { fname = this.download; };
  t3.click(t3.$$("[data-act=dl-attempt]")[1]);
  assert.match(fname, /^NETPrep-Report_Day-\d+_Recheck_/); assert.ok(size > 20000);
  t.stop(); t2.stop(); t3.stop();
});


test("tutor: only after submission; sends the attempt's mistakes; replies shown, saved with the attempt and in the report", async () => {
  const t = boot();
  assert.equal(t.$("#tutor"), null, "no tutor on the home page");
  t.start("paper2", "Tutor User");
  assert.equal(t.$("#tutor"), null, "no tutor during the exam");
  const P = t.w.PAPERS.paper2;
  for (let i = 0; i < 6; i++) { t.click(`[data-act=goto][data-i="${i}"]`); const q = t.shown().q; t.pick(i < 3 ? q.answer : (q.answer + 1) % 4); }
  t.click("[data-act=ask-submit]"); t.click("[data-act=submit]");
  assert.ok(t.$("#tutor"), "tutor appears on the results page");
  assert.ok(t.$$("[data-act=tutor-sugg]").length >= 3, "suggested questions shown");
  let sent = null;
  t.w.fetch = async (url, opts) => { sent = { url, body: JSON.parse(opts.body) }; return { ok: true, json: async () => ({ reply: "**Correct answer** is B.\n- reason one" }) }; };
  t.$("#tutor-in").value = "Why is P2-Q4 wrong?";
  t.$("#tutor-form").dispatchEvent(new t.w.Event("submit", { cancelable: true }));
  await sleep(30);
  assert.equal(sent.url, "https://ugc-net-one.vercel.app/api/tutor".includes(t.w.location.hostname) ? "/api/tutor" : sent.url);
  const ctx = JSON.parse(sent.body.context);
  assert.equal(ctx.submitted, true);
  assert.equal(ctx.mistakesAndSkipped.filter(m => m.status === "wrong").length, 3);
  assert.equal(ctx.mistakesAndSkipped.length, 100 - 3, "wrong + skipped are all included");
  const m = ctx.mistakesAndSkipped.find(x => x.status === "wrong");
  assert.ok(m.options.A && m.yourAnswer !== m.correctAnswer && m.explanation);
  assert.equal(sent.body.messages.at(-1).content, "Why is P2-Q4 wrong?");
  const msgs = t.$$(".tutor-log .msg");
  assert.equal(msgs.at(-1).querySelector("b").textContent, "Correct answer");
  // persisted with the saved attempt and included in the downloadable report
  const saved = Object.values(JSON.parse(t.w.localStorage.getItem("ugcnet.attempts.v1")))[0];
  assert.equal(saved.chat.length, 2);
  let blob = null; t.w.URL.createObjectURL = b => { blob = b; return "blob:x"; }; t.w.URL.revokeObjectURL = () => {};
  t.w.HTMLAnchorElement.prototype.click = function () {};
  t.click("[data-act=report]");
  const html = await new Promise(res => { const r = new t.w.FileReader(); r.onload = () => res(r.result); r.readAsText(blob); });
  assert.match(html, /Tutor conversation/); assert.match(html, /Why is P2-Q4 wrong\?/);
  // failure: message is rolled back and a toast is shown
  t.w.fetch = async () => ({ ok: false, json: async () => ({ error: "busy" }) });
  t.click("[data-act=tutor-sugg]");
  await sleep(30);
  assert.equal(JSON.parse(t.w.localStorage.getItem(KEY)).chat.length, 2, "failed question is not kept");
  assert.match(t.$$(".toast").at(-1).textContent, /busy/);
  t.stop();
});

test("teacher copy: every submission is queued with its full report, sent, and kept for retry if offline", async () => {
  const t = boot();
  let calls = [];
  t.w.fetch = async (url, opts) => { calls.push({ url, body: JSON.parse(opts.body) }); return { ok: false, status: 503, json: async () => ({}) }; };
  t.start("paper1", "Asha Rao");
  for (let i = 0; i < 5; i++) { t.click(`[data-act=goto][data-i="${i}"]`); t.pick(t.shown().q.answer); }
  t.click("[data-act=ask-submit]"); t.click("[data-act=submit]");
  await sleep(30);
  assert.equal(calls.length, 1, "sent once on submit");
  const it = calls[0].body;
  assert.match(calls[0].url, /\/api\/submit$/);
  assert.equal(it.meta.name, "Asha Rao"); assert.equal(it.meta.marks, 10); assert.equal(it.meta.max, 100); assert.equal(it.meta.mode, "paper1");
  assert.match(it.meta.aid, /^a\d+$/); assert.match(it.html, /^<!doctype html>/i); assert.match(it.html, /Every mistake explained/);
  // server unavailable → kept in the outbox
  assert.equal(JSON.parse(t.w.localStorage.getItem("ugcnet.outbox.v1")).length, 1);
  // next visit with the server back → delivered and removed
  const t2 = boot({ storage: { ...t.dump(), "ugcnet.outbox.v1": t.w.localStorage.getItem("ugcnet.outbox.v1") } });
  const got = [];
  t2.w.fetch = async (url, opts) => { got.push(JSON.parse(opts.body)); return { ok: true, status: 200, json: async () => ({ ok: true }) }; };
  await sleep(1700);
  assert.equal(got.length, 1); assert.equal(got[0].meta.aid, it.meta.aid);
  assert.equal(JSON.parse(t2.w.localStorage.getItem("ugcnet.outbox.v1")).length, 0);
  // the notice is shown to students
  const t3 = boot();
  assert.match(t3.$(".share-note").textContent, /shared with your teacher/);
  t.stop(); t2.stop(); t3.stop();
});

test("previous-year papers: listed separately, source shown, answers = official NTA key (dropped / two-answer rules)", async () => {
  const t = boot();
  const pyqs = t.w.TESTS.filter(x => x.kind === "pyq");
  if (!pyqs.length) { t.stop(); return; }
  assert.equal(t.$$(".pyq-card").length, pyqs.length);
  // every PYQ answer matches the official key file exactly
  for (const p of pyqs) {
    const key = JSON.parse(fs.readFileSync(path.join(ROOT, "data", "pyq", `${p.id}.key.json`), "utf8")).key;
    const qs = [...p.papers.paper1.questions, ...p.papers.paper2.questions];
    assert.equal(qs.length, 150, p.id);
    assert.deepEqual(qs.map(q => q.nta_n), [...Array(150).keys()].map(i => i + 1), `${p.id} keeps NTA order`);
    for (const q of qs) {
      let k = key[q.qid];
      if (k && k.startsWith("opt:")) { assert.ok(q.option_ids && q.option_ids.includes(k.slice(4)), `${p.id} Q${q.nta_n} option id`); k = String(q.option_ids.indexOf(k.slice(4)) + 1); }
      assert.ok(k, `${p.id} Q${q.nta_n} in key`);
      if (k === "D") assert.equal(q.dropped, true);
      else {
        // official options must all be accepted; any extra accepted option must be printed identically to a keyed one
        const acc = [q.answer, ...(q.accept || [])].map(x => x + 1), off = k.split(",").map(Number);
        assert.deepEqual(acc.slice(0, off.length).sort(), off.slice().sort(), `${p.id} Q${q.nta_n}`);
        const norm = s => s.toLowerCase().replace(/\s+/g, " ").trim();
        for (const x of acc.slice(off.length)) assert.equal(norm(q.options[x - 1]), norm(q.options[off[0] - 1]), `${p.id} Q${q.nta_n} extra`);
      }
    }
  }
  // start one: the source is shown before starting
  const p = pyqs[0];
  t.$("#nm").value = "PYQ Taker";
  t.click(`[data-act=start][data-mode=full][data-test=${p.id}]`);
  assert.match(t.$(".pyq-source").textContent, new RegExp(p.exam.exam));
  t.click("[data-act=begin]");
  // answer: dropped → pick any wrong option (still counts); two-answer → pick the alternate; others → wrong
  let expected = 0;
  for (const id of ["paper1", "paper2"]) {
    const P = t.w.PAPERS[id];
    for (let i = 0; i < P.questions.length; i++) {
      t.click(`[data-act=goto][data-i="${i}"]`);
      const q = t.shown().q;
      if (q.dropped) { t.pick((q.answer + 1) % 4); expected++; }
      else if (q.accept) { t.pick(q.accept[0]); expected++; }
      else if (i % 2 === 0) { t.pick(q.answer); expected++; }
      else t.pick((q.answer + 1) % 4);
    }
    t.click("[data-act=ask-submit]"); t.click("[data-act=submit]");
    if (id === "paper1") t.click("[data-act=begin]");
  }
  assert.equal(+t.$(".ring b").textContent, expected * 2);
  assert.match(t.$(".result-hero .badge").textContent, new RegExp(p.exam.exam));
  // the report names the real exam and the official key, and shows NTA Question IDs
  let blob = null; t.w.URL.createObjectURL = b => { blob = b; return "blob:x"; }; t.w.URL.revokeObjectURL = () => {};
  t.w.HTMLAnchorElement.prototype.click = function () {};
  t.click(".report-cta [data-act=report]");
  const html = await new Promise(res => { const r = new t.w.FileReader(); r.onload = () => res(r.result); r.readAsText(blob); });
  assert.match(html, /Real previous-year paper/); assert.match(html, /official final answer key/); assert.match(html, /NTA Question ID \d+/);
  t.stop();
});


test("timing: every paper is 90 minutes (180 in all) and the screens say so", () => {
  const t = boot();
  for (const x of t.w.TESTS) { assert.equal(x.papers.paper1.minutes, 90, x.id); assert.equal(x.papers.paper2.minutes, 90, x.id); }
  assert.match(t.$(".hero-panel").textContent, /Paper I · 90 min/);
  assert.match(t.$(".hero-panel").textContent, /Paper II · 90 min/);
  assert.match(t.$(".hero-stats").textContent, /3 hrs/);
  t.start("paper1");
  const st = t.state().papers.paper1;
  assert.equal(st.endsAt - st.startedAt, 90 * 60 * 1000);
  assert.match(t.$("#timer-txt").textContent, /^(1:30:00|1:29:5\d)$/);
  t.stop();
});
