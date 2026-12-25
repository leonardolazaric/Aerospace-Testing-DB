#!/usr/bin/env python3
"""Extracts real figures from open-access PDFs in Aerospace-Testing-DB and builds
an interactive HTML gallery (`dago_v_gallery.html`) mapped to DAGO (V) Visual groups."""

from __future__ import annotations

import base64
import io
import json
import pathlib
import shutil
import pymupdf
from PIL import Image, ImageChops

PDF_DIR = pathlib.Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b5d39771-0584-450c-b7fa-ed9a5d082b27/scratch/pdfs")
DB_ROOT = pathlib.Path("/home/antigravity/leonardolazaric/Aerospace-Testing-DB")
OEI_DIST = pathlib.Path("/home/antigravity/leonardolazaric/OEI/dist")
ART_DIR = pathlib.Path("/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/b5d39771-0584-450c-b7fa-ed9a5d082b27")

OUT_IMG_DIST = OEI_DIST / "v_gallery_imgs"
OUT_IMG_DB = DB_ROOT / "docs" / "v_gallery_imgs"
OUT_IMG_DIST.mkdir(parents=True, exist_ok=True)
OUT_IMG_DB.mkdir(parents=True, exist_ok=True)

# (filename, doc_id, page_1based, crop_frac (x0,y0,x1,y1), v_group, title, visual_elements, dago_mapping)
ITEMS = [
    (
        "doc36_p11_icing_stripchart.png", "DOC-36", 11, (0.04, 0.05, 0.96, 0.56),
        "1. Multi-Track / Stripchart",
        "SENS4ICE Natural Icing — Time History Multi-Traccia (Embraer Phenom 300)",
        "Tracce sincronizzate sullo stesso asse tempi, soglie di detection, zone di incontro ghiaccio naturale.",
        "Layer/Stack da v8 + banda derivata {lo, hi} + marker eventi su LogTable."
    ),
    (
        "doc34_p10_autorot_transients.png", "DOC-34", 10, (0.05, 0.06, 0.95, 0.92),
        "1. Multi-Track / Stripchart",
        "AS350 STC — Transitori Ingresso Autorotazione Back-to-Back (Clean vs Basket)",
        "Confronto multi-traccia di Nr, coppia e comandi dal taglio motore all'ingresso autorotazione.",
        "Layer/Stack da v8 + DataOverlayJoin in [M] per allineare su t_trigger."
    ),
    (
        "doc01_p210_rocs_time_match.png", "DOC-01", 210, (0.08, 0.08, 0.92, 0.88),
        "2. QTG & Proof-of-Match",
        "RoCS Certification-by-Simulation — Time Histories Flight Test vs Simulator",
        "Sovrapposizione tracce di volo reale vs modello di simulazione su manovra certificativa.",
        "Sovrapposizione via DataOverlayJoin [M] + banda tolleranza {lo, hi} + stile condizionale (già in v9)."
    ),
    (
        "doc03_p10_aw169_failure.png", "DOC-03", 10, (0.05, 0.06, 0.95, 0.72),
        "2. QTG & Proof-of-Match",
        "AW169 Tail Rotor Control Failure in Hover (Flight Test vs FLIGHTLAB)",
        "Sovrapposizione multi-canale tra volo reale e simulazione ad alta fedeltà su guasto critico.",
        "Stesso motore di DOC-01: Layer/Stack + DataOverlayJoin + bande tolleranza."
    ),
    (
        "doc34_p05_hv_diagram.png", "DOC-34", 5, (0.05, 0.08, 0.95, 0.52),
        "3. Inviluppi 2D & Poligoni",
        "AS350 EASA STC — Height–Velocity (H–V) Avoid Diagram (CS-27/29.79)",
        "Piano 2D Altezza AGL vs Velocità IAS con regione proibita (Dead Man's Curve) e punti critici A–E.",
        "Primitiva polygon(pts, fill, stroke) + formula in_polygon() + template tooltip."
    ),
    (
        "doc11_p12_x29_loads_envelope.png", "DOC-11", 12, (0.05, 0.08, 0.95, 0.88),
        "3. Inviluppi 2D & Poligoni",
        "NASA X-29A — Structural Loads Cross-Plot ('Potato Plot')",
        "Carichi strutturali in volo tracciati dentro il poligono di inviluppo limite della sezione alare.",
        "Esattamente lo stesso codice di H–V: scatter + polygon(fill, stroke) + in_polygon()."
    ),
    (
        "doc31_p04_istar_envelope.png", "DOC-31", 4, (0.05, 0.06, 0.95, 0.60),
        "3. Inviluppi 2D & Poligoni",
        "DLR Falcon 2000LX ISTAR — Flight Envelope & Test Points Map",
        "Inviluppo operativo quota vs Mach/IAS con tutti i punti di prova SysID e level accel/decel.",
        "Scatter 2D (già in v9) + polilinea inviluppo da (R) + tooltip con CL."
    ),
    (
        "doc34_p09_hover_backtoback.png", "DOC-34", 9, (0.05, 0.06, 0.95, 0.62),
        "4. Calibrazione & Polari",
        "AS350 STC — Hover Performance IGE & OGE (Back-to-Back Clean vs Basket)",
        "Curve prestazionali adimensionali C_P vs C_T sovrapposte tra configurazione baseline e modificata.",
        "Scatter/Line XY (già in v9) + formule adimensionali BlockEngine + DataOverlayJoin."
    ),
    (
        "doc11_p19_x29_drag_polar.png", "DOC-11", 19, (0.05, 0.08, 0.95, 0.85),
        "4. Calibrazione & Polari",
        "NASA X-29A — Pushover-Pullup Drag Polar (CL vs CD)",
        "Polare aerodinamica ridotta dai dati di volo reali confrontata con predizione.",
        "Scatter/Line XY (già in v9) + formule CL/CD in (R)."
    ),
    (
        "doc31_p11_istar_dcc_calib.png", "DOC-31", 11, (0.05, 0.06, 0.95, 0.68),
        "4. Calibrazione & Polari",
        "DLR ISTAR — Data Compatibility Check (DCC) & Airdata Calibration",
        "Confronto tra segnale misurato (nose-boom) e ricostruito inerziale per stimare bias/polinomi α/β.",
        "Layer/Stack + DataOverlayJoin + SensorCalibrationSpec (ADP-20)."
    ),
    (
        "doc24_p05_v280_bode.png", "DOC-24", 5, (0.04, 0.05, 0.96, 0.88),
        "5. Frequenza, Flutter, HQR & Polare",
        "Bell V-280 Valor — Roll & Yaw Rate Bode Frequency Response (CIFER)",
        "Risposta in frequenza su asse logaritmico (Ampiezza dB, Fase deg) per varie configurazioni.",
        "Layer/Stack + scale: 'log' su asse X (~25 LOC)."
    ),
    (
        "doc01_p172_rocs_bode_match.png", "DOC-01", 172, (0.08, 0.08, 0.92, 0.85),
        "5. Frequenza, Flutter, HQR & Polare",
        "RoCS Springer — OGE Hover Pedal-to-Yaw Bode + Coherence (Flight vs Model)",
        "Bode Flight Test vs Simulatore su asse log con curva di coerenza γ².",
        "Identico a DOC-24: Layer/Stack + scale: 'log' + linea soglia γ²=0.70."
    ),
    (
        "doc11_p13_x29_flutter_vg.png", "DOC-11", 13, (0.05, 0.06, 0.95, 0.56),
        "5. Frequenza, Flutter, HQR & Polare",
        "NASA X-29A — Structural Mode Frequency & Damping (Flutter V–g / V–f)",
        "Frequenza modale f e smorzamento g rispetto alla velocità/Mach per clearance aeroelastica.",
        "Già coperto (zero nuovo codice grafico): Layer/Stack + polilinea g=0."
    ),
    (
        "doc17_p06_darwin_bedford.png", "DOC-17", 6, (0.05, 0.06, 0.95, 0.68),
        "5. Frequenza, Flutter, HQR & Polare",
        "SESAR DARWIN (Pipistrel Panthera) — Pilot Workload (Bedford) & SA Rating",
        "Distribuzione rating qualitativi pilota per scenario/task su asse categoriale.",
        "scale: 'category' + whisker {min, med, max} + fasce Level 1/2/3."
    ),
    (
        "doc01_p166_wind_azimuth.png", "DOC-01", 166, (0.08, 0.08, 0.92, 0.68),
        "5. Frequenza, Flutter, HQR & Polare",
        "RoCS Springer — Tail Rotor Control Margin vs Wind Azimuth (0–360°)",
        "Escursione pedale/controllo in funzione dell'azimuth del vento relativo (confronto Flight vs Model).",
        "Scatter/Line XY (già in v9) o proiezione Polar2D (Tier 1) + linee margine 0%/100%."
    ),
    (
        "doc37_p10_hale_modal_gvt.png", "DOC-37", 10, (0.05, 0.06, 0.95, 0.72),
        "5. Frequenza, Flutter, HQR & Polare",
        "DLR HALE Solar — Wing Bending Mode Shapes (FTI 15 sensori vs GVT 80 sensori)",
        "Confronto forme modali ala flessibile misurate con FTI di volo rispetto al GVT a terra.",
        "Scatter/Line XY con sovrapposizione via DataOverlayJoin [M]."
    ),
]


def trim_whitespace(im: Image.Image, pad: int = 8) -> Image.Image:
    bg = Image.new(im.mode, im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg)
    bbox = diff.getbbox()
    if not bbox:
        return im
    x0 = max(0, bbox[0] - pad)
    y0 = max(0, bbox[1] - pad)
    x1 = min(im.width, bbox[2] + pad)
    y1 = min(im.height, bbox[3] + pad)
    return im.crop((x0, y0, x1, y1))


def main() -> None:
    docs_map = {
        d["id"]: d
        for d in json.loads((DB_ROOT / "data/documents.json").read_text(encoding="utf-8"))["documents"]
    }
    cards = []
    for fname, did, pg, crop, grp, title, elems, dago_map in ITEMS:
        pdf_path = PDF_DIR / f"{did}.pdf"
        if not pdf_path.exists():
            print(f"SKIP missing {pdf_path}")
            continue
        doc = pymupdf.open(pdf_path)
        if pg > len(doc):
            print(f"SKIP page {pg} > {len(doc)} in {did}")
            continue
        page = doc[pg - 1]
        r = page.rect
        clip = pymupdf.Rect(
            r.x0 + crop[0] * r.width,
            r.y0 + crop[1] * r.height,
            r.x0 + crop[2] * r.width,
            r.y0 + crop[3] * r.height,
        )
        pix = page.get_pixmap(matrix=pymupdf.Matrix(2.0, 2.0), clip=clip, alpha=False)
        im = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        im = trim_whitespace(im, pad=10)
        # Cap width to 1200px to keep files crisp yet lightweight
        if im.width > 1200:
            nh = int(im.height * 1200 / im.width)
            im = im.resize((1200, nh), Image.LANCZOS)
        out_p = OUT_IMG_DIST / fname
        im.save(out_p, "PNG", optimize=True)
        shutil.copy2(out_p, OUT_IMG_DB / fname)
        buf = io.BytesIO()
        im.convert("RGB").save(buf, format="JPEG", quality=86, optimize=True)
        b64 = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
        d = docs_map[did]
        cards.append({
            "img": b64,
            "doc_id": did,
            "page": pg,
            "group": grp,
            "title": title,
            "doc_title": d["title"],
            "authors": ", ".join(d["authors"][:3]),
            "year": d["year"],
            "org": d["organization"],
            "url": d["url"],
            "elements": elems,
            "dago": dago_map,
        })
        print(f"Extracted {fname} ({im.width}x{im.height}, jpg_b64={len(b64)//1024} KB)")

    payload = json.dumps(cards, ensure_ascii=False)
    html = f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Galleria Figure Reali dal Database · Dominio (V) Visual</title>
<style>
  :root {{ --bg:#f8fafc; --panel:#ffffff; --fg:#0f172a; --muted:#475569; --border:#cbd5e1; --pri:#2563eb; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--fg); font-size:13px; line-height:1.45; }}
  .wrap {{ max-width:1420px; margin:0 auto; padding:18px 18px 60px; }}
  .hero {{ background:var(--panel); border:1px solid var(--border); border-radius:14px; padding:16px 20px; margin-bottom:14px; }}
  .kicker {{ font-size:11px; font-weight:800; letter-spacing:.08em; text-transform:uppercase; color:var(--pri); }}
  h1 {{ margin:4px 0 6px; font-size:20px; }}
  .filters {{ display:flex; gap:6px; flex-wrap:wrap; background:var(--panel); border:1px solid var(--border); border-radius:10px; padding:10px 12px; margin-bottom:14px; align-items:center; }}
  .fbtn {{ border:1px solid var(--border); background:#fff; border-radius:7px; padding:6px 11px; font-size:12px; font-weight:700; cursor:pointer; }}
  .fbtn.active {{ background:var(--pri); color:#fff; border-color:var(--pri); }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(420px,1fr)); gap:14px; }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; overflow:hidden; display:flex; flex-direction:column; }}
  .img-wrap {{ background:#fff; border-bottom:1px solid #e2e8f0; height:270px; display:flex; align-items:center; justify-content:center; padding:8px; cursor:zoom-in; overflow:hidden; }}
  .img-wrap img {{ max-width:100%; max-height:100%; object-fit:contain; transition:transform .15s; }}
  .img-wrap:hover img {{ transform:scale(1.02); }}
  .body {{ padding:12px 14px; display:flex; flex-direction:column; gap:6px; flex:1; }}
  .meta {{ display:flex; gap:6px; flex-wrap:wrap; align-items:center; }}
  .badge {{ display:inline-block; padding:2px 7px; border-radius:999px; font-size:10px; font-weight:700; }}
  .b-pri {{ background:#dbeafe; color:#1d4ed8; }}
  .b-grp {{ background:#f1f5f9; color:#334155; border:1px solid #cbd5e1; }}
  .title {{ font-weight:800; font-size:13.5px; color:#0f172a; }}
  .src {{ font-size:11px; color:var(--muted); }}
  .dago {{ background:#eff6ff; border-left:3px solid var(--pri); padding:6px 9px; border-radius:6px; font-size:11.5px; color:#1e3a8a; margin-top:auto; }}
  a {{ color:var(--pri); text-decoration:none; font-weight:600; }}
  .lb {{ position:fixed; inset:0; background:rgba(15,23,42,.88); display:none; align-items:center; justify-content:center; z-index:999; padding:24px; }}
  .lb.open {{ display:flex; }}
  .lb-inner {{ background:#fff; border-radius:12px; max-width:95vw; max-height:94vh; display:flex; flex-direction:column; overflow:hidden; }}
  .lb-head {{ padding:10px 14px; background:#f8fafc; border-bottom:1px solid #cbd5e1; display:flex; align-items:center; gap:10px; }}
  .lb-body {{ overflow:auto; padding:12px; text-align:center; background:#fff; }}
  .lb-body img {{ max-width:90vw; max-height:80vh; object-fit:contain; }}
  .close-btn {{ margin-left:auto; border:1px solid #cbd5e1; background:#fff; border-radius:6px; padding:4px 10px; font-weight:700; cursor:pointer; }}
</style>
</head>
<body>
<div class="wrap">
  <header class="hero">
    <div class="kicker">Aerospace-Testing-DB · Galleria Immagini Reali Estratte dai PDF Originali</div>
    <h1>Galleria Figure Reali del Dominio (V) Visual ({len(cards)} figure da 9 paper open-access)</h1>
    <p style="margin:6px 0 0;color:#334155">Tutte le immagini qui sotto sono <b>estratte direttamente dai PDF originali</b> (NASA, DLR, PoliTo, Leonardo/NLR, Bell/VFS, SESAR/Pipistrel, Springer RoCS). Clicca su qualsiasi immagine per aprirla a schermo intero.</p>
  </header>

  <div class="filters" id="filters"></div>
  <div class="grid" id="grid"></div>
</div>

<div class="lb" id="lb">
  <div class="lb-inner">
    <div class="lb-head">
      <b id="lb-title"></b>
      <button class="close-btn" id="lb-close">Chiudi (ESC)</button>
    </div>
    <div class="lb-body"><img id="lb-img" src="" alt="" /></div>
  </div>
</div>

<script>
const CARDS = {payload};
function esc(x){{ return String(x==null?"":x).replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c])); }}
const groups = ["Tutti", ...Array.from(new Set(CARDS.map(c => c.group)))];
let activeGrp = "Tutti";

function renderFilters() {{
  document.getElementById("filters").innerHTML = "<b>Filtra per gruppo (V):</b> " + groups.map(g => {{
    const cnt = g === "Tutti" ? CARDS.length : CARDS.filter(c => c.group === g).length;
    return `<button class="fbtn ${{g === activeGrp ? 'active' : ''}}" data-g="${{esc(g)}}">${{esc(g)}} (${{cnt}})</button>`;
  }}).join("");
  document.querySelectorAll("#filters .fbtn").forEach(b => b.onclick = () => {{ activeGrp = b.dataset.g; renderFilters(); renderGrid(); }});
}}

function renderGrid() {{
  const list = activeGrp === "Tutti" ? CARDS : CARDS.filter(c => c.group === activeGrp);
  document.getElementById("grid").innerHTML = list.map((c, idx) => `
    <article class="card">
      <div class="img-wrap" data-idx="${{idx}}"><img src="${{esc(c.img)}}" alt="${{esc(c.title)}}" loading="lazy" /></div>
      <div class="body">
        <div class="meta">
          <span class="badge b-pri">${{esc(c.doc_id)}} · p.${{c.page}}</span>
          <span class="badge b-grp">${{esc(c.group)}}</span>
          <a href="${{esc(c.url)}}" target="_blank" rel="noopener" style="margin-left:auto;font-size:11px">PDF / Fonte ↗</a>
        </div>
        <div class="title">${{esc(c.title)}}</div>
        <div class="src">${{esc(c.authors)}} (${{c.year}}) · ${{esc(c.org)}}</div>
        <div style="font-size:12px;color:#334155"><b>Cosa si vede:</b> ${{esc(c.elements)}}</div>
        <div class="dago"><b>Mappatura DAGO (V)/[M]:</b> ${{esc(c.dago)}}</div>
      </div>
    </article>`).join("");
  document.querySelectorAll(".img-wrap").forEach(w => w.onclick = () => {{
    const c = list[Number(w.dataset.idx)];
    document.getElementById("lb-title").textContent = c.doc_id + " (p." + c.page + ") · " + c.title;
    document.getElementById("lb-img").src = c.img;
    document.getElementById("lb").classList.add("open");
  }});
}}

document.getElementById("lb-close").onclick = () => document.getElementById("lb").classList.remove("open");
document.getElementById("lb").onclick = e => {{ if (e.target.id === "lb") document.getElementById("lb").classList.remove("open"); }};
document.onkeydown = e => {{ if (e.key === "Escape") document.getElementById("lb").classList.remove("open"); }};
renderFilters();
renderGrid();
</script>
</body>
</html>"""

    for p in (OEI_DIST / "dago_v_gallery.html", DB_ROOT / "docs" / "V_REAL_FIGURES_GALLERY.html", ART_DIR / "dago_v_gallery.html"):
        p.write_text(html, encoding="utf-8")
        print(f"Written {p} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
