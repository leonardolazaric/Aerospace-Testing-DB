# Audit Dettagliato per Singolo Dominio DAGO (DB → DAGO → C'è / Manca → Modifica)

> **Metodo**: Per ciascuno degli 8 domini DAGO v10 (ordinati per Wave W1→W5), ogni evidenza trovata nei 38 documenti del database (28 su prove di volo reali) viene scomposta nei suoi elementi atomici, confrontata con ciò che esiste oggi nel codice DAGO (v9/v10), separata in [C'È] vs [MANCA] e tradotta nella modifica esatta da fare.

---
## `W1` · `(K)` Kernel — Elementi implementativi comuni
**File DAGO ispezionati**: `src/oei_sim/v9/kernel/bus.py`, `units.py`, `blocks.py`, `tree.py`, `query.py`, `src/oei_sim/v10/kernel/__init__.py`

### Propagazione live tra viste, cambio scenario e sincronizzazione cursore temporale (DOC-11, DOC-19, DOC-32, DOC-33)

**1. Cosa ho trovato nei documenti del database:**
- Cambio volo/configurazione sincronizzato su tutte le viste (debriefing T-FLEX, Jetstream, P2006T)
- Cursore temporale unico (playhead t) condiviso tra stripchart 1D, mappa traiettoria e 3D/HUD
- Invalidazione automatica dei report quando cambiano dati o calibrazioni

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9/kernel/bus.py (CommandBus per undo/redo locale)
- v9/d5_views/model.py (hash STALE su FrozenSnapshot)
- v10/kernel/__init__.py (WorkspaceBus scheletro base)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Hashing deterministico per rilevare STALE
- ✅ **C'È**: CommandBus per azioni di editing locale
- ✅ **C'È**: TreeStrip condiviso (ui_tree_strip_v9.js)
- ❌ **MANCA**: Topic reattivo globale `active_scenario / active_config_rev` propagato a tutti i tab
- ❌ **MANCA**: Topic `cursor_t` condiviso tra grafici 2D e viste 3D/mappa
- ❌ **MANCA**: Registry pluggabile per registrare Adapter [C], Transform [M] e Preset (R)

**4. Modifica precisa da fare:** Estendere `v10/kernel/__init__.py` con `WorkspaceBus` tipizzato (`scenario`, `config_rev`, `cursor_t`, `stale`) e `PluginRegistry` (~160 LOC, W1 · Tier 0).

### Unità di misura, formule derivate e allineamento temporale multi-rate (DOC-29, DOC-31, DOC-35, DOC-37, DOC-38)

**1. Cosa ho trovato nei documenti del database:**
- Conversione coerente SI ↔ Aviation (kt, ft, fpm, deg, g, lb, N·m, °C, dBA)
- Allineamento temporale di sensori a frequenze diverse (es. IRS 80 Hz + Airdata 50 Hz + Microfoni + Video)
- Formule derivate adimensionali (Cp, Ct, μ, CL, CD, W/δ, TAS/CAS/EAS)

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9/kernel/units.py (UnitRegistry + DisplayUnitAdapter)
- v9/kernel/blocks.py (BlockEngine per formule derivate)
- v9/b13_produce/ingest.py (ingest CSV a singolo clock)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Conversione unità base (m/ft, m/s/kt, kg/lb, °C/K)
- ✅ **C'È**: Motore formule pure su canali scalari/1D
- ❌ **MANCA**: Unità elettriche/acustiche/carichi (`SoC %`, `C-rate`, `dBA`, `N·m`, `με` microstrain)
- ❌ **MANCA**: Helper `resample_align(series_a, series_b, dt)` su base tempi comune (GPS UTC / IRIG)

**4. Modifica precisa da fare:** Aggiungere unità mancanti in `v10/kernel/units.py` e helper `time_align()` (~60 LOC, W1 · Tier 0).

---
## `W1` · `(R)` Reference — Elementi informativi comuni
**File DAGO ispezionati**: `src/oei_sim/v9/refs/store.py`, `src/oei_sim/v9/defaults/`, `src/oei_sim/v10/reference/__init__.py`

### Configurazione velivolo/FTI versionata & confronto Back-to-Back (Clean vs Modified) (DOC-10, DOC-32, DOC-34, DOC-36, DOC-37)

**1. Cosa ho trovato nei documenti del database:**
- Scheda configurazione esatta per ogni volo (peso, CG fwd/aft, flap, winglet, basket esterno STC, versioni SW/FTI)
- Confronto delta automatico rispetto al volo precedente o alla baseline clean (anti-amnesia storica)
- Profilo topografico pista (runway V-slope, TORA/TODA) e profili ambiente (ship-deck, natural icing LWC/MVD)

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9/d1_plan/model.py (`ConfigAsset` dentro Plan, non in R)
- v9/defaults/ (6 file JSON separati)
- v10/reference/__init__.py (`ReferenceStore` iniziale)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Oggetto `ConfigAsset` base e 6 JSON di default
- ✅ **C'È**: Concetto di `ReferenceStore` in v10
- ❌ **MANCA**: Unificazione in `ReferenceStore` di `ConfigAsset` + `diff(rev_a, rev_b)` automatico
- ❌ **MANCA**: Supporto a configurazioni ambientali (`RunwayProfile`, `ShipDeckProfile`, `IcingConditionSpec`) come record JSON di (R)

**4. Modifica precisa da fare:** Spostare `ConfigAsset` in `v10/reference/` con `config_diff()` e `schema_kind` unificato (~70 LOC, W1 · Tier 0).

### Calibrazioni Sensori FTI, Limiti/Inviluppi Dichiarativi, Tolleranze QTG e Template Report (DOC-05, DOC-29, DOC-30, DOC-31, DOC-34, DOC-37, DOC-38)

**1. Cosa ho trovato nei documenti del database:**
- Curve di calibrazione sensori versionate: polinomi Pitot-Static ΔPs/qc, polinomi α/β per configurazione flap, lag pneumatico/IRS, matrice Skopinski (strain → momento/taglio)
- Poligoni/curve di inviluppo normativi: H–V Avoid, V–n, Conversion Corridor, ADS-33E L1/L2/L3, Potato Plot M–T, SHOL settori Green/Red
- Tabelle tolleranze QTG (±% o ±unità assolute per manovra) e template di report (Pre-Flight, Quick-Look, PFTR, QTG, Cert MoC, NCR)

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9/refs/store.py (soglie scalari semplici WAT/OEI)
- v9/d5_views/model.py (`StylePreset` mescolato nelle viste)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Limiti scalari semplici (es. max torque, min Nr, max temp)
- ❌ **MANCA**: `SensorCalibrationSpec` JSON in (R) (polinomi, ritardi, matrice lineare Skopinski)
- ❌ **MANCA**: `LimitEnvelopeSpec` JSON in (R) (poligoni/curve riusabili da Chart2D/Polar2D)
- ❌ **MANCA**: `ToleranceSpec` (bande QTG ±%/±abs) e `ViewTemplate` JSON (6 report standard)

**4. Modifica precisa da fare:** Definire i 4 schemi JSON dichiarativi (`SensorCalibrationSpec`, `LimitEnvelopeSpec`, `ToleranceSpec`, `ViewTemplate`) in `v10/reference/` + file preset di esempio (~70 LOC + JSON, W1 · Tier 0).

---
## `W2` · `(D)` Data — Dati registrati (Sim · Reali) & Dati scritti dagli utenti
**File DAGO ispezionati**: `src/oei_sim/v9/d3_data/model.py`, `src/oei_sim/v9/b13_correspond/model.py`, `src/oei_sim/v10/data/__init__.py`, `spectral.py`, `aeroelastic.py`

### Spettro continuo sorgenti dati + Metadati volo reale (Config, Calibrazione applicata, QualityMask, UQ) (DOC-01, DOC-08, DOC-29, DOC-31, DOC-32, DOC-33, DOC-36)

**1. Cosa ho trovato nei documenti del database:**
- Tracciabilità esatta della sorgente lungo lo spettro: teoria analitica → sim low/high → HIL → subscale → volo reale
- Tracciabilità della versione di `ConfigAsset` e `SensorCalibrationSpec` usata per produrre ogni canale
- Flag qualità campioni (`QualityMask`: dropout, saturazione, turbolenza, fallback) e residui DCC (Data Compatibility Check)
- Metadati ambientali di prova reale (METAR/vento pista, OAT, LWC/MVD ghiaccio, peso/CG istantaneo)

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9/d3_data/model.py (`FlightRecord` con serie 1D e `QualityMask` base)
- v10/data/__init__.py (`DataRecord` con `source_tier` ordinato)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: `source_tier` ordinato in `v10/data/`
- ✅ **C'È**: Serie time-domain 1D e `QualityMask` base in v9
- ❌ **MANCA**: Collegamento obbligatorio `config_ref` + `calibration_ref` su ogni `DataRecord`
- ❌ **MANCA**: Blocco `env_context` (meteo/pista/LWC) e `uncertainty_metrics` (2-σ, bias, RMSE, residui DCC)
- ❌ **MANCA**: `CompositeRecordBundle` per collegare onboard FTI + array microfoni/video su GPS time (Tier 1)

**4. Modifica precisa da fare:** Estendere `DataRecord` in `v10/data/__init__.py` con `config_ref`, `calibration_ref`, `env_context`, `uncertainty_metrics` (~110 LOC, W2 · Tier 0; `CompositeRecordBundle` in Tier 1).

### Dati scritti dagli utenti: Corrispondenze P↔D, Waiver, ★, Rating Pilota (HQR/Bedford/PIO) & Confidence Level (CL 1–5) (DOC-05, DOC-17, DOC-23, DOC-34, DOC-38)

**1. Cosa ho trovato nei documenti del database:**
- Rating qualitativi pilota agganciati al punto di prova: Cooper–Harper (HQR 1–10), Bedford Workload, PIO rating + commenti
- Data Confidence Level (USNTPS CL 1–5) assegnato da pilota/FTE durante o subito dopo la manovra per pesare i fit
- Link N:M tra punti pianificati e run eseguiti, Waiver motivati, battesimo punto canonico ★, Working Limit e Issue/NCR

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9/b13_correspond/model.py (Rosetta N:M, Waiver e ★ in un ponte separato B13b)
- v10/data/__init__.py (`UserRecord` abbozzato)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Concetto di link N:M, Waiver e ★ (ma dispersi in B13b)
- ✅ **C'È**: Scheletro `UserRecord` in v10
- ❌ **MANCA**: Scioglimento definitivo di `B13b` in un UNICO `UserRecord(kind, target_ref, author, config_rev, payload)` in (D)
- ❌ **MANCA**: Tipi `pilot_rating` (HQR/Bedford/PIO), `confidence_level` (CL 1–5), `working_limit` e `issue_ncr` con schema validato

**4. Modifica precisa da fare:** Consolidare `UserRecord` unico in `v10/data/__init__.py` con tutti i 7 `kind` (inclusi `pilot_rating` e `confidence_level`) (~100 LOC, W2 · Tier 0).

### Dataset derivati: Spettrali (Bode/PSD), Modali (V–g/V–f), Riduzione Prestazioni & Parity UQ (DOC-07, DOC-13, DOC-18, DOC-32, DOC-33, DOC-37)

**1. Cosa ho trovato nei documenti del database:**
- FRF Bode (ampiezza dB, fase deg, coerenza γ²) e PSD/spettrogrammi vibrazioni
- Tabella modi aeroelastici (frequenza f, smorzamento g vs EAS/q) e confronti FTI vs GVT
- Riduzione prestazioni (Cp–μ, CL–CD, rateo salita ridotto ISA, distanza decollo a 35 ft)

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v10/data/spectral.py (prototipo Bode/coerenza)
- v10/data/aeroelastic.py (prototipo Flutter V–g)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Prototipi separati in `v10/data/spectral.py` e `aeroelastic.py`
- ❌ **MANCA**: Unificazione in un solo `DerivedDataset(kind, source_hashes, channels, stats)` con cache e possibilità di importare curve già calcolate da tool esterni (CIFER/NASTRAN)

**4. Modifica precisa da fare:** Unificare `DerivedDataset` in `v10/data/__init__.py` con cache per hash input (~80 LOC, W2 · Tier 0).

---
## `W2` · `(P)` Plan — Lista di cose da fare
**File DAGO ispezionati**: `src/oei_sim/v9/d1_plan/model.py`, `commands.py`, `src/oei_sim/v10/plan/__init__.py`, `rotorcraft.py`, `fixed_wing.py`, `hybrid.py`

### Condizioni di prova multi-asse, configurazioni Back-to-Back, eccitazioni SysID & limiti di sicurezza (DOC-03, DOC-04, DOC-24, DOC-30, DOC-32, DOC-34, DOC-36, DOC-38)

**1. Cosa ho trovato nei documenti del database:**
- Prove di stallo/calibrazione su griglie parametriche: peso × CG (fwd/aft) × flap (0/20/45°) × velocità × heading (DOC-30, DOC-32)
- Prove comparative back-to-back Clean vs Modified (winglet Tecnam, basket AS350)
- Assi specifici per classe: `nacelle_tilt_deg` (ibridi), `wind_az` (SHOL), profili eccitazione (`doublet/sweep/multisine`), degradazioni Δ-model
- Limiti operativi/abort (knock-it-off, quota minima escape in natural icing DOC-36) e Build-Up Gate tra punti
- Profili leggeri per UAV/Phase-1 senza burocrazia CS-25/29

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9/d1_plan/model.py (albero ricorsivo Campaign→Plan→Request→Card→Point con PropSlot ereditabile, static/procedural/search)
- v10/plan/ (estensioni separate in rotorcraft.py, fixed_wing.py, hybrid.py)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Albero ricorsivo completo con ereditarietà `PropSlot` e tracciamento seed procedurale→statico
- ✅ **C'È**: Concetto di `BuildUpGate` e requisiti di accettazione base
- ❌ **MANCA**: Unificazione degli assi specifici (`nacelle_tilt_deg`, `flap_deg`, `cg_pct`, `wind_az`, `entry_rate`) in un `TestPoint.axes` 100% data-driven da (R) (evitando 3 file separati per classe!)
- ❌ **MANCA**: Campo generico `overlays_ref[]` (eccitazione, degradazione, ship-deck, icing) e `baseline_config_ref` per back-to-back
- ❌ **MANCA**: Campo `abort_limits_ref` (knock-it-off / escape altitude) e flag `validation_profile: 'strict' | 'lean'`

**4. Modifica precisa da fare:** Generalizzare `TestPoint` e `TestPlan` in `v10/plan/__init__.py` (unificando i 3 file di classe) con `axes` data-driven, `overlays_ref[]`, `abort_limits_ref`, `config_ref` e `validation_profile` (~200 LOC, W2 · Tier 0).

---
## `W3` · `(C)` Create — Traduzione (P) → (D)
**File DAGO ispezionati**: `src/oei_sim/v9/b13_produce/ingest.py`, `orchestrator.py`, `physics.py`, `src/oei_sim/v10/create/__init__.py`

### Ingest FTI/UAV/EFIS + Applicazione Calibrazioni Sensori (Pitot-Static, α/β, Skopinski) & DCC (DOC-20, DOC-21, DOC-29, DOC-30, DOC-31, DOC-32, DOC-37)

**1. Cosa ho trovato nei documenti del database:**
- Importazione log reali da hardware eterogenei: CSYS 10 Hz + DGPS/AHRS (DOC-32), IRS 80 Hz + Airdata 50 Hz (DOC-31), PX4/ArduPilot (DOC-20), Garmin EFIS (DOC-21), strain gages + accelerometri (DOC-37)
- Applicazione in ingest di curve di calibrazione (polinomi pitot-static/α-β, lag pneumatico, matrice Skopinski strain→carichi)
- Controllo Data Compatibility Check (DCC) per scovare bias/ritardi sensori prima dell'analisi
- Estrazione automatica di manovre/straight-legs e trigger eventi (rotazione VR, liftoff, 35 ft, entry autorotation)

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9/b13_produce/ingest.py (ingest CSV FTI base con QualityMask semplice)
- v9/b13_produce/orchestrator.py (simulatore OEI/WAT interno)
- v10/create/__init__.py (`CreateAdapter` base)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Simulatore interno collegato ai TestPoint di (P)
- ✅ **C'È**: Ingest CSV tabellare base con QualityMask elementare
- ❌ **MANCA**: `TabularImportAdapter` unico guidato da `ColumnMapPreset` JSON in (R) (copre FTI, EFIS, PX4 CSV, output sim esterne)
- ❌ **MANCA**: Step di calibrazione parametrizzato da `SensorCalibrationSpec` in (R) (polinomi, ritardi, matrice lineare Skopinski)
- ❌ **MANCA**: `auto_slice_segments()` (steady, straight-leg, trigger eventi discreti VR/liftoff/stall)
- ❌ **MANCA**: API/Form unificato in [C] per creare `UserRecord` (HQR, CL 1–5, Waiver, Link P↔D)

**4. Modifica precisa da fare:** Consolidare `v10/create/__init__.py` con `TabularImportAdapter` + step `apply_calibration()` + `auto_slice_segments()` + `record_user_input()` (~450 LOC incl. ADP-20, W3 · Tier 0; parser binario ULog e Co-Sim in Tier 1; streaming live ADP-09 in Tier 2).

---
## `W4` · `(M)` Manifest — Traduzione read-only (D) + (R) → (V)
**File DAGO ispezionati**: `src/oei_sim/v9/b35_present/engine.py`, `src/oei_sim/v10/manifest/__init__.py`, `rotorcraft.py`, `fixed_wing.py`, `hybrid.py`

### Motore grafico unificato + 3 trasformazioni numeriche pure (senza scritture inverse su D) (DOC-05, DOC-07, DOC-13, DOC-29, DOC-32, DOC-33, DOC-34)

**1. Cosa ho trovato nei documenti del database:**
- Sovrapposizione Flight Test vs SIM (o Clean vs Modified back-to-back) con bande di tolleranza ±% / ±abs e conteggio sforamenti
- Trasformazione in frequenza (FFT/Bode + coerenza γ² ≥ 0.70) e calcolo metriche UQ (bias, RMSE, R², intervalli 2-σ)
- Conversione unità di visualizzazione e applicazione poligoni/limiti normativi da (R) senza mutare (D)

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9/b35_present/engine.py (`DisplayUnitAdapter`, `PivotEngine`, `UnifiedPlotRenderer` 1D/2D base — ma aveva `promote_to_data` che scriveva indietro su D3!)
- v10/manifest/__init__.py (read-only puro)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: `DisplayUnitAdapter` e `PivotEngine` ricorsivo
- ✅ **C'È**: Separazione read-only impostata in `v10/manifest/`
- ❌ **MANCA**: Generalizzazione di `Chart2D` (multi-track X condiviso, scale lin/log/cat, serie `band`/`bar`/`whisker`, `overlays[]` da R)
- ❌ **MANCA**: 3 funzioni pure in [M]: `eval_qtg_band()`, `compute_bode_coherence()`, `compute_parity_stats()`
- ❌ **MANCA**: Color-coding condizionale heatmap sul `PivotEngine`

**4. Modifica precisa da fare:** Implementare `Chart2D` generalizzato + `OverlayLayer` + 3 funzioni pure + Pivot heatmap in `v10/manifest/` (~330 LOC, W4 · Tier 0; `Field2D` heatmap/Carpet e `Polar2D` SHOL in Tier 1).

---
## `W4` · `(V)` Visual — Grafici, Tabelle e Riassunti concreti (Anatomia Puntuale)
**File DAGO ispezionati**: `src/oei_sim/v9/d5_views/model.py`, `src/oei_sim/v10/visual/__init__.py`, `dist/dago_v9_app.html`

### Grafico 1 · Stripchart Multi-Traccia & Takeoff Ground-Roll Reconstruction (DOC-19, DOC-32, DOC-33, DOC-36)

**1. Cosa ho trovato nei documenti del database:**
- 3–6 tracce sincronizzate sullo stesso asse X (tempo o distanza pista s): IAS, altitudine/AGL, pitch/AoA, accelerazione ax/nz, torque/EGT, comandi
- Marker verticali di eventi discreti (V_MCG, V_R, liftoff, 35 ft screen height, stall break, ice-detector trigger)
- Bande verticali ombreggiate per qualità dato (QualityMask / turbolenza / gust headwind) e linee orizzontali di soglia (red-line EGT/torque)

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9 `UnifiedPlotRenderer` 1D (singola traccia su asse tempi con banda soglia semplice)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Tracciamento 1D di una curva nel tempo con zoom/tooltip base
- ✅ **C'È**: Linee soglia orizzontali semplici
- ❌ **MANCA**: Stack sincronizzato di N tracce con unico asse X e cursore verticale condiviso
- ❌ **MANCA**: Overlay di marker verticali nominati (eventi da LogTable / auto-slicer)
- ❌ **MANCA**: Bande verticali semitrasparenti da `QualityMask`

**4. Modifica precisa da fare:** Aggiungere `tracks[]` + `vlines[]` + `vbands[]` in `Chart2D` (`v10/manifest/` + renderer JS, W4 · Tier 0).

### Grafico 2 · QTG Proof-of-Match (Flight vs SIM) & Back-to-Back Config Comparison (DOC-05, DOC-32, DOC-34)

**1. Cosa ho trovato nei documenti del database:**
- Curva di riferimento (Flight Test o Config Clean) + curva test (SIM o Config Modified) sovrapposte
- Tubo di tolleranza ombreggiato (`y_ref ± tol_abs` o `±tol_pct`) attorno alla curva di riferimento
- Evidenziazione dei punti fuori tolleranza + box riassuntivo PASS/FAIL (% campioni in banda, max delta) + badge configurazione congelata

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9 `ViewBook` con `FrozenSnapshot` (congelamento e hash STALE), ma nessuna serie di tipo banda di tolleranza né verdetto QTG automatico

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Sovrapposizione di 2 curve sullo stesso grafico
- ✅ **C'È**: Meccanismo `FrozenSnapshot` con stato STALE
- ❌ **MANCA**: Tipo di serie `band` (`y_low(x)`, `y_high(x)`) in `Chart2D`
- ❌ **MANCA**: Evidenziazione campioni fuori banda + badge KPI PASS/FAIL generato da `eval_qtg_band()`

**4. Modifica precisa da fare:** Aggiungere serie `band` (poligono SVG/Canvas di ~20 LOC) in `Chart2D` + funzione `eval_qtg_band()` (~25 LOC, W4 · Tier 0).

### Grafico 3 · Inviluppi 2D con Poligoni Normativi (H–V Avoid, V–n, Conversion Corridor, Potato Plot M–T, ADS-33E) (DOC-03, DOC-11, DOC-24, DOC-34, DOC-38)

**1. Cosa ho trovato nei documenti del database:**
- Piano XY con 1 o più poligoni/regioni colorate normativi (es. zona proibita H–V, confini L1/L2/L3 ADS-33E, poligono resistenza M–T, corridoio tilt)
- Scatter dei punti volati/simulati colorati per esito (PASS / CAUTION / FAIL) o per configurazione (Clean vs Basket, Fwd vs Aft CG)
- Etichetta punto / hover con ID TestPoint, Confidence Level (CL 1–5) e margine residuo al bordo del poligono

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9 `UnifiedPlotRenderer` 2D (scatter/contour base per WAT, senza poligoni normativi dichiarativi)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Scatter 2D di punti colorati per gruppo/stato
- ❌ **MANCA**: Rendering di `overlays[].type = 'polygon' | 'polyline'` letti da `LimitEnvelopeSpec` in (R)
- ❌ **MANCA**: Tooltip arricchito con `confidence_level` e distanza/margine dal poligono

**4. Modifica precisa da fare:** Aggiungere `OverlayLayer` per poligoni/polilinee in `Chart2D` (~40 LOC) + file JSON di inviluppo in `(R)` (sblocca 5 grafici diversi in un colpo solo, W4 · Tier 0).

### Grafico 4 · Calibrazione Airdata (ΔPs/qc vs IAS/α), Polari Prestazioni (Cp–μ, CL–CD) & Parity Plot UQ (DOC-29, DOC-30, DOC-31, DOC-32, DOC-33, DOC-38)

**1. Cosa ho trovato nei documenti del database:**
- Scatter dei punti di prova sperimentali con barre di errore (2-σ / incertezza sensore) e peso per Confidence Level (CL 1–5)
- Curva di fit polinomiale (calibrazione pitot-static / α-β / polare drag) o bisettrice 45° (Parity Plot)
- Istogramma dei residui (misurato − predetto) con statistiche Bias, RMSE, R²

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9 scatter XY semplice (senza barre 2-σ, senza bisettrice/istogramma residui)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Scatter XY e curve lineari base
- ❌ **MANCA**: Barre d'errore / `whisker` su punti scatter + overlay retta `y = x` e bande ±%
- ❌ **MANCA**: Serie `bar` (istogramma residui) + box metriche (Bias, RMSE, R², 2-σ)

**4. Modifica precisa da fare:** Aggiungere serie `bar` + `whisker` e overlay `ray` in `Chart2D` + `compute_parity_stats()` (~50 LOC, W4 · Tier 0).

### Grafico 5 · Frequenza & Aeroelasticità (CIFER Bode + Coerenza γ², Flutter V–g/V–f, Campbell) (DOC-07, DOC-13, DOC-18, DOC-24, DOC-37)

**1. Cosa ho trovato nei documenti del database:**
- Bode: 3 tracce impilate su asse X **logaritmico** (Mag dB, Phase deg, Coherence γ²) con linea soglia γ² = 0.70 e zone a bassa coerenza ombreggiate
- Flutter: 2 tracce impilate (smorzamento g e frequenza f vs EAS/q) con linea critica g=0, retta di estrapolazione a Vf e margine +15% VD
- Campbell: frequenze modali vs RPM con raggi armonici 1P, 2P, 4P

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v10 prototipo SVG statico Flutter in `build_v10_full_comparison_report.py` (non ancora nel renderer generico interattivo)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Calcolo prototipale Bode e Flutter V–g in Python (`v10/data/`)
- ❌ **MANCA**: Supporto `x_scale: 'log'` e overlay `ray` (rette per l'origine) nel `Chart2D` interattivo

**4. Modifica precisa da fare:** Aggiungere `scale: 'log'` (~25 LOC) e overlay `ray` (~15 LOC) in `Chart2D` (riusa esattamente lo stesso multi-track del Grafico 1, W4 · Tier 0).

### Grafico 6 · Rating Qualitativi Pilota (HQR / Bedford / PIO) & Polare Vento SHOL (DOC-04, DOC-17, DOC-23, DOC-35)

**1. Cosa ho trovato nei documenti del database:**
- HQR/Bedford: asse X categoriale (Mission Task Element), range min-mediana-max per pilota/config, fasce orizzontali Level 1 (1–3) / Level 2 (4–6) / Level 3 (7–9)
- SHOL Wind Polar: coordinate polari (velocità vento relativo × azimuth 0–360°), settori Green/Red ponte nave, poligono inviluppo approvato

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- Assenti in v9 (nessun asse categoriale whisker né proiezione polare)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Nessuno dei due è ancora presente nel renderer v9
- ❌ **MANCA**: Asse `scale: 'category'` + serie `whisker` in `Chart2D` (per HQR/Bedford · Tier 0)
- ❌ **MANCA**: Mini-motore `Polar2D` (~120 LOC · Tier 1) per SHOL / Acustica emisferica

**4. Modifica precisa da fare:** Aggiungere `scale: 'category'` in `Chart2D` (W4 · Tier 0) e `Polar2D` on-demand in Tier 1.

### Report Documentali (6/7 archetipi: Pre-Flight, Quick-Look, PFTR, QTG, Cert MoC, NCR Note) (DOC-01, DOC-05, DOC-19, DOC-32, DOC-34, DOC-36, DOC-38)

**1. Cosa ho trovato nei documenti del database:**
- Testata fissa con versione ConfigAsset + diff rispetto al volo precedente + stato calibrazioni FTI
- Tabella riassuntiva KPI / Plan↔Exec (ON/OFF/WAIVED/MISS) / Confidence Level / Verdetto MoC
- Griglia di grafici congelati + sezione note pilota (PFTR) / anomalie (NCR) + export PDF stampabile con firma

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9 `ViewBook` + `FrozenSnapshot` + tabella MoC base in `d5_views/model.py` (senza layout stampabile né ViewTemplate dichiarativi)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: `ViewBook`, `FrozenSnapshot`, hash STALE e tabella MoC base
- ❌ **MANCA**: `ReportComposer` guidato da `ViewTemplate` JSON in (R) + foglio di stile `@media print`
- ❌ **MANCA**: Blocco automatico `ConfigDiff` (delta configurazione) e sezione `CredibilityScorecard` / PFTR

**4. Modifica precisa da fare:** Estendere `VisualBook` in `v10/visual/` con `ViewTemplate` + `@media print` + `ConfigDiff` (~150 LOC, W4 · Tier 0).

---
## `W5` · `(A)` Adapt — Traduzione pura (V) + (R) → (P')
**File DAGO ispezionati**: `src/oei_sim/v9/b51_adapt/engine.py`, `src/oei_sim/v10/adapt/__init__.py`

### Chiusura d'anello pura: Gate Clearance, Replan rev B, Ripetizione punti a basso CL, NCR & Model-Update (DOC-08, DOC-12, DOC-24, DOC-32, DOC-33, DOC-34, DOC-38)

**1. Cosa ho trovato nei documenti del database:**
- Decisione Go/No-Go sul punto successivo di envelope expansion (es. incremento velocità flutter o apertura punti H–V solo se back-to-back mostra delta > soglia in DOC-34)
- Ripianificazione automatica di punti MISS, OFF-spec o con Confidence Level basso (CL ≤ 2 per turbolenza/gust come Flight 5 in DOC-33)
- Apertura Discrepancy/NCR (es. aggiunta winglet su P2006T per migliorare climb OEI in DOC-32) e proposta patch parametri modello (Model-Update Note)

**2. Cosa ho trovato oggi in DAGO (`v9`/`v10`):**
- v9/b51_adapt/engine.py (`evaluate_gate`, `generate_replan`, `generate_resim` — ma importava direttamente `D3` e `B13b`!)
- v10/adapt/__init__.py (versione pura disaccoppiata da D/C, verificata via AST)

**3. Quindi — ✅ C'È vs ❌ MANCA:**
- ✅ **C'È**: Architettura pura `v10/adapt/` verificata via AST (0 import di D o C)
- ✅ **C'È**: Valutazione Gate base e generazione Replan rev B
- ❌ **MANCA**: Regola unificata `AdaptRule(summary_in_V, rule_in_R) -> PlanPatch` che copra insieme: (1) Gate unlock, (2) Replan per MISS/OFF/low-CL, (3) Apertura `IssueRecord`/NCR, (4) `ModelUpdateProposal`
- ❌ **MANCA**: Connessione live su `WorkspaceBus` per applicare `PlanPatch` in 1 click su `(P)` senza copia-incolla JSON

**4. Modifica precisa da fare:** Consolidare `AdaptEngine` con `AdaptRule` + `PlanPatch` in `v10/adapt/__init__.py` e collegarlo a `WorkspaceBus` (~180 LOC, W5 · Tier 0).

