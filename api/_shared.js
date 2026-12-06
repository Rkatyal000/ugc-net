// Helpers shared by the api/ functions (files starting with "_" are not exposed as endpoints by Vercel).
const crypto = require("crypto");

const ALLOWED_ORIGINS = [/^https:\/\/ugc-net[\w-]*\.vercel\.app$/, /^https:\/\/rkatyal000\.github\.io$/, /^http:\/\/localhost(:\d+)?$/];

function cors(req, res, methods = "POST, OPTIONS", headers = "Content-Type") {
  const o = req.headers.origin || "";
  const ok = !o || ALLOWED_ORIGINS.some(r => r.test(o));
  if (o && ok) {
    res.setHeader("Access-Control-Allow-Origin", o);
    res.setHeader("Vary", "Origin");
    res.setHeader("Access-Control-Allow-Methods", methods);
    res.setHeader("Access-Control-Allow-Headers", headers);
  }
  return ok;
}

const buckets = new Map();
function limited(req, name, max, windowMs = 10 * 60 * 1000) {
  const ip = (req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "unknown";
  const k = `${name}:${ip}`, now = Date.now();
  const arr = (buckets.get(k) || []).filter(t => now - t < windowMs);
  arr.push(now); buckets.set(k, arr);
  return arr.length > max;
}

function safeEqual(a, b) {
  const x = Buffer.from(String(a || "")), y = Buffer.from(String(b || ""));
  return x.length === y.length && x.length > 0 && crypto.timingSafeEqual(x, y);
}

function parseBody(req) {
  let b = req.body;
  if (typeof b === "string") { try { b = JSON.parse(b); } catch (e) { b = null; } }
  return b && typeof b === "object" ? b : null;
}

// report file name encodes the listing data so the admin list needs no extra reads:
// reports/<ISO time>__<testId>__<marks>-<max>__<mode>__<url-encoded name>__<attempt id>.html
const SEP = "__";
function reportPath(m) {
  const t = new Date(m.at || Date.now()).toISOString().replace(/[:.]/g, "-");
  const name = encodeURIComponent(String(m.name || "Student").slice(0, 60)).replace(/%20/g, "+");
  return `reports/${t}${SEP}${m.testId}${SEP}${m.marks}-${m.max}${SEP}${m.mode}${SEP}${name}${SEP}${m.aid}.html`;
}
function parseReportPath(p) {
  const base = p.replace(/^reports\//, "").replace(/\.html$/, "");
  const [t, testId, score, mode, name, aid] = base.split(SEP);
  if (!aid) return null;
  const [marks, max] = (score || "").split("-").map(Number);
  const iso = t.replace(/^(\d{4}-\d{2}-\d{2}T\d{2})-(\d{2})-(\d{2})-(\d{3})Z$/, "$1:$2:$3.$4Z");
  return { path: p, at: iso, testId, marks, max, mode, name: decodeURIComponent(name.replace(/\+/g, "%20")), aid };
}

module.exports = { cors, limited, safeEqual, parseBody, reportPath, parseReportPath };
