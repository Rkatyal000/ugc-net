/* NETPrep teacher dashboard: lists every submitted attempt stored by api/submit.js.
   The password is checked by api/admin.js; it is kept only in this browser tab (sessionStorage). */
(function () {
  "use strict";
  const API = (/github\.io$/.test(location.hostname) || location.protocol === "file:") ? "https://ugc-net-one.vercel.app/api/admin" : "/api/admin";
  const root = document.getElementById("root"), logoutBtn = document.getElementById("logout");
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const pct = (a, b) => (b ? Math.round((a / b) * 1000) / 10 : 0);
  const MODE = { full: "Full test", paper1: "Paper I", paper2: "Paper II" };
  const dayLabel = id => (id || "").replace(/^day(\d+)$/, "Day $1").replace(/^pyq-(\d{4})-(\d{2})-(\d{2})$/, (m, y, mo, d) => `PYQ ${+d} ${["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][+mo - 1]} ${y}`);
  let key = sessionStorage.getItem("netprep.admin") || "", rows = [], filt = { q: "", day: "all" };

  async function api(params, opts = {}) {
    const r = await fetch(`${API}?${new URLSearchParams(params)}`, { ...opts, headers: { "x-admin-key": key, ...(opts.headers || {}) } });
    if (r.status === 401) { key = ""; sessionStorage.removeItem("netprep.admin"); throw new Error("Wrong password."); }
    if (!r.ok) { const d = await r.json().catch(() => ({})); throw new Error(d.error || `Error ${r.status}`); }
    return r;
  }

  function loginView(msg) {
    logoutBtn.style.display = "none";
    root.innerHTML = `<div class="card login"><h2>Teacher dashboard</h2>
      <p class="muted small">Every student's submitted report is listed here. Enter the admin password.</p>
      <form id="lf"><label class="field" for="pw">Password</label><input id="pw" class="text" type="password" autocomplete="current-password" />
      <button class="btn primary lg block" type="submit">Open dashboard</button></form>
      ${msg ? `<p style="color:var(--bad);margin:.8em 0 0">${esc(msg)}</p>` : ""}</div>`;
    document.getElementById("lf").onsubmit = e => { e.preventDefault(); key = document.getElementById("pw").value; load(); };
    document.getElementById("pw").focus();
  }

  async function load() {
    root.innerHTML = `<div class="card empty">Loading submissions…</div>`;
    try {
      const d = await (await api({ action: "list" })).json();
      sessionStorage.setItem("netprep.admin", key);
      rows = d.attempts || [];
      logoutBtn.style.display = "";
      view();
    } catch (e) { loginView(e.message); }
  }

  function filtered() {
    const q = filt.q.trim().toLowerCase();
    return rows.filter(r => (filt.day === "all" || r.testId === filt.day) && (!q || r.name.toLowerCase().includes(q)));
  }

  function view() {
    const list = filtered(), days = [...new Set(rows.map(r => r.testId))].sort((a, b) => parseInt(a.slice(3)) - parseInt(b.slice(3)));
    const students = new Set(list.map(r => r.name.trim().toLowerCase())).size;
    const avg = list.length ? Math.round(list.reduce((a, r) => a + pct(r.marks, r.max), 0) / list.length * 10) / 10 : 0;
    const qual = list.filter(r => pct(r.marks, r.max) >= 40).length;
    root.innerHTML = `
      <div class="admin-top"><div><h1 style="margin:0">Submitted attempts</h1><p class="muted small" style="margin:.3em 0 0">Newest first. Each report is the same file the student can download.</p></div>
        <div class="actions-row"><button class="btn" id="refresh">↻ Refresh</button><button class="btn soft" id="csv">⬇ Export CSV</button></div></div>
      <div class="stats">
        <div class="stat"><b>${list.length}</b><span>Attempts</span></div>
        <div class="stat"><b>${students}</b><span>Students</span></div>
        <div class="stat"><b>${avg}%</b><span>Average score</span></div>
        <div class="stat"><b>${qual}</b><span>At or above 40%</span></div>
      </div>
      <div class="card">
        <div class="filters">
          <input class="text" id="q" placeholder="Search student name…" value="${esc(filt.q)}" />
          <select class="sel" id="day"><option value="all">All days</option>${days.map(d => `<option value="${d}" ${filt.day === d ? "selected" : ""}>${dayLabel(d)}</option>`).join("")}</select>
        </div>
        ${list.length ? `<div class="tbl-wrap"><table class="tbl"><thead><tr><th>Submitted</th><th>Student</th><th>Day</th><th>Test</th>
          <th class="num">Score</th><th class="num">%</th><th>Report</th></tr></thead><tbody>
          ${list.map((r, i) => `<tr><td>${new Date(r.at).toLocaleString([], { dateStyle: "medium", timeStyle: "short" })}</td><td><b>${esc(r.name)}</b></td>
            <td>${esc(dayLabel(r.testId))}</td><td>${esc(MODE[r.mode] || r.mode)}</td><td class="num">${r.marks}/${r.max}</td>
            <td class="num"><span class="pct-pill" style="color:${pct(r.marks, r.max) >= 40 ? "var(--ok)" : "var(--bad)"}">${pct(r.marks, r.max)}%</span></td>
            <td><div class="actions-row"><button class="btn soft sm" data-view="${i}">View</button><button class="btn sm" data-dl="${i}">⬇</button><button class="btn ghost sm" data-del="${i}" title="Delete">✕</button></div></td></tr>`).join("")}
          </tbody></table></div>` : `<div class="empty">${rows.length ? "No attempts match this filter." : "No submissions yet. They appear here as soon as a student submits a test."}</div>`}
      </div>`;
    document.getElementById("refresh").onclick = load;
    document.getElementById("csv").onclick = () => exportCsv(list);
    document.getElementById("q").oninput = e => { filt.q = e.target.value; const pos = e.target.selectionStart; view(); const n = document.getElementById("q"); n.focus(); n.setSelectionRange(pos, pos); };
    document.getElementById("day").onchange = e => { filt.day = e.target.value; view(); };
    root.querySelectorAll("[data-view]").forEach(b => b.onclick = () => openReport(list[+b.dataset.view], false));
    root.querySelectorAll("[data-dl]").forEach(b => b.onclick = () => openReport(list[+b.dataset.dl], true));
    root.querySelectorAll("[data-del]").forEach(b => b.onclick = () => removeReport(list[+b.dataset.del]));
  }

  async function openReport(r, download) {
    const w = download ? null : window.open("", "_blank");
    try {
      const html = await (await api({ action: "report", path: r.path })).text();
      const url = URL.createObjectURL(new Blob([html], { type: "text/html" }));
      if (download) {
        const a = document.createElement("a");
        a.href = url; a.download = `NETPrep-Report_${dayLabel(r.testId).replace(" ", "-")}_${r.name.replace(/[^A-Za-z0-9]+/g, "-")}_${r.at.slice(0, 10)}.html`;
        document.body.appendChild(a); a.click(); a.remove();
      } else if (w) w.location = url;
      setTimeout(() => URL.revokeObjectURL(url), 60000);
    } catch (e) { if (w) w.close(); alert(e.message); if (!key) loginView(e.message); }
  }

  async function removeReport(r) {
    if (!confirm(`Delete ${r.name}'s ${dayLabel(r.testId)} report (${r.marks}/${r.max})? This cannot be undone.`)) return;
    try { await api({ action: "delete" }, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ path: r.path }) }); rows = rows.filter(x => x.path !== r.path); view(); }
    catch (e) { alert(e.message); }
  }

  function exportCsv(list) {
    const q = v => `"${String(v).replace(/"/g, '""')}"`;
    const lines = [["Submitted", "Student", "Day", "Test", "Marks", "Max", "Percent"].join(",")]
      .concat(list.map(r => [new Date(r.at).toLocaleString(), r.name, dayLabel(r.testId), MODE[r.mode] || r.mode, r.marks, r.max, pct(r.marks, r.max)].map(q).join(",")));
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob(["﻿" + lines.join("\n")], { type: "text/csv" }));
    a.download = `NETPrep-attempts_${new Date().toISOString().slice(0, 10)}.csv`;
    document.body.appendChild(a); a.click(); a.remove();
  }

  logoutBtn.onclick = () => { key = ""; sessionStorage.removeItem("netprep.admin"); loginView(); };
  key ? load() : loginView();
})();
