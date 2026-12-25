#!/usr/bin/env python3
"""Generates per-domain detailed gap audit (docs/DOMAIN_GAP_AUDIT.md & interactive HTML)."""

from __future__ import annotations

import json
import pathlib

DB_ROOT = pathlib.Path("/home/antigravity/leonardolazaric/Aerospace-Testing-DB")
OEI_DIST = pathlib.Path("/home/antigravity/leonardolazaric/OEI/dist")
ART_DIR = pathlib.Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b5d39771-0584-450c-b7fa-ed9a5d082b27")


def build_md(data: dict) -> str:
    lines = [
        "# Audit Dettagliato per Singolo Dominio DAGO (DB → DAGO → C'è / Manca → Modifica)",
        "",
        f"> **Metodo**: {data['method']}",
        "",
    ]
    for dom in data["domains"]:
        lines += [
            f"---",
            f"## `{dom['wave']}` · `({dom['id']})` {dom['name']}",
            f"**File DAGO ispezionati**: " + ", ".join(f"`{f}`" for f in dom["dago_files"]),
            "",
        ]
        for it in dom["items"]:
            lines += [
                f"### {it['topic']} ({', '.join(it['sources'])})",
                "",
                "**1. Cosa ho trovato nei documenti del database:**",
            ]
            for x in it["found_in_db"]:
                lines.append(f"- {x}")
            lines += ["", "**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**"]
            for x in it["found_in_dago"]:
                lines.append(f"- {x}")
            lines += ["", "**3. Quindi — ✅ C'È vs ❌ MANCA:**"]
            for x in it["present"]:
                lines.append(f"- ✅ **C'È**: {x}")
            for x in it["missing"]:
                lines.append(f"- ❌ **MANCA**: {x}")
            lines += ["", f"**4. Modifica precisa da fare:** {it['modifications']}", ""]
    return "\n".join(lines) + "\n"


def build_html(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Audit Dettagliato per Dominio DAGO · Trovato nel DB vs Trovato in DAGO</title>
<style>
  :root {{ --bg:#f8fafc; --panel:#ffffff; --fg:#0f172a; --muted:#475569; --border:#cbd5e1; --pri:#2563eb; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--fg); font-size:13px; line-height:1.45; }}
  .wrap {{ max-width:1360px; margin:0 auto; padding:18px 18px 60px; }}
  .hero {{ background:var(--panel); border:1px solid var(--border); border-radius:14px; padding:16px 20px; margin-bottom:14px; }}
  .kicker {{ font-size:11px; font-weight:800; letter-spacing:.08em; text-transform:uppercase; color:var(--pri); }}
  h1 {{ margin:4px 0 6px; font-size:20px; }}
  .tabs {{ display:flex; gap:6px; flex-wrap:wrap; margin-bottom:14px; }}
  .tab {{ border:1px solid var(--border); background:var(--panel); color:var(--fg); border-radius:8px; padding:7px 12px; font-weight:700; cursor:pointer; font-size:12px; }}
  .tab.active {{ background:var(--pri); color:#fff; border-color:var(--pri); }}
  .dom-head {{ background:var(--panel); border:1px solid var(--border); border-left:4px solid var(--pri); border-radius:10px; padding:12px 16px; margin-bottom:14px; }}
  .audit-card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:14px 16px; margin-bottom:14px; }}
  .audit-title {{ display:flex; align-items:center; gap:8px; flex-wrap:wrap; margin-bottom:10px; padding-bottom:8px; border-bottom:1px solid #e2e8f0; }}
  .audit-title h3 {{ margin:0; font-size:15px; }}
  .cols {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(290px,1fr)); gap:12px; }}
  .box {{ border:1px solid #e2e8f0; border-radius:9px; padding:10px 12px; background:#f8fafc; }}
  .box h4 {{ margin:0 0 6px; font-size:11.5px; text-transform:uppercase; letter-spacing:.04em; color:#334155; }}
  .box ul {{ margin:0; padding-left:16px; font-size:12px; }}
  .box li {{ margin-bottom:4px; }}
  .box-ok {{ background:#f0fdf4; border-color:#bbf7d0; }}
  .box-miss {{ background:#fef2f2; border-color:#fecaca; }}
  .mod-bar {{ margin-top:10px; background:#eff6ff; border:1px solid #bfdbfe; border-radius:8px; padding:9px 12px; font-size:12.5px; color:#1e3a8a; }}
  .badge {{ display:inline-block; padding:2px 7px; border-radius:999px; font-size:10px; font-weight:700; }}
  .b-info {{ background:#dbeafe; color:#1d4ed8; }}
  .b-muted {{ background:#e2e8f0; color:#334155; }}
  .b-ok {{ background:#dcfce7; color:#166534; }}
  .b-err {{ background:#fee2e2; color:#991b1b; }}
  code {{ background:#e2e8f0; padding:1px 4px; border-radius:4px; font-size:11.5px; }}
</style>
</head>
<body>
<div class="wrap">
  <header class="hero">
    <div class="kicker">DAGO v10 · Audit Puntuale per Singolo Dominio (38 Documenti DB → Codice DAGO Reale)</div>
    <h1>Trovato nel Database → Trovato in DAGO → ✅ C'è / ❌ Manca → Modifica Esatta</h1>
    <p style="margin:6px 0 0;color:#334155" id="method"></p>
  </header>

  <nav class="tabs" id="tabs"></nav>
  <div id="content"></div>
</div>
<script>
const A = {payload};
function esc(x){{ return String(x==null?"":x).replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c])); }}
document.getElementById("method").textContent = A.method;

let activeId = "V"; // Open on (V) Visual by default as requested in the user's example, with all 8 tabs 1-click away

function renderTabs() {{
  document.getElementById("tabs").innerHTML = A.domains.map(d =>
    `<button class="tab ${{d.id === activeId ? 'active' : ''}}" data-id="${{d.id}}">${{d.wave}} · (${{d.id}}) ${{esc(d.name.split('—')[0].trim())}} (${{d.items.length}})</button>`
  ).join("") + `<button class="tab ${{activeId === 'ALL' ? 'active' : ''}}" data-id="ALL">Tutti gli 8 Domini</button>`;
  document.querySelectorAll("#tabs .tab").forEach(b => b.onclick = () => {{ activeId = b.dataset.id; renderTabs(); renderBody(); }});
}}

function renderDom(d) {{
  return `
    <div class="dom-head">
      <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap">
        <span class="badge b-info">${{esc(d.wave)}}</span>
        <b style="font-size:16px">(${{esc(d.id)}}) ${{esc(d.name)}}</b>
      </div>
      <div style="margin-top:5px;font-size:11.5px;color:#475569"><b>File DAGO verificati:</b> ${{d.dago_files.map(f => `<code>${{esc(f)}}</code>`).join(" ")}}</div>
    </div>
    ${{d.items.map(it => `
      <div class="audit-card">
        <div class="audit-title">
          <h3>${{esc(it.topic)}}</h3>
          <div style="margin-left:auto">${{it.sources.map(s => `<span class="badge b-info">${{esc(s)}}</span>`).join(" ")}}</div>
        </div>
        <div class="cols">
          <div class="box">
            <h4>1. Ho trovato questo nei documenti DB</h4>
            <ul>${{it.found_in_db.map(x => `<li>${{esc(x)}}</li>`).join("")}}</ul>
          </div>
          <div class="box">
            <h4>2. Ho trovato questo oggi in DAGO</h4>
            <ul>${{it.found_in_dago.map(x => `<li>${{esc(x)}}</li>`).join("")}}</ul>
          </div>
          <div class="box box-ok">
            <h4>3a. ✅ Quindi questo C'È</h4>
            <ul>${{it.present.map(x => `<li>${{esc(x)}}</li>`).join("")}}</ul>
          </div>
          <div class="box box-miss">
            <h4>3b. ❌ Quindi questo MANCA</h4>
            <ul>${{it.missing.map(x => `<li>${{esc(x)}}</li>`).join("")}}</ul>
          </div>
        </div>
        <div class="mod-bar"><b>4. Modifica precisa da fare:</b> ${{esc(it.modifications)}}</div>
      </div>
    `).join("")}}`;
}}

function renderBody() {{
  const list = activeId === "ALL" ? A.domains : A.domains.filter(d => d.id === activeId);
  document.getElementById("content").innerHTML = list.map(renderDom).join("");
}}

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
