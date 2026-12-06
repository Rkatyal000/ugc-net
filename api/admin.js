// Teacher-only API. Every request must send the header  x-admin-key: <ADMIN_PASSWORD>.
//   GET  /api/admin?action=list                    → all submitted attempts (newest first)
//   GET  /api/admin?action=report&path=<pathname>  → the report HTML (add &download=1 to download)
//   POST /api/admin?action=delete  {path}          → delete one report
const { list, get, del } = require("@vercel/blob");
const { cors, limited, safeEqual, parseBody, parseReportPath } = require("./_shared");

module.exports = async (req, res) => {
  const ok = cors(req, res, "GET, POST, OPTIONS", "Content-Type, x-admin-key");
  if (req.method === "OPTIONS") return res.status(204).end();
  if (!ok) return res.status(403).json({ error: "Not allowed." });
  if (!process.env.ADMIN_PASSWORD) return res.status(503).json({ error: "Admin access is not configured." });
  if (limited(req, "admin-fail", 1000) ) return res.status(429).json({ error: "Too many requests." });
  if (!safeEqual(req.headers["x-admin-key"], process.env.ADMIN_PASSWORD)) {
    if (limited(req, "admin-bad", 10)) return res.status(429).json({ error: "Too many wrong passwords. Try again later." });
    return res.status(401).json({ error: "Wrong password." });
  }
  res.setHeader("Cache-Control", "no-store");
  const action = (req.query && req.query.action) || "list";

  try {
    if (action === "list") {
      const out = [];
      let cursor;
      do {
        const page = await list({ prefix: "reports/", cursor, limit: 1000 });
        page.blobs.forEach(b => { const p = parseReportPath(b.pathname); if (p) out.push({ ...p, size: b.size, uploadedAt: b.uploadedAt }); });
        cursor = page.hasMore ? page.cursor : undefined;
      } while (cursor);
      out.sort((a, b) => String(b.at).localeCompare(String(a.at)));
      return res.status(200).json({ attempts: out });
    }
    if (action === "report") {
      const path = String((req.query && req.query.path) || "");
      if (!/^reports\/[^/]+\.html$/.test(path)) return res.status(400).json({ error: "Bad path." });
      const r = await get(path, { access: "private", useCache: false });
      if (!r) return res.status(404).json({ error: "Not found." });
      const html = await new Response(r.stream).text();
      res.setHeader("Content-Type", "text/html; charset=utf-8");
      if (req.query.download) res.setHeader("Content-Disposition", `attachment; filename="${path.split("__").pop().replace(/[^\w.-]/g, "") || "report.html"}"`);
      return res.status(200).send(html);
    }
    if (action === "delete" && req.method === "POST") {
      const b = parseBody(req);
      const path = b && String(b.path || "");
      if (!path || !/^reports\/[^/]+\.html$/.test(path)) return res.status(400).json({ error: "Bad path." });
      await del(path);
      return res.status(200).json({ ok: true });
    }
    return res.status(400).json({ error: "Unknown action." });
  } catch (e) {
    console.error("admin error", e && e.message);
    return res.status(502).json({ error: "Storage error. Please try again." });
  }
};
