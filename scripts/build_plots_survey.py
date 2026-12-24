#!/usr/bin/env python3
"""Generates docs/PLOTS_AND_REPORTING_SURVEY.md and interactive docs/PLOTS_AND_REPORTING_SURVEY.html."""

from __future__ import annotations

import html
import json
import pathlib

DB_ROOT = pathlib.Path("/home/antigravity/leonardolazaric/Aerospace-Testing-DB")
OEI_DIST = pathlib.Path("/home/antigravity/leonardolazaric/OEI/dist")
ART_DIR = pathlib.Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b5d39771-0584-450c-b7fa-ed9a5d082b27")


def build_md(data: dict) -> str:
    lines = [
        "# Survey Tipologie di Grafici e Reporting Aerospaziale",
        "",
        "Catalogo sistematico di **24 archetipi di grafici** (in 7 famiglie) e **7 archetipi di report** usati nelle prove di volo e nella validazione/estrapolazione dei simulatori, mappati su **6 sole primitive di rendering** per DAGO v10 (`[M] Manifest` → `(V) Visual`).",
        "",
        "## 1. Unificazione Architetturale: 24 Grafici → 6 Primitive di Rendering in `[M]`",
        "",
        "| Primitiva | Nome | Ruolo in DAGO v10 `[M]` |",
        "|---|---|---|",
    ]
    for p in data["rendering_primitives"]:
        lines.append(f"| `{p['id']}` | **{p['name']}** | {p['desc']} |")

    lines += ["", "## 2. Tassonomia dei 24 Archetipi di Grafici", ""]
    for fam in data["plot_families"]:
        lines += [
            f"### {fam['family']}",
            "| ID | Grafico | Primitiva `[M]` | Classi | Standard / Rif. | Stato v9 | Priorità v10 |",
            "|---|---|---|---|---|---|---|",
        ]
        for pl in fam["plots"]:
            lines.append(
                f"| `{pl['id']}` | **{pl['name']}** | `{pl['primitive']}` | {', '.join(pl['classes'])} | {pl['standards']} | {pl['v9']} | **{pl['v10_priority']}** |"
            )
        lines.append("")

    lines += [
        "## 3. Tassonomia dei 7 Archetipi di Reporting",
        "",
        "| ID | Tipo Report | Fase | Destinatari | Standard / Rif. | Stato v9 | Ruolo in DAGO v10 |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in data["report_archetypes"]:
        lines.append(
            f"| `{r['id']}` | **{r['name']}** | {r['phase']} | {r['audience']} | {r['standards']} | {r['v9_status']} | {r['v10_role']} |"
        )
    return "\n".join(lines) + "\n"


def build_html(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Survey Grafici &amp; Reporting Aerospaziale · DAGO v10 [M] &amp; (V)</title>
<style>
  :root {{ --bg:#f8fafc; --panel:#ffffff; --fg:#0f172a; --muted:#475569; --border:#cbd5e1; --pri:#2563eb; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--fg); font-size:13px; line-height:1.45; }}
  .wrap {{ max-width:1300px; margin:0 auto; padding:20px 18px 60px; }}
  .hero {{ background:var(--panel); border:1px solid var(--border); border-radius:14px; padding:18px 22px; margin-bottom:16px; }}
  .kicker {{ font-size:11px; font-weight:800; letter-spacing:.08em; text-transform:uppercase; color:var(--pri); }}
  h1 {{ margin:4px 0 6px; font-size:21px; }}
  h2 {{ margin:20px 0 10px; font-size:17px; }}
  .prim-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:10px; margin-bottom:16px; }}
  .prim-card {{ background:var(--panel); border:1px solid var(--border); border-top:3px solid var(--pri); border-radius:10px; padding:10px 12px; }}
  .filters {{ display:flex; gap:8px; flex-wrap:wrap; background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:10px 12px; margin-bottom:14px; align-items:center; }}
  select, input {{ border:1px solid var(--border); border-radius:6px; padding:5px 8px; font-size:12px; background:#fff; color:var(--fg); }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:14px; margin-bottom:16px; overflow-x:auto; }}
  table {{ width:100%; border-collapse:collapse; font-size:12px; }}
  th, td {{ text-align:left; padding:7px 8px; border-bottom:1px solid #e2e8f0; vertical-align:top; }}
  th {{ font-size:10.5px; text-transform:uppercase; color:var(--muted); background:#f1f5f9; }}
  .badge {{ display:inline-block; padding:2px 7px; border-radius:999px; font-size:10px; font-weight:700; margin:1px; }}
  .b-ok {{ background:#dcfce7; color:#166534; }}
  .b-info {{ background:#dbeafe; color:#1d4ed8; }}
  .b-warn {{ background:#fef3c7; color:#92400e; }}
  .b-err {{ background:#fee2e2; color:#991b1b; }}
  .b-muted {{ background:#e2e8f0; color:#334155; }}
  .m {{ font-size:11px; color:var(--muted); margin-top:2px; }}
</style>
</head>
<body>
<div class="wrap">
  <header class="hero">
    <div class="kicker">Aerospace-Testing-DB · Survey Visualizzazione &amp; Reporting</div>
    <h1>24 Archetipi di Grafici &amp; 7 Archetipi di Report → 6 Primitive per DAGO v10</h1>
    <p style="margin:6px 0 0;color:#334155">Mappatura completa della grammatica visiva e documentale usata nelle prove di volo (NTPS, USAF TPS, ADS-33E, CS-FSTD, CS-25/29, RoCS, SC-VTOL, T-FLEX, DLR) per progettare <code>[M] Manifest</code> e <code>(V) Visual</code> senza proliferazione di codice.</p>
  </header>

  <h2>1. Unificazione: 24 Grafici ridotti a 6 Primitive Componibili in <code>[M]</code></h2>
  <div class="prim-grid" id="prim-grid"></div>

  <h2>2. Catalogo Interattivo dei 24 Archetipi di Grafici</h2>
  <div class="filters">
    <b>Filtra:</b>
    <select id="f-cls"><option value="">Tutte le classi</option><option value="ala fissa">ala fissa</option><option value="ala rotante">ala rotante</option><option value="ibridi">ibridi (ala fissa + rotante)</option></select>
    <select id="f-prim"><option value="">Tutte le primitive</option></select>
    <select id="f-prio"><option value="">Tutte le priorità v10</option><option value="Alta">Priorità Alta</option><option value="Media">Priorità Media</option><option value="Bassa">Priorità Bassa</option></select>
    <input id="f-q" type="search" placeholder="Cerca grafico, standard (ADS-33, QTG, Flutter…)" style="min-width:240px" />
    <span id="f-cnt" style="margin-left:auto;color:#475569"></span>
  </div>
  <div class="card" id="plots-tbl"></div>

  <h2>3. Catalogo dei 7 Archetipi di Reporting Aerospaziale</h2>
  <div class="card" id="reports-tbl"></div>
</div>
<script>
const S = {payload};
function esc(x){{ return String(x==null?"":x).replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c])); }}

document.getElementById("prim-grid").innerHTML = S.rendering_primitives.map(p =>
  `<div class="prim-card"><span class="badge b-info">${{esc(p.id)}}</span><div style="font-weight:700;margin-top:4px">${{esc(p.name)}}</div><div class="m">${{esc(p.desc)}}</div></div>`
).join("");

const primSel = document.getElementById("f-prim");
S.rendering_primitives.forEach(p => {{ const o = document.createElement("option"); o.value = p.id; o.textContent = p.id + " · " + p.name; primSel.appendChild(o); }});

const flatPlots = S.plot_families.flatMap(f => f.plots.map(p => Object.assign({{ family: f.family }}, p)));

function renderPlots() {{
  const cls = document.getElementById("f-cls").value;
  const prim = document.getElementById("f-prim").value;
  const prio = document.getElementById("f-prio").value;
  const q = document.getElementById("f-q").value.toLowerCase();
  const rows = flatPlots.filter(p =>
    (!cls || p.classes.includes(cls)) &&
    (!prim || p.primitive.includes(prim)) &&
    (!prio || p.v10_priority.startsWith(prio)) &&
    (!q || JSON.stringify(p).toLowerCase().includes(q))
  );
  document.getElementById("f-cnt").innerHTML = `<b>${{rows.length}}</b> / ${{flatPlots.length}} grafici`;
  document.getElementById("plots-tbl").innerHTML = `<table>
    <thead><tr><th>ID &amp; Famiglia</th><th>Grafico &amp; Scopo</th><th>Primitiva [M]</th><th>Classi</th><th>Standard</th><th>v9.0</th><th>Priorità v10</th></tr></thead>
    <tbody>${{rows.map(p => {{
      const v9c = p.v9.startsWith("Presente") ? "b-ok" : (p.v9.startsWith("Parziale") ? "b-warn" : "b-err");
      const prc = p.v10_priority.startsWith("Alta") ? "b-info" : (p.v10_priority.startsWith("Media") ? "b-warn" : "b-muted");
      return `<tr>
        <td><b>${{esc(p.id)}}</b><div class="m">${{esc(p.family)}}</div></td>
        <td><b>${{esc(p.name)}}</b><div class="m">${{esc(p.desc)}}</div></td>
        <td><span class="badge b-muted">${{esc(p.primitive)}}</span></td>
        <td>${{p.classes.map(c=>`<span class="badge b-info">${{esc(c)}}</span>`).join("")}}</td>
        <td class="m">${{esc(p.standards)}}</td>
        <td><span class="badge ${{v9c}}">${{esc(p.v9)}}</span></td>
        <td><span class="badge ${{prc}}">${{esc(p.v10_priority)}}</span></td>
      </tr>`;
    }}).join("")}}</tbody></table>`;
}}

document.getElementById("reports-tbl").innerHTML = `<table>
  <thead><tr><th>ID</th><th>Archetipo Report &amp; Contenuti Chiave</th><th>Fase &amp; Destinatari</th><th>Standard</th><th>Stato v9.0</th><th>Ruolo in DAGO v10</th></tr></thead>
  <tbody>${{S.report_archetypes.map(r => {{
    const vc = r.v9_status.startsWith("Assente") ? "b-err" : "b-warn";
    return `<tr>
      <td><b>${{esc(r.id)}}</b></td>
      <td><b>${{esc(r.name)}}</b><div class="m">${{esc(r.key_contents)}}</div></td>
      <td><b>${{esc(r.phase)}}</b><div class="m">${{esc(r.audience)}}</div></td>
      <td class="m">${{esc(r.standards)}}</td>
      <td><span class="badge ${{vc}}">${{esc(r.v9_status)}}</span></td>
      <td>${{esc(r.v10_role)}}</td>
    </tr>`;
  }}).join("")}}</tbody></table>`;

["f-cls","f-prim","f-prio"].forEach(id => document.getElementById(id).onchange = renderPlots);
document.getElementById("f-q").oninput = renderPlots;
renderPlots();
</script>
</body>
</html>"""


def main() -> None:
    data = json.loads((DB_ROOT / "data/plots_and_reporting_survey.json").read_text(encoding="utf-8"))
    (DB_ROOT / "docs/PLOTS_AND_REPORTING_SURVEY.md").write_text(build_md(data), encoding="utf-8")
    h = build_html(data)
    for p in (DB_ROOT / "docs/PLOTS_AND_REPORTING_SURVEY.html", OEI_DIST / "dago_plots_reporting_survey.html", ART_DIR / "dago_plots_reporting_survey.html"):
        p.write_text(h, encoding="utf-8")
        print(f"Written {p} ({len(h):,} bytes)")


if __name__ == "__main__":
    main()
