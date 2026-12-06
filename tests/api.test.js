// Server functions tested with an in-memory fake of @vercel/blob.
const { test } = require("node:test");
const assert = require("node:assert/strict");
const path = require("path");
const ROOT = path.join(__dirname, "..");

const store = new Map();
const blobPath = require.resolve(path.join(ROOT, "node_modules", "@vercel", "blob"));
require.cache[blobPath] = { id: blobPath, filename: blobPath, loaded: true, exports: {
  put: async (p, body, o) => { assert.equal(o.access, "private"); store.set(p, body); return { pathname: p }; },
  list: async ({ prefix }) => ({ blobs: [...store.keys()].filter(k => k.startsWith(prefix)).map(k => ({ pathname: k, size: store.get(k).length, uploadedAt: new Date() })), hasMore: false }),
  get: async p => store.has(p) ? { stream: new Blob([store.get(p)]).stream() } : null,
  del: async p => { store.delete(p); },
} };
const submit = require(path.join(ROOT, "api", "submit.js"));
const admin = require(path.join(ROOT, "api", "admin.js"));
const shared = require(path.join(ROOT, "api", "_shared.js"));

function call(handler, { method = "POST", body, query = {}, headers = {} } = {}) {
  return new Promise(resolve => {
    const res = { code: 200, h: {}, setHeader(k, v) { this.h[k] = v; }, status(c) { this.code = c; return this; },
      json(o) { resolve({ code: this.code, body: o, h: this.h }); }, send(o) { resolve({ code: this.code, body: o, h: this.h }); }, end() { resolve({ code: this.code }); } };
    handler({ method, body, query, headers: { origin: "https://ugc-net-one.vercel.app", "x-forwarded-for": "9.9.9." + Math.floor(Math.random() * 200), ...headers } }, res);
  });
}
const meta = { aid: "a1796577267329", at: Date.UTC(2026, 11, 6, 17, 13, 10), name: "Priya Sharma", testId: "day3", testLabel: "Day 3 · Sun 6 Dec", mode: "full", modeLabel: "Full test", marks: 182, max: 300, fileName: "x.html" };
const html = "<!doctype html><html><body>NETPrep report</body></html>";

test("report file name round-trips the listing data", () => {
  const p = shared.reportPath(meta), back = shared.parseReportPath(p);
  assert.match(p, /^reports\/2026-12-06T17-13-10-000Z__day3__182-300__full__Priya\+Sharma__a1796577267329\.html$/);
  assert.deepEqual([back.name, back.testId, back.marks, back.max, back.mode, back.aid, back.at], ["Priya Sharma", "day3", 182, 300, "full", meta.aid, "2026-12-06T17:13:10.000Z"]);
});

test("submit stores valid reports privately and rejects bad input / foreign origins", async () => {
  delete process.env.RESEND_API_KEY;
  const ok = await call(submit, { body: { meta, html } });
  assert.equal(ok.code, 200); assert.equal(ok.body.email, "skipped"); assert.ok(store.has(ok.body.stored));
  assert.equal((await call(submit, { body: { meta: { ...meta, marks: 400 }, html } })).code, 400);
  assert.equal((await call(submit, { body: { meta: { ...meta, testId: "../x" }, html } })).code, 400);
  assert.equal((await call(submit, { body: { meta, html: "<html>not a report</html>" } })).code, 400);
  assert.equal((await call(submit, { body: { meta, html }, headers: { origin: "https://evil.example" } })).code, 403);
  assert.equal((await call(submit, { method: "GET" })).code, 405);
});

test("submit emails the report when Resend is configured", async () => {
  process.env.RESEND_API_KEY = "re_test"; process.env.REPORT_EMAIL_TO = "teacher@example.com";
  const sent = [];
  const realFetch = global.fetch;
  global.fetch = async (url, opts) => { sent.push({ url, body: JSON.parse(opts.body) }); return { ok: true }; };
  const r = await call(submit, { body: { meta: { ...meta, aid: "a1796577267330" }, html } });
  global.fetch = realFetch; delete process.env.RESEND_API_KEY; delete process.env.REPORT_EMAIL_TO;
  assert.equal(r.body.email, "sent");
  assert.equal(sent[0].url, "https://api.resend.com/emails");
  assert.deepEqual(sent[0].body.to, ["teacher@example.com"]);
  assert.match(sent[0].body.subject, /Priya Sharma scored 182\/300/);
  assert.equal(Buffer.from(sent[0].body.attachments[0].content, "base64").toString(), html);
});

test("admin requires the password and lists, opens and deletes reports", async () => {
  process.env.ADMIN_PASSWORD = "correct-horse";
  assert.equal((await call(admin, { method: "GET", query: { action: "list" } })).code, 401);
  assert.equal((await call(admin, { method: "GET", query: { action: "list" }, headers: { "x-admin-key": "nope" } })).code, 401);
  const H = { "x-admin-key": "correct-horse" };
  const l = await call(admin, { method: "GET", query: { action: "list" }, headers: H });
  assert.equal(l.code, 200); assert.ok(l.body.attempts.length >= 2);
  const a = l.body.attempts[0];
  assert.equal(a.name, "Priya Sharma"); assert.equal(a.marks, 182);
  const rep = await call(admin, { method: "GET", query: { action: "report", path: a.path }, headers: H });
  assert.equal(rep.code, 200); assert.equal(rep.body, html);
  assert.equal((await call(admin, { method: "GET", query: { action: "report", path: "../secrets" }, headers: H })).code, 400);
  const d = await call(admin, { method: "POST", query: { action: "delete" }, body: { path: a.path }, headers: H });
  assert.equal(d.code, 200); assert.ok(!store.has(a.path));
});

test("dashboard page: login, list with stats, search/filter, view and wrong-password handling", async () => {
  const { JSDOM } = require("jsdom");
  const fs = require("fs");
  const html = fs.readFileSync(path.join(ROOT, "admin.html"), "utf8").replace(/<script src="[^"]+"><\/script>/g, "");
  const dom = new JSDOM(html, { runScripts: "outside-only", url: "https://ugc-net-one.vercel.app/admin.html", pretendToBeVisual: true });
  const w = dom.window, d = w.document;
  const rows = [
    { path: "reports/a.html", at: "2026-12-06T10:00:00.000Z", testId: "day3", marks: 182, max: 300, mode: "full", name: "Priya Sharma", aid: "a1" },
    { path: "reports/b.html", at: "2026-12-05T10:00:00.000Z", testId: "day2", marks: 30, max: 100, mode: "paper1", name: "Ravi Kumar", aid: "a2" },
  ];
  const seen = [];
  w.fetch = async (url, opts) => {
    seen.push({ url: String(url), key: opts.headers["x-admin-key"] });
    if (opts.headers["x-admin-key"] !== "pw-ok") return { ok: false, status: 401, json: async () => ({ error: "Wrong password." }) };
    if (String(url).includes("action=list")) return { ok: true, status: 200, json: async () => ({ attempts: rows }) };
    return { ok: true, status: 200, text: async () => "<!doctype html><p>NETPrep report</p>" };
  };
  w.open = () => ({ location: null, close() {} });
  w.URL.createObjectURL = () => "blob:x"; w.URL.revokeObjectURL = () => {};
  w.eval(fs.readFileSync(path.join(ROOT, "admin.js"), "utf8"));
  const login = pw => { d.getElementById("pw").value = pw; d.getElementById("lf").dispatchEvent(new w.Event("submit", { cancelable: true })); };
  login("bad");
  await new Promise(r => setTimeout(r, 20));
  assert.match(d.body.textContent, /Wrong password/);
  login("pw-ok");
  await new Promise(r => setTimeout(r, 20));
  assert.equal(d.querySelectorAll("tbody tr").length, 2);
  const stats = [...d.querySelectorAll(".stat b")].map(b => b.textContent);
  assert.deepEqual(stats, ["2", "2", "45.4%", "1"]);   // (60.7 + 30) / 2 = 45.35 → 45.4; one at or above 40%
  d.getElementById("q").value = "ravi"; d.getElementById("q").dispatchEvent(new w.Event("input"));
  assert.equal(d.querySelectorAll("tbody tr").length, 1);
  assert.match(d.querySelector("tbody tr").textContent, /Ravi Kumar/);
  d.querySelector("[data-view]").click();
  await new Promise(r => setTimeout(r, 20));
  assert.ok(seen.some(s => /action=report/.test(s.url) && /reports%2Fb\.html/.test(s.url) && s.key === "pw-ok"));
  assert.equal(w.sessionStorage.getItem("netprep.admin"), "pw-ok", "password kept for this tab only");
  w.close();
});
