#!/usr/bin/env python3
"""Generates docs/PLOTS_AND_REPORTING_SURVEY.md and interactive docs/PLOTS_AND_REPORTING_SURVEY.html."""

from __future__ import annotations

import json
import pathlib

DB_ROOT = pathlib.Path("/home/antigravity/leonardolazaric/Aerospace-Testing-DB")
OEI_DIST = pathlib.Path("/home/antigravity/leonardolazaric/OEI/dist")
ART_DIR = pathlib.Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b5d39771-0584-450c-b7fa-ed9a5d082b27")


def build_md(data: dict) -> str:
    lines = [
        "# Survey Tipologie di Grafici e Reporting Aerospaziale (v2 · Analisi di Unificazione)",
        "",
        f"> **Tesi chiave**: {data['unification_thesis']}",
        "",
        "## 1. Motori Reali vs Nomi di Dominio (24 Grafici + 7 Report → 6 Mini-Motori)",
        "",
        "| Motore | Archetipi coperti | Stato v9/v8 | Piccole generalizzazioni necessarie | Stima sforzo |",
        "|---|---|---|---|---|",
    ]
    for e in data["core_engines"]:
        gens = "; ".join(e["small_generalizations"])
        lines.append(
            f"| `{e['id']}` **{e['name']}** | **{e['plots_covered']}** | {e['already_in_v9']} | {gens} | `{e['est_loc']}` |"
        )

    lines += ["", "## 2. Giudizio Rivisto sulle Cose da Implementare", ""]
    for v in data["revised_implementation_verdict"]:
        lines.append(f"### {v['tier']} — *{v['effort']}*")
        for it in v["items"]:
            lines.append(f"- {it}")
        lines.append("")

    lines += ["## 3. Tassonomia dei 24 Grafici: Rendering vs Preset `(R)` vs Calcolo `(D)`", ""]
    for fam in data["plot_families"]:
        lines += [
            f"### {fam['family']}",
            "| ID | Grafico | Motore | Codice grafico nuovo | Calcolo / Riduzione `(D)` | Priorità v10 |",
            "|---|---|---|---|---|---|",
        ]
        for pl in fam["plots"]:
            lines.append(
                f"| `{pl['id']}` | **{pl['name']}** | `{pl['engine']}` | {pl['new_code_needed']} | {pl['data_compute']} | **{pl['v10_priority']}** |"
            )
        lines.append("")

    lines += [
        "## 4. Tassonomia dei 7 Report (6 su 7 = stesso `VisualBook` + `ViewTemplate` JSON)",
        "",
        "| ID | Tipo Report | Motore | Fase | Stato v9 | Ruolo rivisto v10 |",
        "|---|---|---|---|---|---|",
    ]
    for r in data["report_archetypes"]:
        lines.append(
            f"| `{r['id']}` | **{r['name']}** | `{r['engine']}` | {r['phase']} | {r['v9_status']} | {r['v10_role']} |"
        )
    return "\n".join(lines) + "\n"


def build_html(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Survey Grafici &amp; Reporting Aerospaziale (v2 · Unificazione) · DAGO v10</title>
<style>
  :root {{ --bg:#f8fafc; --panel:#ffffff; --fg:#0f172a; --muted:#475569; --border:#cbd5e1; --pri:#2563eb; --ok:#16a34a; --warn:#d97706; --err:#dc2626; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--fg); font-size:13px; line-height:1.45; }}
  .wrap {{ max-width:1340px; margin:0 auto; padding:20px 18px 60px; }}
  .hero {{ background:var(--panel); border:1px solid var(--border); border-radius:14px; padding:18px 22px; margin-bottom:16px; }}
  .kicker {{ font-size:11px; font-weight:800; letter-spacing:.08em; text-transform:uppercase; color:var(--pri); }}
  h1 {{ margin:4px 0 8px; font-size:21px; }}
  h2 {{ margin:22px 0 10px; font-size:17px; }}
  .thesis {{ background:#eff6ff; border-left:4px solid var(--pri); padding:10px 14px; border-radius:8px; color:#1e3a8a; font-size:13px; }}
  .grid3 {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(310px,1fr)); gap:12px; margin-bottom:16px; }}
  .tier-card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:14px; }}
  .tier-0 {{ border-top:4px solid var(--ok); }}
  .tier-1 {{ border-top:4px solid var(--warn); }}
  .tier-2 {{ border-top:4px solid var(--err); }}
  .tier-card ul {{ margin:8px 0 0; padding-left:18px; }}
  .tier-card li {{ margin-bottom:5px; }}
  .eng-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(320px,1fr)); gap:10px; margin-bottom:16px; }}
  .eng-card {{ background:var(--panel); border:1px solid var(--border); border-top:3px solid var(--pri); border-radius:10px; padding:12px 14px; }}
  .eng-card ul {{ margin:6px 0 0; padding-left:16px; font-size:11.5px; color:#334155; }}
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
    <div class="kicker">Aerospace-Testing-DB · Survey v2 · Analisi di Unificazione</div>
    <h1>24 Grafici &amp; 7 Report smontati all'osso: quanto è davvero codice nuovo?</h1>
    <div class="thesis" id="thesis"></div>
  </header>

  <h2>1. Giudizio Rivisto: Cosa Implementare Subito, Cosa Dopo, Cosa Evitare</h2>
  <div class="grid3" id="verdict-grid"></div>

  <h2>2. I 6 Mini-Motori Reali (e le piccole generalizzazioni che sbloccano tutto)</h2>
  <div class="eng-grid" id="eng-grid"></div>

  <h2>3. Mappa Dettagliata dei 24 Grafici: Motore vs Codice Nuovo vs Calcolo Dati</h2>
  <div class="filters">
    <b>Filtra:</b>
    <select id="f-eng"><option value="">Tutti i motori</option></select>
    <select id="f-cls"><option value="">Tutte le classi</option><option value="ala fissa">ala fissa</option><option value="ala rotante">ala rotante</option><option value="ibridi">ibridi (ala fissa + rotante)</option></select>
    <select id="f-zero"><option value="">Tutti</option><option value="zero">Solo ZERO codice grafico (solo JSON in R)</option><option value="code">Richiede generalizzazione codice</option></select>
    <input id="f-q" type="search" placeholder="Cerca grafico, standard (ADS-33, QTG, Flutter…)" style="min-width:240px" />
    <span id="f-cnt" style="margin-left:auto;color:#475569"></span>
  </div>
  <div class="card" id="plots-tbl"></div>

  <h2>4. I 7 Archetipi di Reporting (6 su 7 = stesso VisualBook + ViewTemplate JSON)</h2>
  <div class="card" id="reports-tbl"></div>
</div>
<script>
const S = {payload};
function esc(x){{ return String(x==null?"":x).replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c])); }}

document.getElementById("thesis").textContent = S.unification_thesis;

document.getElementById("verdict-grid").innerHTML = S.revised_implementation_verdict.map((v, i) =>
  `<div class="tier-card tier-${{i}}">
    <div style="font-weight:800;font-size:14px">${{esc(v.tier)}}</div>
    <div class="m" style="font-weight:700;color:#1e293b">${{esc(v.effort)}}</div>
    <ul>${{v.items.map(it => `<li>${{esc(it)}}</li>`).join("")}}</ul>
  </div>`
).join("");

document.getElementById("eng-grid").innerHTML = S.core_engines.map(e =>
  `<div class="eng-card">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:6px">
      <span class="badge b-info">${{esc(e.id)}}</span>
      <span class="badge b-ok">${{e.plots_covered}} archetipi</span>
      <span class="badge b-muted" style="margin-left:auto">${{esc(e.est_loc)}}</span>
    </div>
    <div style="font-weight:700;margin-top:6px;font-size:13.5px">${{esc(e.name)}}</div>
    <div class="m"><b>v8/v9:</b> ${{esc(e.already_in_v9)}}</div>
    <div class="m">${{esc(e.desc)}}</div>
    <ul>${{e.small_generalizations.map(g => `<li>${{esc(g)}}</li>`).join("")}}</ul>
  </div>`
).join("");

const engSel = document.getElementById("f-eng");
S.core_engines.filter(e => e.id !== "ENG-BOOK").forEach(e => {{
  const o = document.createElement("option");
  o.value = e.id;
  o.textContent = e.id + " · " + e.name;
  engSel.appendChild(o);
}});

const flatPlots = S.plot_families.flatMap(f => f.plots.map(p => Object.assign({{ family: f.family }}, p)));

function renderPlots() {{
  const eng = document.getElementById("f-eng").value;
  const cls = document.getElementById("f-cls").value;
  const zero = document.getElementById("f-zero").value;
  const q = document.getElementById("f-q").value.toLowerCase();
  const rows = flatPlots.filter(p => {{
    const isZero = p.new_code_needed.toUpperCase().includes("ZERO") || p.new_code_needed.startsWith("Già fatto");
    return (!eng || p.engine === eng) &&
      (!cls || p.classes.includes(cls)) &&
      (!zero || (zero === "zero" ? isZero : !isZero)) &&
      (!q || JSON.stringify(p).toLowerCase().includes(q));
  }});
  const zeroCnt = rows.filter(p => p.new_code_needed.toUpperCase().includes("ZERO") || p.new_code_needed.startsWith("Già fatto")).length;
  document.getElementById("f-cnt").innerHTML = `<b>${{rows.length}}</b> / ${{flatPlots.length}} grafici (<b>${{zeroCnt}}</b> a costo grafico zero / già pronti)`;
  document.getElementById("plots-tbl").innerHTML = `<table>
    <thead><tr><th>ID &amp; Famiglia</th><th>Grafico</th><th>Motore</th><th>Codice grafico nuovo</th><th>Calcolo / Riduzione (D)</th><th>Priorità v10</th></tr></thead>
    <tbody>${{rows.map(p => {{
      const isZero = p.new_code_needed.toUpperCase().includes("ZERO") || p.new_code_needed.startsWith("Già fatto");
      const cc = isZero ? "b-ok" : "b-warn";
      const prc = p.v10_priority.includes("Tier 0") ? "b-info" : (p.v10_priority.includes("Tier 1") ? "b-warn" : "b-muted");
      return `<tr>
        <td><b>${{esc(p.id)}}</b><div class="m">${{esc(p.family)}}</div></td>
        <td><b>${{esc(p.name)}}</b><div class="m">${{esc(p.desc)}}</div></td>
        <td><span class="badge b-info">${{esc(p.engine)}}</span></td>
        <td><span class="badge ${{cc}}">${{esc(p.new_code_needed)}}</span></td>
        <td class="m">${{esc(p.data_compute)}}</td>
        <td><span class="badge ${{prc}}">${{esc(p.v10_priority)}}</span></td>
      </tr>`;
    }}).join("")}}</tbody></table>`;
}}

document.getElementById("reports-tbl").innerHTML = `<table>
  <thead><tr><th>ID</th><th>Archetipo Report</th><th>Motore</th><th>Fase</th><th>Stato v9.0</th><th>Giudizio Rivisto v10</th></tr></thead>
  <tbody>${{S.report_archetypes.map(r => {{
    const ec = r.engine === "ENG-BOOK" ? "b-ok" : "b-err";
    return `<tr>
      <td><b>${{esc(r.id)}}</b></td>
      <td><b>${{esc(r.name)}}</b><div class="m">${{esc(r.key_contents)}}</div></td>
      <td><span class="badge ${{ec}}">${{esc(r.engine)}}</span></td>
      <td class="m">${{esc(r.phase)}}</td>
      <td><span class="badge b-muted">${{esc(r.v9_status)}}</span></td>
      <td>${{esc(r.v10_role)}}</td>
    </tr>`;
  }}).join("")}}</tbody></table>`;

["f-eng","f-cls","f-zero"].forEach(id => document.getElementById(id).onchange = renderPlots);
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
