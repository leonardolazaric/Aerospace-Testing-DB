#!/usr/bin/env python3
"""Generates docs/DOMAINS_UNIFICATION_SURVEY.md and interactive docs/DOMAINS_UNIFICATION_SURVEY.html."""

from __future__ import annotations

import json
import pathlib

DB_ROOT = pathlib.Path("/home/antigravity/leonardolazaric/Aerospace-Testing-DB")
OEI_DIST = pathlib.Path("/home/antigravity/leonardolazaric/OEI/dist")
ART_DIR = pathlib.Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b5d39771-0584-450c-b7fa-ed9a5d082b27")


def build_md(data: dict) -> str:
    tot_naive = sum(d["naive_loc"] for d in data["domains"])
    tot_t0 = sum(d["tier0_loc"] for d in data["domains"])
    tot_t1 = sum(d["tier1_loc"] for d in data["domains"])
    cut_pct = round((1 - tot_t0 / max(1, tot_naive)) * 100)
    lines = [
        "# Survey di Unificazione su Tutti gli 8 Domini DAGO v10 & Ordine di Lavoro (Wave 1 → 5)",
        "",
        f"> **Principio chiave**: {data['core_principle']}",
        "",
        f"**Impatto dell'unificazione**: da `~{tot_naive:,} LOC` (stima per-feature) a **`~{tot_t0:,} LOC` (Tier 0 nucleo unificato, -{cut_pct}%)** + `~{tot_t1:,} LOC` (Tier 1 on-demand).",
        "",
        "## 1. Ordine di Sviluppo a Onde (Dipendenze tra Domini)",
        "",
        "| Wave | Domini | Perché in questo ordine | Exit Gate | Sforzo Naive → Tier 0 |",
        "|---|---|---|---|---|",
    ]
    for w in data["build_waves"]:
        lines.append(
            f"| **{w['wave']}** | `{' + '.join(w['domains'])}` | {w['why_first']} | {w['exit_gate']} | `~{w['naive_loc']}` → **`~{w['tier0_loc']} LOC`** |"
        )

    lines += ["", "## 2. Analisi di Unificazione per Singolo Dominio", ""]
    for d in data["domains"]:
        deps = ", ".join(f"`{x}`" for x in d["depends_on"]) or "*nessuna*"
        enab = ", ".join(f"`{x}`" for x in d["enables"])
        lines += [
            f"### `{d['id']}` — {d['name']} ({d['wave']})",
            f"- **Dipende da**: {deps} · **Abilita**: {enab} · **ADP coperti**: `{', '.join(d['adp_ids'])}`",
            f"- **Sforzo rivisto**: `~{d['naive_loc']} LOC` (naive) → **`~{d['tier0_loc']} LOC` (Tier 0)** + `~{d['tier1_loc']} LOC` (Tier 1)",
            "- **False differenze collassate**:",
        ]
        for fs in d["false_splits_collapsed"]:
            lines.append(f"  - {fs}")
        lines.append("- **Meccanismi unificati da costruire**:")
        for um in d["unified_mechanisms"]:
            lines.append(f"  - {um}")
        tv = d["tier_verdict"]
        lines += [
            f"- **Tier 0 (subito)**: {tv['tier0']}",
            f"- **Tier 1 (on-demand)**: {tv['tier1']}",
            f"- **Tier 2 (rimandato)**: {tv['tier2']}",
            "",
        ]
    return "\n".join(lines) + "\n"


def _svg_waves(waves: list[dict]) -> str:
    W, H = 1040, 155
    bw, gap, x0, y0, bh = 188, 18, 14, 24, 108
    colors = ["#2563eb", "#7c3aed", "#0891b2", "#059669", "#d97706"]
    parts = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="background:#fff;border:1px solid #cbd5e1;border-radius:10px">']
    parts.append('<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/></marker></defs>')
    for i, w in enumerate(waves):
        x = x0 + i * (bw + gap)
        c = colors[i % len(colors)]
        doms = " + ".join(w["domains"])
        parts.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="10" fill="#f8fafc" stroke="{c}" stroke-width="2"/>')
        parts.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="26" rx="8" fill="{c}"/>')
        parts.append(f'<text x="{x+10}" y="{y0+17}" font-size="11.5" font-weight="800" fill="#fff">{w["wave"]} · {doms}</text>')
        parts.append(f'<text x="{x+10}" y="{y0+46}" font-size="10.5" font-weight="700" fill="#0f172a">{w["name"].split("· ",1)[-1][:26]}</text>')
        parts.append(f'<text x="{x+10}" y="{y0+66}" font-size="10" fill="#475569">Naive: ~{w["naive_loc"]} LOC</text>')
        parts.append(f'<text x="{x+10}" y="{y0+84}" font-size="11" font-weight="800" fill="#166534">Tier 0: ~{w["tier0_loc"]} LOC</text>')
        parts.append(f'<text x="{x+10}" y="{y0+100}" font-size="9.5" fill="#64748b">(-{round((1-w["tier0_loc"]/max(1,w["naive_loc"]))*100)}% codice)</text>')
        if i < len(waves) - 1:
            ax1, ax2, ay = x + bw + 2, x + bw + gap - 3, y0 + bh / 2
            parts.append(f'<line x1="{ax1}" y1="{ay:.1f}" x2="{ax2}" y2="{ay:.1f}" stroke="#475569" stroke-width="2" marker-end="url(#arr)"/>')
    parts.append('<text x="14" y="15" font-size="10.5" font-weight="700" fill="#475569">ORDINE DI SVILUPPO OBBLIGATO (OGNI WAVE SBLOCCA LA SUCCESSIVA SENZA RISCRITTURE)</text>')
    parts.append('</svg>')
    return "\n".join(parts)


def build_html(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False)
    svg = _svg_waves(data["build_waves"])
    tot_naive = sum(d["naive_loc"] for d in data["domains"])
    tot_t0 = sum(d["tier0_loc"] for d in data["domains"])
    tot_t1 = sum(d["tier1_loc"] for d in data["domains"])
    cut_pct = round((1 - tot_t0 / max(1, tot_naive)) * 100)
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Survey Unificazione 8 Domini DAGO v10 &amp; Ordine di Sviluppo (Wave 1→5)</title>
<style>
  :root {{ --bg:#f8fafc; --panel:#ffffff; --fg:#0f172a; --muted:#475569; --border:#cbd5e1; --pri:#2563eb; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--fg); font-size:13px; line-height:1.45; }}
  .wrap {{ max-width:1340px; margin:0 auto; padding:20px 18px 60px; }}
  .hero {{ background:var(--panel); border:1px solid var(--border); border-radius:14px; padding:18px 22px; margin-bottom:16px; }}
  .kicker {{ font-size:11px; font-weight:800; letter-spacing:.08em; text-transform:uppercase; color:var(--pri); }}
  h1 {{ margin:4px 0 8px; font-size:21px; }}
  h2 {{ margin:22px 0 10px; font-size:17px; }}
  .thesis {{ background:#eff6ff; border-left:4px solid var(--pri); padding:10px 14px; border-radius:8px; color:#1e3a8a; }}
  .kpi-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:10px; margin-top:12px; }}
  .kpi {{ background:#f1f5f9; border:1px solid var(--border); border-radius:9px; padding:10px 12px; }}
  .kpi b {{ font-size:18px; display:block; }}
  .kpi span {{ font-size:11px; color:var(--muted); }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:14px; margin-bottom:16px; overflow-x:auto; }}
  .dom-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(420px,1fr)); gap:12px; }}
  .dom-card {{ background:var(--panel); border:1px solid var(--border); border-top:4px solid var(--pri); border-radius:12px; padding:14px; }}
  .dom-card ul {{ margin:5px 0 8px; padding-left:18px; font-size:12px; }}
  .dom-card li {{ margin-bottom:4px; }}
  .badge {{ display:inline-block; padding:2px 7px; border-radius:999px; font-size:10px; font-weight:700; margin:1px; }}
  .b-ok {{ background:#dcfce7; color:#166534; }}
  .b-info {{ background:#dbeafe; color:#1d4ed8; }}
  .b-warn {{ background:#fef3c7; color:#92400e; }}
  .b-err {{ background:#fee2e2; color:#991b1b; }}
  .b-muted {{ background:#e2e8f0; color:#334155; }}
  table {{ width:100%; border-collapse:collapse; font-size:12px; }}
  th, td {{ text-align:left; padding:7px 8px; border-bottom:1px solid #e2e8f0; vertical-align:top; }}
  th {{ font-size:10.5px; text-transform:uppercase; color:var(--muted); background:#f1f5f9; }}
  .filters {{ display:flex; gap:8px; flex-wrap:wrap; background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:10px 12px; margin-bottom:14px; align-items:center; }}
  select {{ border:1px solid var(--border); border-radius:6px; padding:5px 8px; font-size:12px; background:#fff; }}
  .m {{ font-size:11px; color:var(--muted); }}
</style>
</head>
<body>
<div class="wrap">
  <header class="hero">
    <div class="kicker">Aerospace-Testing-DB · Survey Unificazione Globale (8 Domini)</div>
    <h1>Unificazione di Tutti gli 8 Domini DAGO v10 &amp; Ordine di Sviluppo (Wave 1 → 5)</h1>
    <div class="thesis" id="thesis"></div>
    <div class="kpi-grid">
      <div class="kpi"><b>~{tot_naive:,} → ~{tot_t0:,} LOC</b><span>Taglio codice Tier 0 dopo unificazione (-{cut_pct}%)</span></div>
      <div class="kpi"><b>5 Onde (W1 → W5)</b><span>Ordine aciclico: (K+R) → (D+P) → [C] → [M]+(V) → [A]</span></div>
      <div class="kpi"><b>+~{tot_t1:,} LOC Tier 1</b><span>Estensioni opzionali on-demand (Polar2D, ULog, Co-Sim, Bundle)</span></div>
      <div class="kpi"><b>0 riscritture</b><span>Congelare (R) e (D) prima di [M]/(V) evita rework dei grafici</span></div>
    </div>
  </header>

  <h2>1. Grafo delle Dipendenze &amp; Ordine Obbligato di Lavoro (Wave 1 → Wave 5)</h2>
  <div class="card">
    {svg}
    <table style="margin-top:12px">
      <thead><tr><th>Wave</th><th>Domini</th><th>Obiettivo &amp; Perché in quest'ordine</th><th>Exit Gate (quando si passa alla Wave successiva)</th><th>Sforzo</th></tr></thead>
      <tbody id="wave-rows"></tbody>
    </table>
  </div>

  <h2>2. Survey di Unificazione per Singolo Dominio</h2>
  <div class="filters">
    <b>Filtra per Wave:</b>
    <select id="f-wave"><option value="">Tutte le Wave (W1–W5)</option><option value="W1">W1 · K + R</option><option value="W2">W2 · D + P</option><option value="W3">W3 · C</option><option value="W4">W4 · M + V</option><option value="W5">W5 · A</option></select>
  </div>
  <div class="dom-grid" id="dom-grid"></div>
</div>
<script>
const S = {payload};
function esc(x){{ return String(x==null?"":x).replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c])); }}
document.getElementById("thesis").textContent = S.core_principle;

document.getElementById("wave-rows").innerHTML = S.build_waves.map(w => `<tr>
  <td><span class="badge b-info">${{esc(w.wave)}}</span></td>
  <td><b>${{esc(w.domains.join(" + "))}}</b></td>
  <td><b>${{esc(w.goal)}}</b><div class="m"><b>Perché ora:</b> ${{esc(w.why_first)}}</div></td>
  <td class="m">${{esc(w.exit_gate)}}</td>
  <td><span class="badge b-muted">~${{w.naive_loc}}</span> → <span class="badge b-ok">~${{w.tier0_loc}} LOC</span></td>
</tr>`).join("");

function renderDoms() {{
  const wf = document.getElementById("f-wave").value;
  const list = S.domains.filter(d => !wf || d.wave === wf);
  document.getElementById("dom-grid").innerHTML = list.map(d => `<div class="dom-card">
    <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap">
      <span class="badge b-info">${{esc(d.wave)}}</span>
      <span style="font-size:15px;font-weight:800">(${{esc(d.id)}}) ${{esc(d.name)}}</span>
      <span class="badge b-ok" style="margin-left:auto">~${{d.naive_loc}} → ~${{d.tier0_loc}} LOC</span>
    </div>
    <div class="m" style="margin-top:4px"><b>Dipende da:</b> ${{d.depends_on.length ? d.depends_on.join(", ") : "nessuno"}} · <b>Abilita:</b> ${{d.enables.join(", ")}} · <b>ADP:</b> ${{d.adp_ids.join(", ")}}</div>
    <div style="font-weight:700;margin-top:8px;color:#1e3a8a">False differenze smontate:</div>
    <ul>${{d.false_splits_collapsed.map(x => `<li>${{esc(x)}}</li>`).join("")}}</ul>
    <div style="font-weight:700;color:#166534">Meccanismi unificati da costruire (Tier 0):</div>
    <ul>${{d.unified_mechanisms.map(x => `<li>${{esc(x)}}</li>`).join("")}}</ul>
    <div class="m">
      <span class="badge b-ok">Tier 0</span> ${{esc(d.tier_verdict.tier0)}}<br/>
      <span class="badge b-warn">Tier 1 (+~${{d.tier1_loc}} LOC)</span> ${{esc(d.tier_verdict.tier1)}}<br/>
      <span class="badge b-err">Tier 2 (Rimandato)</span> ${{esc(d.tier_verdict.tier2)}}
    </div>
  </div>`).join("");
}}
document.getElementById("f-wave").onchange = renderDoms;
renderDoms();
</script>
</body>
</html>"""


def main() -> None:
    data = json.loads((DB_ROOT / "data/domains_unification_survey.json").read_text(encoding="utf-8"))
    (DB_ROOT / "docs/DOMAINS_UNIFICATION_SURVEY.md").write_text(build_md(data), encoding="utf-8")
    h = build_html(data)
    for p in (DB_ROOT / "docs/DOMAINS_UNIFICATION_SURVEY.html", OEI_DIST / "dago_domains_unification_survey.html", ART_DIR / "dago_domains_unification_survey.html"):
        p.write_text(h, encoding="utf-8")
        print(f"Written {p} ({len(h):,} bytes)")


if __name__ == "__main__":
    main()
