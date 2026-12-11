// Receives a student's full report when they submit a test, stores it privately in Vercel Blob,
// and (if RESEND_API_KEY + REPORT_EMAIL_TO are set) emails it to the teacher.
const { put } = require("@vercel/blob");
const { cors, limited, parseBody, reportPath } = require("./_shared");

const MAX_HTML = 3 * 1024 * 1024;

async function emailReport(meta, html) {
  const key = process.env.RESEND_API_KEY, to = process.env.REPORT_EMAIL_TO;
  if (!key || !to) return "skipped";
  const from = process.env.REPORT_EMAIL_FROM || "NETPrep Reports <onboarding@resend.dev>";
  const pctv = meta.max ? Math.round((meta.marks / meta.max) * 1000) / 10 : 0;
  const subject = `NETPrep: ${meta.name} scored ${meta.marks}/${meta.max} (${pctv}%) · ${meta.testLabel || meta.testId}`;
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      from, to: to.split(",").map(s => s.trim()).filter(Boolean), subject,
      html: `<p><b>${escapeHtml(meta.name)}</b> submitted <b>${escapeHtml(meta.testLabel || meta.testId)}</b> (${escapeHtml(meta.modeLabel || meta.mode)}).</p>
             <p>Score: <b>${meta.marks}/${meta.max}</b> (${pctv}%).</p><p>The full report is attached. Open it in any browser.</p>`,
      attachments: [{ filename: meta.fileName || "NETPrep-Report.html", content: Buffer.from(html).toString("base64") }],
    }),
  });
  return r.ok ? "sent" : `failed ${r.status}`;
}
function escapeHtml(s) { return String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }

module.exports = async (req, res) => {
  const ok = cors(req, res);
  if (req.method === "OPTIONS") return res.status(204).end();
  if (req.method !== "POST") return res.status(405).json({ error: "Use POST." });
  if (!ok) return res.status(403).json({ error: "Not allowed." });
  if (limited(req, "submit", 30)) return res.status(429).json({ error: "Too many submissions." });

  const b = parseBody(req);
  const m = b && b.meta, html = b && b.html;
  if (!m || typeof html !== "string") return res.status(400).json({ error: "Missing report." });
  if (html.length > MAX_HTML || !/^<!doctype html>/i.test(html) || !/NETPrep/.test(html)) return res.status(400).json({ error: "Invalid report." });
  if (!/^(day\d{1,2}|pyq-\d{4}-\d{2}-\d{2})$/.test(m.testId || "") || !/^(full|paper1|paper2)$/.test(m.mode || "") || !/^a\d{10,16}$/.test(m.aid || "")
      || !Number.isInteger(m.marks) || !Number.isInteger(m.max) || m.marks < 0 || m.max <= 0 || m.marks > m.max || m.max > 300) {
    return res.status(400).json({ error: "Invalid details." });
  }
  const meta = { ...m, name: String(m.name || "Student").trim().slice(0, 60) || "Student" };

  try {
    const blob = await put(reportPath(meta), html, { access: "private", contentType: "text/html; charset=utf-8", addRandomSuffix: false, allowOverwrite: true });
    let email = "skipped";
    try { email = await emailReport(meta, html); } catch (e) { email = "failed"; console.error("email failed", e && e.message); }
    return res.status(200).json({ ok: true, stored: blob.pathname, email });
  } catch (e) {
    console.error("store failed", e && e.message);
    return res.status(502).json({ error: "Could not save the report right now." });
  }
};
