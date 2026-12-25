#!/usr/bin/env python3
"""Generates 1-to-1 row-aligned per-domain gap audit (docs/DOMAIN_GAP_AUDIT.md & interactive HTML)."""

from __future__ import annotations

import json
import pathlib

DB_ROOT = pathlib.Path("/home/antigravity/leonardolazaric/Aerospace-Testing-DB")
OEI_DIST = pathlib.Path("/home/antigravity/leonardolazaric/OEI/dist")
ART_DIR = pathlib.Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b5d39771-0584-450c-b7fa-ed9a5d082b27")

STATUS_LBL = {
    "PRESENT": "✅ C'È",
    "PARTIAL": "⚠️ PARZIALE",
    "MISSING": "❌ MANCA",
}


def build_md(data: dict) -> str:
    lines = [
        "# Audit 1-a-1 per Singolo Dominio DAGO (DB → DAGO → Stato → Modifica Esatta)",
        "",
        f"> **Metodo**: {data['method']}",
        "",
    ]
    for dom in data["domains"]:
        all_rows = [r for g in dom["groups"] for r in g["rows"]]
        n_ok = sum(1 for r in all_rows if r["status"] == "PRESENT")
        n_pa = sum(1 for r in all_rows if r["status"] == "PARTIAL")
        n_mi = sum(1 for r in all_rows if r["status"] == "MISSING")
        lines += [
            "---",
            f"## `{dom['wave']}` · `({dom['id']})` {dom['name']} — ✅ {n_ok} · ⚠️ {n_pa} · ❌ {n_mi}",
            "",
        ]
        for g in dom["groups"]:
            lines += [
                f"### {g['title']}",
                "| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |",
                "|---|---|---|---|---|",
            ]
            for idx, r in enumerate(g["rows"], 1):
                srcs = ", ".join(r["sources"])
                lines.append(
                    f"| {idx} | {r['found_in_db']} *({srcs})* | {r['found_in_dago']} | **{STATUS_LBL[r['status']]}** | {r['modification']} |"
                )
            lines.append("")
    return "\n".join(lines) + "\n"


def build_html(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Audit 1-a-1 per Dominio DAGO · Trovato nel DB vs Trovato in DAGO</title>
<style>
  :root {{ --bg:#f8fafc; --panel:#ffffff; --fg:#0f172a; --muted:#475569; --border:#cbd5e1; --pri:#2563eb; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--fg); font-size:13px; line-height:1.45; }}
  .wrap {{ max-width:1400px; margin:0 auto; padding:18px 18px 60px; }}
  .hero {{ background:var(--panel); border:1px solid var(--border); border-radius:14px; padding:16px 20px; margin-bottom:14px; }}
  .kicker {{ font-size:11px; font-weight:800; letter-spacing:.08em; text-transform:uppercase; color:var(--pri); }}
  h1 {{ margin:4px 0 6px; font-size:20px; }}
  .tabs {{ display:flex; gap:6px; flex-wrap:wrap; margin-bottom:10px; }}
  .tab {{ border:1px solid var(--border); background:var(--panel); color:var(--fg); border-radius:8px; padding:7px 11px; font-weight:700; cursor:pointer; font-size:12px; }}
  .tab.active {{ background:var(--pri); color:#fff; border-color:var(--pri); }}
  .filters {{ display:flex; gap:8px; flex-wrap:wrap; align-items:center; background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:9px 12px; margin-bottom:14px; }}
  .fbtn {{ border:1px solid var(--border); background:#fff; border-radius:6px; padding:5px 10px; font-size:12px; font-weight:600; cursor:pointer; }}
  .fbtn.active {{ background:#0f172a; color:#fff; border-color:#0f172a; }}
  input[type=search] {{ border:1px solid var(--border); border-radius:6px; padding:5px 9px; font-size:12px; min-width:240px; }}
  .dom-head {{ background:var(--panel); border:1px solid var(--border); border-left:4px solid var(--pri); border-radius:10px; padding:11px 16px; margin:14px 0 10px; display:flex; align-items:center; gap:10px; flex-wrap:wrap; }}
  .grp-card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:12px 14px; margin-bottom:14px; overflow-x:auto; }}
  .grp-card h3 {{ margin:0 0 10px; font-size:14.5px; color:#0f172a; }}
  table {{ width:100%; border-collapse:collapse; font-size:12.5px; }}
  th, td {{ text-align:left; padding:8px 9px; border-bottom:1px solid #e2e8f0; vertical-align:top; }}
  th {{ font-size:10.5px; text-transform:uppercase; letter-spacing:.04em; color:var(--muted); background:#f1f5f9; }}
  tr.st-PRESENT td {{ background:#f8fff9; }}
  tr.st-PARTIAL td {{ background:#fffdf5; }}
  tr.st-MISSING td {{ background:#fff8f8; }}
  .badge {{ display:inline-block; padding:2px 7px; border-radius:999px; font-size:10.5px; font-weight:700; white-space:nowrap; }}
  .b-PRESENT {{ background:#dcfce7; color:#166534; }}
  .b-PARTIAL {{ background:#fef3c7; color:#92400e; }}
  .b-MISSING {{ background:#fee2e2; color:#991b1b; }}
  .b-info {{ background:#dbeafe; color:#1d4ed8; }}
  .b-doc {{ background:#e2e8f0; color:#334155; font-size:10px; margin:1px 2px 0 0; }}
  .mod-ok {{ color:#166534; font-weight:600; }}
  .mod-todo {{ color:#1e3a8a; }}
  code {{ background:#e2e8f0; padding:1px 4px; border-radius:4px; font-size:11.5px; }}
</style>
</head>
<body>
<div class="wrap">
  <header class="hero">
    <div class="kicker">DAGO v10 · Audit 1-a-1 per Singolo Dominio (v2 · Riga = Singolo Elemento)</div>
    <h1>Confronto Riga-per-Riga: Trovato nel DB → Trovato in DAGO → Stato → Modifica Esatta</h1>
    <p style="margin:6px 0 0;color:#334155" id="method"></p>
  </header>

  <nav class="tabs" id="tabs"></nav>
  <div class="filters">
    <b>Mostra stato:</b>
    <button class="fbtn active" data-st="ALL">Tutti</button>
    <button class="fbtn" data-st="MISSING">❌ Solo MANCA</button>
    <button class="fbtn" data-st="PARTIAL">⚠️ Solo PARZIALE</button>
    <button class="fbtn" data-st="PRESENT">✅ Solo C'È</button>
    <input id="q" type="search" placeholder="Cerca elemento, file DAGO, DOC-xx…" />
    <span id="cnt" style="margin-left:auto;color:#475569;font-size:12px"></span>
  </div>
  <div id="content"></div>
</div>
<script>
const A = {payload};
const LBL = {{ PRESENT: "✅ C'È", PARTIAL: "⚠️ PARZIALE", MISSING: "❌ MANCA" }};
function esc(x){{ return String(x==null?"":x).replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c])); }}
function fmt(s){{ return esc(s).replace(/`([^`]+)`/g, "<code>$1</code>"); }}
document.getElementById("method").textContent = A.method;

let activeDom = "V";
let activeSt = "ALL";

function domCounts(d) {{
  const rows = d.groups.flatMap(g => g.rows);
  return {{
    ok: rows.filter(r => r.status === "PRESENT").length,
    pa: rows.filter(r => r.status === "PARTIAL").length,
    mi: rows.filter(r => r.status === "MISSING").length,
    tot: rows.length
  }};
}}

function renderTabs() {{
  document.getElementById("tabs").innerHTML = A.domains.map(d => {{
    const c = domCounts(d);
    return `<button class="tab ${{d.id === activeDom ? 'active' : ''}}" data-id="${{d.id}}">${{d.wave}} · (${{d.id}}) ${{esc(d.name.split('—')[0].trim())}} <small style="opacity:.85">(${{c.ok}}✅ ${{c.pa}}⚠️ ${{c.mi}}❌)</small></button>`;
  }}).join("") + `<button class="tab ${{activeDom === 'ALL' ? 'active' : ''}}" data-id="ALL">Tutti gli 8 Domini</button>`;
  document.querySelectorAll("#tabs .tab").forEach(b => b.onclick = () => {{ activeDom = b.dataset.id; renderTabs(); renderBody(); }});
}}

function renderBody() {{
  const q = (document.getElementById("q").value || "").toLowerCase();
  const domList = activeDom === "ALL" ? A.domains : A.domains.filter(d => d.id === activeDom);
  let shown = 0, total = 0;
  const htmlParts = domList.map(d => {{
    const c = domCounts(d);
    const grpHtml = d.groups.map(g => {{
      total += g.rows.length;
      const rows = g.rows.filter(r =>
        (activeSt === "ALL" || r.status === activeSt) &&
        (!q || JSON.stringify(r).toLowerCase().includes(q) || g.title.toLowerCase().includes(q))
      );
      if (!rows.length) return "";
      shown += rows.length;
      return `<div class="grp-card">
        <h3>${{esc(g.title)}}</h3>
        <table>
          <thead><tr>
            <th style="width:28%">1. Cosa ho trovato nei documenti DB</th>
            <th style="width:27%">2. Cosa ho trovato oggi in DAGO</th>
            <th style="width:11%">3. Stato</th>
            <th style="width:34%">4. Modifica esatta al codice (scopo)</th>
          </tr></thead>
          <tbody>${{rows.map(r => `<tr class="st-${{r.status}}">
            <td><b>${{fmt(r.found_in_db)}}</b><div style="margin-top:4px">${{r.sources.map(s => `<span class="badge b-doc">${{esc(s)}}</span>`).join("")}}</div></td>
            <td>${{fmt(r.found_in_dago)}}</td>
            <td><span class="badge b-${{r.status}}">${{LBL[r.status]}}</span></td>
            <td class="${{r.status === 'PRESENT' ? 'mod-ok' : 'mod-todo'}}">${{fmt(r.modification)}}</td>
          </tr>`).join("")}}</tbody>
        </table>
      </div>`;
    }}).join("");
    if (!grpHtml) return "";
    return `<div class="dom-head">
      <span class="badge b-info">${{esc(d.wave)}}</span>
      <b style="font-size:15.5px">(${{esc(d.id)}}) ${{esc(d.name)}}</b>
      <span style="margin-left:auto">
        <span class="badge b-PRESENT">${{c.ok}} ✅ C'È</span>
        <span class="badge b-PARTIAL">${{c.pa}} ⚠️ PARZIALE</span>
        <span class="badge b-MISSING">${{c.mi}} ❌ MANCA</span>
      </span>
    </div>${{grpHtml}}`;
  }}).join("");
  document.getElementById("cnt").innerHTML = `Mostrate <b>${{shown}}</b> / ${{total}} righe`;
  document.getElementById("content").innerHTML = htmlParts || `<div class="grp-card" style="color:#64748b">Nessuna riga corrisponde ai filtri selezionati.</div>`;
}}

document.querySelectorAll(".fbtn").forEach(b => b.onclick = () => {{
  activeSt = b.dataset.st;
  document.querySelectorAll(".fbtn").forEach(x => x.classList.toggle("active", x === b));
  renderBody();
}});
document.getElementById("q").oninput = renderBody;
renderTabs();
renderBody();
</script>
</body>
</html>"""


def main() -> None:
    data = json.loads((DB_ROOT / "data/domain_gap_audit.json").read_text(encoding="utf-8"))
    (DB_ROOT / "docs/DOMAIN_GAP_AUDIT.md").write_text(build_md(data), encoding="utf-8")
    h = build_html(data)
    for p in (DB_ROOT / "docs/DOMAIN_GAP_AUDIT.html", OEI_DIST / "dago_domain_gap_audit.html", ART_DIR / "dago_domain_gap_audit.html"):
        p.write_text(h, encoding="utf-8")
        print(f"Written {p} ({len(h):,} bytes)")


if __name__ == "__main__":
    main()
