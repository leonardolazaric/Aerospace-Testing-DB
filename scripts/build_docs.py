#!/usr/bin/env python3
"""Generate README.md, docs/DAGO_GAP_MATRIX.md, docs/V10_SCENARIOS.md, and docs/interactive_matrix.html
from single-source-of-truth JSON files in `data/`."""

from __future__ import annotations

from collections import Counter
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DOCS = ROOT / "docs"
DOCS.mkdir(parents=True, exist_ok=True)


def load_json(name: str) -> dict:
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def build_readme(docs_db: dict, gap_db: dict, scen_db: dict) -> str:
    docs = docs_db["documents"]
    adps = gap_db["adaptations"]
    by_lift = Counter(d["classe"]["portanza"] for d in docs)
    by_orig = Counter(d["origine"] for d in docs)
    by_chg = Counter(a["cambiamento"] for a in adps)

    lines = [
        "# Aerospace-Testing-DB",
        "",
        "Database curato di documentazione **con autori noti** su prove di volo sperimentali, simulazione di preparazione, validazione del simulatore rispetto ai dati di volo ed estrapolazione oltre i limiti volati — mappato sui **domini di DAGO v9** per progettare la roadmap **DAGO v10**.",
        "",
        "## Contenuto del Repository",
        "",
        "- [`data/documents.json`](data/documents.json) — **{} documenti firmati** (NASA NTRS, AIAA, VFS/ERF, DLR, NLR, TU Delft, ETH Zurich, Univ. Liverpool, PoliMi, Leonardo, Bell, Embraer, Joby, EAA/NATO).",
        "- [`data/dago_gap_matrix.json`](data/dago_gap_matrix.json) — **{} adattamenti** mappati sui 9 domini/ponti DAGO con `TAG: Cambiamento` e `TAG: raffinamenti`.",
        "- [`data/v10_scenarios.json`](data/v10_scenarios.json) — **3 Scenari di evoluzione v10** (3 assiemi alternativi di modifiche per `ala rotante`, `ala fissa`, `ala fissa + ala rotante`).",
        "- [`docs/DAGO_GAP_MATRIX.md`](docs/DAGO_GAP_MATRIX.md) — Matrice leggibile Domini DAGO × TAG.",
        "- [`docs/V10_SCENARIOS.md`](docs/V10_SCENARIOS.md) — Confronto dettagliato dei 3 scenari v10 (cosa sblocca vs cosa rimanda ciascun pacchetto).",
        "- [`docs/interactive_matrix.html`](docs/interactive_matrix.html) — Explorer HTML interattivo 100% offline con filtri multi-TAG e comparatore scenari v10.",
        "",
        "## Statistiche del Database",
        "",
        "### Distribuzione per Classe di Portanza",
        "| Classe (`portanza`) | Documenti |",
        "|---|---|",
    ]
    lines[4] = lines[4].format(len(docs))
    lines[5] = lines[5].format(len(adps))
    for k, v in sorted(by_lift.items()):
        lines.append(f"| `{k}` | **{v}** |")

    lines += [
        "",
        "### Distribuzione per Origine",
        "| Origine | Documenti |",
        "|---|---|",
    ]
    for k, v in sorted(by_orig.items()):
        lines.append(f"| `{k}` | **{v}** |")

    lines += [
        "",
        "### Distribuzione Adattamenti DAGO (`TAG: Cambiamento`)",
        "| Livello Cambiamento | Numero Adattamenti |",
        "|---|---|",
    ]
    for k in ("piccolo", "medio", "grande", "architetturale"):
        lines.append(f"| `{k}` | **{by_chg.get(k, 0)}** |")

    lines += [
        "",
        "## Indice Completo dei Documenti",
        "",
        "| ID | Anno | Autori / Ente | Classe (Portanza × Peso) | Contesto | Origine |",
        "|---|---|---|---|---|---|",
    ]
    for d in docs:
        auth = ", ".join(d["authors"][:2]) + (" et al." if len(d["authors"]) > 2 else "")
        cls = f"{d['classe']['portanza']} × {d['classe']['peso']}"
        ctx = "; ".join(d["contesto"])
        lines.append(f"| [{d['id']}]({d['url']}) | {d['year']} | **{auth}** ({d['organization']}) | {cls} | {ctx} | {d['origine']} |")

    return "\n".join(lines) + "\n"


def build_gap_md(docs_db: dict, gap_db: dict) -> str:
    adps = gap_db["adaptations"]
    domains = gap_db["dago_domains"]
    lines = [
        "# Matrice Adattamenti DAGO (Domini × TAG)",
        "",
        "Mappatura sistematica tra i **9 domini/ponti di DAGO v9** e i cluster di documenti raggruppati per `TAG: contesto`, `TAG: origine`, `TAG: classe` e `TAG: raffinamenti`.",
        "",
        "## Riepilogo per Dominio DAGO",
        "",
        "| Dominio | Modulo | Piccolo | Medio | Grande | Architetturale | IDs |",
        "|---|---|---|---|---|---|---|",
    ]
    for dom in domains:
        sub = [a for a in adps if a["domain"] == dom["id"]]
        c = Counter(a["cambiamento"] for a in sub)
        ids = ", ".join(a["id"] for a in sub) or "—"
        lines.append(
            f"| **{dom['id']} · {dom['name']}** | `{dom['module']}` | {c['piccolo']} | {c['medio']} | {c['grande']} | {c['architetturale']} | {ids} |"
        )

    lines += [
        "",
        "## Dettaglio Adattamenti (`TAG: Cambiamento` & `TAG: raffinamenti`)",
        "",
        "| ID | Dominio | Cambiamento | Titolo | TAG Trigger & Raffinamenti | Documenti | Adattamento Proposto |",
        "|---|---|---|---|---|---|---|",
    ]
    for a in adps:
        tgs = " · ".join(f"`{k}: {v}`" for k, v in a["triggered_by_tags"].items())
        dids = ", ".join(a["doc_ids"])
        lines.append(
            f"| **{a['id']}** | `{a['domain']}` | **`{a['cambiamento']}`** | {a['title']} | {tgs} | {dids} | {a['adaptation']} |"
        )
    return "\n".join(lines) + "\n"


def build_scenarios_md(docs_db: dict, gap_db: dict, scen_db: dict) -> str:
    adp_map = {a["id"]: a for a in gap_db["adaptations"]}
    doc_map = {d["id"]: d for d in docs_db["documents"]}

    lines = [
        "# 3 Scenari Strategici per DAGO v10",
        "",
        f"> {scen_db['philosophy']}",
        "",
        "## Confronto Rapido",
        "",
        "| Scenario | Classe Target | Piccolo | Medio | Grande | Architetturale | Doc Sbloccati | Doc Rimandati |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for s in scen_db["scenarios"]:
        ep = s["effort_profile"]
        lines.append(
            f"| **{s['id']}** | `{s['classe_target']}` | {ep['piccolo']} | {ep['medio']} | {ep['grande']} | {ep['architetturale']} | **{len(s['unlocks_doc_ids'])}** | {len(s['deferred_doc_ids'])} |"
        )

    # Identify common core adaptations present in all 3 scenarios
    common = sorted(set.intersection(*(set(s["included_adaptations"]) for s in scen_db["scenarios"])))
    lines += [
        "",
        "## Nucleo Comune Trasversale (presente in tutti e 3 gli scenari)",
        "",
    ]
    for aid in common:
        a = adp_map[aid]
        lines.append(f"- **`{aid}`** (`{a['domain']}` · `{a['cambiamento']}`): **{a['title']}** — {a['adaptation']}")

    for s in scen_db["scenarios"]:
        lines += [
            "",
            f"---",
            f"## {s['name']}",
            f"*{s['tagline']}*",
            "",
            "### Pacchetto di Modifiche Incluse",
        ]
        for aid in s["included_adaptations"]:
            a = adp_map[aid]
            lines.append(f"- **`{aid}`** (`{a['domain']}` · `{a['cambiamento']}`): {a['title']}")
        lines += ["", "### Cosa Sblocca (Capacità & Documenti DB)"]
        for cap in s["unlocks_capabilities"]:
            lines.append(f"- ✅ {cap}")
        lines.append("- **Documenti coperti**: " + ", ".join(f"`{did}` ({doc_map[did]['title'][:42]}…)" for did in s["unlocks_doc_ids"] if did in doc_map))
        lines += ["", "### Cosa Rimanda Consapevolmente"]
        for r in s["deferred_rationale"]:
            lines.append(f"- ⏸ {r}")

    return "\n".join(lines) + "\n"


def build_interactive_html(docs_db: dict, gap_db: dict, scen_db: dict) -> str:
    payload = json.dumps({"docs": docs_db, "gap": gap_db, "scenarios": scen_db}, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Aerospace-Testing-DB · Matrice DAGO &amp; Scenari v10</title>
<style>
  :root {{ --bg:#f8fafc; --panel:#ffffff; --fg:#0f172a; --muted:#475569; --border:#cbd5e1; --pri:#2563eb; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--fg); font-size:13px; }}
  header {{ background:var(--panel); border-bottom:1px solid var(--border); padding:14px 20px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px; }}
  h1 {{ margin:0; font-size:18px; }}
  .tabs {{ display:flex; gap:6px; flex-wrap:wrap; }}
  .tab {{ border:1px solid var(--border); background:var(--panel); color:var(--fg); border-radius:7px; padding:6px 12px; font-weight:600; cursor:pointer; }}
  .tab.active {{ background:var(--pri); color:#fff; border-color:var(--pri); }}
  main {{ max-width:1360px; margin:0 auto; padding:16px 20px 50px; }}
  .filters {{ display:flex; gap:8px; flex-wrap:wrap; background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:10px 12px; margin-bottom:14px; align-items:center; }}
  select, input {{ border:1px solid var(--border); border-radius:6px; padding:5px 8px; font-size:12px; background:#fff; color:var(--fg); }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:14px; margin-bottom:14px; overflow-x:auto; }}
  table {{ width:100%; border-collapse:collapse; font-size:12px; }}
  th, td {{ text-align:left; padding:7px 8px; border-bottom:1px solid #e2e8f0; vertical-align:top; }}
  th {{ font-size:10.5px; text-transform:uppercase; color:var(--muted); background:#f1f5f9; }}
  .badge {{ display:inline-block; padding:2px 7px; border-radius:999px; font-size:10.5px; font-weight:700; margin:1px 2px; }}
  .b-piccolo {{ background:#dcfce7; color:#166534; }}
  .b-medio {{ background:#dbeafe; color:#1d4ed8; }}
  .b-grande {{ background:#fef3c7; color:#92400e; }}
  .b-architetturale {{ background:#fee2e2; color:#991b1b; }}
  .b-tag {{ background:#f1f5f9; color:#334155; border:1px solid #cbd5e1; }}
  .b-dom {{ background:#eff6ff; color:#1e40af; border:1px solid #93c5fd; }}
  .scen-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(360px,1fr)); gap:14px; }}
  .scen-card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:16px; display:flex; flex-direction:column; gap:10px; }}
  .scen-card h3 {{ margin:0; font-size:15px; }}
  .kpi-row {{ display:flex; gap:6px; flex-wrap:wrap; }}
  a {{ color:var(--pri); text-decoration:none; font-weight:600; }}
  a:hover {{ text-decoration:underline; }}
  ul {{ margin:4px 0; padding-left:18px; }}
  li {{ margin-bottom:5px; }}
</style>
</head>
<body>
<header>
  <div>
    <h1>🛰️ Aerospace-Testing-DB · Matrice DAGO v9 → v10</h1>
    <div style="font-size:12px;color:#475569">28 fonti con autori verificati · 20 adattamenti DAGO · 3 scenari evolutivi v10</div>
  </div>
  <nav class="tabs" id="tabs">
    <button class="tab active" data-v="matrix">🧩 Matrice Domini DAGO × TAG</button>
    <button class="tab" data-v="scenarios">🚀 3 Scenari v10</button>
    <button class="tab" data-v="docs">📚 Database Documenti (28)</button>
  </nav>
</header>
<main>
  <section id="view-matrix"></section>
  <section id="view-scenarios" style="display:none"></section>
  <section id="view-docs" style="display:none"></section>
</main>
<script>
const DB = {payload};
function esc(s) {{ return String(s==null?"":s).replace(/[&<>"]/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c])); }}

function renderMatrix() {{
  const el = document.getElementById("view-matrix");
  const doms = DB.gap.dago_domains;
  const adps = DB.gap.adaptations;
  const chgF = (document.getElementById("f-chg") || {{value:""}}).value;
  const domF = (document.getElementById("f-dom") || {{value:""}}).value;
  const qF = ((document.getElementById("f-q") || {{value:""}}).value || "").toLowerCase();

  const filtered = adps.filter(a =>
    (!chgF || a.cambiamento === chgF) &&
    (!domF || a.domain === domF) &&
    (!qF || JSON.stringify(a).toLowerCase().includes(qF))
  );

  const summaryCols = doms.map(d => {{
    const sub = filtered.filter(a => a.domain === d.id);
    const pills = sub.map(a => `<span class="badge b-${{a.cambiamento}}" title="${{esc(a.title)}}">${{a.id}}</span>`).join(" ");
    return `<td>${{pills || '<span style="color:#94a3b8">—</span>'}}</td>`;
  }}).join("");

  el.innerHTML = `
    <div class="filters">
      <b>Filtri:</b>
      <select id="f-dom"><option value="">Tutti i domini DAGO</option>${{doms.map(d=>`<option value="${{d.id}}" ${{domF===d.id?"selected":""}}>${{d.id}} · ${{d.name}}</option>`).join("")}}</select>
      <select id="f-chg"><option value="">Tutti i Cambiamenti</option>${{["piccolo","medio","grande","architetturale"].map(c=>`<option value="${{c}}" ${{chgF===c?"selected":""}}>${{c}}</option>`).join("")}}</select>
      <input id="f-q" type="search" value="${{esc(qF)}}" placeholder="Cerca TAG, raffinamenti, DOC-ID…" style="min-width:220px" />
      <span style="margin-left:auto;color:#475569"><b>${{filtered.length}}</b> / ${{adps.length}} adattamenti</span>
    </div>
    <div class="card">
      <h3 style="margin:0 0 8px">Vista per Colonna · Domini DAGO v9</h3>
      <table><thead><tr>${{doms.map(d=>`<th>${{d.id}}<br><small>${{d.name}}</small></th>`).join("")}}</tr></thead>
      <tbody><tr>${{summaryCols}}</tr></tbody></table>
    </div>
    <div class="card">
      <table><thead><tr><th>ID</th><th>Dominio</th><th>Cambiamento</th><th>Adattamento &amp; Gap</th><th>TAG &amp; Raffinamenti</th><th>Documenti</th></tr></thead>
      <tbody>${{filtered.map(a=>`<tr>
        <td><b>${{a.id}}</b></td>
        <td><span class="badge b-dom">${{a.domain}}</span></td>
        <td><span class="badge b-${{a.cambiamento}}">${{a.cambiamento}}</span></td>
        <td><b>${{esc(a.title)}}</b><div style="color:#475569;margin-top:3px"><i>Gap:</i> ${{esc(a.gap)}}</div><div style="margin-top:3px"><i>Soluzione:</i> ${{esc(a.adaptation)}}</div></td>
        <td>${{Object.entries(a.triggered_by_tags).map(([k,v])=>`<span class="badge b-tag">${{esc(k)}}: ${{esc(v)}}</span>`).join(" ")}}</td>
        <td>${{a.doc_ids.map(id=>`<span class="badge b-tag">${{id}}</span>`).join(" ")}}</td>
      </tr>`).join("")}}</tbody></table>
    </div>`;
  document.getElementById("f-dom").onchange = renderMatrix;
  document.getElementById("f-chg").onchange = renderMatrix;
  document.getElementById("f-q").oninput = renderMatrix;
}}

function renderScenarios() {{
  const el = document.getElementById("view-scenarios");
  const adpMap = Object.fromEntries(DB.gap.adaptations.map(a => [a.id, a]));
  el.innerHTML = `
    <div class="card"><b>Strategia v10:</b> ${{esc(DB.scenarios.philosophy)}}</div>
    <div class="scen-grid">
      ${{DB.scenarios.scenarios.map(s => `
        <article class="scen-card">
          <div><span class="badge b-dom">${{esc(s.id)}}</span> <span class="badge b-tag">${{esc(s.classe_target)}}</span></div>
          <h3>${{esc(s.name)}}</h3>
          <div style="color:#475569">${{esc(s.tagline)}}</div>
          <div class="kpi-row">
            <span class="badge b-piccolo">piccolo: ${{s.effort_profile.piccolo}}</span>
            <span class="badge b-medio">medio: ${{s.effort_profile.medio}}</span>
            <span class="badge b-grande">grande: ${{s.effort_profile.grande}}</span>
            <span class="badge b-architetturale">architetturale: ${{s.effort_profile.architetturale}}</span>
          </div>
          <div><b>Modifiche incluse (${{s.included_adaptations.length}}):</b>
            <div style="margin-top:4px">${{s.included_adaptations.map(id => `<span class="badge b-${{adpMap[id].cambiamento}}" title="${{esc(adpMap[id].title)}}">${{id}} (${{adpMap[id].domain}})</span>`).join(" ")}}</div>
          </div>
          <div><b>✅ Cosa sblocca (${{s.unlocks_doc_ids.length}} documenti DB):</b>
            <ul>${{s.unlocks_capabilities.map(c => `<li>${{esc(c)}}</li>`).join("")}}</ul>
          </div>
          <div><b>⏸ Cosa rimanda consapevolmente:</b>
            <ul>${{s.deferred_rationale.map(r => `<li>${{esc(r)}}</li>`).join("")}}</ul>
          </div>
        </article>`).join("")}}
    </div>`;
}}

function renderDocs() {{
  const el = document.getElementById("view-docs");
  const docs = DB.docs.documents;
  const ctxF = (document.getElementById("d-ctx") || {{value:""}}).value;
  const origF = (document.getElementById("d-orig") || {{value:""}}).value;
  const liftF = (document.getElementById("d-lift") || {{value:""}}).value;
  const qF = ((document.getElementById("d-q") || {{value:""}}).value || "").toLowerCase();

  const filtered = docs.filter(d =>
    (!ctxF || d.contesto.includes(ctxF)) &&
    (!origF || d.origine === origF) &&
    (!liftF || d.classe.portanza === liftF) &&
    (!qF || JSON.stringify(d).toLowerCase().includes(qF))
  );

  el.innerHTML = `
    <div class="filters">
      <select id="d-ctx"><option value="">Tutti i contesti</option>${{DB.docs.taxonomy.contesto.map(c=>`<option value="${{esc(c)}}" ${{ctxF===c?"selected":""}}>${{esc(c)}}</option>`).join("")}}</select>
      <select id="d-orig"><option value="">Tutte le origini</option>${{DB.docs.taxonomy.origine.map(o=>`<option value="${{esc(o)}}" ${{origF===o?"selected":""}}>${{esc(o)}}</option>`).join("")}}</select>
      <select id="d-lift"><option value="">Tutte le classi portanza</option>${{DB.docs.taxonomy.portanza.map(p=>`<option value="${{esc(p)}}" ${{liftF===p?"selected":""}}>${{esc(p)}}</option>`).join("")}}</select>
      <input id="d-q" type="search" value="${{esc(qF)}}" placeholder="Cerca autore, ente, raffinamento…" />
      <span style="margin-left:auto;color:#475569"><b>${{filtered.length}}</b> / ${{docs.length}} documenti</span>
    </div>
    <div class="card">
      <table><thead><tr><th>ID</th><th>Documento &amp; Autori</th><th>Classe (Portanza × Peso)</th><th>Contesto &amp; Origine</th><th>Raffinamenti</th></tr></thead>
      <tbody>${{filtered.map(d=>`<tr>
        <td><a href="${{esc(d.url)}}" target="_blank" rel="noopener">${{d.id}} ↗</a><div style="color:#64748b">${{d.year}}</div></td>
        <td><b>${{esc(d.title)}}</b><div style="color:#1e40af;margin-top:2px">${{esc(d.authors.join(", "))}}</div><div style="color:#475569;font-size:11px">${{esc(d.organization)}}</div><div style="margin-top:4px">${{esc(d.summary)}}</div></td>
        <td><span class="badge b-dom">${{esc(d.classe.portanza)}}</span><div style="margin-top:3px"><span class="badge b-tag">${{esc(d.classe.peso)}}</span></div></td>
        <td>${{d.contesto.map(c=>`<div class="badge b-medio">${{esc(c)}}</div>`).join("")}}<div style="margin-top:4px"><span class="badge b-tag">${{esc(d.origine)}}</span></div></td>
        <td>${{Object.entries(d.raffinamenti).map(([k,v])=>`<span class="badge b-tag">${{esc(k)}}: ${{esc(v)}}</span>`).join(" ")}}</td>
      </tr>`).join("")}}</tbody></table>
    </div>`;
  document.getElementById("d-ctx").onchange = renderDocs;
  document.getElementById("d-orig").onchange = renderDocs;
  document.getElementById("d-lift").onchange = renderDocs;
  document.getElementById("d-q").oninput = renderDocs;
}}

document.querySelectorAll("#tabs .tab").forEach(b => b.onclick = () => {{
  document.querySelectorAll("#tabs .tab").forEach(x => x.classList.toggle("active", x === b));
  ["matrix","scenarios","docs"].forEach(v => document.getElementById("view-" + v).style.display = (v === b.dataset.v ? "block" : "none"));
}});
renderMatrix(); renderScenarios(); renderDocs();
</script>
</body>
</html>"""


def main() -> None:
    docs_db = load_json("documents.json")
    gap_db = load_json("dago_gap_matrix.json")
    scen_db = load_json("v10_scenarios.json")

    (ROOT / "README.md").write_text(build_readme(docs_db, gap_db, scen_db), encoding="utf-8")
    (DOCS / "DAGO_GAP_MATRIX.md").write_text(build_gap_md(docs_db, gap_db), encoding="utf-8")
    (DOCS / "V10_SCENARIOS.md").write_text(build_scenarios_md(docs_db, gap_db, scen_db), encoding="utf-8")
    (DOCS / "interactive_matrix.html").write_text(build_interactive_html(docs_db, gap_db, scen_db), encoding="utf-8")
    print("Generated README.md, docs/DAGO_GAP_MATRIX.md, docs/V10_SCENARIOS.md, docs/interactive_matrix.html")


if __name__ == "__main__":
    main()
