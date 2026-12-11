"""Embedded templates, CSS, JS, and logo - no external files needed."""

CSS = r"""/* === Outland DMS - stylesheet =========================== */
*{box-sizing:border-box;margin:0;padding:0}
:root{
  --bg:#0f1117; --surface:#181b23; --surface2:#1e2230; --surface3:#252a3a;
  --border:#2a2f42; --border2:#353b52;
  --accent:#1f7a4d; --accent2:#176039; --accent-light:#34d07f;
  --green:#16a34a; --green-bg:#052e16; --green-light:#4ade80;
  --red:#dc2626; --red-bg:#450a0a;
  --amber:#d97706; --amber-bg:#1c1003; --amber-light:#fbbf24;
  --text:#f1f5f9; --text2:#94a3b8; --text3:#64748b;
  --radius:6px; --radius-lg:10px;
}
html,body{height:100%;font-family:'Inter',system-ui,sans-serif;background:var(--bg);color:var(--text);font-size:14px;line-height:1.5}
a{color:inherit;text-decoration:none}

.shell{display:flex;height:100vh;overflow:hidden}
.sidebar{width:220px;flex-shrink:0;background:var(--surface);border-right:1px solid var(--border);display:flex;flex-direction:column;overflow-y:auto}
.logo-bar{padding:14px 16px;border-bottom:1px solid var(--border);display:flex;align-items:center;justify-content:center}
.logo-bar img{width:100%;max-width:150px;height:auto;display:block}
.nav-section{padding:8px 0}
.nav-label{font-size:10px;font-weight:600;letter-spacing:0.08em;color:var(--text3);padding:4px 16px 2px;text-transform:uppercase}
.nav-item{display:flex;align-items:center;gap:9px;padding:8px 16px;font-size:13px;color:var(--text2);cursor:pointer;border:none;background:none;width:100%;text-align:left;border-left:2px solid transparent;transition:all .12s}
.nav-item svg{width:15px;height:15px;flex-shrink:0;opacity:.7}
.nav-item:hover{color:var(--text);background:var(--surface2)}
.nav-item.active{color:var(--text);background:var(--surface3);border-left-color:var(--accent-light);font-weight:500}
.nav-item.active svg{opacity:1}
.sidebar-footer{margin-top:auto;padding:12px 16px;border-top:1px solid var(--border);display:flex;flex-direction:column;gap:8px}
.user-chip{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--text2)}
.user-avatar{width:26px;height:26px;border-radius:50%;background:var(--accent);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:12px;flex-shrink:0}
.data-btns{display:flex;gap:6px}
.data-btn{flex:1;padding:6px 8px;font-size:11px;font-weight:500;border-radius:var(--radius);border:1px solid var(--border2);background:var(--surface2);color:var(--text2);cursor:pointer;display:flex;align-items:center;justify-content:center;gap:4px;transition:all .12s;text-decoration:none}
.data-btn:hover{background:var(--surface3);color:var(--text);border-color:var(--accent)}
.data-btn.export{border-color:var(--accent-light);color:var(--accent-light)}
.data-btn.import{border-color:var(--green);color:var(--green-light)}

.main{flex:1;display:flex;flex-direction:column;overflow:hidden}
.topbar{padding:12px 20px;border-bottom:1px solid var(--border);display:flex;align-items:center;justify-content:space-between;background:var(--surface);flex-shrink:0}
.topbar-title{font-size:15px;font-weight:600;letter-spacing:-.2px}
.topbar-actions{display:flex;gap:8px;align-items:center}
.content{flex:1;overflow-y:auto;padding:20px}

.btn{display:inline-flex;align-items:center;gap:6px;padding:7px 14px;border-radius:var(--radius);border:1px solid var(--border2);background:var(--surface2);color:var(--text);font-size:12px;font-weight:500;cursor:pointer;font-family:inherit;transition:all .12s;white-space:nowrap}
.btn svg{width:13px;height:13px}
.btn:hover{background:var(--surface3)}
.btn.primary{background:var(--accent);border-color:var(--accent);color:#fff}
.btn.primary:hover{background:var(--accent2)}
.btn.success{background:var(--green-bg);border-color:var(--green);color:var(--green-light)}
.btn.danger{background:var(--red-bg);border-color:var(--red);color:#fca5a5}
.btn.danger:hover{background:#5a0a0a}
.btn.sm{padding:4px 10px;font-size:11px}
.btn.xs{padding:3px 7px;font-size:10px}

.grid-4{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:20px}
.grid-3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:20px}
.grid-2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media(max-width:900px){.grid-4{grid-template-columns:repeat(2,1fr)}.grid-2{grid-template-columns:1fr}}

.stat-card{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius-lg);padding:14px 16px}
.stat-label{font-size:11px;color:var(--text3);font-weight:500;letter-spacing:.04em;text-transform:uppercase;margin-bottom:6px}
.stat-value{font-size:26px;font-weight:600;letter-spacing:-.5px;font-family:'IBM Plex Mono',monospace}
.stat-value.green{color:var(--green-light)}
.stat-value.blue{color:var(--accent-light)}
.stat-value.amber{color:var(--amber-light)}
.stat-sub{font-size:11px;color:var(--text3);margin-top:3px}

.card{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius-lg);padding:16px;margin-bottom:16px}
.card-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px}
.card-title{font-size:12px;font-weight:600;color:var(--text2);text-transform:uppercase;letter-spacing:.06em}

.table-wrap{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius-lg);overflow:hidden;margin-bottom:16px}
table{width:100%;border-collapse:collapse}
th{padding:9px 12px;text-align:left;font-size:10px;font-weight:600;color:var(--text3);text-transform:uppercase;letter-spacing:.07em;border-bottom:1px solid var(--border);background:var(--surface2);white-space:nowrap}
td{padding:9px 12px;font-size:12px;border-bottom:1px solid var(--border);vertical-align:middle}
tr:last-child td{border-bottom:none}
tr:hover td{background:var(--surface2)}

.form-row{display:grid;gap:12px;margin-bottom:12px}
.form-row.cols-2{grid-template-columns:1fr 1fr}
.form-row.cols-3{grid-template-columns:1fr 1fr 1fr}
.form-row.cols-4{grid-template-columns:1fr 1fr 1fr 1fr}
.form-group{display:flex;flex-direction:column;gap:4px}
.form-group label{font-size:11px;font-weight:500;color:var(--text3);letter-spacing:.04em;text-transform:uppercase}
.form-group input,.form-group select,.form-group textarea{background:var(--surface2);border:1px solid var(--border2);border-radius:var(--radius);color:var(--text);font-size:13px;padding:7px 10px;font-family:inherit;width:100%}
.form-group textarea{resize:vertical;min-height:60px}
.form-group input:focus,.form-group select:focus,.form-group textarea:focus{outline:none;border-color:var(--accent-light)}
select option{background:var(--surface2)}

.overlay{display:none;position:fixed;inset:0;background:rgba(0,0,0,.65);z-index:200;align-items:center;justify-content:center;padding:20px}
.overlay.open{display:flex}
.modal{background:var(--surface);border:1px solid var(--border2);border-radius:var(--radius-lg);padding:20px;width:100%;max-width:600px;max-height:90vh;overflow-y:auto}
.modal-lg{max-width:820px}
.modal-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;padding-bottom:12px;border-bottom:1px solid var(--border)}
.modal-title{font-size:14px;font-weight:600}
.modal-footer{display:flex;justify-content:flex-end;gap:8px;margin-top:16px;padding-top:12px;border-top:1px solid var(--border)}
.close-x{background:none;border:none;color:var(--text3);cursor:pointer;font-size:18px;line-height:1}
.close-x:hover{color:var(--text)}

.badge{display:inline-flex;align-items:center;padding:2px 8px;border-radius:20px;font-size:10px;font-weight:600;letter-spacing:.04em;white-space:nowrap}
.badge-green{background:var(--green-bg);color:var(--green-light);border:1px solid #166534}
.badge-blue{background:#0c2a1a;color:#86efac;border:1px solid #15803d}
.badge-amber{background:var(--amber-bg);color:var(--amber-light);border:1px solid #78350f}
.badge-red{background:var(--red-bg);color:#fca5a5;border:1px solid #7f1d1d}
.badge-gray{background:var(--surface3);color:var(--text2);border:1px solid var(--border2)}

.mono{font-family:'IBM Plex Mono',monospace}
.green-text{color:var(--green-light)}
.red-text{color:#fca5a5}
.text2{color:var(--text2)}.text3{color:var(--text3)}
.section-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;flex-wrap:wrap;gap:8px}
.section-title{font-size:12px;font-weight:600;color:var(--text2);text-transform:uppercase;letter-spacing:.06em}
.empty-state{text-align:center;padding:36px;color:var(--text3);font-size:13px}
.divider{border:none;border-top:1px solid var(--border);margin:14px 0}

.rep-bar-wrap{margin-bottom:10px}
.rep-bar-top{display:flex;justify-content:space-between;font-size:12px;margin-bottom:4px}
.rep-bar-bg{height:6px;background:var(--surface3);border-radius:3px;overflow:hidden}
.rep-bar-fill{height:100%;border-radius:3px;transition:width .4s}

.activity-item{display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid var(--border);font-size:12px}
.activity-item:last-child{border-bottom:none}
.activity-dot{width:7px;height:7px;border-radius:50%;background:var(--accent-light);flex-shrink:0}

.search-bar{position:relative}
.search-bar input{padding-left:30px}
.search-bar svg{position:absolute;left:9px;top:50%;transform:translateY(-50%);width:13px;height:13px;color:var(--text3);pointer-events:none}
.filter-select{font-size:12px;padding:6px 10px;border-radius:var(--radius);border:1px solid var(--border2);background:var(--surface2);color:var(--text);height:34px}

.quote-result{background:var(--surface2);border:1px solid var(--border);border-radius:var(--radius-lg);padding:14px;margin-top:12px}
.quote-line{display:flex;justify-content:space-between;padding:4px 0;font-size:12px;border-bottom:1px solid var(--border)}
.quote-line:last-child{border-bottom:none;font-weight:600;font-size:14px;padding-top:8px}

.tabs{display:flex;gap:2px;background:var(--surface2);border-radius:var(--radius);padding:3px;margin-bottom:16px;width:fit-content}
.tab{padding:5px 14px;font-size:12px;font-weight:500;color:var(--text3);cursor:pointer;border-radius:4px;border:none;background:none;font-family:inherit}
.tab.active{background:var(--surface);color:var(--text)}

#toast{position:fixed;bottom:20px;right:20px;background:var(--surface3);border:1px solid var(--border2);color:var(--text);padding:10px 16px;border-radius:var(--radius-lg);font-size:12px;z-index:999;opacity:0;transition:opacity .2s;pointer-events:none}
#toast.show{opacity:1}

/* flash messages */
.flashes{position:fixed;top:16px;right:16px;z-index:500;display:flex;flex-direction:column;gap:8px}
.flash{padding:10px 16px;border-radius:var(--radius-lg);font-size:13px;border:1px solid;min-width:240px}
.flash.success{background:var(--green-bg);border-color:var(--green);color:var(--green-light)}
.flash.danger{background:var(--red-bg);border-color:var(--red);color:#fca5a5}
.flash.warning{background:var(--amber-bg);border-color:var(--amber);color:var(--amber-light)}
.flash.info{background:var(--surface3);border-color:var(--border2);color:var(--text2)}

/* login */
.login-wrap{display:flex;align-items:center;justify-content:center;min-height:100vh;padding:20px}
.login-card{background:var(--surface);border:1px solid var(--border);border-radius:var(--radius-lg);padding:32px;width:100%;max-width:380px}
.login-logo{text-align:center;margin-bottom:24px}
.login-logo img{max-width:180px;height:auto}
.login-card h1{font-size:18px;font-weight:600;text-align:center;margin-bottom:4px}
.login-card .sub{font-size:13px;color:var(--text3);text-align:center;margin-bottom:24px}
.login-card .form-group{margin-bottom:14px}
.login-card .btn{width:100%;justify-content:center;padding:10px}
.checkbox-row{display:flex;align-items:center;gap:8px;font-size:13px;color:var(--text2);margin-bottom:16px}
.checkbox-row input{width:auto}

/* ===================== THEMES ===================== */
/* Default (dark) values live in :root above. These override per theme. */
body[data-theme="light"]{
  --bg:#f4f5f7; --surface:#ffffff; --surface2:#f0f2f5; --surface3:#e4e7ec;
  --border:#dde1e7; --border2:#cbd2dc;
  --text:#1a1d23; --text2:#4b5563; --text3:#8a94a3;
}
body[data-theme="light"] .stat-value{color:#1a1d23}
body[data-theme="blue"]{
  --bg:#0a1628; --surface:#0f1f38; --surface2:#142844; --surface3:#1c3556;
  --border:#1e3a5f; --border2:#274b78;
  --accent:#2563eb; --accent2:#1d4ed8; --accent-light:#60a5fa;
  --text:#eaf2ff; --text2:#9fb3d1; --text3:#6b86ab;
}
body[data-theme="gray"]{
  --bg:#1a1a1d; --surface:#222226; --surface2:#2a2a2f; --surface3:#34343a;
  --border:#34343a; --border2:#43434b;
  --accent:#6b7280; --accent2:#4b5563; --accent-light:#9ca3af;
  --text:#f3f4f6; --text2:#a8aab0; --text3:#71757e;
}
body[data-theme="red"]{
  --bg:#1a0f0f; --surface:#241515; --surface2:#2e1a1a; --surface3:#3a2222;
  --border:#3a2222; --border2:#4d2c2c;
  --accent:#dc2626; --accent2:#b91c1c; --accent-light:#f87171;
  --text:#fdf0f0; --text2:#d4a8a8; --text3:#a07676;
}
"""

JS = r"""// === Outland DMS - shared client helpers ===============
const fmt = n => '$' + Math.round(n || 0).toLocaleString();
const fmtD = n => '$' + (n || 0).toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
const pct = (a, b) => b > 0 ? ((a / b) * 100).toFixed(1) + '%' : '0%';

const statusBadge = s => ({
  Delivered: 'badge-green', Confirmed: 'badge-blue', Pending: 'badge-amber',
  Cancelled: 'badge-red', Open: 'badge-amber', Converted: 'badge-green',
  Available: 'badge-green', Reserved: 'badge-amber', Sold: 'badge-gray',
  delivered: 'badge-green'
}[s] || 'badge-gray');

function toast(msg) {
  let t = document.getElementById('toast');
  if (!t) { t = document.createElement('div'); t.id = 'toast'; document.body.appendChild(t); }
  t.textContent = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 2600);
}

function openModal(id) { document.getElementById(id).classList.add('open'); }
function closeModal(id) { document.getElementById(id).classList.remove('open'); }

// API helpers
async function apiGet(path) {
  const r = await fetch('/api' + path);
  if (!r.ok) throw new Error('GET ' + path + ' failed');
  return r.json();
}
async function apiSend(path, method, body) {
  const r = await fetch('/api' + path, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body ? JSON.stringify(body) : undefined,
  });
  if (!r.ok) {
    const err = await r.json().catch(() => ({}));
    throw new Error(err.error || (method + ' ' + path + ' failed'));
  }
  return r.json();
}

// Close modals by clicking backdrop
document.addEventListener('click', e => {
  if (e.target.classList && e.target.classList.contains('overlay')) {
    e.target.classList.remove('open');
  }
});

// Auto-dismiss flash messages
setTimeout(() => {
  document.querySelectorAll('.flash').forEach(f => {
    f.style.transition = 'opacity .4s';
    f.style.opacity = '0';
    setTimeout(() => f.remove(), 400);
  });
}, 4000);

// Import handler (used on pages with #import-input)
function handleImport(input) {
  const file = input.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = async e => {
    try {
      const data = JSON.parse(e.target.result);
      await apiSend('/import', 'POST', data);
      toast('Data imported - reloading...');
      setTimeout(() => location.reload(), 800);
    } catch (err) {
      toast('Import failed: ' + err.message);
    }
  };
  reader.readAsText(file);
  input.value = '';
}
"""

LOGO_SVG = r"""<img src="data:image/png;base64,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" alt="Outland Trailers" style="max-width:150px;height:auto">"""

TEMPLATES = {
    'gen_commissions.html': r"""{% extends "base.html" %}
{% set active = 'gen_commissions' %}
{% block title %}Commission Statements - Outland DMS{% endblock %}
{% block page_title %}Commission Statements{% endblock %}

{% block content %}
<div class="grid-4" id="gc-stats"></div>

<div class="card">
  <div class="card-header">
    <span class="card-title">Your commissions <span class="text3" style="font-size:12px;font-weight:400">({{ rate }}% of each won sale)</span></span>
    <select id="gc-period" onchange="renderComm()" style="width:auto;padding:6px 10px">
      <option value="all">All time</option>
      <option value="this">This pay period</option>
      <option value="last">Last pay period</option>
      <option value="unpaid">Unpaid only</option>
    </select>
  </div>
  <div style="font-size:11px;color:var(--text3);margin-bottom:10px">Pay periods run every 2 weeks. Pending amounts are paid on the next cycle.</div>
  <div id="gc-table"><div class="empty-state">Loading...</div></div>
</div>
{% endblock %}

{% block scripts %}
<script>
let commData = null;

// pay period helpers: 2-week cycles anchored to a fixed Monday
const ANCHOR = new Date('2026-01-05T00:00:00'); // a Monday
function periodIndex(d) {
  const days = Math.floor((d - ANCHOR) / (1000 * 60 * 60 * 24));
  return Math.floor(days / 14);
}
function currentPeriod() { return periodIndex(new Date()); }

async function loadComm() {
  commData = await apiGet('/gen/commissions');
  document.getElementById('gc-stats').innerHTML = `
    <div class="stat-card"><div class="stat-value green">${fmt(commData.total)}</div><div class="stat-sub">total earned</div></div>
    <div class="stat-card"><div class="stat-value">${fmt(commData.paid)}</div><div class="stat-sub">paid out</div></div>
    <div class="stat-card"><div class="stat-value amber">${fmt(commData.pending)}</div><div class="stat-sub">pending</div></div>
    <div class="stat-card"><div class="stat-value">${commData.rows.length}</div><div class="stat-sub">won deals</div></div>`;
  renderComm();
}

function renderComm() {
  const filter = document.getElementById('gc-period').value;
  const cp = currentPeriod();
  let rows = commData.rows.slice();
  if (filter === 'this') rows = rows.filter(r => r.date && periodIndex(new Date(r.date)) === cp);
  else if (filter === 'last') rows = rows.filter(r => r.date && periodIndex(new Date(r.date)) === cp - 1);
  else if (filter === 'unpaid') rows = rows.filter(r => !r.paid);

  const el = document.getElementById('gc-table');
  if (!rows.length) { el.innerHTML = '<div class="empty-state">No commissions in this view.</div>'; return; }
  const sum = rows.reduce((a, r) => a + r.commission, 0);
  el.innerHTML = `
    <table>
      <thead><tr><th>Date</th><th>Customer</th><th>Sale subtotal</th><th>Rate</th><th>Commission</th><th>Status</th></tr></thead>
      <tbody>${rows.map(r => `
        <tr>
          <td class="text3">${r.date ? new Date(r.date).toLocaleDateString() : ''}</td>
          <td style="font-weight:500">${r.customer}</td>
          <td class="mono">${fmt(r.subtotal)}</td>
          <td class="mono text3">${r.rate}%</td>
          <td class="mono green-text" style="font-weight:600">${fmt(r.commission)}</td>
          <td>${r.paid ? '<span class="badge badge-green">Paid</span>' : '<span class="badge badge-amber">Pending</span>'}</td>
        </tr>`).join('')}</tbody>
      <tfoot><tr style="border-top:2px solid var(--border)"><td colspan="4" style="font-weight:600;text-align:right">Total shown</td><td class="mono" style="font-weight:700">${fmt(sum)}</td><td></td></tr></tfoot>
    </table>`;
}
loadComm();
</script>
{% endblock %}
""",
    'gen_leads.html': r"""{% extends "base.html" %}
{% set active = 'gen_leads' %}
{% block title %}My Leads - Outland DMS{% endblock %}
{% block page_title %}View Submitted Leads{% endblock %}

{% block content %}
<div class="grid-4" id="gl-stats"></div>

<div class="card">
  <div class="card-header">
    <span class="card-title">Your submitted leads</span>
    <select id="gl-filter" onchange="renderLeads()" style="width:auto;padding:6px 10px">
      <option value="all">All statuses</option>
      <option value="New">New</option>
      <option value="Contacted">Contacted</option>
      <option value="Hot">Hot</option>
      <option value="Won">Won</option>
      <option value="Lost">Lost</option>
    </select>
  </div>
  <div id="gl-table"><div class="empty-state">Loading...</div></div>
</div>
{% endblock %}

{% block scripts %}
<script>
let allLeads = [];

function statusBadge(s) {
  const map = { New:'badge-blue', Contacted:'badge-gray', Hot:'badge-red',
    'Follow Up':'badge-amber', Won:'badge-green', Lost:'badge-gray' };
  return `<span class="badge ${map[s] || 'badge-gray'}">${s}</span>`;
}

async function loadLeads() {
  allLeads = await apiGet('/gen/leads');
  const won = allLeads.filter(l => l.status === 'Won').length;
  const paid = allLeads.filter(l => l.gen_paid).length;
  document.getElementById('gl-stats').innerHTML = `
    <div class="stat-card"><div class="stat-value">${allLeads.length}</div><div class="stat-sub">total submitted</div></div>
    <div class="stat-card"><div class="stat-value green">${won}</div><div class="stat-sub">won</div></div>
    <div class="stat-card"><div class="stat-value">${allLeads.length - won}</div><div class="stat-sub">in progress</div></div>
    <div class="stat-card"><div class="stat-value">${paid}</div><div class="stat-sub">paid out</div></div>`;
  renderLeads();
}

function renderLeads() {
  const f = document.getElementById('gl-filter').value;
  const rows = f === 'all' ? allLeads : allLeads.filter(l => l.status === f);
  const el = document.getElementById('gl-table');
  if (!rows.length) { el.innerHTML = '<div class="empty-state">No leads to show.</div>'; return; }
  el.innerHTML = `
    <table>
      <thead><tr><th>Customer</th><th>Phone</th><th>Submitted</th><th>Status</th><th>Payout</th></tr></thead>
      <tbody>${rows.map(l => `
        <tr>
          <td style="font-weight:500">${l.name}</td>
          <td class="mono">${l.phone}</td>
          <td class="text3">${l.created_at ? new Date(l.created_at).toLocaleDateString() : ''}</td>
          <td>${statusBadge(l.status)}</td>
          <td>${l.status === 'Won'
              ? (l.gen_paid ? '<span class="badge badge-green">Paid</span>' : '<span class="badge badge-amber">Pending</span>')
              : '<span class="text3">-</span>'}</td>
        </tr>`).join('')}</tbody>
    </table>`;
}
loadLeads();
</script>
{% endblock %}
""",
    'signatures.html': r"""{% extends "base.html" %}
{% set active = 'signatures' %}
{% block title %}Signatures - Outland DMS{% endblock %}
{% block page_title %}E-Signatures{% endblock %}
{% block actions %}
{% if current_user.is_admin %}
<button class="btn primary" onclick="openModal('modal-esign')">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>Send for signature
</button>
{% endif %}
{% endblock %}

{% block content %}
<div style="font-size:13px;color:var(--text2);margin-bottom:14px">
  Upload a PDF, get a private signing link, and send it to your customer. They
  sign in their browser and submit - the signed copy appears here to download,
  and you get a bell notification up top.
</div>

<div class="card">
  <div class="card-header"><span class="card-title">Signature requests</span></div>
  <div id="esign-table"><div class="empty-state">Loading...</div></div>
</div>

<!-- create modal -->
<div class="overlay" id="modal-esign">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title">Send a document for signature</div>
      <button class="close-x" onclick="closeModal('modal-esign')">x</button>
    </div>
    <div class="form-group"><label>Customer name</label><input id="es-name" placeholder="John Smith"></div>
    <div class="form-group"><label>Customer email <span class="text3" style="font-size:10px">(for your reference)</span></label><input id="es-email" placeholder="john@example.com"></div>
    <div class="form-group"><label>Document name</label><input id="es-docname" placeholder="RTO Agreement"></div>
    <div class="form-group">
      <label>PDF file</label>
      <input type="file" id="es-file" accept="application/pdf">
    </div>
    <div class="modal-footer">
      <button class="btn" onclick="closeModal('modal-esign')">Cancel</button>
      <button class="btn primary" onclick="createEsign()">Create signing link</button>
    </div>
  </div>
</div>

<!-- link modal (shown after create) -->
<div class="overlay" id="modal-esign-link">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title">Signing link ready</div>
      <button class="close-x" onclick="closeModal('modal-esign-link')">x</button>
    </div>
    <div style="font-size:13px;color:var(--text2);margin-bottom:10px">
      Copy this link and email it to your customer. When they sign, you'll see it here.
    </div>
    <div class="form-group">
      <input id="es-link" readonly style="font-family:monospace;font-size:12px">
    </div>
    <div class="modal-footer">
      <button class="btn primary" onclick="copyEsignLink()">Copy link</button>
    </div>
  </div>
</div>
{% endblock %}

{% block scripts %}
<script>
function esBadge(s) {
  const m = { Sent:'badge-gray', Viewed:'badge-amber', Signed:'badge-green' };
  return `<span class="badge ${m[s] || 'badge-gray'}">${s}</span>`;
}

async function loadEsign() {
  const rows = await apiGet('/esign');
  const el = document.getElementById('esign-table');
  if (!rows.length) {
    el.innerHTML = '<div class="empty-state">No signature requests yet. Click "Send for signature" to create one.</div>';
    return;
  }
  el.innerHTML = `
    <table>
      <thead><tr><th>Document</th><th>Customer</th><th>Sent</th><th>Status</th><th></th></tr></thead>
      <tbody>${rows.map(r => `
        <tr>
          <td style="font-weight:500">${r.doc_name}</td>
          <td>${r.signer_name || '-'}${r.signer_email ? '<div class="text3" style="font-size:11px">'+r.signer_email+'</div>' : ''}</td>
          <td class="text3">${r.created_at ? new Date(r.created_at).toLocaleDateString() : ''}</td>
          <td>${esBadge(r.status)}</td>
          <td style="display:flex;gap:4px;flex-wrap:wrap">
            <button class="btn xs" onclick="copyLink('${r.token}')">Copy link</button>
            ${r.has_signed ? `<a class="btn xs primary" href="/api/esign/${r.id}/download">Download signed</a>` : ''}
            <button class="btn xs danger" onclick="delEsign(${r.id})">Del</button>
          </td>
        </tr>`).join('')}</tbody>
    </table>`;
}

async function createEsign() {
  const file = document.getElementById('es-file').files[0];
  if (!file) { toast('Choose a PDF first'); return; }
  const fd = new FormData();
  fd.append('file', file);
  fd.append('signer_name', document.getElementById('es-name').value);
  fd.append('signer_email', document.getElementById('es-email').value);
  fd.append('doc_name', document.getElementById('es-docname').value);
  try {
    const res = await fetch('/api/esign/create', { method: 'POST', body: fd });
    const data = await res.json();
    if (!res.ok) { toast(data.error || 'Could not create'); return; }
    closeModal('modal-esign');
    ['es-name','es-email','es-docname'].forEach(id => document.getElementById(id).value = '');
    document.getElementById('es-file').value = '';
    const link = window.location.origin + data.sign_path;
    document.getElementById('es-link').value = link;
    openModal('modal-esign-link');
    loadEsign();
  } catch (e) { toast('Could not create signing link'); }
}

function copyLink(token) {
  const link = window.location.origin + '/sign/' + token;
  navigator.clipboard.writeText(link).then(() => toast('Link copied'),
    () => { document.getElementById('es-link').value = link; openModal('modal-esign-link'); });
}
function copyEsignLink() {
  const inp = document.getElementById('es-link');
  inp.select();
  navigator.clipboard.writeText(inp.value).then(() => toast('Copied!'), () => {});
}

async function delEsign(id) {
  if (!confirm('Delete this signature request?')) return;
  await apiSend('/esign/' + id, 'DELETE');
  toast('Deleted');
  loadEsign();
}
loadEsign();
</script>
{% endblock %}
""",
    'gen_submit.html': r"""{% extends "base.html" %}
{% set active = 'gen_submit' %}
{% block title %}Submit New Lead - Outland DMS{% endblock %}
{% block page_title %}Submit New Lead{% endblock %}

{% block content %}
<div class="card" style="max-width:560px">
  <div class="card-header">
    <span class="card-title">New lead</span>
    {% if my_dealership %}<span class="text3" style="font-size:12px">for {{ my_dealership.name }}</span>{% endif %}
  </div>
  {% if not my_dealership %}
  <div style="background:var(--surface2);border-left:3px solid #fbbf24;border-radius:6px;padding:10px 12px;font-size:12px;margin-bottom:14px">
    You haven't selected a dealership yet. Go to <strong>Settings</strong> and choose the dealership you work for before submitting leads.
  </div>
  {% endif %}
  <div class="form-group"><label>Customer name <span style="color:#f87171">*</span></label><input id="g-name" placeholder="John Smith"></div>
  <div class="form-group"><label>Customer phone <span style="color:#f87171">*</span></label><input id="g-phone" placeholder="(803) 555-1234"></div>
  <div class="form-group"><label>Customer address <span class="text3" style="font-size:10px">(optional)</span></label><input id="g-address" placeholder="123 Main St, Sumter SC"></div>
  <div class="form-group"><label>Additional notes <span class="text3" style="font-size:10px">(optional)</span></label><textarea id="g-notes" rows="3" placeholder="Interested in a 10x16 barn, wants delivery in 2 weeks..."></textarea></div>
  <button class="btn primary" onclick="submitLead()">Submit lead</button>
</div>

<div class="card" style="max-width:560px" id="recent-card" style="display:none">
  <div class="card-header"><span class="card-title">Just submitted</span></div>
  <div id="recent"></div>
</div>
{% endblock %}

{% block scripts %}
<script>
async function submitLead() {
  const name = document.getElementById('g-name').value.trim();
  const phone = document.getElementById('g-phone').value.trim();
  if (!name || !phone) { toast('Name and phone are required'); return; }
  try {
    const res = await fetch('/api/gen/leads', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        name, phone,
        address: document.getElementById('g-address').value.trim(),
        notes: document.getElementById('g-notes').value.trim(),
      })
    });
    const data = await res.json();
    if (!res.ok) { toast(data.error || 'Could not submit'); return; }
    toast('Lead submitted!');
    ['g-name','g-phone','g-address','g-notes'].forEach(id => document.getElementById(id).value = '');
    const card = document.getElementById('recent-card');
    card.style.display = 'block';
    document.getElementById('recent').innerHTML =
      `<div class="activity-item"><div style="flex:1"><strong>${data.lead.name}</strong> - ${data.lead.phone}<div class="text3" style="font-size:12px">Submitted just now - status: New</div></div></div>`
      + document.getElementById('recent').innerHTML;
  } catch (e) { toast('Could not submit lead'); }
}
</script>
{% endblock %}
""",
    'quote_print.html': r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Quote #Q{{ quote.id }}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Inter',sans-serif;background:#f3f4f6;color:#111;padding:24px}
.toolbar{max-width:760px;margin:0 auto 14px;display:flex;justify-content:flex-end;gap:8px}
.btn{padding:8px 16px;border-radius:6px;border:1px solid #d1d5db;background:#fff;font-size:13px;cursor:pointer;font-family:inherit;color:#111;text-decoration:none}
.btn.primary{background:#1f7a4d;color:#fff;border-color:#1f7a4d}
.doc{background:#fff;max-width:760px;margin:0 auto;padding:34px 40px;border-radius:10px;box-shadow:0 1px 4px rgba(0,0,0,.1)}
.head{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:20px;padding-bottom:16px;border-bottom:2px solid #e5e7eb}
.logo img,.logo svg{max-width:150px;height:auto}
.title{font-size:24px;font-weight:700;color:#1f7a4d;text-align:right}
.meta{font-size:11px;color:#6b7280;text-align:right;margin-top:3px}
.cols{display:flex;justify-content:space-between;gap:24px;margin-bottom:18px}
.col{flex:1}
.col h3{font-size:10px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#6b7280;margin-bottom:6px;border-bottom:1px solid #e5e7eb;padding-bottom:4px}
.col .line{font-size:12px;color:#222;margin-bottom:2px}
.col .name{font-weight:600;font-size:13px;margin-bottom:3px}
.spec-table{width:100%;border-collapse:collapse;margin-bottom:16px;font-size:12px}
.spec-table td{padding:6px 10px;border-bottom:1px solid #f6f6f6}
.spec-table td:first-child{color:#6b7280;width:130px;font-size:11px;text-transform:uppercase;letter-spacing:.04em}
.totals{margin-left:auto;width:300px;margin-bottom:20px}
.totals .row{display:flex;justify-content:space-between;padding:6px 10px;font-size:13px}
.totals .grand{background:#ecfdf5;font-weight:700;color:#1f7a4d;font-size:16px;border-top:2px solid #a7f3d0;border-radius:0 0 6px 6px}
.sig{display:flex;justify-content:space-between;gap:40px;margin-top:30px;padding-top:8px}
.sig .field{flex:1}
.sig .sigline{border-bottom:1.5px solid #333;height:34px}
.sig .siglabel{font-size:10px;color:#6b7280;text-transform:uppercase;letter-spacing:.06em;margin-top:5px}
.note{font-size:11px;color:#6b7280;margin-top:14px;font-style:italic}
.footer{margin-top:24px;padding-top:12px;border-top:1px solid #e5e7eb;font-size:10px;color:#9ca3af;text-align:center}
.mono{font-family:'IBM Plex Mono',monospace}
@media print{
  @page{size:letter;margin:0.4in}
  body{background:#fff;padding:0}
  .toolbar{display:none}
  .doc{box-shadow:none;max-width:100%;border-radius:0;padding:0}
}
</style>
</head>
<body>
<div class="toolbar">
  <a class="btn" href="{{ url_for('main.quotes') }}">&larr; Back</a>
  <button class="btn primary" onclick="window.print()">Print / Save PDF</button>
</div>
<div class="doc">
  <div class="head">
    <div class="logo">{% if CUSTOM_LOGO %}<img src="{{ CUSTOM_LOGO }}" alt="{{ settings.name }}">{% else %}{{ LOGO_SVG|safe }}{% endif %}</div>
    <div>
      <div class="title">QUOTE</div>
      <div class="meta">#Q{{ quote.id }}</div>
      <div class="meta">Date: {{ quote.quote_date }}</div>
    </div>
  </div>
  <div class="cols">
    <div class="col">
      <h3>From</h3>
      <div class="name">{{ settings.name }}</div>
      {% if settings.address %}<div class="line">{{ settings.address }}</div>{% endif %}
      {% if settings.phone %}<div class="line">{{ settings.phone }}</div>{% endif %}
      {% if settings.email %}<div class="line">{{ settings.email }}</div>{% endif %}
    </div>
    <div class="col">
      <h3>Prepared for</h3>
      <div class="name">{{ quote.customer }}</div>
    </div>
  </div>
  <table class="spec-table">
    <tr><td>Structure</td><td><strong>{{ quote.type }}</strong></td></tr>
    <tr><td>Size</td><td>{{ quote.size }}</td></tr>
    {% if quote.notes %}<tr><td>Notes</td><td>{{ quote.notes }}</td></tr>{% endif %}
  </table>
  <div class="totals">
    <div class="row"><span>Quoted price</span><span class="mono">${{ '{:,.2f}'.format(quote.price) }}</span></div>
    <div class="row grand"><span>Total</span><span class="mono">${{ '{:,.2f}'.format(quote.price) }}</span></div>
  </div>
  <div class="note">This quote is an estimate and is valid for 30 days from the date above. Prices subject to change.</div>
  <div class="sig">
    <div class="field"><div class="sigline"></div><div class="siglabel">Customer signature</div></div>
    <div class="field" style="max-width:180px"><div class="sigline"></div><div class="siglabel">Date</div></div>
  </div>
  <div class="footer">{{ settings.name }}{% if settings.phone %} &middot; {{ settings.phone }}{% endif %}</div>
</div>
</body>
</html>
""",
    'pdf_editor.html': r"""{% extends "base.html" %}
{% set active = 'pdfeditor' %}
{% block title %}PDF Editor - Outland DMS{% endblock %}
{% block page_title %}PDF Editor{% endblock %}

{% block content %}
<div class="card" id="pe-upload-card">
  <div class="card-header"><span class="card-title">Upload a PDF to edit</span></div>
  <div style="font-size:12px;color:var(--text2);margin-bottom:12px">
    Everything happens in your browser - the file is never uploaded to a server.
    Add typed text, draw or sign by hand, white-out anything, then download the
    edited PDF.
  </div>
  <div id="pe-dropzone" style="border:2px dashed var(--border2);border-radius:10px;padding:40px;text-align:center;cursor:pointer">
    <svg viewBox="0 0 24 24" fill="none" stroke="var(--text3)" stroke-width="2" style="width:34px;height:34px;margin-bottom:8px"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
    <div style="font-weight:500">Click to choose a PDF, or drop one here</div>
    <div class="text3" style="font-size:12px;margin-top:4px">Works best on standard (non-scanned) PDFs</div>
  </div>
  <input type="file" id="pe-file" accept="application/pdf" style="display:none">
</div>

<div id="pe-editor" style="display:none">
  <div class="card" style="position:sticky;top:0;z-index:20">
    <div style="display:flex;flex-wrap:wrap;gap:6px;align-items:center">
      <button class="btn xs pe-tool" data-tool="select" onclick="setTool('select')">Move</button>
      <button class="btn xs pe-tool" data-tool="text" onclick="setTool('text')">Type</button>
      <button class="btn xs pe-tool" data-tool="draw" onclick="setTool('draw')">Draw</button>
      <button class="btn xs pe-tool" data-tool="sign" onclick="openSignPad()">Sign</button>
      <button class="btn xs pe-tool" data-tool="whiteout" onclick="setTool('whiteout')">White-out</button>
      <button class="btn xs pe-tool" data-tool="erase" onclick="setTool('erase')">Erase</button>
      <span style="width:1px;height:20px;background:var(--border);margin:0 4px"></span>
      <label style="display:flex;align-items:center;gap:4px;font-size:11px;color:var(--text3);text-transform:none;letter-spacing:0">
        Color <input type="color" id="pe-color" value="#111111" style="width:30px;height:26px;padding:0;border:none;background:none;cursor:pointer">
      </label>
      <label style="display:flex;align-items:center;gap:4px;font-size:11px;color:var(--text3);text-transform:none;letter-spacing:0">
        Size <input type="range" id="pe-size" min="1" max="48" value="16" style="width:90px">
        <span id="pe-size-val" class="mono text2">16</span>
      </label>
      <span style="width:1px;height:20px;background:var(--border);margin:0 4px"></span>
      <button class="btn xs" onclick="undoLast()">Undo</button>
      <button class="btn xs" onclick="clearPage()">Clear page</button>
      <span style="width:1px;height:20px;background:var(--border);margin:0 4px"></span>
      <button class="btn xs" onclick="prevPage()">Prev</button>
      <span class="mono text2" id="pe-page-ind" style="font-size:12px">1 / 1</span>
      <button class="btn xs" onclick="nextPage()">Next</button>
      <span style="margin-left:auto"></span>
      <button class="btn xs" onclick="resetEditor()">New file</button>
      <button class="btn primary xs" onclick="downloadPdf()">Download edited PDF</button>
    </div>
    <div class="text3" style="font-size:11px;margin-top:6px" id="pe-hint">Type tool: click where you want text. Draw/White-out: click and drag.</div>
  </div>

  <div class="card" style="overflow:auto;max-height:75vh;background:var(--surface2)">
    <div id="pe-stage" style="position:relative;margin:0 auto;width:max-content">
      <canvas id="pe-page" style="display:block;box-shadow:0 2px 12px rgba(0,0,0,.3)"></canvas>
      <canvas id="pe-overlay" style="position:absolute;top:0;left:0;cursor:crosshair"></canvas>
    </div>
  </div>
</div>

<!-- signature pad modal -->
<div class="overlay" id="modal-signpad">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title">Draw your signature</div>
      <button class="close-x" onclick="closeModal('modal-signpad')">x</button>
    </div>
    <div style="font-size:12px;color:var(--text2);margin-bottom:8px">Sign in the box, then place it on the page by clicking.</div>
    <canvas id="pe-sigpad" width="440" height="160" style="background:#fff;border:1px solid var(--border2);border-radius:8px;width:100%;touch-action:none;cursor:crosshair"></canvas>
    <div class="modal-footer">
      <button class="btn" onclick="clearSigPad()">Clear</button>
      <button class="btn primary" onclick="useSignature()">Use signature</button>
    </div>
  </div>
</div>
{% endblock %}

{% block scripts %}
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js"></script>
<script>
pdfjsLib.GlobalWorkerOptions.workerSrc = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';

let originalBytes = null;     // Uint8Array of the uploaded PDF (kept intact for pdf-lib)
let pdfDoc = null;            // pdf.js document
let pageNum = 1;
let pageCount = 1;
let renderScale = 1.5;
let pageHeightPt = 0;         // current page height in PDF points
let pageWidthPt = 0;
let currentTool = 'text';
let annotations = {};         // { pageIndex: [ {..} ] }
let pendingSignature = null;  // dataURL awaiting placement

const pageCanvas = document.getElementById('pe-page');
const overlay = document.getElementById('pe-overlay');
const octx = overlay.getContext('2d');

// ---------- file loading ----------
document.getElementById('pe-dropzone').onclick = () => document.getElementById('pe-file').click();
document.getElementById('pe-file').onchange = e => { if (e.target.files[0]) loadFile(e.target.files[0]); };
const dz = document.getElementById('pe-dropzone');
dz.ondragover = e => { e.preventDefault(); dz.style.borderColor = 'var(--accent-light)'; };
dz.ondragleave = () => { dz.style.borderColor = 'var(--border2)'; };
dz.ondrop = e => {
  e.preventDefault(); dz.style.borderColor = 'var(--border2)';
  const f = e.dataTransfer.files[0];
  if (f && f.type === 'application/pdf') loadFile(f);
};

async function loadFile(file) {
  const buf = await file.arrayBuffer();
  originalBytes = new Uint8Array(buf);
  // pass a COPY to pdf.js so it doesn't detach our bytes
  pdfDoc = await pdfjsLib.getDocument({ data: originalBytes.slice(0) }).promise;
  pageCount = pdfDoc.numPages;
  pageNum = 1;
  annotations = {};
  document.getElementById('pe-upload-card').style.display = 'none';
  document.getElementById('pe-editor').style.display = 'block';
  setTool('text');
  await renderPage();
}

async function renderPage() {
  const page = await pdfDoc.getPage(pageNum);
  const vp1 = page.getViewport({ scale: 1 });
  pageWidthPt = vp1.width; pageHeightPt = vp1.height;
  // scale to fit ~850px wide
  renderScale = Math.min(2, Math.max(0.6, 850 / vp1.width));
  const vp = page.getViewport({ scale: renderScale });
  pageCanvas.width = vp.width; pageCanvas.height = vp.height;
  overlay.width = vp.width; overlay.height = vp.height;
  const ctx = pageCanvas.getContext('2d');
  await page.render({ canvasContext: ctx, viewport: vp }).promise;
  document.getElementById('pe-page-ind').textContent = pageNum + ' / ' + pageCount;
  redrawOverlay();
}

function prevPage() { if (pageNum > 1) { pageNum--; renderPage(); } }
function nextPage() { if (pageNum < pageCount) { pageNum++; renderPage(); } }

// ---------- tools ----------
function setTool(t) {
  currentTool = t;
  document.querySelectorAll('.pe-tool').forEach(b => b.classList.toggle('primary', b.dataset.tool === t));
  const hints = {
    select: 'Move tool: (drawing stays put) switch to a tool to add marks.',
    text: 'Type tool: click where you want text, then type.',
    draw: 'Draw tool: click and drag to draw freehand.',
    whiteout: 'White-out: click and drag a box to cover something.',
    erase: 'Erase: click a mark you added to remove it.',
    sign: 'Click on the page to place your signature.'
  };
  document.getElementById('pe-hint').textContent = hints[t] || '';
  overlay.style.cursor = (t === 'text') ? 'text' : (t === 'erase' ? 'pointer' : 'crosshair');
}

document.getElementById('pe-size').oninput = e => {
  document.getElementById('pe-size-val').textContent = e.target.value;
};

function pageAnns() { return annotations[pageNum] || (annotations[pageNum] = []); }
function color() { return document.getElementById('pe-color').value; }
function sizeVal() { return parseInt(document.getElementById('pe-size').value, 10); }

// pointer position in canvas pixels
function posOf(e) {
  const r = overlay.getBoundingClientRect();
  return {
    x: (e.clientX - r.left) * (overlay.width / r.width),
    y: (e.clientY - r.top) * (overlay.height / r.height)
  };
}

// ---------- drawing interactions ----------
let drawing = false, startPt = null, curPath = null;

overlay.addEventListener('pointerdown', e => {
  const p = posOf(e);
  if (currentTool === 'text') {
    placeTextInput(p.x, p.y);
  } else if (currentTool === 'draw') {
    drawing = true; curPath = { type: 'draw', color: color(), width: Math.max(1, sizeVal() / 6), points: [p] };
    pageAnns().push(curPath);
  } else if (currentTool === 'whiteout') {
    drawing = true; startPt = p;
  } else if (currentTool === 'sign' && pendingSignature) {
    placeSignature(p.x, p.y);
  } else if (currentTool === 'erase') {
    eraseAt(p.x, p.y);
  }
});

overlay.addEventListener('pointermove', e => {
  if (!drawing) return;
  const p = posOf(e);
  if (currentTool === 'draw' && curPath) { curPath.points.push(p); redrawOverlay(); }
  else if (currentTool === 'whiteout' && startPt) {
    redrawOverlay();
    octx.fillStyle = 'rgba(255,255,255,0.85)';
    octx.strokeStyle = '#4ade80';
    octx.fillRect(startPt.x, startPt.y, p.x - startPt.x, p.y - startPt.y);
    octx.strokeRect(startPt.x, startPt.y, p.x - startPt.x, p.y - startPt.y);
  }
});

overlay.addEventListener('pointerup', e => {
  if (!drawing) return;
  const p = posOf(e);
  if (currentTool === 'whiteout' && startPt) {
    const x = Math.min(startPt.x, p.x), y = Math.min(startPt.y, p.y);
    const w = Math.abs(p.x - startPt.x), h = Math.abs(p.y - startPt.y);
    if (w > 3 && h > 3) pageAnns().push({ type: 'whiteout', x, y, w, h });
  }
  drawing = false; startPt = null; curPath = null;
  redrawOverlay();
});

// typed text via a floating input
function placeTextInput(x, y) {
  const inp = document.createElement('input');
  const stage = document.getElementById('pe-stage');
  const fs = sizeVal();
  inp.type = 'text';
  inp.style.cssText = `position:absolute;left:${x}px;top:${y}px;font-size:${fs}px;color:${color()};` +
    `background:rgba(255,255,255,.6);border:1px dashed #4ade80;outline:none;padding:0 2px;z-index:30;min-width:40px`;
  stage.appendChild(inp);
  setTimeout(() => inp.focus(), 10);
  const commit = () => {
    const val = inp.value.trim();
    if (val) pageAnns().push({ type: 'text', x, y, text: val, size: fs, color: color() });
    if (inp.parentNode) inp.parentNode.removeChild(inp);
    redrawOverlay();
  };
  inp.addEventListener('blur', commit);
  inp.addEventListener('keydown', ev => { if (ev.key === 'Enter') { ev.preventDefault(); inp.blur(); } });
}

function placeSignature(x, y) {
  const img = new Image();
  img.onload = () => {
    const w = 160, h = w * (img.height / img.width);
    pageAnns().push({ type: 'image', x, y, w, h, dataUrl: pendingSignature });
    redrawOverlay();
  };
  img.src = pendingSignature;
}

function eraseAt(x, y) {
  const a = pageAnns();
  for (let i = a.length - 1; i >= 0; i--) {
    const it = a[i];
    let hit = false;
    if (it.type === 'whiteout' || it.type === 'image') {
      hit = x >= it.x && x <= it.x + it.w && y >= it.y && y <= it.y + it.h;
    } else if (it.type === 'text') {
      const w = it.text.length * it.size * 0.55, h = it.size * 1.2;
      hit = x >= it.x && x <= it.x + w && y >= it.y && y <= it.y + h;
    } else if (it.type === 'draw') {
      hit = it.points.some(pt => Math.abs(pt.x - x) < 8 && Math.abs(pt.y - y) < 8);
    }
    if (hit) { a.splice(i, 1); redrawOverlay(); return; }
  }
}

function undoLast() { const a = pageAnns(); a.pop(); redrawOverlay(); }
function clearPage() { annotations[pageNum] = []; redrawOverlay(); }

// draw all annotations for the current page onto the overlay
function redrawOverlay() {
  octx.clearRect(0, 0, overlay.width, overlay.height);
  for (const it of pageAnns()) {
    if (it.type === 'whiteout') {
      octx.fillStyle = '#ffffff';
      octx.fillRect(it.x, it.y, it.w, it.h);
    } else if (it.type === 'draw') {
      octx.strokeStyle = it.color; octx.lineWidth = it.width;
      octx.lineJoin = 'round'; octx.lineCap = 'round';
      octx.beginPath();
      it.points.forEach((pt, i) => i ? octx.lineTo(pt.x, pt.y) : octx.moveTo(pt.x, pt.y));
      octx.stroke();
    } else if (it.type === 'text') {
      octx.fillStyle = it.color;
      octx.font = it.size + 'px Helvetica, Arial, sans-serif';
      octx.textBaseline = 'top';
      octx.fillText(it.text, it.x, it.y);
    } else if (it.type === 'image') {
      const im = new Image();
      im.onload = () => octx.drawImage(im, it.x, it.y, it.w, it.h);
      im.src = it.dataUrl;
    }
  }
}

// ---------- signature pad ----------
let sigDrawing = false, sigHasInk = false;
const sigpad = document.getElementById('pe-sigpad');
const sctx = sigpad.getContext('2d');
sctx.lineWidth = 2.5; sctx.lineCap = 'round'; sctx.strokeStyle = '#111';

function sigPos(e) {
  const r = sigpad.getBoundingClientRect();
  return { x: (e.clientX - r.left) * (sigpad.width / r.width), y: (e.clientY - r.top) * (sigpad.height / r.height) };
}
sigpad.addEventListener('pointerdown', e => { sigDrawing = true; const p = sigPos(e); sctx.beginPath(); sctx.moveTo(p.x, p.y); });
sigpad.addEventListener('pointermove', e => { if (!sigDrawing) return; const p = sigPos(e); sctx.lineTo(p.x, p.y); sctx.stroke(); sigHasInk = true; });
sigpad.addEventListener('pointerup', () => sigDrawing = false);
sigpad.addEventListener('pointerleave', () => sigDrawing = false);

function openSignPad() { setTool('sign'); openModal('modal-signpad'); }
function clearSigPad() { sctx.clearRect(0, 0, sigpad.width, sigpad.height); sigHasInk = false; }
function useSignature() {
  if (!sigHasInk) { toast('Draw your signature first'); return; }
  pendingSignature = sigpad.toDataURL('image/png');
  closeModal('modal-signpad');
  setTool('sign');
  toast('Now click on the page to place your signature');
}

// ---------- reset ----------
function resetEditor() {
  originalBytes = null; pdfDoc = null; annotations = {}; pendingSignature = null;
  document.getElementById('pe-editor').style.display = 'none';
  document.getElementById('pe-upload-card').style.display = 'block';
  document.getElementById('pe-file').value = '';
}

// ---------- bake annotations into a real PDF ----------
function hexRgb(hex) {
  const n = parseInt(hex.replace('#', ''), 16);
  return PDFLib.rgb(((n >> 16) & 255) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255);
}

async function downloadPdf() {
  if (!originalBytes) return;
  toast('Building your PDF...');
  try {
    const doc = await PDFLib.PDFDocument.load(originalBytes);
    const font = await doc.embedFont(PDFLib.StandardFonts.Helvetica);
    const pages = doc.getPages();

    for (const [pIdxStr, items] of Object.entries(annotations)) {
      const pIdx = parseInt(pIdxStr, 10) - 1;
      if (pIdx < 0 || pIdx >= pages.length) continue;
      const page = pages[pIdx];
      const Hpt = page.getHeight();
      // scale: our overlay was rendered at renderScale for the CURRENT page, but
      // each page may differ; recompute per page from its own dimensions.
      const pv = await pdfDoc.getPage(pIdx + 1);
      const vp1 = pv.getViewport({ scale: 1 });
      const S = Math.min(2, Math.max(0.6, 850 / vp1.width));

      for (const it of items) {
        if (it.type === 'whiteout') {
          page.drawRectangle({
            x: it.x / S, y: Hpt - (it.y + it.h) / S,
            width: it.w / S, height: it.h / S, color: PDFLib.rgb(1, 1, 1)
          });
        } else if (it.type === 'text') {
          const sizePt = it.size / S;
          page.drawText(it.text, {
            x: it.x / S, y: Hpt - it.y / S - sizePt,
            size: sizePt, font, color: hexRgb(it.color)
          });
        } else if (it.type === 'draw') {
          const col = hexRgb(it.color), th = it.width / S;
          for (let i = 1; i < it.points.length; i++) {
            const a = it.points[i - 1], b = it.points[i];
            page.drawLine({
              start: { x: a.x / S, y: Hpt - a.y / S },
              end: { x: b.x / S, y: Hpt - b.y / S },
              thickness: th, color: col
            });
          }
        } else if (it.type === 'image') {
          const png = await doc.embedPng(it.dataUrl);
          page.drawImage(png, {
            x: it.x / S, y: Hpt - (it.y + it.h) / S,
            width: it.w / S, height: it.h / S
          });
        }
      }
    }

    const bytes = await doc.save();
    const blob = new Blob([bytes], { type: 'application/pdf' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url; a.download = 'edited.pdf';
    document.body.appendChild(a); a.click(); a.remove();
    URL.revokeObjectURL(url);
    toast('Downloaded edited.pdf');
  } catch (err) {
    toast('Could not build the PDF: ' + err.message);
  }
}
</script>
{% endblock %}
""",
    'commissions.html': r"""{% extends "base.html" %}
{% set active = 'commissions' %}
{% block title %}Commissions - Outland DMS{% endblock %}
{% block page_title %}Commissions{% endblock %}

{% block content %}
<div class="grid-2">
  <div class="card">
    <div class="card-header"><span class="card-title">Commission settings</span></div>
    <div class="form-row cols-2">
      <div class="form-group"><label>Base rate %</label><input type="number" id="c-base" value="10" step="0.1" oninput="loadComm()"></div>
      <div class="form-group"><label>Bonus threshold ($)</label><input type="number" id="c-thresh" value="50000" step="5000" oninput="loadComm()"></div>
    </div>
    <div class="form-row cols-2">
      <div class="form-group"><label>Bonus rate %</label><input type="number" id="c-bonus" value="12" step="0.1" oninput="loadComm()"></div>
      <div class="form-group"><label>Period</label>
        <select id="c-period" onchange="loadComm()"><option value="all">All time</option><option value="year">This year</option><option value="month">This month</option></select>
      </div>
    </div>
    <button class="btn primary" onclick="saveCommSettings()" style="margin-top:6px">Save commission settings</button>
  </div>
  <div class="card">
    <div class="card-header"><span class="card-title">Total commissions owed</span></div>
    <div id="c-total"></div>
  </div>
</div>

<div class="card">
  <div class="card-header"><span class="card-title">Per-rep breakdown</span></div>
  <div id="c-table"></div>
</div>
{% endblock %}

{% block scripts %}
<script>
async function loadComm() {
  const base = document.getElementById('c-base').value;
  const threshold = document.getElementById('c-thresh').value;
  const bonus = document.getElementById('c-bonus').value;
  const period = document.getElementById('c-period').value;
  const data = await apiGet(`/commissions?base=${base}&threshold=${threshold}&bonus=${bonus}&period=${period}`);

  document.getElementById('c-total').innerHTML = `
    <div class="stat-value green">${fmt(data.total_owed)}</div>
    <div class="stat-sub">total owed to all reps</div>
    <div style="margin-top:12px;font-size:12px;color:var(--text3)">Base: ${base}% up to ${fmt(threshold)}  Bonus: ${bonus}% above threshold</div>`;

  if (!data.rows.length) { document.getElementById('c-table').innerHTML = '<div class="empty-state">No reps</div>'; return; }
  document.getElementById('c-table').innerHTML = `
    <table>
      <thead><tr><th>Rep</th><th>Sales</th><th>Revenue</th><th>Threshold progress</th><th>Rate</th><th>Commission owed</th><th></th></tr></thead>
      <tbody>${data.rows.map(r => `
        <tr>
          <td style="font-weight:500">${r.name}</td>
          <td class="mono">${r.sales}</td>
          <td class="mono" style="color:var(--accent-light)">${fmt(r.revenue)}</td>
          <td><div style="display:flex;align-items:center;gap:8px">
            <div class="rep-bar-bg" style="width:100px"><div class="rep-bar-fill" style="width:${r.progress}%;background:${r.progress>=100?'var(--green-light)':'var(--accent-light)'}"></div></div>
            <span class="mono text3" style="font-size:11px">${r.progress}%</span></div></td>
          <td class="mono">${r.rate}%</td>
          <td class="mono green-text" style="font-weight:600">${fmt(r.commission)}</td>
          <td><a class="btn xs" href="/commissions/print?rep=${encodeURIComponent(r.name)}&base=${base}&threshold=${threshold}&bonus=${bonus}&period=${period}" target="_blank">Statement</a></td>
        </tr>`).join('')}</tbody>
    </table>
    <div style="margin-top:14px;display:flex;justify-content:flex-end">
      <a class="btn" href="/commissions/print?rep=__DEALER__&base=${base}&threshold=${threshold}&bonus=${bonus}&period=${period}" target="_blank">
        Print dealer statement (dealer cut - rep commissions)
      </a>
    </div>`;
}

async function saveCommSettings() {
  await apiSend('/dealer-settings', 'POST', {
    commission_base: document.getElementById('c-base').value,
    commission_threshold: document.getElementById('c-thresh').value,
    commission_bonus: document.getElementById('c-bonus').value,
  });
  toast('Commission settings saved');
}

(async () => {
  try {
    const s = await apiGet('/dealer-settings');
    document.getElementById('c-base').value = s.commission_base;
    document.getElementById('c-thresh').value = s.commission_threshold;
    document.getElementById('c-bonus').value = s.commission_bonus;
  } catch(e) {}
  loadComm();
})();
</script>
{% endblock %}
""",
    'invoice_print.html': r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Invoice {{ settings.prefix }}-{{ '%04d'|format(sale.id) }}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Inter',sans-serif;background:#f3f4f6;color:#111;padding:24px}
.toolbar{max-width:760px;margin:0 auto 14px;display:flex;justify-content:flex-end;gap:8px}
.btn{padding:8px 16px;border-radius:6px;border:1px solid #d1d5db;background:#fff;font-size:13px;cursor:pointer;font-family:inherit;color:#111;text-decoration:none}
.btn.primary{background:#1f7a4d;color:#fff;border-color:#1f7a4d}
.invoice{background:#fff;max-width:760px;margin:0 auto;padding:34px 40px;border-radius:10px;box-shadow:0 1px 4px rgba(0,0,0,.1)}
.inv-header{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:20px;padding-bottom:16px;border-bottom:2px solid #e5e7eb}
.inv-logo img{max-width:150px;height:auto}
.inv-logo svg{max-width:150px;height:auto}
.inv-title{font-size:24px;font-weight:700;color:#1f7a4d;text-align:right}
.inv-meta{font-size:11px;color:#6b7280;text-align:right;margin-top:3px}
.cols{display:flex;justify-content:space-between;gap:24px;margin-bottom:18px}
.col{flex:1}
.col h3{font-size:10px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#6b7280;margin-bottom:6px;border-bottom:1px solid #e5e7eb;padding-bottom:4px}
.col .line{font-size:12px;color:#222;margin-bottom:2px}
.col .name{font-weight:600;font-size:13px;margin-bottom:3px}
.inv-table{width:100%;border-collapse:collapse;margin:6px 0 16px}
.inv-table th{background:#f3f4f6;padding:7px 10px;text-align:left;font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:#374151}
.inv-table td{padding:8px 10px;border-bottom:1px solid #f3f4f6;font-size:12px}
.spec-table{width:100%;border-collapse:collapse;margin-bottom:16px;font-size:12px}
.spec-table td{padding:5px 10px;border-bottom:1px solid #f6f6f6}
.spec-table td:first-child{color:#6b7280;width:130px;font-size:11px;text-transform:uppercase;letter-spacing:.04em}
.totals{margin-left:auto;width:280px;margin-bottom:20px}
.totals .row{display:flex;justify-content:space-between;padding:6px 10px;font-size:13px}
.totals .grand{background:#ecfdf5;font-weight:700;color:#1f7a4d;font-size:15px;border-top:2px solid #a7f3d0;border-radius:0 0 6px 6px}
.sig{display:flex;justify-content:space-between;gap:40px;margin-top:30px;padding-top:8px}
.sig .field{flex:1}
.sig .sigline{border-bottom:1.5px solid #333;height:34px}
.sig .siglabel{font-size:10px;color:#6b7280;text-transform:uppercase;letter-spacing:.06em;margin-top:5px}
.inv-footer{margin-top:24px;padding-top:12px;border-top:1px solid #e5e7eb;font-size:10px;color:#9ca3af;text-align:center}
.mono{font-family:'IBM Plex Mono',monospace}
@media print{
  @page{size:letter;margin:0.4in}
  body{background:#fff;padding:0}
  .toolbar{display:none}
  .invoice{box-shadow:none;max-width:100%;border-radius:0;padding:0}
}
</style>
</head>
<body>
<div class="toolbar">
  <a class="btn" href="{{ url_for('main.invoices') }}">&larr; Back</a>
  <button class="btn primary" onclick="window.print()">Print / Save PDF</button>
</div>

<div class="invoice">
  <div class="inv-header">
    <div class="inv-logo">
      {% if CUSTOM_LOGO %}<img src="{{ CUSTOM_LOGO }}" alt="{{ settings.name }}">{% else %}{{ LOGO_SVG|safe }}{% endif %}
    </div>
    <div>
      <div class="inv-title">INVOICE</div>
      <div class="inv-meta">{{ settings.prefix }}-{{ '%04d'|format(sale.id) }}</div>
      <div class="inv-meta">Date: {{ sale.sale_date }}</div>
    </div>
  </div>

  <div class="cols">
    <div class="col">
      <h3>From</h3>
      <div class="name">{{ settings.name }}</div>
      {% if settings.address %}<div class="line">{{ settings.address }}</div>{% endif %}
      {% if settings.phone %}<div class="line">{{ settings.phone }}</div>{% endif %}
      {% if settings.email %}<div class="line">{{ settings.email }}</div>{% endif %}
    </div>
    <div class="col">
      <h3>Bill to</h3>
      <div class="name">{{ sale.customer_name }}</div>
      {% if sale.customer %}
        {% if sale.customer.phone %}<div class="line">{{ sale.customer.phone }}</div>{% endif %}
        {% if sale.customer.email %}<div class="line">{{ sale.customer.email }}</div>{% endif %}
      {% endif %}
    </div>
    <div class="col">
      <h3>Deliver to</h3>
      {% if sale.customer and sale.customer.address %}
        <div class="line">{{ sale.customer.address }}</div>
      {% endif %}
      {% if sale.customer %}
        <div class="line">{{ sale.customer.city }}{% if sale.customer.state %}, {{ sale.customer.state }}{% endif %} {{ sale.customer.zip }}</div>
      {% endif %}
    </div>
  </div>

  <table class="spec-table">
    <tr><td>Building</td><td><strong>{{ sale.type }}</strong></td></tr>
    <tr><td>Size</td><td>{{ sale.size }}</td></tr>
    <tr><td>Serial #</td><td class="mono">{{ sale.serial or '-' }}</td></tr>
    <tr><td>Status</td><td>{{ sale.status }}</td></tr>
    {% if sale.notes %}<tr><td>Notes</td><td>{{ sale.notes }}</td></tr>{% endif %}
  </table>

  <div class="totals">
    <div class="row"><span>Subtotal</span><span class="mono">${{ '{:,.2f}'.format(sale.price) }}</span></div>
    <div class="row grand"><span>Total Due</span><span class="mono">${{ '{:,.2f}'.format(sale.price) }}</span></div>
  </div>

  <div class="sig">
    <div class="field">
      <div class="sigline"></div>
      <div class="siglabel">Customer signature</div>
    </div>
    <div class="field" style="max-width:180px">
      <div class="sigline"></div>
      <div class="siglabel">Date</div>
    </div>
  </div>

  <div class="inv-footer">Thank you for your business &middot; {{ settings.name }}{% if settings.phone %} &middot; {{ settings.phone }}{% endif %}</div>
</div>
</body>
</html>
""",
    'dashboard.html': r"""{% extends "base.html" %}
{% set active = 'dashboard' %}
{% block title %}Dashboard - Outland DMS{% endblock %}
{% block page_title %}Dashboard{% endblock %}

{% block content %}
<div class="grid-4">
  <div class="stat-card">
    <div class="stat-label">Total Revenue</div>
    <div class="stat-value blue">${{ '{:,.0f}'.format(total_rev) }}</div>
    <div class="stat-sub">{{ sales_count }} sales</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">Gross Profit</div>
    <div class="stat-value green">${{ '{:,.0f}'.format(total_profit) }}</div>
    <div class="stat-sub">{{ margin }}% margin</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">Avg Sale Value</div>
    <div class="stat-value">${{ '{:,.0f}'.format(avg_sale) }}</div>
    <div class="stat-sub">per transaction</div>
  </div>
  <div class="stat-card">
    <div class="stat-label">Open Quotes</div>
    <div class="stat-value amber">{{ open_quotes }}</div>
    <div class="stat-sub">pending conversion</div>
  </div>
</div>

<div class="grid-2">
  <div>
    <div class="card">
      <div class="card-header">
        <span class="card-title">Sales by type</span>
        <div style="display:flex;gap:4px" id="layout-switch">
          <button class="btn xs view-btn primary" data-view="bars" onclick="setView('bars')">Bars</button>
          <button class="btn xs view-btn" data-view="donut" onclick="setView('donut')">Donut</button>
          <button class="btn xs view-btn" data-view="line" onclick="setView('line')">Line</button>
        </div>
      </div>
      {% set colors = ['#34d07f','#4ade80','#fbbf24','#60a5fa','#f87171','#a78bfa'] %}
      <div id="view-bars">
        {% for type, data in by_type.items() %}
        <div class="rep-bar-wrap">
          <div class="rep-bar-top">
            <span>{{ type }} ({{ data.count }})</span>
            <span class="mono text2">${{ '{:,.0f}'.format(data.revenue) }}  <span class="green-text">${{ '{:,.0f}'.format(data.profit) }}</span></span>
          </div>
          <div class="rep-bar-bg">
            <div class="rep-bar-fill" style="width:{{ (data.revenue / total_rev_for_bars * 100) if total_rev_for_bars else 0 }}%;background:{{ colors[loop.index0 % 6] }}"></div>
          </div>
        </div>
        {% else %}
        <div class="empty-state">No sales yet</div>
        {% endfor %}
      </div>
      <div id="view-donut" style="display:none;height:280px"><canvas id="chart-donut"></canvas></div>
      <div id="view-line" style="display:none;height:280px"><canvas id="chart-line"></canvas></div>
    </div>

    <div class="card">
      <div class="card-header"><span class="card-title">Top sales reps</span></div>
      {% for name, rev in top_reps %}
      <div class="rep-bar-wrap">
        <div class="rep-bar-top"><span>{{ name }}</span><span class="mono text2">${{ '{:,.0f}'.format(rev) }}</span></div>
        <div class="rep-bar-bg"><div class="rep-bar-fill" style="width:{{ (rev / top_reps[0][1] * 100) if top_reps else 0 }}%;background:var(--accent-light)"></div></div>
      </div>
      {% else %}
      <div class="empty-state">No rep data - assign reps to sales</div>
      {% endfor %}
    </div>
  </div>

  <div>
    <div class="card">
      <div class="card-header"><span class="card-title">Recent activity</span></div>
      {% for s in recent %}
      <div class="activity-item">
        <div class="activity-dot"></div>
        <div style="flex:1"><span style="font-weight:500">{{ s.customer_name }}</span> - {{ s.type }} {{ s.size }}</div>
        <span class="mono green-text">${{ '{:,.0f}'.format(s.profit) }}</span>
      </div>
      {% else %}
      <div class="empty-state">No activity</div>
      {% endfor %}
    </div>

    <div class="card">
      <div class="card-header"><span class="card-title">Open quotes</span></div>
      {% for q in open_q %}
      <div class="activity-item">
        <div class="activity-dot" style="background:var(--amber-light)"></div>
        <div style="flex:1"><span style="font-weight:500">{{ q.customer }}</span> - {{ q.type }} {{ q.size }}</div>
        <span class="mono text2">${{ '{:,.0f}'.format(q.price) }}</span>
      </div>
      {% else %}
      <div class="empty-state">No open quotes</div>
      {% endfor %}
    </div>
  </div>
</div>
{% endblock %}

{% block scripts %}
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script>
<script>
const TYPE_DATA = [
  {% for type, data in by_type.items() %}
  { label: {{ type|tojson }}, revenue: {{ data.revenue|round(0) }}, profit: {{ data.profit|round(0) }}, count: {{ data.count }} },
  {% endfor %}
];
const PALETTE = ['#34d07f','#4ade80','#fbbf24','#60a5fa','#f87171','#a78bfa','#22d3ee','#fb923c'];
let donutChart = null, lineChart = null;

function setView(v) {
  ['bars','donut','line'].forEach(name => {
    document.getElementById('view-' + name).style.display = name === v ? (name==='bars'?'block':'block') : 'none';
  });
  document.querySelectorAll('.view-btn').forEach(b => b.classList.toggle('primary', b.dataset.view === v));
  try { localStorage.setItem('dash_view', v); } catch(e) {}
  if (v === 'donut') renderDonut();
  if (v === 'line') renderLine();
}

function renderDonut() {
  if (donutChart || !TYPE_DATA.length) return;
  const ctx = document.getElementById('chart-donut');
  donutChart = new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels: TYPE_DATA.map(d => d.label),
      datasets: [{ data: TYPE_DATA.map(d => d.revenue), backgroundColor: PALETTE, borderWidth: 0 }]
    },
    options: { responsive: true, maintainAspectRatio: false,
      plugins: { legend: { position: 'right', labels: { color: getTextColor(), font: { size: 11 } } } } }
  });
}

function renderLine() {
  if (lineChart || !TYPE_DATA.length) return;
  const ctx = document.getElementById('chart-line');
  lineChart = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: TYPE_DATA.map(d => d.label),
      datasets: [
        { label: 'Revenue', data: TYPE_DATA.map(d => d.revenue), backgroundColor: '#60a5fa' },
        { label: 'Profit', data: TYPE_DATA.map(d => d.profit), backgroundColor: '#34d07f' }
      ]
    },
    options: { responsive: true, maintainAspectRatio: false,
      plugins: { legend: { labels: { color: getTextColor(), font: { size: 11 } } } },
      scales: { x: { ticks: { color: getTextColor(), font: { size: 10 } } },
                y: { ticks: { color: getTextColor() }, grid: { color: 'rgba(128,128,128,.15)' } } } }
  });
}

function getTextColor() {
  return getComputedStyle(document.body).getPropertyValue('--text2') || '#9aa';
}

// restore saved view
(function(){
  let v = 'bars';
  try { v = localStorage.getItem('dash_view') || 'bars'; } catch(e) {}
  setView(v);
})();
</script>
{% endblock %}
""",
    'login.html': r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Sign in - Outland DMS</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{{ CSS|safe }}</style>

</head>
<body>

{% with messages = get_flashed_messages(with_categories=true) %}
  {% if messages %}
  <div class="flashes">
    {% for category, message in messages %}
      <div class="flash {{ category }}">{{ message }}</div>
    {% endfor %}
  </div>
  {% endif %}
{% endwith %}

<div class="login-wrap">
  <div class="login-card">
    <div class="login-logo">
      {{ LOGO_SVG|safe }}
    </div>
    <h1>Outland DMS</h1>
    <div class="sub">Dealership Management System</div>
    <form method="POST" action="{{ url_for('auth.login') }}">
      <div class="form-group">
        <label>Username or email</label>
        <input type="text" name="username" autocomplete="username" required autofocus>
      </div>
      <div class="form-group">
        <label>Password</label>
        <input type="password" name="password" autocomplete="current-password" required>
      </div>
      <div class="checkbox-row">
        <input type="checkbox" name="remember" id="remember" checked>
        <label for="remember" style="text-transform:none;letter-spacing:0">Keep me signed in</label>
      </div>
      <button type="submit" class="btn primary">Sign in</button>
    </form>
  </div>
</div>

<script>
setTimeout(() => document.querySelectorAll('.flash').forEach(f => f.remove()), 5000);
</script>
</body>
</html>
""",
    'sign_document.html': r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">
<title>Sign Document - Outland Trailers</title>
<style>
  :root { --green:#0b6b4f; --ink:#1a1a1a; --line:#dcdcdc; --bg:#f4f5f4; }
  * { box-sizing:border-box; }
  body { margin:0; font-family:-apple-system,Segoe UI,Roboto,Arial,sans-serif; background:var(--bg); color:var(--ink); }
  header { background:var(--green); color:#fff; padding:14px 18px; display:flex; align-items:center; gap:12px; position:sticky; top:0; z-index:40; }
  header .title { font-weight:700; font-size:16px; }
  header .sub { font-size:12px; opacity:.85; }
  .toolbar { position:sticky; top:52px; z-index:30; background:#fff; border-bottom:1px solid var(--line); padding:10px 14px; display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
  .btn { border:1px solid var(--line); background:#fff; border-radius:8px; padding:9px 14px; font-size:14px; cursor:pointer; font-weight:500; }
  .btn.primary { background:var(--green); color:#fff; border-color:var(--green); }
  .btn.big { padding:12px 20px; font-size:15px; }
  .btn:disabled { opacity:.5; cursor:not-allowed; }
  .hint { font-size:12px; color:#666; }
  #stage { max-width:900px; margin:16px auto; padding:0 10px 60px; }
  .page-wrap { position:relative; margin:0 auto 16px; width:max-content; box-shadow:0 2px 10px rgba(0,0,0,.15); background:#fff; }
  .page-wrap canvas.pdf { display:block; }
  .page-wrap canvas.ov { position:absolute; top:0; left:0; }
  .overlay { position:fixed; inset:0; background:rgba(0,0,0,.5); display:none; align-items:center; justify-content:center; z-index:60; }
  .overlay.show { display:flex; }
  .modal { background:#fff; border-radius:12px; padding:18px; width:min(92vw,480px); }
  .modal h3 { margin:0 0 6px; }
  #sigpad { background:#fff; border:1px dashed var(--green); border-radius:8px; width:100%; height:180px; touch-action:none; }
  .done { max-width:520px; margin:60px auto; background:#fff; border-radius:12px; padding:30px; text-align:center; box-shadow:0 2px 10px rgba(0,0,0,.1); }
  .done .check { width:60px; height:60px; border-radius:50%; background:var(--green); color:#fff; display:flex; align-items:center; justify-content:center; font-size:32px; margin:0 auto 16px; }
  .toast { position:fixed; bottom:20px; left:50%; transform:translateX(-50%); background:#1a1a1a; color:#fff; padding:10px 18px; border-radius:8px; font-size:14px; z-index:80; opacity:0; transition:opacity .2s; }
  .toast.show { opacity:1; }
</style>
</head>
<body data-token="{{ token }}">
<header>
  <div>
    <div class="title">Outland Trailers</div>
    <div class="sub">Document signing</div>
  </div>
</header>

<div id="app">
  <div class="toolbar">
    <button class="btn primary" id="btn-sign" onclick="openPad()">Draw signature</button>
    <button class="btn" id="btn-place" onclick="armPlace()" disabled>Place signature</button>
    <span class="hint" id="hint">Step 1: draw your signature. Step 2: tap where it goes on the document.</span>
    <span style="margin-left:auto"></span>
    <button class="btn primary big" id="btn-submit" onclick="submitSigned()" disabled>Submit signed document</button>
  </div>
  <div id="stage"><div style="text-align:center;padding:60px;color:#666">Loading document...</div></div>
</div>

<div id="done-view" style="display:none">
  <div class="done">
    <div class="check">&#10003;</div>
    <h2>Thank you!</h2>
    <p>Your signed document has been submitted to Outland Trailers. You can close this page.</p>
  </div>
</div>

<!-- signature pad -->
<div class="overlay" id="pad-overlay">
  <div class="modal">
    <h3>Draw your signature</h3>
    <p class="hint">Use your finger or mouse.</p>
    <canvas id="sigpad" width="440" height="180"></canvas>
    <div style="display:flex; gap:8px; justify-content:flex-end; margin-top:12px">
      <button class="btn" onclick="clearPad()">Clear</button>
      <button class="btn" onclick="closePad()">Cancel</button>
      <button class="btn primary" onclick="usePad()">Use signature</button>
    </div>
  </div>
</div>

<div class="toast" id="toast"></div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js"></script>
<script>
const TOKEN = document.body.getAttribute('data-token');
pdfjsLib.GlobalWorkerOptions.workerSrc = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';

let originalBytes = null, pdfDoc = null, pageScales = [], placements = {};
let signatureDataUrl = null, placeArmed = false;

function toast(m) { const t = document.getElementById('toast'); t.textContent = m; t.classList.add('show'); setTimeout(() => t.classList.remove('show'), 1800); }

function b64ToBytes(b64) {
  const bin = atob(b64); const len = bin.length; const bytes = new Uint8Array(len);
  for (let i = 0; i < len; i++) bytes[i] = bin.charCodeAt(i);
  return bytes;
}

async function load() {
  let data;
  try {
    const res = await fetch('/api/sign/' + TOKEN + '/pdf');
    data = await res.json();
    if (!res.ok) throw new Error();
  } catch (e) {
    document.getElementById('stage').innerHTML = '<div style="text-align:center;padding:60px;color:#b00">Could not load this document. The link may be invalid.</div>';
    return;
  }
  if (data.already_signed) {
    document.getElementById('app').style.display = 'none';
    document.getElementById('done-view').style.display = 'block';
    document.querySelector('#done-view h2').textContent = 'Already signed';
    document.querySelector('#done-view p').textContent = 'This document has already been signed. Thank you.';
    return;
  }
  originalBytes = b64ToBytes(data.pdf_b64);
  pdfDoc = await pdfjsLib.getDocument({ data: originalBytes.slice(0) }).promise;
  const stage = document.getElementById('stage');
  stage.innerHTML = '';
  for (let p = 1; p <= pdfDoc.numPages; p++) {
    const page = await pdfDoc.getPage(p);
    const vp1 = page.getViewport({ scale: 1 });
    const scale = Math.min(2, Math.max(0.5, (Math.min(880, window.innerWidth - 24)) / vp1.width));
    pageScales[p] = scale;
    const vp = page.getViewport({ scale });
    const wrap = document.createElement('div');
    wrap.className = 'page-wrap';
    const c = document.createElement('canvas'); c.className = 'pdf'; c.width = vp.width; c.height = vp.height;
    const ov = document.createElement('canvas'); ov.className = 'ov'; ov.width = vp.width; ov.height = vp.height;
    ov.dataset.page = p;
    ov.addEventListener('pointerdown', onPlace);
    wrap.appendChild(c); wrap.appendChild(ov); stage.appendChild(wrap);
    await page.render({ canvasContext: c.getContext('2d'), viewport: vp }).promise;
  }
}

// ---- signature pad ----
let padDrawing = false, padInk = false;
const sigpad = document.getElementById('sigpad');
const sctx = sigpad.getContext('2d');
sctx.lineWidth = 2.5; sctx.lineCap = 'round'; sctx.strokeStyle = '#0b2e5c';
function padPos(e) { const r = sigpad.getBoundingClientRect(); return { x: (e.clientX - r.left) * (sigpad.width / r.width), y: (e.clientY - r.top) * (sigpad.height / r.height) }; }
sigpad.addEventListener('pointerdown', e => { padDrawing = true; const p = padPos(e); sctx.beginPath(); sctx.moveTo(p.x, p.y); });
sigpad.addEventListener('pointermove', e => { if (!padDrawing) return; const p = padPos(e); sctx.lineTo(p.x, p.y); sctx.stroke(); padInk = true; });
window.addEventListener('pointerup', () => padDrawing = false);
function openPad() { document.getElementById('pad-overlay').classList.add('show'); }
function closePad() { document.getElementById('pad-overlay').classList.remove('show'); }
function clearPad() { sctx.clearRect(0, 0, sigpad.width, sigpad.height); padInk = false; }
function usePad() {
  if (!padInk) { toast('Please draw your signature first'); return; }
  signatureDataUrl = sigpad.toDataURL('image/png');
  closePad();
  document.getElementById('btn-place').disabled = false;
  armPlace();
}

function armPlace() {
  if (!signatureDataUrl) { toast('Draw your signature first'); return; }
  placeArmed = true;
  document.getElementById('hint').textContent = 'Now tap on the document where your signature should go.';
}

function onPlace(e) {
  if (!placeArmed || !signatureDataUrl) return;
  const ov = e.currentTarget;
  const r = ov.getBoundingClientRect();
  const x = (e.clientX - r.left) * (ov.width / r.width);
  const y = (e.clientY - r.top) * (ov.height / r.height);
  const page = parseInt(ov.dataset.page, 10);
  const img = new Image();
  img.onload = () => {
    const w = 150, h = w * (img.height / img.width);
    (placements[page] = placements[page] || []).push({ x: x - w / 2, y: y - h / 2, w, h });
    const ctx = ov.getContext('2d');
    ctx.drawImage(img, x - w / 2, y - h / 2, w, h);
    document.getElementById('btn-submit').disabled = false;
    toast('Signature placed. Tap again to add more, or Submit.');
  };
  img.src = signatureDataUrl;
}

async function submitSigned() {
  if (!Object.keys(placements).length) { toast('Place your signature on the document first'); return; }
  document.getElementById('btn-submit').disabled = true;
  document.getElementById('btn-submit').textContent = 'Submitting...';
  try {
    const doc = await PDFLib.PDFDocument.load(originalBytes);
    const png = await doc.embedPng(signatureDataUrl);
    const pages = doc.getPages();
    for (const [pStr, items] of Object.entries(placements)) {
      const pIdx = parseInt(pStr, 10) - 1;
      if (pIdx < 0 || pIdx >= pages.length) continue;
      const page = pages[pIdx];
      const H = page.getHeight();
      const S = pageScales[pIdx + 1];
      for (const it of items) {
        page.drawImage(png, { x: it.x / S, y: H - (it.y + it.h) / S, width: it.w / S, height: it.h / S });
      }
    }
    const bytes = await doc.save();
    let bin = ''; const chunk = 0x8000;
    for (let i = 0; i < bytes.length; i += chunk) bin += String.fromCharCode.apply(null, bytes.subarray(i, i + chunk));
    const b64 = btoa(bin);
    const res = await fetch('/api/sign/' + TOKEN + '/submit', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ pdf_b64: b64 })
    });
    const data = await res.json();
    if (!res.ok) { toast(data.error || 'Submit failed'); document.getElementById('btn-submit').disabled = false; document.getElementById('btn-submit').textContent = 'Submit signed document'; return; }
    document.getElementById('app').style.display = 'none';
    document.getElementById('done-view').style.display = 'block';
  } catch (e) {
    toast('Could not submit. Please try again.');
    document.getElementById('btn-submit').disabled = false;
    document.getElementById('btn-submit').textContent = 'Submit signed document';
  }
}

load();
</script>
</body>
</html>
""",
    'customers.html': r"""{% extends "base.html" %}
{% set active = 'customers' %}
{% block title %}Customers - Outland DMS{% endblock %}
{% block page_title %}Customers{% endblock %}
{% block actions %}
<button class="btn primary" onclick="openCustomerModal()">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>Add Customer
</button>
{% endblock %}

{% block content %}
<div class="table-wrap">
  <table>
    <thead><tr><th>Name</th><th>Phone</th><th>Email</th><th>City / State</th><th>Purchases</th><th>Lifetime Value</th><th></th></tr></thead>
    <tbody id="cust-tbody"><tr><td colspan="7" class="empty-state">Loading...</td></tr></tbody>
  </table>
</div>

<div class="overlay" id="modal-customer">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title" id="cust-modal-title">Add Customer</div>
      <button class="close-x" onclick="closeModal('modal-customer')">x</button>
    </div>
    <div class="form-row cols-2">
      <div class="form-group"><label>First name</label><input id="c-fname"></div>
      <div class="form-group"><label>Last name</label><input id="c-lname"></div>
    </div>
    <div class="form-row cols-2">
      <div class="form-group"><label>Phone</label><input id="c-phone"></div>
      <div class="form-group"><label>Email</label><input id="c-email"></div>
    </div>
    <div class="form-row cols-3">
      <div class="form-group"><label>City</label><input id="c-city"></div>
      <div class="form-group"><label>State</label><input id="c-state"></div>
      <div class="form-group"><label>Zip</label><input id="c-zip"></div>
    </div>
    <div class="form-row cols-2">
      <div class="form-group"><label>Street address</label><input id="c-address"></div>
      <div class="form-group"><label>Driver's license #</label><input id="c-dl"></div>
    </div>
    <div class="form-row"><div class="form-group"><label>Notes</label><textarea id="c-notes"></textarea></div></div>
    <div class="modal-footer">
      <button class="btn" onclick="closeModal('modal-customer')">Cancel</button>
      <button class="btn primary" onclick="saveCustomer()">Save customer</button>
    </div>
  </div>
</div>
{% endblock %}

{% block scripts %}
<script>
let editingCustId = null;

async function geocodeCustomer(id, c) {
  const q = [c.address, c.city, c.state, c.zip].filter(Boolean).join(', ');
  if (!q || (!c.city && !c.address)) return;
  try {
    const res = await fetch('https://nominatim.openstreetmap.org/search?format=json&limit=1&q=' + encodeURIComponent(q));
    const hits = await res.json();
    if (hits && hits.length) {
      await apiSend('/customers/' + id, 'PUT', { lat: parseFloat(hits[0].lat), lng: parseFloat(hits[0].lon) });
    }
  } catch(e) {}
}

async function loadCustomers() {
  const list = await apiGet('/customers');
  const tbody = document.getElementById('cust-tbody');
  if (!list.length) { tbody.innerHTML = '<tr><td colspan="7" class="empty-state">No customers yet</td></tr>'; return; }
  tbody.innerHTML = list.map(c => `
    <tr>
      <td style="font-weight:500">${c.full_name}</td>
      <td class="text2">${c.phone || '-'}</td>
      <td style="color:var(--accent-light)">${c.email || '-'}</td>
      <td class="text2">${c.city || '-'}</td>
      <td class="mono">${c.purchases}</td>
      <td class="mono green-text">${c.lifetime_value > 0 ? fmt(c.lifetime_value) : '-'}</td>
      <td style="display:flex;gap:4px">
        <button class="btn xs" onclick='editCustomer(${JSON.stringify(c)})'>Edit</button>
        <button class="btn xs danger" onclick="deleteCustomer(${c.id})">Del</button>
      </td>
    </tr>`).join('');
}

function openCustomerModal() {
  editingCustId = null;
  document.getElementById('cust-modal-title').textContent = 'Add Customer';
  ['c-fname','c-lname','c-phone','c-email','c-city','c-state','c-zip','c-address','c-dl','c-notes'].forEach(id => document.getElementById(id).value = '');
  openModal('modal-customer');
}

function editCustomer(c) {
  editingCustId = c.id;
  document.getElementById('cust-modal-title').textContent = 'Edit Customer';
  document.getElementById('c-fname').value = c.fname;
  document.getElementById('c-lname').value = c.lname;
  document.getElementById('c-phone').value = c.phone;
  document.getElementById('c-email').value = c.email;
  document.getElementById('c-city').value = c.city;
  document.getElementById('c-state').value = c.state || '';
  document.getElementById('c-zip').value = c.zip || '';
  document.getElementById('c-address').value = c.address || '';
  document.getElementById('c-dl').value = c.dl;
  document.getElementById('c-notes').value = c.notes;
  openModal('modal-customer');
}

async function saveCustomer() {
  const payload = {
    fname: document.getElementById('c-fname').value,
    lname: document.getElementById('c-lname').value,
    phone: document.getElementById('c-phone').value,
    email: document.getElementById('c-email').value,
    city: document.getElementById('c-city').value,
    state: document.getElementById('c-state').value,
    zip: document.getElementById('c-zip').value,
    address: document.getElementById('c-address').value,
    dl: document.getElementById('c-dl').value,
    notes: document.getElementById('c-notes').value,
  };
  if (!payload.fname && !payload.lname) { toast('Please enter a name'); return; }
  let saved;
  if (editingCustId) saved = await apiSend('/customers/' + editingCustId, 'PUT', payload);
  else saved = await apiSend('/customers', 'POST', payload);
  closeModal('modal-customer');
  toast(editingCustId ? 'Customer updated' : 'Customer added');
  loadCustomers();
  // geocode in the background so they show on the Reports map
  geocodeCustomer(saved.id, payload);
}

async function deleteCustomer(id) {
  if (!confirm('Delete this customer?')) return;
  await apiSend('/customers/' + id, 'DELETE');
  toast('Customer deleted');
  loadCustomers();
}

loadCustomers();
</script>
{% endblock %}
""",
    'reps.html': r"""{% extends "base.html" %}
{% set active = 'reps' %}
{% block title %}Sales Reps - Outland DMS{% endblock %}
{% block page_title %}Sales Reps{% endblock %}
{% block actions %}
<button class="btn primary" onclick="openRepModal()">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>Add Rep
</button>
{% endblock %}

{% block content %}
<div class="table-wrap">
  <table>
    <thead><tr><th>Name</th><th>Phone</th><th>Email</th><th>Sales</th><th>Revenue</th><th>Comm. Rate</th><th>Earned</th><th></th></tr></thead>
    <tbody id="reps-tbody"><tr><td colspan="8" class="empty-state">Loading...</td></tr></tbody>
  </table>
</div>

<div class="overlay" id="modal-rep">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title" id="rep-modal-title">Add Sales Rep</div>
      <button class="close-x" onclick="closeModal('modal-rep')">x</button>
    </div>
    <div class="form-row cols-2">
      <div class="form-group"><label>First name</label><input id="r-fname"></div>
      <div class="form-group"><label>Last name</label><input id="r-lname"></div>
    </div>
    <div class="form-row cols-2">
      <div class="form-group"><label>Phone</label><input id="r-phone"></div>
      <div class="form-group"><label>Email</label><input id="r-email"></div>
    </div>
    <div class="form-row cols-2">
      <div class="form-group"><label>Commission rate %</label><input type="number" id="r-rate" value="10" step="0.5"></div>
      <div class="form-group"><label>Hire date</label><input type="date" id="r-hiredate"></div>
    </div>
    <div class="modal-footer">
      <button class="btn" onclick="closeModal('modal-rep')">Cancel</button>
      <button class="btn primary" onclick="saveRep()">Save rep</button>
    </div>
  </div>
</div>
{% endblock %}

{% block scripts %}
<script>
let editingRepId = null;

async function loadReps() {
  const list = await apiGet('/reps');
  const tbody = document.getElementById('reps-tbody');
  if (!list.length) { tbody.innerHTML = '<tr><td colspan="8" class="empty-state">No reps yet</td></tr>'; return; }
  tbody.innerHTML = list.map(r => `
    <tr>
      <td style="font-weight:500">${r.full_name}</td>
      <td class="text2">${r.phone || '-'}</td>
      <td style="color:var(--accent-light)">${r.email || '-'}</td>
      <td class="mono">${r.sales_count}</td>
      <td class="mono" style="color:var(--accent-light)">${fmt(r.revenue)}</td>
      <td class="mono">${r.rate}%</td>
      <td class="mono green-text">${fmt(r.commission)}</td>
      <td style="display:flex;gap:4px">
        <button class="btn xs" onclick='editRep(${JSON.stringify(r)})'>Edit</button>
        <button class="btn xs danger" onclick="deleteRep(${r.id})">Del</button>
      </td>
    </tr>`).join('');
}

function openRepModal() {
  editingRepId = null;
  document.getElementById('rep-modal-title').textContent = 'Add Sales Rep';
  ['r-fname','r-lname','r-phone','r-email','r-hiredate'].forEach(id => document.getElementById(id).value = '');
  document.getElementById('r-rate').value = '10';
  openModal('modal-rep');
}

function editRep(r) {
  editingRepId = r.id;
  document.getElementById('rep-modal-title').textContent = 'Edit Sales Rep';
  document.getElementById('r-fname').value = r.fname;
  document.getElementById('r-lname').value = r.lname;
  document.getElementById('r-phone').value = r.phone;
  document.getElementById('r-email').value = r.email;
  document.getElementById('r-rate').value = r.rate;
  document.getElementById('r-hiredate').value = r.hiredate;
  openModal('modal-rep');
}

async function saveRep() {
  const payload = {
    fname: document.getElementById('r-fname').value,
    lname: document.getElementById('r-lname').value,
    phone: document.getElementById('r-phone').value,
    email: document.getElementById('r-email').value,
    rate: parseFloat(document.getElementById('r-rate').value) || 10,
    hiredate: document.getElementById('r-hiredate').value,
  };
  if (!payload.fname) { toast('Please enter a name'); return; }
  if (editingRepId) await apiSend('/reps/' + editingRepId, 'PUT', payload);
  else await apiSend('/reps', 'POST', payload);
  closeModal('modal-rep');
  toast(editingRepId ? 'Rep updated' : 'Rep added');
  loadReps();
}

async function deleteRep(id) {
  if (!confirm('Delete this rep?')) return;
  await apiSend('/reps/' + id, 'DELETE');
  toast('Rep deleted');
  loadReps();
}

loadReps();
</script>
{% endblock %}
""",
    'quotes.html': r"""{% extends "base.html" %}
{% set active = 'quotes' %}
{% block title %}Quotes - Outland DMS{% endblock %}
{% block page_title %}Quotes{% endblock %}

{% block content %}
<div class="tabs">
  <button class="tab active" id="tab-builder" onclick="switchTab('builder')">Quote Builder</button>
  <button class="tab" id="tab-list" onclick="switchTab('list')">Saved Quotes</button>
</div>

<div id="view-builder">
  <div class="grid-2">
    <div class="card">
      <div class="card-header"><span class="card-title">Build quote</span></div>
      <div class="form-row cols-2">
        <div class="form-group"><label>Customer</label>
          <select id="q-customer"><option value="">- Select -</option>
            {% for c in customers %}<option value="{{ c.fname }} {{ c.lname }}">{{ c.fname }} {{ c.lname }}</option>{% endfor %}
          </select>
        </div>
        <div class="form-group"><label>Structure type</label>
          <select id="q-type" onchange="calc()"><option>Barn</option><option>Garage</option><option>Cabin</option><option>Shed</option><option>Utility</option><option>Other</option></select>
        </div>
      </div>
      <div class="form-row cols-2">
        <div class="form-group"><label>Size</label><input id="q-size" value="10x16" placeholder="10x16"></div>
        <div class="form-group"><label>Sale price ($)</label><input type="number" id="q-price" value="5000" step="50" oninput="calc()"></div>
      </div>
      <div class="form-row cols-2">
        <div class="form-group"><label>Profit %</label><input type="number" id="q-profitpct" value="10" step="0.5" oninput="calc()"></div>
        <div class="form-group"><label>Discount ($)</label><input type="number" id="q-discount" value="0" step="50" oninput="calc()"></div>
      </div>
      <div class="form-group"><label>Notes</label><textarea id="q-notes"></textarea></div>
      <div style="display:flex;gap:8px;margin-top:12px">
        <button class="btn primary" onclick="saveQuote()">Save quote</button>
        <button class="btn success" onclick="convertToSale()">Convert to sale</button>
      </div>
    </div>
    <div class="card">
      <div class="card-header"><span class="card-title">Estimate breakdown</span></div>
      <div class="quote-result" id="q-result"></div>
    </div>
  </div>
</div>

<div id="view-list" style="display:none">
  <div class="table-wrap">
    <table>
      <thead><tr><th>#</th><th>Date</th><th>Customer</th><th>Type</th><th>Size</th><th>Sale Price</th><th>Profit</th><th>Rep</th><th>Status</th><th></th></tr></thead>
      <tbody id="quotes-tbody"></tbody>
    </table>
  </div>
</div>
{% endblock %}

{% block scripts %}
<script>
function switchTab(t) {
  document.getElementById('view-builder').style.display = t === 'builder' ? 'block' : 'none';
  document.getElementById('view-list').style.display = t === 'list' ? 'block' : 'none';
  document.getElementById('tab-builder').classList.toggle('active', t === 'builder');
  document.getElementById('tab-list').classList.toggle('active', t === 'list');
  if (t === 'list') loadQuotes();
}

function calc() {
  const price = +document.getElementById('q-price').value || 0;
  const profitPct = +document.getElementById('q-profitpct').value || 0;
  const discount = +document.getElementById('q-discount').value || 0;
  const finalPrice = price - discount;
  const profit = finalPrice * (profitPct / 100);
  document.getElementById('q-result').innerHTML = `
    <div class="quote-line"><span class="text2">Structure</span><span>${document.getElementById('q-type').value} ${document.getElementById('q-size').value}</span></div>
    <div class="quote-line"><span class="text2">Sale price</span><span class="mono">${fmt(price)}</span></div>
    <div class="quote-line"><span class="text2">Discount</span><span class="mono red-text">-${fmt(discount)}</span></div>
    <div class="quote-line"><span class="text2">Final price</span><span class="mono" style="color:var(--accent-light)">${fmt(finalPrice)}</span></div>
    <div class="quote-line"><span style="color:var(--green-light);font-weight:600">Profit (${profitPct}%)</span><span class="mono" style="color:var(--green-light)">${fmt(profit)}</span></div>`;
  return { finalPrice, profit, profitPct };
}

async function saveQuote() {
  const r = calc();
  await apiSend('/quotes', 'POST', {
    customer: document.getElementById('q-customer').value || 'Unnamed',
    type: document.getElementById('q-type').value,
    size: document.getElementById('q-size').value,
    price: Math.round(r.finalPrice), cost: Math.round(r.finalPrice - r.profit),
    profit: Math.round(r.profit), margin: String(r.profitPct),
    rep: '',
    date: new Date().toISOString().slice(0,10),
    status: 'Open', notes: document.getElementById('q-notes').value,
  });
  toast('Quote saved - see Saved Quotes to print');
}

async function convertToSale() {
  const r = calc();
  await apiSend('/sales', 'POST', {
    customer: document.getElementById('q-customer').value,
    rep: '',
    type: document.getElementById('q-type').value,
    size: document.getElementById('q-size').value, status: 'Pending',
    price: Math.round(r.finalPrice), profit: Math.round(r.profit),
    date: new Date().toISOString().slice(0,10),
    notes: document.getElementById('q-notes').value,
  });
  toast('Converted to sale - see Sales tab');
}

async function loadQuotes() {
  const list = await apiGet('/quotes');
  const tbody = document.getElementById('quotes-tbody');
  if (!list.length) { tbody.innerHTML = '<tr><td colspan="10" class="empty-state">No quotes saved</td></tr>'; return; }
  tbody.innerHTML = list.map(q => `
    <tr>
      <td class="mono text3">#Q${q.id}</td>
      <td class="text2">${q.date}</td>
      <td style="font-weight:500">${q.customer}</td>
      <td>${q.type}</td>
      <td class="mono">${q.size}</td>
      <td class="mono" style="color:var(--accent-light)">${fmt(q.price)}</td>
      <td class="mono green-text">${fmt(q.profit)}</td>
      <td>${q.rep || '-'}</td>
      <td><span class="badge ${statusBadge(q.status)}">${q.status}</span></td>
      <td style="display:flex;gap:4px">
        <a class="btn xs" href="/quotes/${q.id}/print" target="_blank">Print</a>
        <button class="btn xs danger" onclick="deleteQuote(${q.id})">Del</button>
      </td>
    </tr>`).join('');
}

async function deleteQuote(id) {
  await apiSend('/quotes/' + id, 'DELETE');
  toast('Quote deleted');
  loadQuotes();
}

calc();
</script>
{% endblock %}
""",
    'analytics.html': r"""{% extends "base.html" %}
{% set active = 'analytics' %}
{% block title %}Dealer Analytics - Outland DMS{% endblock %}
{% block page_title %}Dealer Analytics{% endblock %}

{% block content %}
<div class="grid-2">
  <div class="card">
    <div class="card-header">
      <span class="card-title">Monthly expenses</span>
      <button class="btn xs" onclick="addExpense()">+ Add field</button>
    </div>
    <div style="font-size:12px;color:var(--text2);margin-bottom:10px">
      Add your recurring costs. Use <strong>$</strong> for fixed amounts (Lease,
      Utility) or <strong>%</strong> for costs that scale with commission (Power,
      Insurance, Marketing). Saved once.
    </div>
    <div id="expense-list"></div>
    <button class="btn primary" onclick="saveExpenses()" style="margin-top:10px">Save expenses</button>
  </div>

  <div class="card">
    <div class="card-header">
      <span class="card-title">Break-even</span>
      <select id="a-month" onchange="loadAnalytics()" style="width:auto;padding:6px 10px"></select>
    </div>
    <div id="a-result"><div class="empty-state">Loading...</div></div>
  </div>
</div>

<div class="card">
  <div class="card-header"><span class="card-title">Expense breakdown</span></div>
  <div id="a-breakdown"><div class="empty-state">Enter expenses to see the breakdown.</div></div>
</div>
{% endblock %}

{% block scripts %}
<script>
let expenses = [];

function renderExpenses() {
  const el = document.getElementById('expense-list');
  if (!expenses.length) {
    el.innerHTML = '<div class="text3" style="font-size:12px;padding:8px 0">No expense fields yet. Click "+ Add field".</div>';
    return;
  }
  el.innerHTML = expenses.map((e, i) => `
    <div style="display:flex;gap:8px;align-items:center;margin-bottom:8px">
      <input value="${(e.label||'').replace(/"/g,'&quot;')}" placeholder="Label (e.g. Lease)" style="flex:2" oninput="expenses[${i}].label=this.value">
      <input type="number" value="${e.value||''}" placeholder="0" style="flex:1" oninput="expenses[${i}].value=parseFloat(this.value)||0">
      <select style="flex:0 0 70px" onchange="expenses[${i}].kind=this.value">
        <option value="amount" ${e.kind==='amount'?'selected':''}>$</option>
        <option value="percent" ${e.kind==='percent'?'selected':''}>%</option>
      </select>
      <button class="btn xs danger" onclick="removeExpense(${i})">x</button>
    </div>`).join('');
}

function addExpense() { expenses.push({ label: '', value: 0, kind: 'amount' }); renderExpenses(); }
function removeExpense(i) { expenses.splice(i, 1); renderExpenses(); }

async function saveExpenses() {
  await apiSend('/dealer-settings', 'POST', { expense_items: expenses });
  toast('Expenses saved');
  loadAnalytics();
}

function monthOptions() {
  const sel = document.getElementById('a-month');
  const now = new Date();
  let html = '';
  for (let i = 0; i < 12; i++) {
    const d = new Date(now.getFullYear(), now.getMonth() - i, 1);
    const ym = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0');
    html += `<option value="${ym}">${d.toLocaleString('default', { month: 'long', year: 'numeric' })}</option>`;
  }
  sel.innerHTML = html;
}

async function loadAnalytics() {
  const month = document.getElementById('a-month').value;
  const d = await apiGet('/analytics?month=' + month);
  const el = document.getElementById('a-result');
  const pct = Math.min(d.pct_to_break_even, 100);
  const barColor = d.broke_even ? 'var(--green-light)' : '#fbbf24';
  let headline;
  if (d.expenses === 0) {
    headline = `<div class="stat-value">${fmt(d.commission)}</div><div class="stat-sub">commission earned (add expenses to see break-even)</div>`;
  } else if (d.broke_even) {
    headline = `<div class="stat-value green">+${fmt(d.net)}</div><div class="stat-sub">in profit this month (broke even)</div>`;
  } else {
    headline = `<div class="stat-value amber">${fmt(Math.abs(d.net))}</div><div class="stat-sub">away from breaking even</div>`;
  }
  el.innerHTML = `
    ${headline}
    <div class="rep-bar-bg" style="margin:14px 0 6px"><div class="rep-bar-fill" style="width:${pct}%;background:${barColor}"></div></div>
    <div style="display:flex;justify-content:space-between;font-size:12px;color:var(--text3)">
      <span>${d.pct_to_break_even}% of expenses covered</span><span>${d.sales_count} sales</span>
    </div>
    <div style="margin-top:16px;border-top:1px solid var(--border);padding-top:12px">
      <div style="display:flex;justify-content:space-between;padding:4px 0"><span class="text2">Commission earned</span><span class="mono green-text">${fmt(d.commission)}</span></div>
      <div style="display:flex;justify-content:space-between;padding:4px 0"><span class="text2">Total expenses</span><span class="mono red-text">-${fmt(d.expenses)}</span></div>
      <div style="display:flex;justify-content:space-between;padding:6px 0;border-top:1px solid var(--border);font-weight:600"><span>Net</span><span class="mono" style="color:${d.net>=0?'var(--green-light)':'#f87171'}">${fmt(d.net)}</span></div>
    </div>`;

  // breakdown
  const bd = document.getElementById('a-breakdown');
  if (d.expense_breakdown && d.expense_breakdown.length) {
    bd.innerHTML = `<table>
      <thead><tr><th>Expense</th><th>Type</th><th>This month</th></tr></thead>
      <tbody>${d.expense_breakdown.map(e => `
        <tr>
          <td style="font-weight:500">${e.label || '(unnamed)'}</td>
          <td class="text3">${e.kind==='percent' ? e.value+'% of commission' : 'fixed'}</td>
          <td class="mono red-text">${fmt(e.amount)}</td>
        </tr>`).join('')}
        <tr style="border-top:2px solid var(--border)"><td style="font-weight:600">Total</td><td></td><td class="mono" style="font-weight:600">${fmt(d.expenses)}</td></tr>
      </tbody></table>`;
  } else {
    bd.innerHTML = '<div class="empty-state">Enter expenses to see the breakdown.</div>';
  }
}

(async () => {
  monthOptions();
  try {
    const s = await apiGet('/dealer-settings');
    if (s.expense_items) {
      try { expenses = JSON.parse(s.expense_items); } catch(e) { expenses = []; }
    }
    // migrate legacy single number
    if (!expenses.length && s.monthly_expenses && s.monthly_expenses !== '0') {
      expenses = [{ label: 'Monthly expenses', value: parseFloat(s.monthly_expenses), kind: 'amount' }];
    }
  } catch(e) {}
  renderExpenses();
  loadAnalytics();
})();
</script>
{% endblock %}
""",
    'reports.html': r"""{% extends "base.html" %}
{% set active = 'reports' %}
{% block title %}Reports - Outland DMS{% endblock %}
{% block page_title %}Reports{% endblock %}

{% block content %}
<div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:16px;align-items:center">
  <a class="btn sm {{ 'primary' if period=='all' }}" href="?period=all">All time</a>
  <a class="btn sm {{ 'primary' if period=='this_month' }}" href="?period=this_month">This month</a>
  <a class="btn sm {{ 'primary' if period=='last_month' }}" href="?period=last_month">Last month</a>
  <a class="btn sm {{ 'primary' if period=='last_90' }}" href="?period=last_90">Last 90 days</a>
  <select onchange="if(this.value)location.href='?period=month&month='+this.value" style="width:auto;padding:6px 10px">
    <option value="">Select month...</option>
    {% for m in months_avail %}<option value="{{ m }}" {{ 'selected' if month==m }}>{{ m }}</option>{% endfor %}
  </select>
</div>
{% set max_month = (monthly | map(attribute=1) | max) if monthly else 1 %}
{% set max_type = (by_type.values() | map(attribute='revenue') | max) if by_type else 1 %}


<div class="grid-4">
  <div class="stat-card"><div class="stat-label">Gross Revenue</div><div class="stat-value blue">${{ '{:,.0f}'.format(total_rev) }}</div></div>
  <div class="stat-card"><div class="stat-label">Total Profit</div><div class="stat-value green">${{ '{:,.0f}'.format(total_profit) }}</div><div class="stat-sub">{{ ((total_profit/total_rev*100)|round(1)) if total_rev else 0 }}% margin</div></div>
  <div class="stat-card"><div class="stat-label">Total Sales</div><div class="stat-value">{{ sales_count }}</div></div>
  <div class="stat-card"><div class="stat-label">Avg Sale Value</div><div class="stat-value amber">${{ '{:,.0f}'.format(avg_sale) }}</div></div>
</div>

<div class="grid-2">
  <div class="card">
    <div class="card-header"><span class="card-title">Revenue by structure type</span></div>
    {% set colors = ['#34d07f','#4ade80','#fbbf24','#60a5fa','#f87171','#a78bfa'] %}
    {% for type, data in by_type.items() %}
    <div class="rep-bar-wrap">
      <div class="rep-bar-top">
        <span style="font-weight:500">{{ type }}</span>
        <span class="mono" style="font-size:12px">${{ '{:,.0f}'.format(data.revenue) }}  <span class="green-text">${{ '{:,.0f}'.format(data.profit) }} profit</span></span>
      </div>
      <div class="rep-bar-bg"><div class="rep-bar-fill" style="width:{{ (data.revenue/max_type*100) if max_type else 0 }}%;background:{{ colors[loop.index0 % 6] }}"></div></div>
    </div>
    {% else %}<div class="empty-state">No data</div>{% endfor %}
  </div>

  <div class="card">
    <div class="card-header"><span class="card-title">Monthly revenue trend</span></div>
    {% for month, rev in monthly %}
    <div class="rep-bar-wrap">
      <div class="rep-bar-top"><span class="text2">{{ month }}</span><span class="mono">${{ '{:,.0f}'.format(rev) }}</span></div>
      <div class="rep-bar-bg"><div class="rep-bar-fill" style="width:{{ (rev/max_month*100) if max_month else 0 }}%;background:var(--accent-light)"></div></div>
    </div>
    {% else %}<div class="empty-state">No data</div>{% endfor %}
  </div>
</div>

<div class="card">
  <div class="card-header"><span class="card-title">Dealer analytics - break-even</span></div>
  <div class="grid-2">
    <div>
      <div class="form-group">
        <label>Monthly expenses ($)</label>
        <input type="number" id="da-expenses" step="50" placeholder="e.g. 8000">
        <div style="font-size:10px;color:var(--text3);margin-top:3px">Rent, lot fees, payroll, ads, etc. Saved so you only enter it once.</div>
      </div>
      <button class="btn primary" onclick="saveExpenses()">Save expenses</button>
    </div>
    <div id="da-summary"></div>
  </div>
</div>

<div class="card">
  <div class="card-header"><span class="card-title">Customer map - where your buyers are</span></div>
  <div id="customer-map" style="height:380px;border-radius:8px;overflow:hidden;background:var(--surface2)"></div>
  <div style="font-size:11px;color:var(--text3);margin-top:8px">Each pin is a customer with a known delivery location. Cluster density shows where to focus marketing.</div>
</div>

{% endblock %}

{% block scripts %}
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
  /* hide the leaflet attribution watermark */
  .leaflet-control-attribution{display:none !important}
  .leaflet-container{background:var(--surface2)}
</style>
<script>
async function initMap() {
  const pts = await apiGet('/customer-map');
  const map = L.map('customer-map', { attributionControl:false, zoomControl:true });
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 18 }).addTo(map);
  if (!pts.length) {
    map.setView([33.92, -80.34], 7); // South Carolina default
    return;
  }
  const bounds = [];
  pts.forEach(p => {
    const m = L.circleMarker([p.lat, p.lng], {
      radius: 6 + Math.min(p.purchases * 2, 10),
      color: '#1f7a4d', fillColor: '#34d07f', fillOpacity: 0.7, weight: 2
    }).addTo(map);
    m.bindPopup(`<strong>${p.name}</strong><br>${p.city || ''}${p.state ? ', '+p.state : ''}<br>${p.purchases} purchase(s) - $${Math.round(p.value).toLocaleString()}`);
    bounds.push([p.lat, p.lng]);
  });
  if (bounds.length === 1) map.setView(bounds[0], 10);
  else map.fitBounds(bounds, { padding: [40, 40] });
}

async function loadAnalytics() {
  const d = await apiGet('/dealer-analytics');
  document.getElementById('da-expenses').value = d.monthly_expenses || '';
  const s = document.getElementById('da-summary');
  const brokeEven = d.broke_even;
  s.innerHTML = `
    <div class="stat-card" style="margin-bottom:10px">
      <div class="stat-label">This month's commission (profit)</div>
      <div class="stat-value green">${fmt(d.mtd_commission)}</div>
      <div class="stat-sub">from ${fmt(d.mtd_revenue)} in sales</div>
    </div>
    <div class="stat-card" style="border-left:3px solid ${brokeEven ? 'var(--green-light)' : '#f87171'}">
      <div class="stat-label">${brokeEven ? 'Profit above break-even' : 'Left to break even'}</div>
      <div class="stat-value" style="color:${brokeEven ? 'var(--green-light)' : '#f87171'}">${fmt(brokeEven ? d.net : d.remaining)}</div>
      <div class="stat-sub">${brokeEven ? 'You are in the profit this month' : 'more commission needed this month'}</div>
    </div>`;
}

async function saveExpenses() {
  await apiSend('/dealer-analytics', 'POST', { monthly_expenses: document.getElementById('da-expenses').value });
  toast('Expenses saved');
  loadAnalytics();
}

loadAnalytics();

initMap();
</script>
{% endblock %}
""",
    'gen_settings.html': r"""{% extends "base.html" %}
{% set active = 'gen_settings' %}
{% block title %}Settings - Outland DMS{% endblock %}
{% block page_title %}Settings{% endblock %}

{% block content %}
<div class="card" style="max-width:520px">
  <div class="card-header"><span class="card-title">Dealership you work for</span></div>
  <div style="font-size:12px;color:var(--text2);margin-bottom:10px">Leads you submit go to this dealership.</div>
  <div class="form-group">
    <label>Dealership</label>
    <select id="s-dealership">
      {% for d in dealerships %}
      <option value="{{ d.id }}" {{ 'selected' if d.id == current_user.dealership_id }}>{{ d.name }}</option>
      {% endfor %}
    </select>
  </div>
  <button class="btn primary" onclick="saveDealership()">Save dealership</button>
</div>

<div class="card" style="max-width:520px">
  <div class="card-header"><span class="card-title">Appearance</span></div>
  <div class="form-group">
    <label>Theme</label>
    <select id="s-theme" onchange="setTheme(this.value)">
      <option value="dark">Dark</option>
      <option value="light">Light</option>
      <option value="blue">Blue</option>
      <option value="gray">Gray</option>
      <option value="red">Red</option>
    </select>
  </div>
  <div class="text3" style="font-size:12px">Theme is saved on this device.</div>
</div>
{% endblock %}

{% block scripts %}
<script>
async function saveDealership() {
  const did = document.getElementById('s-dealership').value;
  try {
    const res = await fetch('/api/gen/dealership', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ dealership_id: parseInt(did, 10) })
    });
    const data = await res.json();
    if (!res.ok) { toast(data.error || 'Could not save'); return; }
    toast('Dealership saved');
  } catch (e) { toast('Could not save'); }
}

function setTheme(t) {
  document.body.setAttribute('data-theme', t);
  try { localStorage.setItem('theme', t); } catch (e) {}
}
(function () {
  let t = 'dark';
  try { t = localStorage.getItem('theme') || 'dark'; } catch (e) {}
  document.getElementById('s-theme').value = t;
  document.body.setAttribute('data-theme', t);
})();
</script>
{% endblock %}
""",
    'inventory.html': r"""{% extends "base.html" %}
{% set active = 'inventory' %}
{% block title %}Inventory - Outland DMS{% endblock %}
{% block page_title %}Inventory{% endblock %}
{% block actions %}
<a class="btn" href="{{ url_for('api.export_inventory') }}">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:13px;height:13px"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>Export .txt
</a>
{% if current_user.is_admin %}
<button class="btn success" onclick="syncWebsite()">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:13px;height:13px"><path d="M23 4v6h-6M1 20v-6h6"/><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"/></svg>Sync website
</button>
<button class="btn" onclick="openModal('modal-inv-import')">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:13px;height:13px"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>Import .txt
</button>
{% endif %}
<button class="btn primary" onclick="openInvModal()">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>Add Item
</button>
{% endblock %}

{% block content %}
<div class="table-wrap" style="overflow-x:auto">
  <table style="min-width:920px">
    <thead><tr><th>Stock #</th><th>Building</th><th>Size</th><th>Condition</th><th>60mo</th><th>48mo</th><th>36mo</th><th>List Price</th><th>Date Built</th><th>Status</th><th></th></tr></thead>
    <tbody id="inv-tbody"><tr><td colspan="11" class="empty-state">Loading...</td></tr></tbody>
  </table>
</div>

<div class="overlay" id="modal-inv">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title" id="inv-modal-title">Add Inventory Item</div>
      <button class="close-x" onclick="closeModal('modal-inv')">x</button>
    </div>
    <div class="form-row cols-2">
      <div class="form-group"><label>Building name</label><input id="i-name" placeholder="Metal Lofted Barn 10x16"></div>
      <div class="form-group"><label>Size</label><input id="i-size" placeholder="10x16"></div>
    </div>
    <div class="form-row cols-2">
      <div class="form-group"><label>Type</label>
        <select id="i-type"><option>Barn</option><option>Garage</option><option>Shed</option><option>Cabin</option><option>Utility</option><option>Other</option></select>
      </div>
      <div class="form-group"><label>Condition</label>
        <select id="i-cond"><option>new</option><option>used</option></select>
      </div>
    </div>
    <div class="form-row cols-3">
      <div class="form-group"><label>60 month down ($)</label><input type="number" id="i-rto60" step="1"></div>
      <div class="form-group"><label>48 month down ($)</label><input type="number" id="i-rto48" step="1"></div>
      <div class="form-group"><label>36 month down ($)</label><input type="number" id="i-rto36" step="1"></div>
    </div>
    <div class="form-row cols-3">
      <div class="form-group"><label>List price ($)</label><input type="number" id="i-price" step="0.01"></div>
      <div class="form-group"><label>Date built</label><input type="date" id="i-datebuilt"></div>
      <div class="form-group"><label>Status</label>
        <select id="i-status"><option>Available</option><option>Reserved</option><option>Sold</option><option>delivered</option></select>
      </div>
    </div>
    <div class="form-row"><div class="form-group"><label>Notes</label><textarea id="i-notes"></textarea></div></div>
    <div class="modal-footer">
      <button class="btn" onclick="closeModal('modal-inv')">Cancel</button>
      <button class="btn primary" onclick="saveInv()">Save item</button>
    </div>
  </div>
</div>

<div class="overlay" id="modal-inv-import">
  <div class="modal modal-lg">
    <div class="modal-header">
      <div class="modal-title">Import inventory from Shed Suite</div>
      <button class="close-x" onclick="closeModal('modal-inv-import')">x</button>
    </div>
    <div style="font-size:12px;color:var(--text2);margin-bottom:10px">
      In Shed Suite, open your inventory list and use <strong>Copy to clipboard</strong>,
      then paste it below. Include the header row. Prices are read in cents
      automatically. Delivered (sold) items are skipped by default.
    </div>
    <div class="form-group">
      <label>Paste inventory data</label>
      <textarea id="inv-import-text" rows="8" placeholder="Building Image    Building    Size    Condition ... (paste the whole table here)"></textarea>
    </div>
    <div class="form-row cols-2">
      <div class="form-group">
        <label>Mode</label>
        <select id="inv-import-mode">
          <option value="replace">Replace all current inventory</option>
          <option value="append">Add to current inventory</option>
        </select>
      </div>
      <div class="form-group">
        <label>Include sold/delivered?</label>
        <select id="inv-import-sold">
          <option value="0">No - current stock only</option>
          <option value="1">Yes - include delivered</option>
        </select>
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn" onclick="closeModal('modal-inv-import')">Cancel</button>
      <button class="btn primary" onclick="importInventory()">Import inventory</button>
    </div>
  </div>
</div>

{% endblock %}

{% block scripts %}
<script>
let editingInvId = null;

async function loadInventory() {
  const list = await apiGet('/inventory');
  const tbody = document.getElementById('inv-tbody');
  if (!list.length) { tbody.innerHTML = '<tr><td colspan="11" class="empty-state">No inventory items</td></tr>'; return; }
  tbody.innerHTML = list.map(i => {
    const condBadge = i.condition === 'used' ? 'badge-amber' : 'badge-green';
    return `<tr>
      <td class="mono text3">INV-${String(i.id).padStart(3,'0')}</td>
      <td style="font-weight:500;max-width:240px">
        <div style="display:flex;align-items:center;gap:8px">
          ${i.image_url ? `<img src="${i.image_url}" style="width:42px;height:32px;object-fit:cover;border-radius:4px;border:1px solid var(--border2)" onerror="this.style.display='none'">` : ''}
          <span>${i.name || i.type}</span>
        </div>
      </td>
      <td class="mono">${i.size}</td>
      <td><span class="badge ${condBadge}">${i.condition}</span></td>
      <td class="mono text2">${i.rto_60 ? '$'+i.rto_60 : '-'}</td>
      <td class="mono text2">${i.rto_48 ? '$'+i.rto_48 : '-'}</td>
      <td class="mono text2">${i.rto_36 ? '$'+i.rto_36 : '-'}</td>
      <td class="mono" style="color:var(--accent-light)">${fmt(i.price)}</td>
      <td class="text3">${i.datebuilt || '-'}</td>
      <td><span class="badge ${statusBadge(i.status)}">${i.status}</span></td>
      <td style="display:flex;gap:4px">
        <button class="btn xs" onclick='editInv(${JSON.stringify(i)})'>Edit</button>
        <button class="btn xs danger" onclick="deleteInv(${i.id})">Del</button>
      </td>
    </tr>`;
  }).join('');
}

function openInvModal() {
  editingInvId = null;
  document.getElementById('inv-modal-title').textContent = 'Add Inventory Item';
  ['i-name','i-size','i-rto60','i-rto48','i-rto36','i-price','i-datebuilt','i-notes'].forEach(id => document.getElementById(id).value = '');
  document.getElementById('i-type').value = 'Barn';
  document.getElementById('i-cond').value = 'new';
  document.getElementById('i-status').value = 'Available';
  openModal('modal-inv');
}

function editInv(i) {
  editingInvId = i.id;
  document.getElementById('inv-modal-title').textContent = 'Edit Item';
  document.getElementById('i-name').value = i.name;
  document.getElementById('i-type').value = i.type;
  document.getElementById('i-size').value = i.size;
  document.getElementById('i-cond').value = i.condition;
  document.getElementById('i-rto60').value = i.rto_60 || '';
  document.getElementById('i-rto48').value = i.rto_48 || '';
  document.getElementById('i-rto36').value = i.rto_36 || '';
  document.getElementById('i-price').value = i.price;
  document.getElementById('i-datebuilt').value = i.datebuilt;
  document.getElementById('i-status').value = i.status;
  document.getElementById('i-notes').value = i.notes;
  openModal('modal-inv');
}

async function saveInv() {
  const payload = {
    name: document.getElementById('i-name').value,
    type: document.getElementById('i-type').value,
    size: document.getElementById('i-size').value,
    condition: document.getElementById('i-cond').value,
    rto_60: parseFloat(document.getElementById('i-rto60').value) || 0,
    rto_48: parseFloat(document.getElementById('i-rto48').value) || 0,
    rto_36: parseFloat(document.getElementById('i-rto36').value) || 0,
    price: parseFloat(document.getElementById('i-price').value) || 0,
    datebuilt: document.getElementById('i-datebuilt').value,
    status: document.getElementById('i-status').value,
    notes: document.getElementById('i-notes').value,
  };
  if (editingInvId) await apiSend('/inventory/' + editingInvId, 'PUT', payload);
  else await apiSend('/inventory', 'POST', payload);
  closeModal('modal-inv');
  toast(editingInvId ? 'Item updated' : 'Item added');
  loadInventory();
}

async function deleteInv(id) {
  if (!confirm('Delete this item?')) return;
  await apiSend('/inventory/' + id, 'DELETE');
  toast('Item deleted');
  loadInventory();
}


async function syncWebsite() {
  if (!confirm('Pull live inventory from your website? This replaces current inventory.')) return;
  toast('Syncing from website...');
  try {
    const res = await fetch('/api/sync-website', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({})
    });
    const data = await res.json();
    if (!res.ok) { toast(data.error || 'Sync failed - set your website URL in Settings'); return; }
    toast(`Synced ${data.added} items from website`);
    loadInventory();
  } catch(e) { toast('Sync failed'); }
}


async function syncWebsite() {
  if (!confirm('Replace current inventory with live listings from your website?')) return;
  toast('Syncing from website...');
  try {
    const res = await fetch('/api/sync-website', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{}'
    });
    const data = await res.json();
    if (!res.ok) { toast(data.error || 'Sync failed'); return; }
    toast(`Synced ${data.added} item(s) from website`);
    loadInventory();
  } catch(e) { toast('Sync failed - check your website URL in Settings'); }
}

async function importInventory() {
  const text = document.getElementById('inv-import-text').value.trim();
  if (!text) { toast('Paste your inventory data first'); return; }
  const mode = document.getElementById('inv-import-mode').value;
  const sold = document.getElementById('inv-import-sold').value;
  try {
    const res = await fetch(`/api/import-inventory?mode=${mode}&include_sold=${sold}`, {
      method: 'POST',
      headers: { 'Content-Type': 'text/plain' },
      body: text,
    });
    const data = await res.json();
    if (!res.ok) { toast(data.error || 'Import failed'); return; }
    closeModal('modal-inv-import');
    document.getElementById('inv-import-text').value = '';
    toast(`Imported ${data.added} item(s)`);
    loadInventory();
  } catch (e) {
    toast('Import failed - check the pasted data');
  }
}

loadInventory();
</script>
{% endblock %}
""",
    'sales.html': r"""{% extends "base.html" %}
{% set active = 'sales' %}
{% block title %}Sales - Outland DMS{% endblock %}
{% block page_title %}Sales{% endblock %}
{% block actions %}
<button class="btn" onclick="document.getElementById('invoice-file').click()">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:13px;height:13px"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>Upload invoice PDF
</button>
<input type="file" id="invoice-file" accept="application/pdf" style="display:none" onchange="uploadInvoice(this)">
<button class="btn primary" onclick="openSaleModal()">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>New Sale
</button>
{% endblock %}

{% block content %}
<div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:14px">
  <div class="search-bar">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
    <input type="text" id="f-search" placeholder="Search..." oninput="loadSales()" style="width:160px">
  </div>
  <select id="f-month" class="filter-select" onchange="loadSales()"><option value="">All months</option></select>
  <select id="f-rep" class="filter-select" onchange="loadSales()"><option value="">All reps</option></select>
  <select id="f-sort" class="filter-select" onchange="loadSales()">
    <option value="date-desc">Newest first</option>
    <option value="date-asc">Oldest first</option>
    <option value="price-desc">Price: High -> Low</option>
    <option value="price-asc">Price: Low -> High</option>
    <option value="profit-desc">Profit: High -> Low</option>
    <option value="profit-asc">Profit: Low -> High</option>
  </select>
  <button class="btn sm" onclick="clearFilters()">Clear</button>
</div>

<div class="table-wrap">
  <table>
    <thead><tr><th>ID</th><th>Date</th><th>Customer</th><th>Type</th><th>Size</th><th>Sale Price</th><th>Profit</th><th>Rep</th><th>Status</th><th></th></tr></thead>
    <tbody id="sales-tbody"><tr><td colspan="10" class="empty-state">Loading...</td></tr></tbody>
  </table>
</div>

<!-- Sale modal -->
<div class="overlay" id="modal-sale">
  <div class="modal modal-lg">
    <div class="modal-header">
      <div class="modal-title" id="sale-modal-title">New Sale</div>
      <button class="close-x" onclick="closeModal('modal-sale')">x</button>
    </div>
    <input type="hidden" id="s-id">
    <div class="form-row cols-2">
      <div class="form-group"><label>Category</label>
        <select id="s-category" onchange="onCategoryChange()">
          <option value="Shed">Shed / Wood Building</option>
          <option value="Steel">Steel Building / Carport</option>
        </select>
      </div>
      <div class="form-group"><label>Customer</label>
        <select id="s-customer">
          <option value="">- Select -</option>
          {% for c in customers %}<option value="{{ c.fname }} {{ c.lname }}">{{ c.fname }} {{ c.lname }}</option>{% endfor %}
        </select>
      </div>
    </div>
    <div class="form-row cols-2">
      <div class="form-group"><label>Sales rep</label>
        <select id="s-rep">
          <option value="">- Select -</option>
          {% for r in reps %}<option value="{{ r.fname }} {{ r.lname }}">{{ r.fname }} {{ r.lname }}</option>{% endfor %}
        </select>
      </div>
      <div class="form-group"><label>Status</label>
        <select id="s-status"><option>Pending</option><option>Confirmed</option><option>Delivered</option><option>Cancelled</option></select>
      </div>
    </div>

    <!-- SHED type selector -->
    <div class="form-row cols-2" id="shed-type-row">
      <div class="form-group"><label>Structure type</label>
        <select id="s-type"><option>Barn</option><option>Garage</option><option>Cabin</option><option>Shed</option><option>Utility</option><option>Metal Lofted Barn</option><option>Single Lofted Barn</option><option>Lofted Barn</option><option>Side Utility</option><option>Tru-Valu Utility</option><option>Metal Utility</option><option>Garden Shed</option><option>Mini Tack Room</option><option>Other</option></select>
      </div>
      <div class="form-group"><label>Size</label><input id="s-size" placeholder="10x16"></div>
    </div>

    <!-- STEEL type selector -->
    <div id="steel-fields" style="display:none">
      <div class="form-row cols-3">
        <div class="form-group"><label>Steel type</label>
          <select id="s-type-steel"><option>Steel Building</option><option>Carport</option><option>RV Cover</option><option>Garage</option><option>Barn</option><option>Utility Carport</option><option>Other</option></select>
        </div>
        <div class="form-group"><label>Size (W x L)</label><input id="s-size-steel" placeholder="24x30"></div>
        <div class="form-group"><label>Height</label><input id="s-height" placeholder="9 ft"></div>
      </div>
    </div>

    <div class="form-row cols-2">
      <div class="form-group"><label id="price-label">Sale price ($)</label><input type="number" id="s-price" step="0.01" oninput="autoProfit()"></div>
      <div class="form-group" id="deposit-group" style="display:none"><label>Deposit ($)</label><input type="number" id="s-deposit" step="0.01"></div>
      <div class="form-group"><label>Date</label><input type="date" id="s-date"></div>
    </div>

    <div class="form-row cols-2">
      <div class="form-group"><label>Profit ($)</label><input type="number" id="s-profit" step="0.01"></div>
      <div class="form-group">
        <label id="margin-label">Auto-calc profit</label>
        <div style="display:flex;align-items:center;gap:8px;padding-top:4px">
          <label style="text-transform:none;letter-spacing:0;font-size:11px;color:var(--text3);display:flex;align-items:center;gap:6px">
            <input type="checkbox" id="s-auto" style="width:auto" checked onchange="autoProfit()"> Auto
          </label>
          <input type="number" id="s-margin" value="10" step="0.1" style="width:70px" oninput="autoProfit()" title="Margin %">
          <span class="text3" style="font-size:12px">% margin</span>
        </div>
      </div>
    </div>

    <div class="form-row cols-2">
      <div class="form-group"><label>Serial # <span class="text3" id="serial-opt" style="font-size:10px">(optional)</span></label><input id="s-serial" placeholder="SMQ-Z6-..."></div>
      <div class="form-group"><label>Notes</label><input id="s-notes"></div>
    </div>
    <div class="modal-footer">
      <button class="btn" onclick="closeModal('modal-sale')">Cancel</button>
      <button class="btn primary" onclick="saveSale()">Save sale</button>
    </div>
  </div>
</div>
{% endblock %}

{% block scripts %}
<script>
let editingSaleId = null;

function autoProfit() {
  if (document.getElementById('s-auto').checked) {
    const price = parseFloat(document.getElementById('s-price').value) || 0;
    document.getElementById('s-profit').value = (price * 0.10).toFixed(2);
  }
}

function populateMonthRep(sales) {
  const months = [...new Set(sales.map(s => s.date ? s.date.slice(0,7) : null).filter(Boolean))].sort().reverse();
  const reps = [...new Set(sales.map(s => s.rep).filter(Boolean))].sort();
  const mSel = document.getElementById('f-month'), rSel = document.getElementById('f-rep');
  const mCur = mSel.value, rCur = rSel.value;
  if (mSel.options.length <= 1) {
    mSel.innerHTML = '<option value="">All months</option>' + months.map(m => {
      const d = new Date(m + '-01');
      return `<option value="${m}">${d.toLocaleString('default',{month:'long',year:'numeric'})}</option>`;
    }).join('');
    mSel.value = mCur;
  }
  if (rSel.options.length <= 1) {
    rSel.innerHTML = '<option value="">All reps</option>' + reps.map(r => `<option value="${r}">${r}</option>`).join('');
    rSel.value = rCur;
  }
}

async function loadSales() {
  const params = new URLSearchParams({
    search: document.getElementById('f-search').value,
    month: document.getElementById('f-month').value,
    rep: document.getElementById('f-rep').value,
    sort: document.getElementById('f-sort').value,
  });
  const sales = await apiGet('/sales?' + params);
  populateMonthRep(await apiGet('/sales'));
  renderSales(sales);
}

function renderSales(sales) {
  const tbody = document.getElementById('sales-tbody');
  if (!sales.length) { tbody.innerHTML = '<tr><td colspan="10" class="empty-state">No sales match your filters</td></tr>'; return; }
  tbody.innerHTML = sales.map(s => `
    <tr>
      <td class="mono text3">{{ invoice_prefix }}-${String(s.id).padStart(4,'0')}</td>
      <td class="text2">${s.date}</td>
      <td style="font-weight:500">${s.customer}</td>
      <td>${s.category === 'Steel' ? '<span class="badge" style="background:#3b4d61;color:#cfe2f5">Steel</span> ' : ''}${s.type}</td>
      <td class="mono">${s.size}${s.height ? ' x '+s.height : ''}</td>
      <td class="mono" style="color:var(--accent-light)">${fmt(s.price)}</td>
      <td class="mono green-text">${fmt(s.profit)}</td>
      <td>${s.rep || '-'}</td>
      <td><span class="badge ${statusBadge(s.status)}">${s.status}</span></td>
      <td style="display:flex;gap:4px">
        <button class="btn xs" onclick='editSale(${JSON.stringify(s)})'>Edit</button>
        <button class="btn xs danger" onclick="deleteSale(${s.id})">Del</button>
      </td>
    </tr>`).join('');
}

function clearFilters() {
  document.getElementById('f-search').value = '';
  document.getElementById('f-month').value = '';
  document.getElementById('f-rep').value = '';
  document.getElementById('f-sort').value = 'date-desc';
  loadSales();
}

function onCategoryChange() {
  const cat = document.getElementById('s-category').value;
  const steel = cat === 'Steel';
  document.getElementById('steel-fields').style.display = steel ? 'block' : 'none';
  document.getElementById('shed-type-row').style.display = steel ? 'none' : 'flex';
  document.getElementById('deposit-group').style.display = steel ? 'block' : 'none';
  document.getElementById('serial-opt').style.display = steel ? 'inline' : 'none';
  // sheds default to 10% and lock; steel lets you type the margin
  const marginInput = document.getElementById('s-margin');
  if (steel) {
    document.getElementById('margin-label').textContent = 'Supplier margin';
  } else {
    document.getElementById('margin-label').textContent = 'Auto-calc profit';
    marginInput.value = '10';
  }
  autoProfit();
}

function autoProfit() {
  if (!document.getElementById('s-auto').checked) return;
  const price = parseFloat(document.getElementById('s-price').value) || 0;
  const margin = parseFloat(document.getElementById('s-margin').value) || 0;
  document.getElementById('s-profit').value = (price * margin / 100).toFixed(2);
}

function currentType() {
  return document.getElementById('s-category').value === 'Steel'
    ? document.getElementById('s-type-steel').value
    : document.getElementById('s-type').value;
}
function currentSize() {
  return document.getElementById('s-category').value === 'Steel'
    ? document.getElementById('s-size-steel').value
    : document.getElementById('s-size').value;
}

function openSaleModal() {
  editingSaleId = null;
  document.getElementById('sale-modal-title').textContent = 'New Sale';
  document.getElementById('s-id').value = '';
  ['s-size','s-size-steel','s-height','s-price','s-deposit','s-profit','s-serial','s-notes'].forEach(id => document.getElementById(id).value = '');
  document.getElementById('s-customer').value = '';
  document.getElementById('s-rep').value = '';
  document.getElementById('s-status').value = 'Pending';
  document.getElementById('s-category').value = 'Shed';
  document.getElementById('s-margin').value = '10';
  document.getElementById('s-auto').checked = true;
  document.getElementById('s-date').value = new Date().toISOString().slice(0,10);
  onCategoryChange();
  openModal('modal-sale');
}

function editSale(s) {
  editingSaleId = s.id;
  document.getElementById('sale-modal-title').textContent = 'Edit Sale';
  document.getElementById('s-customer').value = s.customer;
  document.getElementById('s-rep').value = s.rep;
  document.getElementById('s-category').value = s.category || 'Shed';
  document.getElementById('s-status').value = s.status;
  document.getElementById('s-price').value = s.price;
  document.getElementById('s-deposit').value = s.deposit || '';
  document.getElementById('s-profit').value = s.profit;
  document.getElementById('s-serial').value = s.serial || '';
  document.getElementById('s-date').value = s.date;
  document.getElementById('s-notes').value = s.notes || '';
  document.getElementById('s-auto').checked = false;
  // margin from existing price/profit
  document.getElementById('s-margin').value = s.margin || (s.price ? (s.profit / s.price * 100).toFixed(1) : 10);
  onCategoryChange();
  if ((s.category || 'Shed') === 'Steel') {
    document.getElementById('s-type-steel').value = s.type;
    document.getElementById('s-size-steel').value = s.size;
    document.getElementById('s-height').value = s.height || '';
  } else {
    document.getElementById('s-type').value = s.type;
    document.getElementById('s-size').value = s.size;
  }
  openModal('modal-sale');
}

async function saveSale() {
  const payload = {
    customer: document.getElementById('s-customer').value,
    rep: document.getElementById('s-rep').value,
    category: document.getElementById('s-category').value,
    type: currentType(),
    size: currentSize(),
    height: document.getElementById('s-height').value,
    status: document.getElementById('s-status').value,
    price: parseFloat(document.getElementById('s-price').value) || 0,
    deposit: parseFloat(document.getElementById('s-deposit').value) || 0,
    profit: parseFloat(document.getElementById('s-profit').value) || 0,
    date: document.getElementById('s-date').value,
    serial: document.getElementById('s-serial').value,
    notes: document.getElementById('s-notes').value,
  };
  try {
    if (editingSaleId) await apiSend('/sales/' + editingSaleId, 'PUT', payload);
    else await apiSend('/sales', 'POST', payload);
    closeModal('modal-sale');
    toast(editingSaleId ? 'Sale updated' : 'Sale saved');
    loadSales();
  } catch (e) { toast(e.message); }
}

async function deleteSale(id) {
  if (!confirm('Delete this sale?')) return;
  await apiSend('/sales/' + id, 'DELETE');
  toast('Sale deleted');
  loadSales();
}


async function uploadInvoice(input) {
  const file = input.files[0];
  if (!file) return;
  input.value = '';
  toast('Reading invoice...');
  const fd = new FormData();
  fd.append('file', file);
  try {
    const res = await fetch('/api/import-invoice', { method: 'POST', body: fd });
    const data = await res.json();
    if (!res.ok) { toast(data.error || 'Could not read invoice'); return; }
    const p = data.parsed;
    toast('Sale created: ' + (p.customer_name || 'customer') + (p.subtotal ? ' - $' + p.subtotal.toLocaleString() : ''));
    loadSales();
  } catch(e) { toast('Invoice upload failed'); }
}

loadSales();
</script>
{% endblock %}
""",
    'leads.html': r"""{% extends "base.html" %}
{% set active = 'leads' %}
{% block title %}Lead Tracker - Outland DMS{% endblock %}
{% block page_title %}Lead Tracker{% endblock %}
{% block actions %}
<button class="btn primary" onclick="openLeadModal()">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>Add Lead
</button>
{% endblock %}

{% block content %}
<!-- NOTIFICATIONS / INBOX -->
<div class="card" id="inbox-card" style="display:none">
  <div class="card-header">
    <span class="card-title">Email activity <span id="unread-pill" class="badge badge-red" style="display:none"></span></span>
    <button class="btn xs" onclick="loadThreads()">Refresh</button>
  </div>
  <div id="threads"></div>
</div>

<div class="grid-4" id="lead-stats"></div>

<div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:14px" id="status-filters">
  {% for s in ['All','New','Contacted','Hot','Follow Up','Won','Lost'] %}
  <button class="btn sm filter-btn{{ ' primary' if s=='All' }}" data-status="{{ s }}" onclick="filterStatus('{{ s }}')">{{ s }}</button>
  {% endfor %}
</div>

<div class="table-wrap">
  <table>
    <thead><tr><th>Name</th><th>Contact</th><th>Location</th><th>Wants</th><th>Budget</th><th>Source</th><th>Follow-up</th><th>Status</th><th></th></tr></thead>
    <tbody id="leads-tbody"><tr><td colspan="9" class="empty-state">Loading...</td></tr></tbody>
  </table>
</div>

<div class="overlay" id="modal-email">
  <div class="modal modal-lg">
    <div class="modal-header">
      <div class="modal-title" id="email-title">Email lead</div>
      <button class="close-x" onclick="closeModal('modal-email')">x</button>
    </div>
    <div id="email-history" style="max-height:200px;overflow-y:auto;background:var(--surface2);border-radius:8px;padding:10px;margin-bottom:10px;font-size:12px"></div>
    <div class="form-group"><label>To</label><input id="email-to" readonly></div>
    <div class="form-group"><label>Subject</label><input id="email-subject" placeholder="Following up on your building"></div>
    <div class="form-group"><label>Message</label><textarea id="email-body" rows="5"></textarea></div>
    <div class="modal-footer">
      <button class="btn" onclick="closeModal('modal-email')">Cancel</button>
      <button class="btn primary" onclick="sendEmail()">Log & open email</button>
    </div>
    <div style="font-size:11px;color:var(--text3);margin-top:6px">This logs the email and opens it in your mail app to send. Automatic sending can be enabled later with a mail service.</div>
  </div>
</div>

<div class="overlay" id="modal-lead">
  <div class="modal modal-lg">
    <div class="modal-header">
      <div class="modal-title" id="lead-modal-title">Add Lead</div>
      <button class="close-x" onclick="closeModal('modal-lead')">x</button>
    </div>
    <input type="hidden" id="l-id">
    <div class="form-row cols-2">
      <div class="form-group"><label>Name</label><input id="l-name"></div>
      <div class="form-group"><label>Phone</label><input id="l-phone"></div>
    </div>
    <div class="form-row cols-2">
      <div class="form-group"><label>Email</label><input id="l-email"></div>
      <div class="form-group"><label>Source</label>
        <select id="l-source"><option>Facebook Marketplace</option><option>Walk-in</option><option>Referral</option><option>Website</option><option>Phone</option><option>Drive-by</option><option>Other</option></select>
      </div>
    </div>
    <div class="form-row cols-3">
      <div class="form-group"><label>City</label><input id="l-city"></div>
      <div class="form-group"><label>State</label><input id="l-state"></div>
      <div class="form-group"><label>Zip</label><input id="l-zip"></div>
    </div>
    <div class="form-row cols-3">
      <div class="form-group"><label>Interested in (style)</label>
        <select id="l-type"><option value="">-</option><option>Barn</option><option>Garage</option><option>Cabin</option><option>Shed</option><option>Utility</option><option>Lofted Barn</option><option>Side Utility</option><option>Garden Shed</option><option>Other</option></select>
      </div>
      <div class="form-group"><label>Size</label><input id="l-size" placeholder="10x16"></div>
      <div class="form-group"><label>Budget ($)</label><input type="number" id="l-budget" step="100"></div>
    </div>
    <div class="form-row cols-2">
      <div class="form-group"><label>Status</label>
        <select id="l-status"><option>New</option><option>Contacted</option><option>Hot</option><option>Follow Up</option><option>Won</option><option>Lost</option></select>
      </div>
      <div class="form-group"><label>Follow-up date</label><input type="date" id="l-followup"></div>
    </div>
    <div class="form-row"><div class="form-group"><label>Notes</label><textarea id="l-notes"></textarea></div></div>
    <div class="modal-footer">
      <button class="btn" onclick="closeModal('modal-lead')">Cancel</button>
      <button class="btn success" id="l-convert-btn" onclick="convertLead()" style="display:none">Convert to customer</button>
      <button class="btn primary" onclick="saveLead()">Save lead</button>
    </div>
  </div>
</div>

<div class="overlay" id="modal-linksale">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title">Link lead to a sale</div>
      <button class="close-x" onclick="closeModal('modal-linksale')">x</button>
    </div>
    <div style="font-size:12px;color:var(--text2);margin-bottom:10px">
      Marking this lead <strong>Won</strong> and linking a sale pays the lead
      generator their commission on the sale subtotal.
    </div>
    <input type="hidden" id="ls-lead-id">
    <div class="form-group">
      <label>Link to an existing sale</label>
      <select id="ls-sale"><option value="">- Select a sale -</option></select>
    </div>
    <div style="text-align:center;font-size:11px;color:var(--text3);margin:6px 0">- or -</div>
    <div class="form-group">
      <label>Enter sale subtotal manually ($)</label>
      <input type="number" id="ls-subtotal" step="0.01" placeholder="0.00">
    </div>
    <div class="modal-footer">
      <button class="btn" onclick="closeModal('modal-linksale')">Cancel</button>
      <button class="btn primary" onclick="saveLinkSale()">Mark Won & pay generator</button>
    </div>
  </div>
</div>

{% endblock %}

{% block scripts %}
<script>
let editingLeadId = null;
let currentStatus = 'All';

const leadBadge = s => ({
  'New':'badge-blue','Contacted':'badge-gray','Hot':'badge-red',
  'Follow Up':'badge-amber','Won':'badge-green','Lost':'badge-gray'
}[s] || 'badge-gray');

async function loadLeads() {
  const all = await apiGet('/leads');
  // stats
  const counts = {New:0,Contacted:0,Hot:0,'Follow Up':0,Won:0,Lost:0};
  all.forEach(l => { if (counts[l.status] !== undefined) counts[l.status]++; });
  document.getElementById('lead-stats').innerHTML = `
    <div class="stat-card"><div class="stat-label">Total Leads</div><div class="stat-value blue">${all.length}</div></div>
    <div class="stat-card"><div class="stat-label">Hot</div><div class="stat-value" style="color:#f87171">${counts.Hot}</div></div>
    <div class="stat-card"><div class="stat-label">Follow Up</div><div class="stat-value amber">${counts['Follow Up']}</div></div>
    <div class="stat-card"><div class="stat-label">Won</div><div class="stat-value green">${counts.Won}</div></div>`;

  const list = currentStatus === 'All' ? all : all.filter(l => l.status === currentStatus);
  const tbody = document.getElementById('leads-tbody');
  if (!list.length) { tbody.innerHTML = '<tr><td colspan="9" class="empty-state">No leads here yet</td></tr>'; return; }
  tbody.innerHTML = list.map(l => `
    <tr>
      <td style="font-weight:500">${l.name || '-'}</td>
      <td class="text2">${l.phone || ''}${l.email ? '<br>'+l.email : ''}</td>
      <td class="text2">${[l.city, l.state].filter(Boolean).join(', ') || '-'}</td>
      <td>${[l.interest_type, l.interest_size].filter(Boolean).join(' ') || '-'}</td>
      <td class="mono">${l.budget ? fmt(l.budget) : '-'}</td>
      <td class="text3">${l.generator ? '<span class="badge badge-blue">'+l.generator+'</span>' : (l.source || '-')}</td>
      <td class="text2">${l.followup_date || '-'}</td>
      <td><span class="badge ${leadBadge(l.status)}">${l.status}</span>${l.generator && l.status==='Won' ? (l.gen_paid ? ' <span class="badge badge-green">Paid</span>' : ' <span class="badge badge-amber">Owes</span>') : ''}</td>
      <td style="display:flex;gap:4px;flex-wrap:wrap">
        ${l.generator ? `<button class="btn xs" onclick='openLinkSale(${JSON.stringify(l)})'>Link sale</button>` : ''}
        <button class="btn xs" onclick='editLead(${JSON.stringify(l)})'>Edit</button>
        <button class="btn xs danger" onclick="deleteLead(${l.id})">Del</button>
      </td>
    </tr>`).join('');
}

function filterStatus(s) {
  currentStatus = s;
  document.querySelectorAll('.filter-btn').forEach(b =>
    b.classList.toggle('primary', b.dataset.status === s));
  loadLeads();
}

function openLeadModal() {
  editingLeadId = null;
  document.getElementById('lead-modal-title').textContent = 'Add Lead';
  document.getElementById('l-convert-btn').style.display = 'none';
  ['l-name','l-phone','l-email','l-city','l-state','l-zip','l-size','l-budget','l-followup','l-notes'].forEach(id => document.getElementById(id).value = '');
  document.getElementById('l-type').value = '';
  document.getElementById('l-status').value = 'New';
  document.getElementById('l-source').value = 'Facebook Marketplace';
  openModal('modal-lead');
}

function editLead(l) {
  editingLeadId = l.id;
  document.getElementById('lead-modal-title').textContent = 'Edit Lead';
  document.getElementById('l-convert-btn').style.display = '';
  document.getElementById('l-name').value = l.name;
  document.getElementById('l-phone').value = l.phone;
  document.getElementById('l-email').value = l.email;
  document.getElementById('l-city').value = l.city;
  document.getElementById('l-state').value = l.state;
  document.getElementById('l-zip').value = l.zip;
  document.getElementById('l-type').value = l.interest_type || '';
  document.getElementById('l-size').value = l.interest_size;
  document.getElementById('l-budget').value = l.budget || '';
  document.getElementById('l-status').value = l.status;
  document.getElementById('l-source').value = l.source || 'Facebook Marketplace';
  document.getElementById('l-followup').value = l.followup_date;
  document.getElementById('l-notes').value = l.notes;
  openModal('modal-lead');
}

async function saveLead() {
  const payload = {
    name: document.getElementById('l-name').value,
    phone: document.getElementById('l-phone').value,
    email: document.getElementById('l-email').value,
    city: document.getElementById('l-city').value,
    state: document.getElementById('l-state').value,
    zip: document.getElementById('l-zip').value,
    interest_type: document.getElementById('l-type').value,
    interest_size: document.getElementById('l-size').value,
    budget: parseFloat(document.getElementById('l-budget').value) || 0,
    status: document.getElementById('l-status').value,
    source: document.getElementById('l-source').value,
    followup_date: document.getElementById('l-followup').value,
    notes: document.getElementById('l-notes').value,
  };
  if (!payload.name) { toast('Enter a name'); return; }
  if (editingLeadId) await apiSend('/leads/' + editingLeadId, 'PUT', payload);
  else await apiSend('/leads', 'POST', payload);
  closeModal('modal-lead');
  toast(editingLeadId ? 'Lead updated' : 'Lead added');
  loadLeads();
}

async function deleteLead(id) {
  if (!confirm('Delete this lead?')) return;
  await apiSend('/leads/' + id, 'DELETE');
  toast('Lead deleted');
  loadLeads();
}

async function convertLead() {
  if (!editingLeadId) return;
  if (!confirm('Mark as Won and create a customer from this lead?')) return;
  await apiSend('/leads/' + editingLeadId + '/convert', 'POST');
  closeModal('modal-lead');
  toast('Lead won and added to customers');
  loadLeads();
}


// ---- Email log / inbox ----
let currentEmailLead = null;

async function loadThreads() {
  let data;
  try { data = await apiGet('/messages/threads'); } catch(e) { return; }
  const card = document.getElementById('inbox-card');
  if (!data.threads || !data.threads.length) { card.style.display = 'none'; return; }
  card.style.display = '';
  const pill = document.getElementById('unread-pill');
  pill.style.display = 'none';
  document.getElementById('threads').innerHTML = data.threads.map(t => `
    <div class="activity-item" style="cursor:pointer;align-items:center" onclick='openEmailById(${t.lead_id})'>
      <div style="flex:1">
        <div style="font-weight:500;font-size:13px">${t.name || t.phone || 'Unknown'}</div>
        <div class="text3" style="font-size:12px">${(t.last_body||'').slice(0,70)}</div>
      </div>
      <div class="text3" style="font-size:11px">${t.last_at ? new Date(t.last_at).toLocaleDateString() : ''}</div>
    </div>`).join('');
}

let _leadCache = {};
async function openEmail(leadId, name, email) {
  currentEmailLead = leadId;
  _leadCache[leadId] = { name, email };
  document.getElementById('email-title').textContent = 'Email - ' + (name || '');
  document.getElementById('email-to').value = email || '';
  document.getElementById('email-subject').value = '';
  document.getElementById('email-body').value = '';
  if (!email) toast('This lead has no email address');
  await renderEmailHistory();
  openModal('modal-email');
}

async function openEmailById(leadId) {
  // look up the lead's email from the leads list
  const leads = await apiGet('/leads');
  const l = leads.find(x => x.id === leadId);
  if (l) openEmail(l.id, l.name, l.email);
}

async function renderEmailHistory() {
  const msgs = await apiGet('/messages?lead_id=' + currentEmailLead);
  const box = document.getElementById('email-history');
  if (!msgs.length) { box.innerHTML = '<div class="text3">No emails logged yet.</div>'; return; }
  box.innerHTML = msgs.map(m => `
    <div style="padding:6px 0;border-bottom:1px solid var(--border)">
      <div class="text3" style="font-size:10px">${m.created_at ? new Date(m.created_at).toLocaleString() : ''} - ${m.status}</div>
      <div style="white-space:pre-wrap">${(m.body||'').replace(/</g,'&lt;')}</div>
    </div>`).join('');
}

async function sendEmail() {
  if (!currentEmailLead) return;
  const subject = document.getElementById('email-subject').value.trim();
  const body = document.getElementById('email-body').value.trim();
  if (!body) { toast('Write a message first'); return; }
  try {
    const res = await fetch('/api/leads/' + currentEmailLead + '/email', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ subject, body })
    });
    const data = await res.json();
    if (!res.ok) { toast(data.error || 'Failed'); return; }
    if (data.mailto) window.location.href = data.mailto;  // open mail app
    toast('Email logged');
    await renderEmailHistory();
    loadThreads();
  } catch(e) { toast('Failed to log email'); }
}

loadThreads();

loadLeads();
</script>
{% endblock %}
""",
    'commission_print.html': r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Commission Statement</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Inter',sans-serif;background:#f3f4f6;color:#111;padding:24px}
.toolbar{max-width:720px;margin:0 auto 14px;display:flex;justify-content:flex-end;gap:8px}
.btn{padding:8px 16px;border-radius:6px;border:1px solid #d1d5db;background:#fff;font-size:13px;cursor:pointer;font-family:inherit;color:#111;text-decoration:none}
.btn.primary{background:#1f7a4d;color:#fff;border-color:#1f7a4d}
.doc{background:#fff;max-width:720px;margin:0 auto;padding:34px 40px;border-radius:10px;box-shadow:0 1px 4px rgba(0,0,0,.1)}
.head{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:18px;padding-bottom:14px;border-bottom:2px solid #e5e7eb}
.logo img,.logo svg{max-width:140px;height:auto}
.title{font-size:20px;font-weight:700;color:#1f7a4d;text-align:right}
.meta{font-size:11px;color:#6b7280;text-align:right;margin-top:3px}
.who{margin-bottom:16px}
.who .name{font-weight:600;font-size:15px}
.who .sub{font-size:12px;color:#6b7280}
table{width:100%;border-collapse:collapse;margin:10px 0;font-size:12px}
th{background:#f3f4f6;padding:7px 10px;text-align:left;font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:#374151}
td{padding:7px 10px;border-bottom:1px solid #f3f4f6}
.totals{margin-left:auto;width:320px;margin-top:14px}
.totals .row{display:flex;justify-content:space-between;padding:6px 10px;font-size:13px}
.totals .grand{background:#ecfdf5;font-weight:700;color:#1f7a4d;font-size:16px;border-top:2px solid #a7f3d0;border-radius:6px}
.totals .neg{color:#b91c1c}
.footer{margin-top:24px;padding-top:12px;border-top:1px solid #e5e7eb;font-size:10px;color:#9ca3af;text-align:center}
.mono{font-family:'IBM Plex Mono',monospace}
.right{text-align:right}
@media print{@page{size:letter;margin:0.4in}body{background:#fff;padding:0}.toolbar{display:none}.doc{box-shadow:none;max-width:100%;border-radius:0;padding:0}}
</style>
</head>
<body>
<div class="toolbar">
  <button class="btn primary" onclick="window.print()">Print / Save PDF</button>
</div>
<div class="doc">
  <div class="head">
    <div class="logo">{% if CUSTOM_LOGO %}<img src="{{ CUSTOM_LOGO }}" alt="{{ settings.name }}">{% else %}{{ LOGO_SVG|safe }}{% endif %}</div>
    <div>
      <div class="title">{% if is_dealer %}DEALER STATEMENT{% else %}COMMISSION STATEMENT{% endif %}</div>
      <div class="meta">Period: {{ period_label }}</div>
      <div class="meta">{{ settings.name }}</div>
    </div>
  </div>

  {% if is_dealer %}
    <div class="who">
      <div class="name">Dealer net commission</div>
      <div class="sub">Dealership profit (cut) minus commissions paid to reps</div>
    </div>
    <table>
      <thead><tr><th>Rep</th><th class="right">Revenue</th><th class="right">Commission paid</th></tr></thead>
      <tbody>
        {% for r in rep_rows %}
        <tr><td>{{ r.name }}</td><td class="right mono">${{ '{:,.2f}'.format(r.revenue) }}</td><td class="right mono">${{ '{:,.2f}'.format(r.commission) }}</td></tr>
        {% else %}
        <tr><td colspan="3" style="color:#6b7280">No rep commissions this period.</td></tr>
        {% endfor %}
      </tbody>
    </table>
    <div class="totals">
      <div class="row"><span>Gross revenue</span><span class="mono">${{ '{:,.2f}'.format(gross_rev) }}</span></div>
      <div class="row"><span>Dealership cut (profit)</span><span class="mono">${{ '{:,.2f}'.format(dealer_cut) }}</span></div>
      <div class="row neg"><span>Less: rep commissions</span><span class="mono">-${{ '{:,.2f}'.format(total_rep_comm) }}</span></div>
      <div class="row grand"><span>Dealer net</span><span class="mono">${{ '{:,.2f}'.format(net) }}</span></div>
    </div>
  {% else %}
    <div class="who">
      <div class="name">{{ rep.full_name }}</div>
      <div class="sub">{{ rep.email or '' }}{% if rep.phone %} - {{ rep.phone }}{% endif %}</div>
    </div>
    <table>
      <thead><tr><th>Date</th><th>Customer</th><th>Building</th><th class="right">Sale price</th></tr></thead>
      <tbody>
        {% for s in sales %}
        <tr><td>{{ s.sale_date }}</td><td>{{ s.customer_name }}</td><td>{{ s.type }} {{ s.size }}</td><td class="right mono">${{ '{:,.2f}'.format(s.price) }}</td></tr>
        {% else %}
        <tr><td colspan="4" style="color:#6b7280">No sales this period.</td></tr>
        {% endfor %}
      </tbody>
    </table>
    <div class="totals">
      <div class="row"><span>Total revenue</span><span class="mono">${{ '{:,.2f}'.format(revenue) }}</span></div>
      <div class="row"><span>Base rate</span><span class="mono">{{ base }}% up to ${{ '{:,.0f}'.format(threshold) }}</span></div>
      <div class="row"><span>Bonus rate</span><span class="mono">{{ bonus }}% above</span></div>
      <div class="row grand"><span>Commission due</span><span class="mono">${{ '{:,.2f}'.format(commission) }}</span></div>
    </div>
    <div style="display:flex;justify-content:space-between;gap:40px;margin-top:36px">
      <div style="flex:1"><div style="border-bottom:1.5px solid #333;height:34px"></div><div style="font-size:10px;color:#6b7280;text-transform:uppercase;margin-top:5px">Rep signature</div></div>
      <div style="flex:1;max-width:180px"><div style="border-bottom:1.5px solid #333;height:34px"></div><div style="font-size:10px;color:#6b7280;text-transform:uppercase;margin-top:5px">Date</div></div>
    </div>
  {% endif %}

  <div class="footer">{{ settings.name }}{% if settings.phone %} - {{ settings.phone }}{% endif %}</div>
</div>
</body>
</html>
""",
    'marketing.html': r"""{% extends "base.html" %}
{% set active = 'marketing' %}
{% block title %}Marketing - Outland DMS{% endblock %}
{% block page_title %}Marketing{% endblock %}

{% block content %}
<!-- TODAY'S LISTINGS -->
<div class="card">
  <div class="card-header">
    <span class="card-title">Today's Listings - what to post now</span>
  </div>
  <div id="todays-listings"><div class="empty-state">Loading...</div></div>
</div>

<!-- DEMAND HEAT MAP -->
<div class="card">
  <div class="card-header"><span class="card-title">Demand heat map by city</span></div>
  <div id="heatmap"><div class="empty-state">Loading...</div></div>
</div>

<!-- DAYS TO SALE -->
<div class="card">
  <div class="card-header"><span class="card-title">Days-to-Sale by building type</span></div>
  <div style="font-size:12px;color:var(--text2);margin-bottom:10px">How long each building type typically sits before selling. Faster movers are safer to stock and list.</div>
  <div id="days-to-sale"><div class="empty-state">Loading...</div></div>
</div>

<!-- GEOGRAPHIC EXPANSION -->
<div class="card">
  <div class="card-header"><span class="card-title">Geographic expansion opportunities</span></div>
  <div style="font-size:12px;color:var(--text2);margin-bottom:10px">Where you've sold in the last 12 months vs. areas with customers/leads but no sales yet - the untapped places to run Marketplace ads.</div>
  <div id="expansion"><div class="empty-state">Loading...</div></div>
</div>
{% endblock %}

{% block scripts %}
<script>
const ICONS = {
  fire: '<span style="color:#f87171">&#128293;</span>',
  warn: '<span style="color:#fbbf24">&#9888;</span>',
  money: '<span style="color:#4ade80">&#128176;</span>',
  chart: '<span style="color:#60a5fa">&#128200;</span>',
};
const priIcon = p => p === 'High'
  ? '<span style="color:#f87171">&#128293; High</span>'
  : p === 'Medium'
    ? '<span style="color:#fbbf24">&#128993; Medium</span>'
    : '<span class="text3">&#9899; Low</span>';

const tierColor = t => t === 'High' ? '#4ade80' : t === 'Medium' ? '#fbbf24' : '#f87171';
const tierDot = t => t === 'High'
  ? '<span style="color:#4ade80">&#128994;</span>'
  : t === 'Medium'
    ? '<span style="color:#fbbf24">&#128993;</span>'
    : '<span style="color:#f87171">&#128308;</span>';

async function loadMarketing() {
  const d = await apiGet('/marketing');

  // -- today's listings --
  const tl = document.getElementById('todays-listings');
  if (!d.listings || !d.listings.length) {
    tl.innerHTML = '<div class="empty-state">No sales data yet. Once you have sales with customer cities, listing suggestions appear here.</div>';
  } else {
    tl.innerHTML = `
      <table>
        <thead><tr><th>Priority</th><th>City</th><th>Building Style</th><th>Size</th><th>Units Sold</th><th>Commission</th><th>In Stock</th><th>Demand Score</th></tr></thead>
        <tbody>${d.listings.slice(0, 12).map(l => `
          <tr>
            <td>${priIcon(l.priority)}</td>
            <td style="font-weight:500">${l.city}</td>
            <td>${l.style}</td>
            <td class="mono">${l.size || '-'}</td>
            <td class="mono">${l.units}</td>
            <td class="mono green-text">${fmt(l.commission)}</td>
            <td class="mono ${l.in_stock ? 'green-text' : 'text3'}">${l.in_stock || '-'}</td>
            <td class="mono text2">${l.score}</td>
          </tr>`).join('')}</tbody>
      </table>`;
  }

  // -- heat map --
  const hm = document.getElementById('heatmap');
  if (!d.cities || !d.cities.length) {
    hm.innerHTML = '<div class="empty-state">No city data yet.</div>';
    return;
  }
  const groups = { High: [], Medium: [], Low: [] };
  d.cities.forEach(c => groups[c.tier].push(c));

  let html = '';
  [['High','High Demand'],['Medium','Medium Demand'],['Low','Low Demand']].forEach(([tier, label]) => {
    const list = groups[tier];
    if (!list.length) return;
    html += `<div style="margin-bottom:18px">
      <div style="font-size:12px;font-weight:600;margin-bottom:8px;display:flex;align-items:center;gap:6px">
        ${tierDot(tier)} ${label} <span class="text3" style="font-weight:400">(${list.length})</span>
      </div>
      <div style="display:flex;flex-wrap:wrap;gap:8px">
        ${list.map(c => `
          <div style="background:var(--surface2);border:1px solid var(--border2);border-left:3px solid ${tierColor(tier)};border-radius:8px;padding:10px 14px;min-width:150px">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:12px">
              <span style="font-weight:600;font-size:13px">${c.city}</span>
              <span class="mono" style="font-size:16px;font-weight:700;color:${tierColor(tier)}">${c.score}</span>
            </div>
            <div class="text3" style="font-size:11px;margin-top:3px">${c.units} sold &middot; ${fmt(c.commission)} comm${c.leads ? ' &middot; '+c.leads+' leads' : ''}</div>
          </div>`).join('')}
      </div>
    </div>`;
  });
  hm.innerHTML = html;

  // -- days to sale --
  const dts = document.getElementById('days-to-sale');
  if (!d.days_to_sale || !d.days_to_sale.length) {
    dts.innerHTML = '<div class="empty-state">No build dates on inventory yet. Import or add inventory with date-built values to see turnover.</div>';
  } else {
    const maxDays = Math.max(...d.days_to_sale.map(x => x.avg_days), 1);
    dts.innerHTML = d.days_to_sale.map(x => `
      <div class="rep-bar-wrap">
        <div class="rep-bar-top">
          <span style="font-weight:500">${x.type}</span>
          <span class="mono text2">${x.avg_days} days avg <span class="text3">(${x.count} in stock)</span></span>
        </div>
        <div class="rep-bar-bg"><div class="rep-bar-fill" style="width:${Math.round(x.avg_days/maxDays*100)}%;background:${x.avg_days<=30?'var(--green-light)':x.avg_days<=75?'#fbbf24':'#f87171'}"></div></div>
      </div>`).join('');
  }

  // -- geographic expansion --
  const exp = document.getElementById('expansion');
  if (d.expansion) {
    const sold = d.expansion.sold || [];
    const untapped = d.expansion.untapped || [];
    let h = '<div class="grid-2">';
    h += `<div>
      <div style="font-size:12px;font-weight:600;margin-bottom:8px;color:var(--green-light)">Sales last 12 months</div>
      ${sold.length ? sold.map(s => `
        <div style="display:flex;justify-content:space-between;padding:6px 0;border-bottom:1px solid var(--border)">
          <span>${s.city}</span><span class="mono green-text">${s.sales}</span>
        </div>`).join('') : '<div class="text3" style="font-size:12px">No sales in the last 12 months yet.</div>'}
    </div>`;
    h += `<div>
      <div style="font-size:12px;font-weight:600;margin-bottom:8px;color:#f87171">No sales recorded from</div>
      ${untapped.length ? untapped.map(c => `
        <div style="display:flex;justify-content:space-between;padding:6px 0;border-bottom:1px solid var(--border)">
          <span>${c}</span><span class="text3" style="font-size:11px">untapped - advertise here</span>
        </div>`).join('') : '<div class="text3" style="font-size:12px">Every known area has sales. Add leads in new towns to spot expansion targets.</div>'}
    </div>`;
    h += '</div>';
    if (untapped.length) {
      h += `<div style="margin-top:12px;font-size:12px;color:var(--text2);background:var(--surface2);border-left:3px solid #f87171;border-radius:6px;padding:10px 12px">
        <strong>&#128293; Where to advertise:</strong> You have customers or leads in
        ${untapped.slice(0,4).join(', ')}${untapped.length>4?' and more':''} but no closed sales there.
        These are the best targets for new Facebook Marketplace ads.</div>`;
    }
    exp.innerHTML = h;
  }
}
loadMarketing();
</script>
{% endblock %}
""",
    'dealerships.html': r"""{% extends "base.html" %}
{% set active = 'dealerships' %}
{% block title %}Dealerships - Outland DMS{% endblock %}
{% block page_title %}Dealerships{% endblock %}
{% block actions %}
<button class="btn primary" onclick="openModal('modal-dealership')">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>New Dealership
</button>
{% endblock %}

{% block content %}
<div style="margin-bottom:16px;font-size:13px;color:var(--text2)">
  Each dealership has its own private data and its own admin login. Creating a
  dealership here also creates its first admin account. That admin can then add
  staff users and import their sales from the Settings tab inside their own login.
</div>

<div class="table-wrap">
  <table>
    <thead><tr><th>Dealership</th><th>Prefix</th><th>Phone</th><th>Email</th><th>Users</th><th></th></tr></thead>
    <tbody>
      {% for d in dealerships %}
      <tr>
        <td style="font-weight:500">{{ d.name }}</td>
        <td class="mono">{{ d.invoice_prefix }}</td>
        <td class="text2">{{ d.phone or '-' }}</td>
        <td style="color:var(--accent-light)">{{ d.email or '-' }}</td>
        <td class="mono">{{ d.users|length }}</td>
        <td>
          <form method="POST" action="{{ url_for('auth.delete_dealership', did=d.id) }}" style="display:inline"
                onsubmit="return confirm('Delete {{ d.name }} and ALL its data, users, and sales? This cannot be undone.')">
            <button class="btn xs danger" type="submit">Delete</button>
          </form>
        </td>
      </tr>
      {% else %}
      <tr><td colspan="6" class="empty-state">No dealerships yet. Create your first one.</td></tr>
      {% endfor %}
    </tbody>
  </table>
</div>

<div class="overlay" id="modal-dealership">
  <div class="modal modal-lg">
    <div class="modal-header">
      <div class="modal-title">New Dealership</div>
      <button class="close-x" onclick="closeModal('modal-dealership')">x</button>
    </div>
    <form method="POST" action="{{ url_for('auth.create_dealership') }}">
      <div class="section-title" style="margin-bottom:10px">Dealership details</div>
      <div class="form-row cols-2">
        <div class="form-group"><label>Dealership name</label><input name="name" required placeholder="Outland Trailers - Sumter"></div>
        <div class="form-group"><label>Invoice prefix</label><input name="prefix" value="OL" maxlength="8"></div>
      </div>
      <div class="form-row cols-2">
        <div class="form-group"><label>Phone</label><input name="phone"></div>
        <div class="form-group"><label>Contact email</label><input name="admin_email" type="email"></div>
      </div>

      <div class="section-title" style="margin:16px 0 10px">Admin login for this dealership</div>
      <div class="form-row cols-2">
        <div class="form-group"><label>Admin username</label><input name="admin_username" required></div>
        <div class="form-group"><label>Admin password</label><input name="admin_password" type="password" required></div>
      </div>
      <div style="font-size:11px;color:var(--text3)">This person can log in, manage their staff, and import/manage their dealership's sales.</div>

      <div class="modal-footer">
        <button class="btn" type="button" onclick="closeModal('modal-dealership')">Cancel</button>
        <button class="btn primary" type="submit">Create dealership</button>
      </div>
    </form>
  </div>
</div>
{% endblock %}
""",
    'base.html': r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{% block title %}Outland DMS{% endblock %}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{{ CSS|safe }}</style>

</head>
<body data-theme="{{ THEME|default('dark') }}">

{% with messages = get_flashed_messages(with_categories=true) %}
  {% if messages %}
  <div class="flashes">
    {% for category, message in messages %}
      <div class="flash {{ category }}">{{ message }}</div>
    {% endfor %}
  </div>
  {% endif %}
{% endwith %}

<div class="shell">
  <div class="sidebar">
    <div class="logo-bar">
{% if CUSTOM_LOGO %}<img src="{{ CUSTOM_LOGO }}" alt="Logo" style="max-width:150px;height:auto">{% else %}{{ LOGO_SVG|safe }}{% endif %}
    </div>

    {% if current_user.is_generator %}
    <div class="nav-section">
      <div class="nav-label">Lead Generator</div>
      <a class="nav-item {{ 'active' if active=='gen_submit' }}" href="{{ url_for('main.gen_submit') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>Submit New Lead
      </a>
      <a class="nav-item {{ 'active' if active=='gen_leads' }}" href="{{ url_for('main.gen_leads') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>View Submitted Leads
      </a>
      <a class="nav-item {{ 'active' if active=='gen_commissions' }}" href="{{ url_for('main.gen_commissions') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 8v4l3 3"/></svg>Commission Statements
      </a>
      <a class="nav-item {{ 'active' if active=='gen_settings' }}" href="{{ url_for('main.gen_settings') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M12 1v6M12 17v6"/></svg>Settings
      </a>
    </div>
    {% endif %}

    {% if not current_user.is_superadmin and not current_user.is_generator %}
    <div class="nav-section">
      <div class="nav-label">Overview</div>
      <a class="nav-item {{ 'active' if active=='dashboard' }}" href="{{ url_for('main.dashboard') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/></svg>Dashboard
      </a>
    </div>

    <div class="nav-section">
      <div class="nav-label">Sales</div>
      <a class="nav-item {{ 'active' if active=='quotes' }}" href="{{ url_for('main.quotes') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>Quotes
      </a>
      <a class="nav-item {{ 'active' if active=='sales' }}" href="{{ url_for('main.sales') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 7H4a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2z"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/></svg>Sales
      </a>
      <a class="nav-item {{ 'active' if active=='invoices' }}" href="{{ url_for('main.invoices') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 13V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v14l4-4h10a2 2 0 0 0 2-2z"/></svg>Invoices
      </a>
    </div>

    <div class="nav-section">
      <div class="nav-label">Inventory</div>
      <a class="nav-item {{ 'active' if active=='inventory' }}" href="{{ url_for('main.inventory') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/></svg>Inventory
      </a>
    </div>

    <div class="nav-section">
      <div class="nav-label">People</div>
      <a class="nav-item {{ 'active' if active=='customers' }}" href="{{ url_for('main.customers') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/></svg>Customers
      </a>
      <a class="nav-item {{ 'active' if active=='reps' }}" href="{{ url_for('main.reps') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>Sales Reps
      </a>
    </div>

    <div class="nav-section">
      <div class="nav-label">Growth</div>
      <a class="nav-item {{ 'active' if active=='leads' }}" href="{{ url_for('main.leads') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>Lead Tracker
      </a>
      <a class="nav-item {{ 'active' if active=='marketing' }}" href="{{ url_for('main.marketing') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 11l18-5v12L3 14v-3z"/><path d="M11.6 16.8a3 3 0 1 1-5.8-1.6"/></svg>Marketing
      </a>
    </div>

    <div class="nav-section">
      <div class="nav-label">Analytics</div>
      <a class="nav-item {{ 'active' if active=='reports' }}" href="{{ url_for('main.reports') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>Reports
      </a>
      <a class="nav-item {{ 'active' if active=='commissions' }}" href="{{ url_for('main.commissions') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 8v4l3 3"/></svg>Commissions
      </a>
      <a class="nav-item {{ 'active' if active=='analytics' }}" href="{{ url_for('main.analytics_page') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="20" x2="12" y2="10"/><line x1="18" y1="20" x2="18" y2="4"/><line x1="6" y1="20" x2="6" y2="16"/></svg>Dealer Analytics
      </a>
    </div>

    <div class="nav-section">
      <div class="nav-label">Tools</div>
      <a class="nav-item {{ 'active' if active=='pdfeditor' }}" href="{{ url_for('main.pdf_editor') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>PDF Editor
      </a>
      {% if current_user.is_admin %}
      <a class="nav-item {{ 'active' if active=='signatures' }}" href="{{ url_for('main.signatures') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6L9 17l-5-5"/></svg>E-Signatures
      </a>
      {% endif %}
    </div>

    {% endif %}
    {% if current_user.is_superadmin %}
    <div class="nav-section">
      <div class="nav-label">Platform</div>
      <a class="nav-item {{ 'active' if active=='dealerships' }}" href="{{ url_for('auth.dealerships') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 21h18"/><path d="M5 21V7l8-4v18"/><path d="M19 21V11l-6-4"/><rect x="9" y="9" width="0.5" height="0.5"/><rect x="9" y="13" width="0.5" height="0.5"/></svg>Dealerships
      </a>
    </div>
    {% endif %}

    {% if not current_user.is_superadmin and not current_user.is_generator %}
    <div class="nav-section">
      <div class="nav-label">Settings</div>
      <a class="nav-item {{ 'active' if active=='settings' }}" href="{{ url_for('main.settings') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>Settings
      </a>
      {% if current_user.is_admin %}
      <a class="nav-item {{ 'active' if active=='users' }}" href="{{ url_for('auth.users') }}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>Users
      </a>
      {% endif %}
    </div>
    {% endif %}

    <div class="sidebar-footer">
      <div class="user-chip">
        <div class="user-avatar">{{ current_user.username[0]|upper }}</div>
        <div>
          <div style="color:var(--text);font-weight:500">{{ current_user.username }}</div>
          <div style="font-size:10px">{{ current_user.role }}</div>
        </div>
      </div>
      <div class="data-btns">
        <a class="data-btn export" href="{{ url_for('api.export_data') }}">
          <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>Export
        </a>
        {% if current_user.is_admin %}
        <button class="data-btn import" onclick="document.getElementById('global-import').click()">
          <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>Import
        </button>
        <input type="file" id="global-import" accept=".json" style="display:none" onchange="handleImport(this)">
        {% endif %}
      </div>
      <a class="data-btn" href="{{ url_for('auth.logout') }}" style="justify-content:center">
        <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>Sign out
      </a>
    </div>
  </div>

  <div class="main">
    <div class="topbar">
      <div class="topbar-title">{% block page_title %}{% endblock %}</div>
      <div class="topbar-actions">
        {% block actions %}{% endblock %}
        {% if current_user.is_admin %}
        <div style="position:relative;margin-left:8px">
          <button class="btn" id="bell-btn" onclick="toggleBell()" title="Notifications" style="position:relative;padding:8px 10px">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:16px;height:16px"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg>
            <span id="bell-badge" style="display:none;position:absolute;top:-4px;right:-4px;background:#f87171;color:#fff;font-size:10px;min-width:16px;height:16px;border-radius:8px;padding:0 4px;line-height:16px;text-align:center;font-weight:700"></span>
          </button>
          <div id="bell-panel" style="display:none;position:absolute;right:0;top:40px;width:300px;background:var(--surface);border:1px solid var(--border2);border-radius:10px;box-shadow:0 8px 24px rgba(0,0,0,.3);z-index:50;overflow:hidden">
            <div style="padding:10px 12px;border-bottom:1px solid var(--border);display:flex;justify-content:space-between;align-items:center">
              <span style="font-weight:600;font-size:13px">Notifications</span>
              <button class="btn xs" onclick="clearBell()">Mark all read</button>
            </div>
            <div id="bell-list" style="max-height:320px;overflow-y:auto"></div>
          </div>
        </div>
        {% endif %}
      </div>
    </div>
    <div class="content">
      {% block content %}{% endblock %}
    </div>
  </div>
</div>

<div id="toast"></div>
<script>{{ JS|safe }}</script>
{% if current_user.is_authenticated and current_user.is_admin %}
<script>
let _bellItems = [];
async function refreshBell() {
  try {
    const res = await fetch('/api/esign/notifications');
    if (!res.ok) return;
    const data = await res.json();
    _bellItems = data.items || [];
    const badge = document.getElementById('bell-badge');
    if (data.count > 0) { badge.style.display = 'block'; badge.textContent = data.count; }
    else badge.style.display = 'none';
    renderBell();
  } catch (e) {}
}
function renderBell() {
  const list = document.getElementById('bell-list');
  if (!list) return;
  if (!_bellItems.length) {
    list.innerHTML = '<div style="padding:16px;text-align:center;color:var(--text3);font-size:13px">No new notifications</div>';
    return;
  }
  list.innerHTML = _bellItems.map(it => `
    <a href="/api/esign/${it.id}/download" onclick="markBellRead(${it.id})" style="display:block;padding:10px 12px;border-bottom:1px solid var(--border);text-decoration:none;color:inherit">
      <div style="font-weight:500;font-size:13px">&#9989; ${it.signer_name || 'Customer'} signed</div>
      <div style="font-size:12px;color:var(--text3)">${it.doc_name} &middot; tap to download</div>
    </a>`).join('');
}
function toggleBell() {
  const p = document.getElementById('bell-panel');
  p.style.display = p.style.display === 'none' ? 'block' : 'none';
  if (p.style.display === 'block') refreshBell();
}
async function markBellRead(id) {
  try { await fetch('/api/esign/' + id + '/read', { method: 'POST' }); } catch (e) {}
  setTimeout(refreshBell, 300);
}
async function clearBell() {
  try { await fetch('/api/esign/read-all', { method: 'POST' }); } catch (e) {}
  refreshBell();
}
document.addEventListener('click', e => {
  const wrap = document.getElementById('bell-panel');
  const btn = document.getElementById('bell-btn');
  if (wrap && btn && !wrap.contains(e.target) && !btn.contains(e.target)) wrap.style.display = 'none';
});
refreshBell();
setInterval(refreshBell, 60000);
</script>
{% endif %}
{% block scripts %}{% endblock %}
</body>
</html>
""",
    'settings.html': r"""{% extends "base.html" %}
{% set active = 'settings' %}
{% block title %}Settings - Outland DMS{% endblock %}
{% block page_title %}Settings{% endblock %}

{% block content %}
<div class="grid-2">
  <div class="card">
    <div class="card-header"><span class="card-title">Dealership info</span></div>
    <form method="POST" action="{{ url_for('main.save_settings') }}">
      <div class="form-row"><div class="form-group"><label>Dealership name</label><input name="name" value="{{ s.name }}"></div></div>
      <div class="form-row cols-2">
        <div class="form-group"><label>Phone</label><input name="phone" value="{{ s.phone }}"></div>
        <div class="form-group"><label>Email</label><input name="email" value="{{ s.email }}"></div>
      </div>
      <div class="form-row"><div class="form-group"><label>Address</label><input name="address" value="{{ s.address }}"></div></div>
      <div class="form-row cols-2">
        <div class="form-group"><label>Invoice prefix</label><input name="prefix" value="{{ s.prefix }}" maxlength="4"></div>
        <div class="form-group"><label>Default commission %</label><input type="number" name="commission_rate" value="{{ s.commission_rate }}" step="0.5"></div>
      </div>
      <div class="form-row cols-2">
        <div class="form-group"><label>Dealer state</label><input name="dealer_state" value="{{ s.dealer_state }}" placeholder="SC" maxlength="2"><div style="font-size:10px;color:var(--text3);margin-top:3px">Used by Marketing's expansion map.</div></div>
        <div class="form-group"><label>Website (for inventory sync)</label><input name="website_url" value="{{ s.website_url }}" placeholder="https://www.outlandtrailers.com"></div>
      </div>
      <div class="form-row">
        <div class="form-group"><label>Contact email (for lead replies)</label><input name="email" value="{{ s.email }}" placeholder="corbin@outlandtrailers.com"></div>
      </div>
      <button class="btn primary" type="submit" style="margin-top:8px">Save settings</button>
    </form>
  </div>

  <div>
    <div class="card">
      <div class="card-header"><span class="card-title">Change password</span></div>
      <form method="POST" action="{{ url_for('auth.change_password') }}">
        <div class="form-row"><div class="form-group"><label>Current password</label><input type="password" name="current_password" required></div></div>
        <div class="form-row"><div class="form-group"><label>New password</label><input type="password" name="new_password" required></div></div>
        <button class="btn primary" type="submit">Update password</button>
      </form>
    </div>

    <div class="card">
      <div class="card-header"><span class="card-title">Branding & theme</span></div>
      <label style="font-size:11px;font-weight:500;color:var(--text3);text-transform:uppercase;letter-spacing:.04em">Dealership logo</label>
      <div style="display:flex;align-items:center;gap:12px;margin:6px 0 12px">
        <div id="logo-preview" style="width:120px;height:64px;background:var(--surface2);border:1px solid var(--border2);border-radius:6px;display:flex;align-items:center;justify-content:center;overflow:hidden">
          <span class="text3" style="font-size:11px">No logo</span>
        </div>
        <div>
          <button class="btn sm" onclick="document.getElementById('logo-file').click()">Upload logo</button>
          <button class="btn sm danger" onclick="clearLogo()">Remove</button>
          <input type="file" id="logo-file" accept="image/*" style="display:none" onchange="onLogoFile(this)">
          <div style="font-size:10px;color:var(--text3);margin-top:4px">PNG/JPG, stored in your account</div>
        </div>
      </div>
      <label style="font-size:11px;font-weight:500;color:var(--text3);text-transform:uppercase;letter-spacing:.04em">Theme</label>
      <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:6px" id="theme-picker">
        <button class="btn sm theme-btn" data-theme="dark" onclick="pickTheme('dark')">Dark</button>
        <button class="btn sm theme-btn" data-theme="light" onclick="pickTheme('light')">Light</button>
        <button class="btn sm theme-btn" data-theme="blue" onclick="pickTheme('blue')">Blue</button>
        <button class="btn sm theme-btn" data-theme="gray" onclick="pickTheme('gray')">Gray</button>
        <button class="btn sm theme-btn" data-theme="red" onclick="pickTheme('red')">Red</button>
      </div>
      <button class="btn primary" style="margin-top:14px" onclick="saveBranding()">Save branding</button>
    </div>

    <div class="card">
      <div class="card-header"><span class="card-title">Data management</span></div>
      <div style="display:flex;flex-direction:column;gap:10px">
        <a class="btn" href="{{ url_for('api.export_data') }}">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:13px;height:13px"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>Export all data as JSON
        </a>
        {% if current_user.is_admin %}
        <button class="btn success" onclick="document.getElementById('settings-import').click()">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="width:13px;height:13px"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>Import data from JSON
        </button>
        <input type="file" id="settings-import" accept=".json" style="display:none" onchange="handleImport(this)">
        <div style="font-size:11px;color:var(--text3)">Reads this app's own JSON exports as well as exports from other sales systems (e.g. Shed Suite). Importing replaces this dealership's existing records, so export a backup first.</div>
        {% endif %}
      </div>
    </div>
  </div>
</div>
{% endblock %}

{% block scripts %}
<script>
let pendingLogo = null;
let pendingTheme = '{{ THEME|default("dark") }}';

function onLogoFile(input) {
  const file = input.files[0];
  if (!file) return;
  if (file.size > 1500000) { toast('Logo too large - keep under 1.5MB'); return; }
  const reader = new FileReader();
  reader.onload = e => {
    pendingLogo = e.target.result;  // data URL
    document.getElementById('logo-preview').innerHTML =
      `<img src="${pendingLogo}" style="max-width:100%;max-height:100%">`;
  };
  reader.readAsDataURL(file);
}

function clearLogo() {
  pendingLogo = '';
  document.getElementById('logo-preview').innerHTML = '<span class="text3" style="font-size:11px">No logo</span>';
}

function pickTheme(t) {
  pendingTheme = t;
  document.body.setAttribute('data-theme', t);  // live preview
  document.querySelectorAll('.theme-btn').forEach(b =>
    b.classList.toggle('primary', b.dataset.theme === t));
}

async function saveBranding() {
  const payload = { theme: pendingTheme };
  if (pendingLogo !== null) payload.logo = pendingLogo;
  await apiSend('/branding', 'POST', payload);
  toast('Branding saved');
  setTimeout(() => location.reload(), 600);
}

// load current branding on open
(async () => {
  try {
    const b = await apiGet('/branding');
    if (b.logo) document.getElementById('logo-preview').innerHTML =
      `<img src="${b.logo}" style="max-width:100%;max-height:100%">`;
    pickTheme(b.theme || 'dark');
  } catch(e) {}
})();
</script>
{% endblock %}
""",
    'sign_notfound.html': r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Link not found - Outland Trailers</title>
<style>
  body { margin:0; font-family:-apple-system,Segoe UI,Roboto,Arial,sans-serif; background:#f4f5f4; color:#1a1a1a; display:flex; align-items:center; justify-content:center; min-height:100vh; }
  .box { background:#fff; border-radius:12px; padding:40px; max-width:460px; text-align:center; box-shadow:0 2px 10px rgba(0,0,0,.1); }
  h1 { color:#0b6b4f; }
</style>
</head>
<body>
  <div class="box">
    <h1>Outland Trailers</h1>
    <h2>Link not found</h2>
    <p>This signing link is invalid or has expired. Please contact Outland Trailers at
       <a href="tel:8033051349">803-305-1349</a> for a new link.</p>
  </div>
</body>
</html>
""",
    'invoices.html': r"""{% extends "base.html" %}
{% set active = 'invoices' %}
{% block title %}Invoices - Outland DMS{% endblock %}
{% block page_title %}Invoices{% endblock %}

{% block content %}
<div class="section-header">
  <span class="section-title">Select a sale to generate its invoice</span>
</div>
<div class="table-wrap">
  <table>
    <thead><tr><th>Invoice #</th><th>Date</th><th>Customer</th><th>Type</th><th>Size</th><th>Sale Price</th><th>Status</th><th></th></tr></thead>
    <tbody>
      {% for s in sales %}
      <tr>
        <td class="mono text3">{{ invoice_prefix }}-{{ '%04d'|format(s.id) }}</td>
        <td class="text2">{{ s.sale_date }}</td>
        <td style="font-weight:500">{{ s.customer_name }}</td>
        <td>{{ s.type }}</td>
        <td class="mono">{{ s.size }}</td>
        <td class="mono" style="color:var(--accent-light)">${{ '{:,.2f}'.format(s.price) }}</td>
        <td><span class="badge">{{ s.status }}</span></td>
        <td><a class="btn xs" href="{{ url_for('main.invoice_detail', sale_id=s.id) }}" target="_blank">View / Print</a></td>
      </tr>
      {% else %}
      <tr><td colspan="8" class="empty-state">No sales to invoice</td></tr>
      {% endfor %}
    </tbody>
  </table>
</div>
{% endblock %}
""",
    'users.html': r"""{% extends "base.html" %}
{% set active = 'users' %}
{% block title %}Users - Outland DMS{% endblock %}
{% block page_title %}User Management{% endblock %}
{% block actions %}
<button class="btn primary" onclick="openModal('modal-user')">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>Add User
</button>
{% endblock %}

{% block content %}
<div class="table-wrap">
  <table>
    <thead><tr><th>Username</th><th>Email</th><th>Role</th><th>Created</th><th></th></tr></thead>
    <tbody>
      {% for u in users %}
      <tr>
        <td style="font-weight:500">{{ u.username }}{% if u.id == current_user.id %} <span class="badge badge-blue">you</span>{% endif %}</td>
        <td class="text2">{{ u.email }}</td>
        <td><span class="badge {{ 'badge-green' if u.role == 'admin' else 'badge-gray' }}">{{ u.role }}</span></td>
        <td class="text3">{{ u.created_at.strftime('%Y-%m-%d') }}</td>
        <td>
          {% if u.id != current_user.id %}
          <form method="POST" action="{{ url_for('auth.delete_user', user_id=u.id) }}" style="display:inline" onsubmit="return confirm('Delete user {{ u.username }}?')">
            <button class="btn xs danger" type="submit">Delete</button>
          </form>
          {% endif %}
        </td>
      </tr>
      {% endfor %}
    </tbody>
  </table>
</div>

<div class="overlay" id="modal-user">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title">Add User</div>
      <button class="close-x" onclick="closeModal('modal-user')">x</button>
    </div>
    <form method="POST" action="{{ url_for('auth.create_user') }}">
      <div class="form-row cols-2">
        <div class="form-group"><label>Username</label><input name="username" required></div>
        <div class="form-group"><label>Role</label><select name="role" onchange="onRoleChange(this.value)"><option value="staff">Staff</option><option value="admin">Admin</option><option value="generator">Lead Generator</option></select></div>
      </div>
      <div class="form-row cols-2">
        <div class="form-group"><label>Email</label><input type="email" name="email"></div>
        <div class="form-group"><label>Commission rate %</label><input type="number" name="commission_rate" value="10" step="0.5" id="u-comm"><div style="font-size:10px;color:var(--text3);margin-top:3px" id="u-comm-hint">This user is also added as a sales rep.</div></div>
      </div>
      <div class="form-row"><div class="form-group"><label>Password</label><input type="password" name="password" required></div></div>
      <div class="modal-footer">
        <button class="btn" type="button" onclick="closeModal('modal-user')">Cancel</button>
        <button class="btn primary" type="submit">Create user</button>
      </div>
    </form>
  </div>
</div>
{% endblock %}

{% block scripts %}
<script>
function onRoleChange(role) {
  const hint = document.getElementById('u-comm-hint');
  const comm = document.getElementById('u-comm');
  if (role === 'generator') {
    comm.value = '1.5';
    hint.textContent = 'Lead generator commission on won sales (default 1.5%).';
  } else {
    if (comm.value === '1.5') comm.value = '10';
    hint.textContent = 'This user is also added as a sales rep.';
  }
}
</script>
{% endblock %}
""",
}
