# Survey Tipologie di Grafici e Reporting Aerospaziale (v2 · Analisi di Unificazione)

> **Tesi chiave**: Togliendo i nomi di dominio, 16 dei 24 grafici sono lo STESSO motore Cartesiano 2D (Chart2D) con 4 piccole generalizzazioni + preset JSON in (R). 6 dei 7 report sono lo STESSO VisualBook stampabile. La complessità reale non è nel disegno, ma in poche trasformazioni numeriche pure (FFT, riduzione adimensionale, check banda QTG) separate dal rendering.

## 1. Motori Reali vs Nomi di Dominio (24 Grafici + 7 Report → 6 Mini-Motori)

| Motore | Archetipi coperti | Stato v9/v8 | Piccole generalizzazioni necessarie | Stima sforzo |
|---|---|---|---|---|
| `ENG-CHART2D` **Chart2D Generalizzato (Multi-Track + Overlay)** | **16** | Base 1D/XY presente (~50%) | tracks[] impilati con asse X condiviso e cursore sincronizzato; scale asse: linear | log | category; serie: line | scatter | band (y_ref ± tol) | bar | whisker; overlays[] dichiarativi da (R): polygon, polyline, hline/vline, hband/vband, ray/circle | `~280 LOC JS + ~80 LOC Py` |
| `ENG-FIELD2D` **Field2D (Isolinee / Heatmap / Carpet)** | **3** | WAT 2D Contour presente (~70%) | Modalità raster heatmap (Canvas ImageData) per spettrogrammi/waterfall; Deformazione lineare asse X (x' = x + k·p, ~10 LOC) per Carpet Plot; Stesso OverlayLayer di Chart2D per geofence/limiti | `~120 LOC JS` |
| `ENG-POLAR2D` **Polar2D (Coordinate r, θ)** | **2** | Assente | Proiezione (r,θ) -> (xc+r·sinθ, yc-r·cosθ) + griglia radiale/anelli; Riusa gli stessi overlays[] (poligoni/settori/scatter) di Chart2D | `~120 LOC JS` |
| `ENG-SCENE3D` **Scene3D + Playhead Sync (già in v8)** | **3** | Già esistente in v8 (WAT 3D, Geo-Map DEM, BodyViz) | Porting modulare da v8 a v10 [M]; Bus cursor_t condiviso (~30 LOC) per sincronizzare playhead tra Chart2D e Scene3D | `~100 LOC glue` |
| `ENG-PIVOT` **Recursive Pivot & Coverage Matrix (già in v9)** | **2** | Già presente in v9.0 (~90%) | Color-coding condizionale celle (heatmap numerica) + badge MoC/status | `~40 LOC JS` |
| `ENG-BOOK` **VisualBook / ReportComposer Unificato (già in v9)** | **6** | ViewBook + Freeze presente (~70%) | Schema ViewTemplate JSON in (R) (sezioni: Header/DeltaConfig, KPI/Verdict, N×Widget, Note/PFTR, Freeze/Sign-off); Foglio di stile @media print per export PDF/stampa 1-click | `~150 LOC JS + CSS print` |

## 2. Giudizio Rivisto sulle Cose da Implementare

### Tier 0 · Fare Subito (Nucleo v10) — *~600 LOC totali · Sblocca 20/24 grafici + 6/7 report*
- Generalizzare Chart2D (multi-track X condiviso, scala lin/log/cat, serie band/bar/whisker, overlays[] da (R)).
- Aggiungere libreria dichiarativa di Overlay Preset JSON in (R) (H-V, V-n, ADS-33, Conversion Corridor, Potato Plot, Campbell rays, QTG band).
- Aggiungere @media print + ViewTemplate JSON in VisualBook (sblocca subito Pre-Flight, Quick-Look, PFTR, QTG, MoC Dossier, NCR Note).
- Aggiungere 3 piccole funzioni pure di calcolo in (D)/[M]: (1) QTG Tolerance Evaluator, (2) FFT/Bode+Coherence, (3) Parity/RMSE Stats.

### Tier 1 · Estensioni Mirate (On-Demand per dominio) — *~340 LOC totali · Porta a 24/24 grafici*
- Field2D: aggiungere modalità raster heatmap (Spectrogram) e shear X (Carpet Plot).
- Polar2D (~120 LOC): aggiungere proiezione polare per SHOL Wind Polar / Acustica.
- Playhead Sync (~100 LOC): collegare cursor_t tra Chart2D e Scene3D (BodyViz / Geo-DEM già esistenti in v8).

### Tier 2 · Rimandare / NON implementare ora — *Alta complessità di calcolo/infrastruttura, basso ROI immediato*
- RPT-02 Real-Time Control Room streaming (10–50 Hz live): cambia il modello da batch/offline a streaming.
- Estrazione automatica avanzata di modi aeroelastici / Flutter Margin o algoritmi CIFER multi-input: in DAGO conviene importare le curve calcolate da tool esterni come canali (D) e disegnarle gratis con Chart2D!

## 3. Tassonomia dei 24 Grafici: Rendering vs Preset `(R)` vs Calcolo `(D)`

### 1. Dominio del Tempo & Telemetria
| ID | Grafico | Motore | Codice grafico nuovo | Calcolo / Riduzione `(D)` | Priorità v10 |
|---|---|---|---|---|---|
| `PLT-01` | **1D Multi-Track Stripchart** | `ENG-CHART2D` | Generalizzazione Chart2D: tracks[] con X condiviso | Nessuno (canali raw) | **Alta (Tier 0)** |
| `PLT-02` | **QTG Proof-of-Match (POM) con Tubo Tolleranza** | `ENG-CHART2D` | Solo serie 'band' in Chart2D (zero plot ad-hoc) | Check banda ±% / ±abs (~25 LOC Py) | **Alta (Tier 0)** |
| `PLT-03` | **Time Playback + BodyViz / Cockpit HUD** | `ENG-SCENE3D` | Bus cursor_t condiviso (~30 LOC) + riuso v8 | Nessuno | **Media (Tier 1)** |

### 2. Prestazioni & Inviluppi Operativi
| ID | Grafico | Motore | Codice grafico nuovo | Calcolo / Riduzione `(D)` | Priorità v10 |
|---|---|---|---|---|---|
| `PLT-04` | **WAT 2D/3D Contours & Carpet Plot** | `ENG-FIELD2D` | Shear X (~10 LOC) per Carpet Plot; resto già fatto | Già presente | **Alta (Tier 0)** |
| `PLT-05` | **Height–Velocity (H–V) Avoid Diagram** | `ENG-CHART2D` | ZERO codice grafico: solo preset JSON polygon in (R) | Nessuno | **Alta (Tier 0 · Gratis)** |
| `PLT-06` | **Polare di Potenza / Drag Adimensionale (Cp–μ, W/σ, CL–CD)** | `ENG-CHART2D` | ZERO codice grafico: scatter/line con group_by | Formule adimensionali in (R)/(D) (già supportate) | **Media (Tier 0 · Gratis)** |
| `PLT-07` | **Conversion Corridor (IAS vs Nacelle/Tilt Angle)** | `ENG-CHART2D` | ZERO codice grafico: identico a H-V (2 curve limite in R) | Nessuno | **Alta (Tier 0 · Gratis)** |
| `PLT-08` | **Energy / Battery SoC & Thermal Envelope** | `ENG-CHART2D` | ZERO codice grafico: identico a Stripchart + hline soglia | Nessuno | **Media (Tier 0 · Gratis)** |

### 3. Qualità di Volo & Controllo (Handling Qualities)
| ID | Grafico | Motore | Codice grafico nuovo | Calcolo / Riduzione `(D)` | Priorità v10 |
|---|---|---|---|---|---|
| `PLT-09` | **ADS-33E Bandwidth vs Phase Delay (ω_BW vs τ_p)** | `ENG-CHART2D` | ZERO codice grafico: scatter + 3 poligoni Level 1/2/3 in (R) | Calcolo ω_BW, τ_p da Bode (~30 LOC Py, già in v10) | **Alta (Tier 0 · Gratis)** |
| `PLT-10` | **Cooper–Harper (HQR) / Bedford / PIO Rating Chart** | `ENG-CHART2D` | Asse X 'category' + serie 'whisker' in Chart2D + hband L1/2/3 | Min/mediana/max per MTE (~15 LOC) | **Alta (Tier 0)** |
| `PLT-11` | **Control Authority & Trim Cross-Plot** | `ENG-CHART2D` | ZERO codice grafico: XY + hline 0%/100% + hband margine | Nessuno | **Media (Tier 0 · Gratis)** |
| `PLT-12` | **Eigenvalue / Pole–Zero Map (s-plane)** | `ENG-CHART2D` | Overlay 'ray' + 'circle' (~20 LOC) su Chart2D | Import poli da tool SysID esterno | **Bassa (Tier 0 · Quasi gratis)** |

### 4. Frequenza, Vibrazioni & System Identification
| ID | Grafico | Motore | Codice grafico nuovo | Calcolo / Riduzione `(D)` | Priorità v10 |
|---|---|---|---|---|---|
| `PLT-13` | **CIFER Bode + Coherence (Mag dB, Phase deg, γ²)** | `ENG-CHART2D` | Solo x_scale='log' in Chart2D (stesso multi-track di PLT-01) | FFT/CSD single-input (~60 LOC Py) o import CIFER | **Alta (Tier 0)** |
| `PLT-14` | **PSD / Spectrogram & Waterfall** | `ENG-FIELD2D` | Modalità raster heatmap in Field2D (PSD 1D è gratis su Chart2D) | STFT / Welch PSD (~50 LOC Py) | **Media (Tier 1)** |
| `PLT-15` | **Campbell Diagram** | `ENG-CHART2D` | ZERO codice grafico: XY + overlay 'ray' (1P, 2P, 4P) | Import frequenze modali o picchi FFT | **Media (Tier 0 · Gratis)** |

### 5. Aeroelasticità & Carichi Strutturali
| ID | Grafico | Motore | Codice grafico nuovo | Calcolo / Riduzione `(D)` | Priorità v10 |
|---|---|---|---|---|---|
| `PLT-16` | **Flutter V–g / V–f & Flutter Margin (FM vs q)** | `ENG-CHART2D` | ZERO codice grafico: identico a 2-track Chart2D + hline(g=0) | Import damping/freq da tool aeroelastico (o fit semplice) | **Alta (Tier 0 · Gratis)** |
| `PLT-17` | **V–n Maneuver & Gust Envelope** | `ENG-CHART2D` | ZERO codice grafico: identico a H-V (poligono V-n in R) | Nessuno (canali EAS, nz) | **Alta (Tier 0 · Gratis)** |
| `PLT-18` | **Structural Loads Cross-Plot ('Potato Plot': M vs T)** | `ENG-CHART2D` | ZERO codice grafico: identico a V-n / H-V (poligono M-T in R) | Nessuno (canali strain/load) | **Media (Tier 0 · Gratis)** |

### 6. Ambiente, Traiettoria & Acustica
| ID | Grafico | Motore | Codice grafico nuovo | Calcolo / Riduzione `(D)` | Priorità v10 |
|---|---|---|---|---|---|
| `PLT-19` | **SHOL Wind Polar (Relative Wind Speed × Azimuth)** | `ENG-POLAR2D` | Nuovo mini-motore Polar2D (~120 LOC), riusa OverlayLayer | Nessuno (vento rel. V, ψ) | **Media (Tier 1)** |
| `PLT-20` | **Geo-Trajectory 2D/3D su DEM & Geofence** | `ENG-SCENE3D` | Riuso/porting da v8 + geofence polygon overlay | Nessuno (lat/lon/alt) | **Media (Tier 1)** |
| `PLT-21` | **Acoustic Ground Footprint / Hemisphere Contour** | `ENG-FIELD2D` | ZERO codice nuovo: riusa Field2D (suolo) o Polar2D (emisfero) | Import griglia dBA/EPNdB da array microfoni | **Bassa (Tier 1 · Gratis)** |

### 7. Statistica, Copertura & Credibilità (UQ)
| ID | Grafico | Motore | Codice grafico nuovo | Calcolo / Riduzione `(D)` | Priorità v10 |
|---|---|---|---|---|---|
| `PLT-22` | **Plan ↔ Exec Coverage Matrix & Campaign Burn-Down** | `ENG-PIVOT` | Già fatto in v9 (Burn-Down è un Chart2D gratis) | Già presente | **Alta (Tier 0 · Già pronto)** |
| `PLT-23` | **Parity Plot (Predicted vs Measured) & Residual Histogram** | `ENG-CHART2D` | ZERO codice grafico: Chart2D scatter + ray 45° + serie 'bar' | Bias, RMSE, R², binning istogramma (~30 LOC) | **Alta (Tier 0)** |
| `PLT-24` | **Recursive Pivot Table & Multi-Dim Heatmap** | `ENG-PIVOT` | Solo color-coding celle (~40 LOC) sul Pivot v9 | Già presente | **Alta (Tier 0)** |

## 4. Tassonomia dei 7 Report (6 su 7 = stesso `VisualBook` + `ViewTemplate` JSON)

| ID | Tipo Report | Motore | Fase | Stato v9 | Ruolo rivisto v10 |
|---|---|---|---|---|---|
| `RPT-01` | **Pre-Flight Briefing & Test Card Pack** | `ENG-BOOK` | Prima del volo (da P + R) | Parziale (solo export JSON TestPlan) | Tier 0 · Solo ViewTemplate JSON in (R) + @media print su VisualBook |
| `RPT-02` | **Real-Time Control Room Clearance View** | `STREAMING (Fuori nucleo)` | Durante il volo (da C live → D → M → V) | Assente | Tier 2 · Rimandato (unico report che richiede architettura push/ring-buffer) |
| `RPT-03` | **Post-Flight Quick-Look & Crew Debrief Report** | `ENG-BOOK` | Subito dopo l'atterraggio (minuti) | Assente | Tier 0 · Solo ViewTemplate JSON in (R) su VisualBook (+ diff config) |
| `RPT-04` | **Pilot Flight Test Report (PFTR) & Qualitative Sheet** | `ENG-BOOK` | Post-volo (valutazione qualitativa) | Assente | Tier 0 · Solo ViewTemplate JSON in (R) che legge UserRecord da (D) |
| `RPT-05` | **Qualification Test Guide (QTG / MQTG) & Proof-of-Match Book** | `ENG-BOOK` | Validazione Simulatore (FSTD) | Parziale (ViewBook congelabile) | Tier 0 · Solo ViewTemplate JSON in (R) + serie 'band' QTG su Chart2D |
| `RPT-06` | **Certification Compliance Dossier & MoC Report (incl. RoCS CbS)** | `ENG-BOOK` | Chiusura Certificazione | Parziale (MoC base in D5) | Tier 0 · Solo ViewTemplate JSON in (R) + sezione CredibilityScorecard |
| `RPT-07` | **Discrepancy / NCR & Model-Update Engineering Note** | `ENG-BOOK` | Iterazione Ingegneristica (V → A → P') | Parziale (JSON Adapt non impaginato) | Tier 0 · Solo ViewTemplate JSON in (R) che impagina l'output di [A] |
