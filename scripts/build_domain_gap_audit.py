#!/usr/bin/env python3
"""Generates 1-to-1 row-aligned per-domain gap audit with annotated SVG reference figures
(callout numbers matching table rows 1-to-1, color-coded by PRESENT / PARTIAL / MISSING)."""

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


def _callout(x: float, y: float, num: int, status: str) -> str:
    col = {"PRESENT": "#16a34a", "PARTIAL": "#d97706", "MISSING": "#dc2626"}[status]
    return (
        f'<g class="co">'
        f'<circle cx="{x}" cy="{y}" r="10.5" fill="{col}" stroke="#fff" stroke-width="2"/>'
        f'<text x="{x}" y="{y+3.8}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#fff">{num}</text>'
        f'</g>'
    )


def _svg_v_stripchart() -> str:
    # V group 0: 1=curva 1D (OK), 2=soglia horiz (OK), 3=multi-track+cursor (MISS), 4=vline events (MISS), 5=vband QualityMask (MISS)
    return f"""<svg viewBox="0 0 820 225" width="100%" class="ref-svg">
  <rect x="0" y="0" width="820" height="225" fill="#fff"/>
  <text x="14" y="18" font-size="11.5" font-weight="800" fill="#0f172a">Figura di riferimento (da DOC-33 Jetstream Takeoff &amp; DOC-32/36) — Stripchart Multi-Traccia</text>
  <!-- 3 stacked tracks -->
  <rect x="65" y="30" width="715" height="50" fill="#f8fafc" stroke="#cbd5e1"/>
  <rect x="65" y="86" width="715" height="50" fill="#f8fafc" stroke="#cbd5e1"/>
  <rect x="65" y="142" width="715" height="50" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="12" y="58" font-size="10" font-weight="700" fill="#334155">IAS (kt)</text>
  <text x="12" y="114" font-size="10" font-weight="700" fill="#334155">AGL (ft)</text>
  <text x="12" y="170" font-size="10" font-weight="700" fill="#334155">EGT (°C)</text>
  <!-- (5) QualityMask / Gust vband -->
  <rect x="380" y="30" width="95" height="162" fill="rgba(245,158,11,0.18)" stroke="#f59e0b" stroke-dasharray="3 2"/>
  <text x="427" y="42" text-anchor="middle" font-size="9" font-weight="700" fill="#b45309">GUST / MASK</text>
  <!-- (4) Discrete Event vlines -->
  <line x1="255" y1="30" x2="255" y2="192" stroke="#7c3aed" stroke-width="1.5" stroke-dasharray="4 2"/>
  <text x="259" y="42" font-size="9" font-weight="700" fill="#6d28d9">V_MCG (90kt)</text>
  <line x1="510" y1="30" x2="510" y2="192" stroke="#7c3aed" stroke-width="1.5" stroke-dasharray="4 2"/>
  <text x="514" y="42" font-size="9" font-weight="700" fill="#6d28d9">V_R (107kt)</text>
  <line x1="655" y1="30" x2="655" y2="192" stroke="#7c3aed" stroke-width="1.5" stroke-dasharray="4 2"/>
  <text x="659" y="42" font-size="9" font-weight="700" fill="#6d28d9">35 ft Screen</text>
  <!-- (3) Shared synced playhead cursor -->
  <line x1="585" y1="26" x2="585" y2="198" stroke="#0f172a" stroke-width="1.6"/>
  <polygon points="580,26 590,26 585,33" fill="#0f172a"/>
  <!-- (2) Horizontal red-line threshold on EGT -->
  <line x1="65" y1="154" x2="780" y2="154" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="6 3"/>
  <text x="774" y="151" text-anchor="end" font-size="9" font-weight="700" fill="#dc2626">Red-line 650 °C</text>
  <!-- (1) Curves -->
  <polyline points="65,76 150,70 255,61 380,50 510,42 655,35 780,33" fill="none" stroke="#2563eb" stroke-width="2.2"/>
  <polyline points="65,132 510,132 560,130 610,118 655,103 780,90" fill="none" stroke="#0891b2" stroke-width="2.2"/>
  <polyline points="65,186 120,164 255,160 380,159 425,152 510,158 655,159 780,161" fill="none" stroke="#ea580c" stroke-width="2.0"/>
  <text x="420" y="213" text-anchor="middle" font-size="10" fill="#475569">Asse X condiviso: Tempo t (s) o Distanza pista s (m) — 0 s → 30 s</text>
  {_callout(175, 66, 1, "PRESENT")}
  {_callout(700, 154, 2, "PRESENT")}
  {_callout(585, 110, 3, "PARTIAL")}
  {_callout(510, 175, 4, "PARTIAL")}
  {_callout(427, 110, 5, "PARTIAL")}
</svg>"""


def _svg_v_qtg() -> str:
    # V group 1: 1=sovrapposizione + DataOverlayJoin (PARTIAL), 2=band(lo,hi) (MISSING), 3=stile condizionale (PRESENT!)
    return f"""<svg viewBox="0 0 820 200" width="100%" class="ref-svg">
  <rect x="0" y="0" width="820" height="200" fill="#fff"/>
  <text x="14" y="18" font-size="11.5" font-weight="800" fill="#0f172a">Figura di riferimento (da DOC-05 CS-FSTD QTG &amp; DOC-34 Back-to-Back) — Proof-of-Match con Tubo Tolleranza</text>
  <rect x="65" y="30" width="540" height="145" fill="#f8fafc" stroke="#cbd5e1"/>
  <!-- (2) Tolerance band polygon -->
  <polygon points="65,118 150,104 240,78 330,68 420,96 510,82 605,88 605,126 510,120 420,134 330,106 240,116 150,142 65,156" fill="rgba(37,99,235,0.14)" stroke="#93c5fd" stroke-dasharray="4 3"/>
  <!-- (1) Reference (Flight Test) & Test (SIM) curves -->
  <polyline points="65,137 150,123 240,97 330,87 420,115 510,101 605,107" fill="none" stroke="#0f172a" stroke-width="2.2"/>
  <polyline points="65,136 150,121 240,94 330,82 420,142 510,104 605,106" fill="none" stroke="#2563eb" stroke-width="2.2" stroke-dasharray="6 3"/>
  <!-- (3) Out-of-band violation highlight (Conditional Formatting ALREADY in v9!) -->
  <circle cx="420" cy="142" r="6" fill="#dc2626" stroke="#fff" stroke-width="1.5"/>
  <rect x="620" y="34" width="185" height="120" rx="8" fill="#f0fdf4" stroke="#86efac"/>
  <text x="632" y="54" font-size="11" font-weight="800" fill="#991b1b">QTG VERDICT: FAIL</text>
  <text x="632" y="74" font-size="10.5" fill="#334155">Tolleranza: ±1.5 deg</text>
  <text x="632" y="92" font-size="10.5" fill="#334155">In banda: 91.4%</text>
  <text x="632" y="110" font-size="10.5" fill="#991b1b">Max delta: +2.7 deg</text>
  <text x="632" y="128" font-size="10" fill="#166534">Stile condizionale: GIÀ C'È</text>
  <text x="335" y="191" text-anchor="middle" font-size="10" fill="#475569">Tempo t (s) · Nero = Flight Test (Ref) · Blu = SIM · Banda = Parametro Derivato [lo, hi]</text>
  {_callout(175, 118, 1, "PARTIAL")}
  {_callout(300, 74, 2, "MISSING")}
  {_callout(420, 142, 3, "PRESENT")}
  {_callout(785, 52, 3, "PRESENT")}
</svg>"""


def _svg_v_envelopes() -> str:
    # V group 2: 1=scatter punti (OK), 2=poligoni inviluppo (MISS), 3=tooltip template dinamico (PARTIAL)
    return f"""<svg viewBox="0 0 820 205" width="100%" class="ref-svg">
  <rect x="0" y="0" width="820" height="205" fill="#fff"/>
  <text x="14" y="18" font-size="11.5" font-weight="800" fill="#0f172a">Figura di riferimento (da DOC-34 H–V STC, DOC-03 ADS-33E, DOC-11 V–n/M–T) — Poligono + Formula + Template Tooltip</text>
  <!-- Left panel: H-V Avoid -->
  <rect x="50" y="30" width="340" height="150" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="60" y="45" font-size="10.5" font-weight="700" fill="#334155">H–V Avoid Diagram (AGL vs IAS)</text>
  <polygon points="50,55 120,62 195,95 215,122 150,152 50,165" fill="rgba(220,38,38,0.18)" stroke="#dc2626" stroke-width="2"/>
  <text x="115" y="112" text-anchor="middle" font-size="10" font-weight="800" fill="#991b1b">AVOID ZONE</text>
  <circle cx="240" cy="80" r="5" fill="#16a34a"/><circle cx="265" cy="115" r="5" fill="#16a34a"/>
  <circle cx="230" cy="145" r="5" fill="#2563eb"/><circle cx="195" cy="135" r="5" fill="#d97706"/>
  <!-- Tooltip mock (3) -->
  <rect x="242" y="128" width="138" height="44" rx="5" fill="#0f172a"/>
  <text x="250" y="143" font-size="9.5" font-weight="700" fill="#fff">TP-14 · Clean vs Basket</text>
  <text x="250" y="156" font-size="9" fill="#fde047">CL: 4/5 · Δ={"{dist}"}: +8 kt</text>
  <text x="250" y="167" font-size="8.5" fill="#93c5fd">AGL 85 ft · IAS 52 kt</text>
  <!-- Right panel: ADS-33E / V-n (same engine!) -->
  <rect x="430" y="30" width="355" height="150" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="440" y="45" font-size="10.5" font-weight="700" fill="#334155">ADS-33E Bandwidth (ω_BW vs τ_p) — Stesso Motore!</text>
  <polygon points="430,180 430,115 565,115 620,180" fill="rgba(22,163,74,0.16)" stroke="#16a34a" stroke-width="1.6"/>
  <polygon points="430,115 430,72 640,72 710,180 620,180 565,115" fill="rgba(245,158,11,0.15)" stroke="#d97706" stroke-width="1.4"/>
  <text x="495" y="155" font-size="10" font-weight="800" fill="#166534">LEVEL 1</text>
  <text x="585" y="102" font-size="10" font-weight="800" fill="#92400e">LEVEL 2</text>
  <text x="715" y="65" font-size="10" font-weight="800" fill="#991b1b">LEVEL 3</text>
  <circle cx="515" cy="138" r="5" fill="#2563eb"/><circle cx="605" cy="118" r="5" fill="#d97706"/>
  <text x="410" y="196" text-anchor="middle" font-size="10" fill="#475569">Il poligono ha solo proprietà grafiche (fill/stroke); dentro/fuori e distanza sono formule pure in BlockEngine</text>
  {_callout(240, 80, 1, "PRESENT")}
  {_callout(135, 80, 2, "MISSING")}
  {_callout(585, 76, 2, "MISSING")}
  {_callout(372, 134, 3, "PARTIAL")}
</svg>"""


def _svg_v_calibration_parity() -> str:
    # V group 3: 1=whisker su {lo,hi} (PARTIAL), 2=istogramma bar (MISSING)
    return f"""<svg viewBox="0 0 820 195" width="100%" class="ref-svg">
  <rect x="0" y="0" width="820" height="195" fill="#fff"/>
  <text x="14" y="18" font-size="11.5" font-weight="800" fill="#0f172a">Figura di riferimento (da DOC-29 Pitot-Static &amp; DOC-33 Jetstream UQ) — Parity Plot (2-σ) &amp; Istogramma Residui</text>
  <!-- Left: Parity + 2-sigma error bars -->
  <rect x="55" y="30" width="335" height="142" fill="#f8fafc" stroke="#cbd5e1"/>
  <line x1="65" y1="162" x2="375" y2="40" stroke="#0f172a" stroke-width="1.6" stroke-dasharray="5 3"/>
  <polygon points="65,152 375,30 375,52 65,172" fill="rgba(37,99,235,0.10)"/>
  <!-- Error bars (whiskers) + points -->
  <g stroke="#2563eb" stroke-width="1.5">
    <line x1="120" y1="126" x2="120" y2="148"/><line x1="115" y1="126" x2="125" y2="126"/><line x1="115" y1="148" x2="125" y2="148"/>
    <line x1="205" y1="95" x2="205" y2="117"/><line x1="200" y1="95" x2="210" y2="95"/><line x1="200" y1="117" x2="210" y2="117"/>
    <line x1="295" y1="62" x2="295" y2="86"/><line x1="290" y1="62" x2="300" y2="62"/><line x1="290" y1="86" x2="300" y2="86"/>
  </g>
  <circle cx="120" cy="137" r="4" fill="#2563eb"/><circle cx="205" cy="106" r="4" fill="#2563eb"/><circle cx="295" cy="74" r="4" fill="#2563eb"/>
  <text x="220" y="186" text-anchor="middle" font-size="10" fill="#475569">Misurato vs Predetto (bisettrice 45° + barre 2-σ)</text>
  <!-- Right: Residual histogram + stats -->
  <rect x="435" y="30" width="350" height="142" fill="#f8fafc" stroke="#cbd5e1"/>
  <rect x="475" y="138" width="36" height="34" fill="#93c5fd" stroke="#2563eb"/>
  <rect x="515" y="102" width="36" height="70" fill="#60a5fa" stroke="#2563eb"/>
  <rect x="555" y="64" width="36" height="108" fill="#2563eb"/>
  <rect x="595" y="96" width="36" height="76" fill="#60a5fa" stroke="#2563eb"/>
  <rect x="635" y="144" width="36" height="28" fill="#93c5fd" stroke="#2563eb"/>
  <rect x="678" y="40" width="98" height="62" rx="6" fill="#fff" stroke="#cbd5e1"/>
  <text x="686" y="56" font-size="9.5" font-weight="700" fill="#0f172a">Bias: -0.12 kt</text>
  <text x="686" y="71" font-size="9.5" fill="#334155">RMSE: 0.21 kt</text>
  <text x="686" y="86" font-size="9.5" fill="#166534">R² = 0.994</text>
  <text x="610" y="186" text-anchor="middle" font-size="10" fill="#475569">Istogramma Residui (Flight − Model)</text>
  {_callout(205, 92, 1, "PARTIAL")}
  {_callout(573, 62, 2, "MISSING")}
</svg>"""


def _svg_v_freq_hqr_shol() -> str:
    # V group 4: 1=Bode log (MISS), 2=Flutter V-g/Campbell (PRESENT!), 3=HQR categoriale (MISS), 4=SHOL Polar (PARTIAL)
    return f"""<svg viewBox="0 0 820 205" width="100%" class="ref-svg">
  <rect x="0" y="0" width="820" height="205" fill="#fff"/>
  <text x="14" y="18" font-size="11.5" font-weight="800" fill="#0f172a">Figura di riferimento (DOC-07 Bode, DOC-13 Flutter, DOC-23 HQR, DOC-04 SHOL) — Frequenza, HQR &amp; Polare</text>
  <!-- 1: Bode log -->
  <rect x="14" y="30" width="190" height="150" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="22" y="44" font-size="9.5" font-weight="700" fill="#334155">Bode + γ² (asse X log)</text>
  <line x1="14" y1="130" x2="204" y2="130" stroke="#cbd5e1"/>
  <line x1="14" y1="148" x2="204" y2="148" stroke="#dc2626" stroke-dasharray="3 2"/>
  <polyline points="22,68 70,66 115,78 165,105 198,122" fill="none" stroke="#2563eb" stroke-width="2"/>
  <polyline points="22,138 70,136 125,140 165,160 198,172" fill="none" stroke="#059669" stroke-width="1.8"/>
  <text x="108" y="193" text-anchor="middle" font-size="9" fill="#475569">0.1 · 1 · 10 rad/s (log)</text>
  <!-- 2: Flutter V-g -->
  <rect x="216" y="30" width="190" height="150" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="224" y="44" font-size="9.5" font-weight="700" fill="#334155">Flutter V–g (g vs EAS)</text>
  <line x1="216" y1="150" x2="406" y2="150" stroke="#dc2626" stroke-dasharray="4 2"/>
  <polyline points="230,72 275,86 315,108 350,126" fill="none" stroke="#2563eb" stroke-width="2"/>
  <line x1="350" y1="126" x2="388" y2="150" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="3 2"/>
  <circle cx="388" cy="150" r="4" fill="#dc2626"/>
  <text x="311" y="193" text-anchor="middle" font-size="9" fill="#475569">EAS (kt) → Vf (g=0)</text>
  <!-- 3: HQR categorical -->
  <rect x="418" y="30" width="190" height="150" fill="#f8fafc" stroke="#cbd5e1"/>
  <rect x="418" y="128" width="190" height="52" fill="rgba(22,163,74,0.12)"/>
  <rect x="418" y="80" width="190" height="48" fill="rgba(245,158,11,0.12)"/>
  <text x="426" y="44" font-size="9.5" font-weight="700" fill="#334155">HQR / Bedford (categoriale)</text>
  <line x1="465" y1="134" x2="465" y2="164" stroke="#0f172a" stroke-width="2"/><circle cx="465" cy="148" r="4" fill="#16a34a"/>
  <line x1="520" y1="92" x2="520" y2="132" stroke="#0f172a" stroke-width="2"/><circle cx="520" cy="110" r="4" fill="#d97706"/>
  <line x1="575" y1="138" x2="575" y2="162" stroke="#0f172a" stroke-width="2"/><circle cx="575" cy="152" r="4" fill="#16a34a"/>
  <text x="513" y="193" text-anchor="middle" font-size="9" fill="#475569">MTE-1 · MTE-2 · MTE-3</text>
  <!-- 4: SHOL Wind Polar -->
  <rect x="620" y="30" width="186" height="150" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="628" y="44" font-size="9.5" font-weight="700" fill="#334155">SHOL Wind Polar (r, θ)</text>
  <circle cx="713" cy="112" r="52" fill="none" stroke="#cbd5e1"/><circle cx="713" cy="112" r="32" fill="none" stroke="#cbd5e1"/>
  <polygon points="713,66 752,85 756,120 713,132 674,118 682,82" fill="rgba(22,163,74,0.22)" stroke="#16a34a" stroke-width="1.8"/>
  <circle cx="713" cy="112" r="2.5" fill="#0f172a"/>
  <text x="713" y="193" text-anchor="middle" font-size="9" fill="#475569">Azimuth 0–360° × Vento kt</text>
  {_callout(110, 74, 1, "MISSING")}
  {_callout(350, 124, 2, "PRESENT")}
  {_callout(520, 108, 3, "MISSING")}
  {_callout(750, 88, 4, "PARTIAL")}
</svg>"""


def _svg_v_report() -> str:
    # V group 5: 1=ViewBook+FrozenSnapshot+MoC (OK), 2=ViewTemplate+ConfigDiff+@media print (MISS)
    return f"""<svg viewBox="0 0 820 185" width="100%" class="ref-svg">
  <rect x="0" y="0" width="820" height="185" fill="#fff"/>
  <text x="14" y="18" font-size="11.5" font-weight="800" fill="#0f172a">Figura di riferimento (da DOC-05 QTG, DOC-19 Debrief, DOC-32/34 Cert) — Layout Report Stampabile (VisualBook)</text>
  <rect x="55" y="28" width="710" height="145" rx="8" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.6"/>
  <!-- Header with ConfigDiff (2) -->
  <rect x="68" y="38" width="684" height="32" rx="5" fill="#eff6ff" stroke="#93c5fd"/>
  <text x="80" y="58" font-size="10.5" font-weight="800" fill="#1e3a8a">TESTATA TEMPLATE: Flight #14 · Config rev 2.1 (Δ vs #13: +Winglet, CG +2% aft) · Calib: Pitot v3</text>
  <!-- Middle: ViewBook widgets + MoC (1) -->
  <rect x="68" y="78" width="215" height="58" rx="5" fill="#f0fdf4" stroke="#86efac"/>
  <text x="80" y="96" font-size="10" font-weight="700" fill="#166534">Tabella Plan↔Exec &amp; MoC</text>
  <text x="80" y="112" font-size="9.5" fill="#334155">ON: 18 · OFF: 1 · CL≥4: 95%</text>
  <text x="80" y="126" font-size="9" fill="#166534">Snapshot: FROZEN (SHA OK)</text>
  <rect x="293" y="78" width="225" height="58" rx="5" fill="#f0fdf4" stroke="#86efac"/>
  <text x="305" y="96" font-size="10" font-weight="700" fill="#166534">Grafici Congelati (Chart2D)</text>
  <polyline points="305,124 345,112 390,116 445,98 502,102" fill="none" stroke="#2563eb" stroke-width="2"/>
  <rect x="528" y="78" width="224" height="58" rx="5" fill="#fef2f2" stroke="#fca5a5"/>
  <text x="540" y="96" font-size="10" font-weight="700" fill="#991b1b">Note Pilota (PFTR) &amp; NCR</text>
  <text x="540" y="112" font-size="9.5" fill="#334155">HQR=2 · Bedford=2 · 0 Squawk</text>
  <text x="540" y="126" font-size="9" fill="#991b1b">Export PDF 1-click (@media print)</text>
  <!-- Footer -->
  <text x="410" y="162" text-anchor="middle" font-size="10" fill="#475569">6 report su 7 (Pre-Flight, Quick-Look, PFTR, QTG, Cert MoC, NCR) usano ESATTAMENTE questo layout da ViewTemplate JSON</text>
  {_callout(175, 108, 1, "PRESENT")}
  {_callout(738, 54, 2, "MISSING")}
  {_callout(738, 108, 2, "MISSING")}
</svg>"""


GROUP_SVGS = {
    ("V", 0): _svg_v_stripchart(),
    ("V", 1): _svg_v_qtg(),
    ("V", 2): _svg_v_envelopes(),
    ("V", 3): _svg_v_calibration_parity(),
    ("V", 4): _svg_v_freq_hqr_shol(),
    ("V", 5): _svg_v_report(),
}


def build_html(data: dict) -> str:
    payload = json.dumps(data, ensure_ascii=False)
    svgs_json = json.dumps({f"{k[0]}:{k[1]}": v for k, v in GROUP_SVGS.items()}, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Audit 1-a-1 per Dominio DAGO · Figure Annotated + Tabella Riga-per-Riga</title>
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
  .grp-card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:14px 16px; margin-bottom:16px; overflow-x:auto; }}
  .grp-card h3 {{ margin:0 0 10px; font-size:14.5px; color:#0f172a; }}
  .fig-box {{ margin-bottom:12px; border:1px solid #cbd5e1; border-radius:10px; overflow:hidden; background:#fff; }}
  .fig-cap {{ background:#f1f5f9; padding:5px 10px; font-size:11px; color:#334155; border-top:1px solid #e2e8f0; }}
  .ref-svg {{ display:block; max-height:245px; }}
  table {{ width:100%; border-collapse:collapse; font-size:12.5px; }}
  th, td {{ text-align:left; padding:8px 9px; border-bottom:1px solid #e2e8f0; vertical-align:top; }}
  th {{ font-size:10.5px; text-transform:uppercase; letter-spacing:.04em; color:var(--muted); background:#f1f5f9; }}
  tr.st-PRESENT td {{ background:#f8fff9; }}
  tr.st-PARTIAL td {{ background:#fffdf5; }}
  tr.st-MISSING td {{ background:#fff8f8; }}
  .num-pill {{ display:inline-flex; align-items:center; justify-content:center; width:22px; height:22px; border-radius:50%; color:#fff; font-size:11px; font-weight:800; }}
  .np-PRESENT {{ background:#16a34a; }}
  .np-PARTIAL {{ background:#d97706; }}
  .np-MISSING {{ background:#dc2626; }}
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
    <div class="kicker">DAGO v10 · Audit 1-a-1 con Figure Annotate (Pallini ①②③ sull'immagine = Righe della Tabella)</div>
    <h1>Confronto Riga-per-Riga: Figura di Riferimento → Trovato nel DB → Trovato in DAGO → Modifica</h1>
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
const SVGS = {svgs_json};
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
    const grpHtml = d.groups.map((g, gi) => {{
      total += g.rows.length;
      const indexed = g.rows.map((r, ri) => Object.assign({{ _num: ri + 1 }}, r));
      const rows = indexed.filter(r =>
        (activeSt === "ALL" || r.status === activeSt) &&
        (!q || JSON.stringify(r).toLowerCase().includes(q) || g.title.toLowerCase().includes(q))
      );
      if (!rows.length) return "";
      shown += rows.length;
      const figKey = d.id + ":" + gi;
      const figHtml = SVGS[figKey] ? `<div class="fig-box">${{SVGS[figKey]}}<div class="fig-cap"><b>Legenda callout sull'immagine:</b> i numeri <span class="badge b-PRESENT">verde = C'È</span> · <span class="badge b-PARTIAL">giallo = PARZIALE</span> · <span class="badge b-MISSING">rosso = MANCA</span> corrispondono 1-a-1 alle righe della tabella qui sotto.</div></div>` : "";
      return `<div class="grp-card">
        <h3>${{esc(g.title)}}</h3>
        ${{figHtml}}
        <table>
          <thead><tr>
            <th style="width:4%">#</th>
            <th style="width:27%">1. Cosa ho trovato nei documenti DB</th>
            <th style="width:26%">2. Cosa ho trovato oggi in DAGO</th>
            <th style="width:11%">3. Stato</th>
            <th style="width:32%">4. Modifica esatta al codice (scopo)</th>
          </tr></thead>
          <tbody>${{rows.map(r => `<tr class="st-${{r.status}}">
            <td><span class="num-pill np-${{r.status}}">${{r._num}}</span></td>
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
