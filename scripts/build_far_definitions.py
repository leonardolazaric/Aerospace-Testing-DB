#!/usr/bin/env python3
"""Generates docs/FAR_25_29_DEFINITIONS.md and interactive docs/FAR_25_29_DEFINITIONS.html."""

from __future__ import annotations

import json
import pathlib

DB_ROOT = pathlib.Path("/home/antigravity/leonardolazaric/Aerospace-Testing-DB")
OEI_DIST = pathlib.Path("/home/antigravity/leonardolazaric/OEI/dist")
ART_DIR = pathlib.Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b5d39771-0584-450c-b7fa-ed9a5d082b27")


def build_md(data: dict) -> str:
    lines = [
        "# Database Definizioni Aeronautiche — FAR 25 & FAR 29 (per DAGO v10)",
        "",
        f"> {data['scope']}",
        "",
        "## 1. Tassonomia Tag Canonici per Poligoni, Soglie e Allarmi in DAGO",
        "",
        "### Livelli di Pericolosità (`14 CFR 25.1322 / 29.1322`)",
        "| Tag | Riferimento FAR | Significato |",
        "|---|---|---|",
    ]
    for s in data["dago_tag_taxonomy"]["severity_tags"]:
        lines.append(f"| **`{s['tag']}`** | {s['far_ref']} | {s['meaning']} |")
    lines += [
        "",
        "### Inviluppi di Volo (`FAA AC 25-7D HQRM / 14 CFR 25.301`)",
        "| Tag | Nome | Riferimento FAR | Significato |",
        "|---|---|---|---|",
    ]
    for e in data["dago_tag_taxonomy"]["envelope_tags"]:
        lines.append(f"| **`{e['tag']}`** | {e['name']} | {e['far_ref']} | {e['meaning']} |")
    lines += [
        "",
        "## 2. Glossario Completo delle Definizioni FAR 25 & FAR 29",
        "",
        "| ID | Categoria | Termine | Norma | Definizione | Uso in DAGO v10 |",
        "|---|---|---|---|---|---|",
    ]
    for d in data["definitions"]:
        lines.append(
            f"| `{d['id']}` | {d['category']} | **{d['term']}** | {d['regulation']} | {d['definition']} | {d['dago_use']} |"
        )
    return "\n".join(lines) + "\n"


def build_html(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Database Definizioni Aeronautiche · FAR 25 &amp; FAR 29 (DAGO v10)</title>
<style>
  :root {{ --bg:#f8fafc; --panel:#ffffff; --fg:#0f172a; --muted:#475569; --border:#cbd5e1; --pri:#2563eb; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--fg); font-size:13px; line-height:1.45; }}
  .wrap {{ max-width:1340px; margin:0 auto; padding:18px 18px 60px; }}
  .hero {{ background:var(--panel); border:1px solid var(--border); border-radius:14px; padding:16px 20px; margin-bottom:14px; }}
  .kicker {{ font-size:11px; font-weight:800; letter-spacing:.08em; text-transform:uppercase; color:var(--pri); }}
  h1 {{ margin:4px 0 6px; font-size:20px; }}
  h2 {{ margin:18px 0 10px; font-size:16px; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(260px,1fr)); gap:10px; margin-bottom:14px; }}
  .tcard {{ background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:10px 12px; }}
  .filters {{ display:flex; gap:8px; flex-wrap:wrap; background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:9px 12px; margin-bottom:12px; align-items:center; }}
  select, input {{ border:1px solid var(--border); border-radius:6px; padding:5px 8px; font-size:12px; background:#fff; }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:12px 14px; overflow-x:auto; }}
  table {{ width:100%; border-collapse:collapse; font-size:12.5px; }}
  th, td {{ text-align:left; padding:8px; border-bottom:1px solid #e2e8f0; vertical-align:top; }}
  th {{ font-size:10.5px; text-transform:uppercase; color:var(--muted); background:#f1f5f9; }}
  .pill {{ display:inline-block; padding:2px 8px; border-radius:999px; font-size:10.5px; font-weight:800; color:#fff; }}
  .m {{ font-size:11px; color:var(--muted); margin-top:2px; }}
  code {{ background:#e2e8f0; padding:1px 4px; border-radius:4px; font-size:11.5px; }}
</style>
</head>
<body>
<div class="wrap">
  <header class="hero">
    <div class="kicker">Aerospace-Testing-DB · Database Definizioni Aeronautiche (FAR 25 &amp; FAR 29)</div>
    <h1>Definizioni Ufficiali FAR 25 &amp; FAR 29 → Tag Inviluppi &amp; Allarmi in DAGO v10</h1>
    <p style="margin:6px 0 0;color:#334155" id="scope"></p>
  </header>

  <h2>1. Tag Canonici di Pericolosità (14 CFR 25.1322 / 29.1322) &amp; Inviluppi (AC 25-7D)</h2>
  <div class="grid" id="sev-grid"></div>
  <div class="grid" id="env-grid"></div>

  <h2>2. Glossario Definizioni FAR 25 &amp; FAR 29</h2>
  <div class="filters">
    <b>Categoria:</b>
    <select id="f-cat"><option value="">Tutte le categorie</option></select>
    <input id="f-q" type="search" placeholder="Cerca Limit Load, LFE, Caution, VNE, Category A…" style="min-width:260px" />
    <span id="cnt" style="margin-left:auto;color:#475569"></span>
  </div>
  <div class="card" id="tbl"></div>
</div>
<script>
const D = {payload};
function esc(x){{ return String(x==null?"":x).replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c])); }}
function fmt(s){{ return esc(s).replace(/`([^`]+)`/g, "<code>$1</code>"); }}
document.getElementById("scope").textContent = D.scope;

document.getElementById("sev-grid").innerHTML = D.dago_tag_taxonomy.severity_tags.map(s =>
  `<div class="tcard" style="border-top:4px solid ${{s.color}}"><span class="pill" style="background:${{s.color}}">${{esc(s.tag)}}</span><div class="m"><b>${{esc(s.far_ref)}}</b></div><div style="margin-top:4px">${{esc(s.meaning)}}</div></div>`
).join("");

document.getElementById("env-grid").innerHTML = D.dago_tag_taxonomy.envelope_tags.map((e, i) => {{
  const col = ["#16a34a","#d97706","#dc2626"][i] || "#2563eb";
  return `<div class="tcard" style="border-left:4px solid ${{col}}"><span class="pill" style="background:${{col}}">${{esc(e.tag)}}</span> <b>${{esc(e.name)}}</b><div class="m">${{esc(e.far_ref)}}</div><div style="margin-top:4px">${{esc(e.meaning)}}</div></div>`;
}}).join("");

const cats = Array.from(new Set(D.definitions.map(x => x.category)));
const sel = document.getElementById("f-cat");
cats.forEach(c => {{ const o = document.createElement("option"); o.value = c; o.textContent = c; sel.appendChild(o); }});

function render() {{
  const cat = sel.value;
  const q = document.getElementById("f-q").value.toLowerCase();
  const rows = D.definitions.filter(x => (!cat || x.category === cat) && (!q || JSON.stringify(x).toLowerCase().includes(q)));
  document.getElementById("cnt").innerHTML = `<b>${{rows.length}}</b> / ${{D.definitions.length}} definizioni`;
  document.getElementById("tbl").innerHTML = `<table>
    <thead><tr><th>ID</th><th>Categoria &amp; Norma</th><th>Termine</th><th>Definizione Ufficiale FAR</th><th>Uso in DAGO v10</th></tr></thead>
    <tbody>${{rows.map(x => `<tr>
      <td><b>${{esc(x.id)}}</b></td>
      <td><b>${{esc(x.category)}}</b><div class="m">${{esc(x.regulation)}}</div></td>
      <td><b>${{esc(x.term)}}</b></td>
      <td>${{esc(x.definition)}}</td>
      <td style="color:#1e3a8a">${{fmt(x.dago_use)}}</td>
    </tr>`).join("")}}</tbody></table>`;
}}
sel.onchange = render;
document.getElementById("f-q").oninput = render;
render();
</script>
</body>
</html>"""


def main() -> None:
    data = json.loads((DB_ROOT / "data/far_definitions.json").read_text(encoding="utf-8"))
    (DB_ROOT / "docs/FAR_25_29_DEFINITIONS.md").write_text(build_md(data), encoding="utf-8")
    h = build_html(data)
    for p in (DB_ROOT / "docs/FAR_25_29_DEFINITIONS.html", OEI_DIST / "dago_far_definitions.html", ART_DIR / "dago_far_definitions.html"):
        p.write_text(h, encoding="utf-8")
        print(f"Written {p} ({len(h):,} bytes)")


if __name__ == "__main__":
    main()
