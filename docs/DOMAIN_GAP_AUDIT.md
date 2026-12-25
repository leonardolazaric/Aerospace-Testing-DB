# Audit 1-a-1 per Singolo Dominio DAGO (DB → DAGO → Stato → Modifica Esatta)

> **Metodo**: Confronto rigoroso 1-a-1 (riga per riga): ogni riga è UNA singola cosa concreta trovata nei 38 documenti del database → affiancata esattamente a ciò che esiste oggi nel codice DAGO per QUELLA cosa → stato netto (C'È / PARZIALE / MANCA) → modifica precisa al codice e suo scopo (o 'Nessuna modifica' se già presente).

---
## `W1` · `(K)` Kernel — Elementi implementativi comuni — ✅ 2 · ⚠️ 2 · ❌ 4

### Sincronizzazione Workspace, Bus & Alberi UI
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Cambio volo/configurazione sincronizzato istantaneamente su tutte le viste (debriefing T-FLEX, Jetstream, P2006T) *(DOC-19, DOC-32, DOC-33)* | In `dago_v9_app.html` il selettore scenario aggiorna solo Tab 1 e Tab 2; Tab 3/4/5 restano sul seed iniziale. | **❌ MANCA** | Aggiungere `WorkspaceBus.setActiveContext(scenario_id, config_rev)` in `v10/kernel/__init__.py` e sottoscrivere tutti i tab (~60 LOC, W1 · Tier 0). |
| 2 | Cursore temporale unico (`playhead t`) condiviso tra stripchart 1D, mappa traiettoria e 3D/HUD *(DOC-11, DOC-33)* | Esisteva solo nel prototipo isolato v8 `dago_tp001_playback`; in `v9` non esiste alcun bus temporale condiviso. | **❌ MANCA** | Aggiungere topic `cursor_t` in `WorkspaceBus` (`v10/kernel/__init__.py`) letto in sync da `Chart2D` e `Scene3D` (~30 LOC, W1/W4 · Tier 1). |
| 3 | Invalidazione automatica dei report quando cambiano dati, configurazione o calibrazioni *(DOC-05, DOC-31, DOC-34)* | In `v9/d5_views/model.py` esiste già `FrozenSnapshot` con hashing deterministico e rilevazione `STALE` sui dati. | **⚠️ PARZIALE** | Includere `config_rev` e `calibration_ref` nell'hash di `FrozenSnapshot` così cambia stato in `STALE` anche se cambia una calibrazione (~15 LOC, W1 · Tier 0). |
| 4 | Navigazione gerarchica ad albero uniforme con ereditarietà proprietà e colonne adattabili *(DOC-01, DOC-19, DOC-32)* | In `v9` esiste già `ui_tree_strip_v9.js` (`<TreeStrip>`) e `v9/kernel/tree.py` con ereditarietà `PropSlot`, ma è montato solo su Tab 3 e Tab 4. | **⚠️ PARZIALE** | Riutilizzare `<TreeStrip>` tal quale su tutti gli alberi di v10 (`Plan`, `Data`, `Visual`) senza scrivere nuovi widget (~30 LOC glue, W1 · Tier 0). |

### Unità di misura, Formule & Allineamento Temporale
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Conversione coerente SI ↔ Aviation (m/ft, m/s/kt, kg/lb, °C/K, fpm, deg, g) *(DOC-29, DOC-32, DOC-38)* | Presente in `v9/kernel/units.py` (`UnitRegistry` + `DisplayUnitAdapter`). | **✅ C'È** | Nessuna modifica necessaria per le unità base. |
| 2 | Unità per propulsione elettrica/H2, carichi strutturali e acustica (`SoC %`, `C-rate`, `N·m`, `με` microstrain, `dBA`) *(DOC-26, DOC-28, DOC-35, DOC-37)* | Non censite in `v9/kernel/units.py`. | **❌ MANCA** | Aggiungere le 5 unità al dizionario di `v10/kernel/units.py` (~15 LOC, W1 · Tier 0). |
| 3 | Motore formule derivate adimensionali (`Cp`, `Ct`, `μ`, `CL`, `CD`, `W/δ`, `TAS/EAS`) *(DOC-02, DOC-32, DOC-38)* | Presente in `v9/kernel/blocks.py` (`BlockEngine` sicuro senza `eval`). | **✅ C'È** | Nessuna modifica al motore: basta aggiungere i preset delle formule aerospaziali nei JSON di `(R)`. |
| 4 | Allineamento temporale multi-rate (es. IRS 80 Hz + Airdata 50 Hz + Array microfoni/Video su GPS UTC) *(DOC-17, DOC-31, DOC-35)* | `v9/b13_produce/ingest.py` assume un unico vettore tempi per file CSV. | **❌ MANCA** | Aggiungere funzione pura `time_align(series_list, target_hz)` con interpolazione lineare in `v10/kernel/` (~45 LOC, W1 · Tier 0). |

---
## `W1` · `(R)` Reference — Elementi informativi comuni — ✅ 0 · ⚠️ 2 · ❌ 4

### Configurazioni Versionate, Ambiente & Normative
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Scheda configurazione velivolo/FTI versionata (peso, CG fwd/aft, flap, winglet, basket STC, SW rev) *(DOC-10, DOC-32, DOC-34, DOC-37)* | Esiste `ConfigAsset` in `v9/d1_plan/model.py`, ma vive dentro `Plan` e non ha una funzione di diff tra versioni. | **⚠️ PARZIALE** | Spostare `ConfigAsset` in `v10/reference/` dentro `ReferenceStore` e aggiungere `config_diff(rev_a, rev_b)` (~50 LOC, W1 · Tier 0). |
| 2 | Profili ambiente/pista (pendenza pista V-slope TORA/TODA, ponte nave mobile SHOL, condizioni ghiaccio LWC/MVD) *(DOC-04, DOC-33, DOC-36)* | Esiste solo un riferimento a DEM statico in `v9/refs/store.py`. | **❌ MANCA** | Aggiungere `schema_kind = 'env_profile'` (`runway | ship_deck | icing_env`) come record JSON in `ReferenceStore` (~25 LOC, W1 · Tier 0). |
| 3 | Soglie scalari e normative (CS-23/25/27/29, SC-VTOL, ADS-33E, CS-FSTD) marcate `read_only` *(DOC-01, DOC-05, DOC-15, DOC-25)* | Soglie scalari base presenti in `v9/refs/store.py` + 6 JSON in `v9/defaults/` sparsi fuori da `(R)`. | **⚠️ PARZIALE** | Assorbire i 6 JSON di `defaults/` dentro `v10/reference/` con flag `read_only: true` (~30 LOC, W1 · Tier 0). |

### Schemi Dichiarativi che Alimentano [C], [M] e (V) senza Codice Ad-Hoc
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Curve di calibrazione sensori FTI (polinomi Pitot-Static ΔPs/qc, polinomi α/β per flap, lag pneumatico, matrice Skopinski strain→carichi) *(DOC-29, DOC-30, DOC-31, DOC-37)* | Assenti in `v9/refs/store.py` e `v10/reference/`. | **❌ MANCA** | Definire schema JSON `SensorCalibrationSpec` (polinomi, ritardi, matrice lineare) in `v10/reference/` (~30 LOC, W1 · Tier 0). |
| 2 | Poligoni/curve di inviluppo normativi (H–V Avoid, V–n, Conversion Corridor, ADS-33E L1/L2/L3, Potato Plot M–T, SHOL settori) *(DOC-03, DOC-04, DOC-11, DOC-24, DOC-34)* | Assenti come dati dichiarativi in `(R)` (in v9 esistono solo limiti scalari). | **❌ MANCA** | Definire schema JSON `LimitEnvelopeSpec` (`polygon | polyline | hband | ray`) in `v10/reference/` + preset di esempio (~25 LOC + JSON, W1 · Tier 0). |
| 3 | Tabelle di tolleranza QTG (±% o ±unità assolute per manovra) e `ViewTemplate` per i 6 report standard *(DOC-05, DOC-19, DOC-32, DOC-38)* | In `v9/d5_views/model.py` esistono solo `StylePreset` grafici; mancano `ToleranceSpec` e `ViewTemplate` di report. | **❌ MANCA** | Definire `ToleranceSpec` e `ViewTemplate` JSON in `v10/reference/` (W1 · Tier 0, letti poi da `[M]` e `(V)` in W4). |

---
## `W2` · `(D)` Data — Dati registrati (Sim · Reali) & Dati scritti dagli utenti — ✅ 2 · ⚠️ 3 · ❌ 4

### Dati Registrati (Simulazione & Prove di Volo Reali)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Spettro continuo sorgenti: teoria analitica → sim low/high → HIL → subscale → volo reale *(DOC-01, DOC-08, DOC-25)* | Già implementato `source_tier` ordinato in `v10/data/__init__.py`. | **✅ C'È** | Nessuna modifica necessaria. |
| 2 | Serie time-domain 1D con `QualityMask` (campioni validi/dropout/fallback) *(DOC-19, DOC-31, DOC-32)* | Presente in `v9/d3_data/model.py` (`FlightRecord` + `QualityMask`). | **✅ C'È** | Portare tal quale in `v10/data/__init__.py`. |
| 3 | Tracciabilità esatta su ogni record di `config_ref`, `calibration_ref`, contesto meteo/pista (`env_context`) e incertezze (`uncertainty_metrics`: 2-σ, RMSE, residui DCC) *(DOC-29, DOC-31, DOC-33, DOC-36)* | In `v9/d3_data/model.py` e `v10/data/__init__.py` ci sono solo tag liberi, mancano i campi strutturati. | **❌ MANCA** | Aggiungere `config_ref`, `calibration_ref`, `env_context`, `uncertainty_metrics` a `DataRecord` in `v10/data/__init__.py` (~60 LOC, W2 · Tier 0). |
| 4 | Dataset derivati spettrali (Bode/PSD), modali (Flutter V–g/V–f) e statistici (Parity UQ) con cache *(DOC-07, DOC-13, DOC-18, DOC-37)* | Esistono 2 prototipi separati (`v10/data/spectral.py` e `aeroelastic.py`) ma senza un contenitore unico cachabile né import di curve da tool esterni. | **⚠️ PARZIALE** | Unificare in `DerivedDataset(kind, source_hashes, channels, stats)` in `v10/data/__init__.py` (~80 LOC, W2 · Tier 0). |
| 5 | Bundle multi-sorgente asincroni (FTI onboard + array microfoni a terra + video cabina sincronizzati su GPS UTC) *(DOC-17, DOC-26, DOC-35)* | Assente (`DataRecord` rappresenta un singolo stream). | **❌ MANCA** | Aggiungere `CompositeRecordBundle(record_ids, sync_clock='gps_utc')` in `v10/data/` (~120 LOC, W2 · Tier 1 on-demand). |

### Dati Scritti dagli Utenti (Unificazione in `UserRecord`)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Corrispondenze N:M Plan↔Exec (Rosetta), Waiver motivati e battesimo punto canonico ★ *(DOC-05, DOC-32, DOC-34)* | Presenti in `v9/b13_correspond/model.py`, ma isolati in un ponte separato (`B13b`) fuori da `(D)`. | **⚠️ PARZIALE** | Sciogliere `B13b` e migrare `rosetta_link`, `waiver`, `baptism_star` dentro `UserRecord` in `v10/data/__init__.py` (~60 LOC, W2 · Tier 0). |
| 2 | Rating qualitativi pilota (Cooper–Harper HQR 1–10, Bedford Workload, PIO) + commenti agganciati al punto *(DOC-09, DOC-17, DOC-23)* | Assenti in `v9`; solo abbozzati in `v10/data/__init__.py`. | **❌ MANCA** | Aggiungere `kind = 'pilot_rating'` (`scale: HQR|Bedford|PIO`, `value`, `mte`, `notes`) in `UserRecord` (~25 LOC, W2 · Tier 0). |
| 3 | Data Confidence Level (USNTPS CL 1–5) per pesare i fit e decidere se ripetere il punto *(DOC-33, DOC-38)* | Assente in `v9` e `v10`. | **❌ MANCA** | Aggiungere `kind = 'confidence_level'` (`cl: 1..5`, `reason: turbulence|technique|sensor`) in `UserRecord` (~15 LOC, W2 · Tier 0). |
| 4 | Working Limit promossi da analisi + Discrepancy/Issue NCR + Event Log *(DOC-03, DOC-32, DOC-36)* | In `v9`, `promote_to_data` veniva scritto all'indietro da `B35` su `D3` violando il read-only. | **⚠️ PARZIALE** | Modellare `working_limit`, `event_log` e `issue_ncr` come `UserRecord` immutabili in `v10/data/` scritti solo da `[C]` (~30 LOC, W2 · Tier 0). |

---
## `W2` · `(P)` Plan — Lista di cose da fare — ✅ 1 · ⚠️ 1 · ❌ 3

### Struttura Piano, Condizioni di Prova & Sicurezza
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Gerarchia ricorsiva Campagna → Piano → Richiesta → TestCard → TestPoint con ereditarietà e tracciamento procedurale→statico *(DOC-01, DOC-32, DOC-38)* | Già completa in `v9/d1_plan/model.py` (`PropSlot` ereditabile, `static/procedural/search`, seed provenance). | **✅ C'È** | Nessuna modifica strutturale: riusare tal quale in `v10/plan/`. |
| 2 | Griglie multi-asse per tutte le classi (peso, CG fwd/aft, flap 0/20/45°, `nacelle_tilt_deg` ibridi, `wind_az` SHOL, entry-rate stallo) *(DOC-04, DOC-24, DOC-30, DOC-32)* | In `v10/plan/` sono stati creati 3 file separati (`rotorcraft.py`, `fixed_wing.py`, `hybrid.py`) con campi hard-coded per classe. | **⚠️ PARZIALE** | Unificare i 3 file in un solo `TestPoint.axes: dict[str, PropSlot]` 100% data-driven dalle definizioni di `(R)` (~80 LOC, W2 · Tier 0). |
| 3 | Overlay componibili sul TestPoint: eccitazione SysID (`doublet/sweep/multisine`), degradazione Δ-model (ghiaccio/guasti), profilo ship-deck/pista *(DOC-03, DOC-04, DOC-07, DOC-12, DOC-18)* | Gestiti separatamente o mancanti nei `TestPoint` di `v9`. | **❌ MANCA** | Aggiungere lista generica `overlays_ref: list[str]` (che punta a record JSON in `(R)`) su `TestPoint` (~40 LOC, W2 · Tier 0). |
| 4 | Confronto Back-to-Back (Clean vs Modified: winglet Tecnam, basket AS350) e limiti di abort/knock-it-off (es. quota minima escape in ghiaccio) *(DOC-32, DOC-34, DOC-36)* | `TestCard` ha criteri di accettazione base ma non `baseline_config_ref` né `abort_limits_ref`. | **❌ MANCA** | Aggiungere `config_ref`, `baseline_config_ref` e `abort_limits_ref` su `TestCard`/`TestPoint` (~40 LOC, W2 · Tier 0). |
| 5 | Profilo leggero per piccoli team UAV / Phase-1 (senza obbligo di link normativi CS-25/29) *(DOC-20, DOC-21, DOC-22)* | In `v9/d1_plan/model.py` i 5 slot assumono sempre vincoli di validazione rigidi. | **❌ MANCA** | Aggiungere campo `validation_profile: 'strict' | 'lean'` su `TestPlan` (~30 LOC, W2 · Tier 0). |

---
## `W3` · `(C)` Create — Traduzione (P) → (D) — ✅ 1 · ⚠️ 2 · ❌ 3

### Simulazione, Ingest Dati Reali, Calibrazione FTI & Input Utente
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Esecuzione simulatore interno a partire dai `TestPoint` di `(P)` *(DOC-01, DOC-02)* | Presente e funzionante in `v9/b13_produce/orchestrator.py` + `physics.py`. | **✅ C'È** | Avvolgere dietro l'interfaccia unica `CreateAdapter` in `v10/create/` (~30 LOC). |
| 2 | Importazione log reali da hardware eterogenei (FTI CSYS/IRS, Garmin EFIS, PX4/ArduPilot CSV, output sim esterne Flightlab/Simulink) *(DOC-08, DOC-20, DOC-21, DOC-31, DOC-32)* | `v9/b13_produce/ingest.py` legge solo uno schema CSV fisso. | **⚠️ PARZIALE** | Generalizzare in un solo `TabularImportAdapter` guidato da `ColumnMapPreset` JSON in `(R)` (~110 LOC, W3 · Tier 0; parser binario ULog in Tier 1). |
| 3 | Applicazione in ingest di calibrazioni sensori (polinomi Pitot-Static/α-β, lag pneumatico, matrice Skopinski strain→carichi) e controllo DCC *(DOC-29, DOC-30, DOC-31, DOC-37)* | Assente in `v9/b13_produce/ingest.py`. | **❌ MANCA** | Aggiungere step `apply_calibration(record, SensorCalibrationSpec)` nella pipeline di `[C]` (~110 LOC, W3 · Tier 0 · `ADP-20`). |
| 4 | Estrazione automatica di manovre / straight-legs e trigger eventi discreti (VR, liftoff, 35 ft, stall break, autorotation entry) *(DOC-19, DOC-20, DOC-33, DOC-34)* | In `v9` il taglio delle finestre temporali è solo manuale. | **❌ MANCA** | Aggiungere `auto_slice_segments()` nella pipeline post-ingest di `[C]` (~110 LOC, W3 · Tier 0). |
| 5 | Inserimento strutturato dati utente (HQR/Bedford/PIO, Confidence Level CL 1–5, Waiver, Link P↔D, Note debrief) *(DOC-17, DOC-23, DOC-38)* | In `v9` esistono solo azioni Rosetta/Waiver dentro `B13b`, nessun form per HQR/CL. | **⚠️ PARZIALE** | Unificare in `record_user_input(kind, payload)` in `v10/create/` che scrive `UserRecord` in `(D)` (~90 LOC, W3 · Tier 0). |
| 6 | Streaming telemetria live real-time 10–50 Hz (Control Room X-29A / banco HIL SaIL AW609) *(DOC-11, DOC-25)* | Assente (`[C]` è 100% batch/offline). | **❌ MANCA** | RIMANDATO (Tier 2 · `ADP-09`): fuori dal nucleo v10 per non introdurre complessità streaming prematura. |

---
## `W4` · `(M)` Manifest — Traduzione read-only (D) + (R) → (V) — ✅ 0 · ⚠️ 3 · ❌ 1

### Architettura Read-Only, Trasformazioni Pure & Motori Grafici
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Separazione netta read-only tra preparazione viste e archivio dati (nessuna scrittura nascosta indietro sui dati) *(DOC-01, DOC-05)* | In `v9/b35_present/engine.py` esiste `promote_to_data` che scriveva su `D3`; in `v10/manifest/` è già impostato read-only. | **⚠️ PARZIALE** | Completare migrazione read-only in `v10/manifest/` eliminando qualsiasi mutazione su `(D)` (~60 LOC, W4 · Tier 0). |
| 2 | Tabella Pivot ricorsiva multi-dimensionale con aggregazioni e color-coding condizionale (heatmap) *(DOC-01, DOC-19, DOC-32)* | `PivotEngine` ricorsivo già presente in `v9/b35_present/engine.py`, senza color-coding heatmap sulle celle. | **⚠️ PARZIALE** | Aggiungere regola colore min/max/soglia alle celle del Pivot (~40 LOC, W4 · Tier 0). |
| 3 | Valutazione automatica QTG Proof-of-Match (`y_test` dentro `y_ref ± tol_abs/pct`, conteggio sforamenti e PASS/FAIL) *(DOC-05, DOC-34)* | Assente in `v9/b35_present/engine.py`. | **❌ MANCA** | Aggiungere funzione pura `eval_qtg_band(ref, test, tol_spec)` in `v10/manifest/` (~25 LOC, W4 · Tier 0). |
| 4 | Calcolo FRF Bode + Coerenza γ² (single-input) e metriche Parity/UQ (Bias, RMSE, R², binning residui) *(DOC-07, DOC-18, DOC-29, DOC-33)* | Prototipo iniziale in `v10/data/spectral.py`; mancano Parity/RMSE stats nel motore `[M]`. | **⚠️ PARZIALE** | Consolidare `compute_bode_coherence()` e `compute_parity_stats()` come trasformazioni pure in `v10/manifest/` (~60 LOC, W4 · Tier 0). |

---
## `W4` · `(V)` Visual — Grafici, Tabelle e Riassunti concreti (Anatomia Elemento per Elemento) — ✅ 5 · ⚠️ 3 · ❌ 11

### Grafico 1 · Stripchart Multi-Traccia & Takeoff Ground-Roll (DOC-19, DOC-32, DOC-33, DOC-36)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Curva 1D di un singolo canale nel tempo con zoom e tooltip *(DOC-19, DOC-32)* | Presente in `v9` (`UnifiedPlotRenderer` 1D in `dago_v9_app.html`). | **✅ C'È** | Nessuna modifica necessaria. |
| 2 | Linee orizzontali di soglia (es. red-line EGT 650 °C, torque max, quota minima escape) *(DOC-33, DOC-36)* | Presente in `v9` (soglia orizzontale singola). | **✅ C'È** | Nessuna modifica necessaria (solo leggere più soglie da `(R)`). |
| 3 | 3–6 tracce impilate sullo stesso asse X (tempo o distanza pista `s`) con cursore verticale sincronizzato *(DOC-19, DOC-32, DOC-33)* | `UnifiedPlotRenderer` v9 disegna 1 solo pannello alla volta, senza stack multi-track né cursore condiviso. | **❌ MANCA** | Aggiungere array `tracks[]` con asse X condiviso e linea cursore sincronizzata in `Chart2D` (~70 LOC JS, W4 · Tier 0). |
| 4 | Marker verticali nominati per eventi discreti (`V_MCG`, `V_R`, liftoff, 35 ft screen, stall break, ice-detector trigger) *(DOC-32, DOC-33, DOC-36)* | Assenti nel renderer 1D di `v9`. | **❌ MANCA** | Aggiungere `overlays[].type = 'vline'` con etichetta verticale in `Chart2D` (~20 LOC JS, W4 · Tier 0). |
| 5 | Bande verticali ombreggiate per qualità dato (`QualityMask`: turbolenza, dropout, gust headwind) *(DOC-31, DOC-33, DOC-38)* | `QualityMask` esiste nei dati v9 ma non viene disegnata come banda verticale sul grafico. | **❌ MANCA** | Aggiungere `overlays[].type = 'vband'` in `Chart2D` alimentato da `QualityMask` (~20 LOC JS, W4 · Tier 0). |

### Grafico 2 · QTG Proof-of-Match & Confronto Back-to-Back Clean vs Modified (DOC-05, DOC-32, DOC-34)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Sovrapposizione di 2 curve (Flight Test vs SIM, oppure Clean vs Basket/Winglet) + congelamento snapshot *(DOC-05, DOC-32, DOC-34)* | Presente in `v9` (`UnifiedPlotRenderer` multi-serie + `FrozenSnapshot` in `d5_views`). | **✅ C'È** | Nessuna modifica necessaria. |
| 2 | Tubo di tolleranza ombreggiato (`y_ref ± tol_abs/pct`) attorno alla curva di riferimento *(DOC-05)* | Assente in `v9` (nessun tipo di serie a banda continua). | **❌ MANCA** | Aggiungere `series.type = 'band'` (`y_low[]`, `y_high[]` come poligono chiuso) in `Chart2D` (~25 LOC JS, W4 · Tier 0). |
| 3 | Evidenziazione dei campioni fuori tolleranza + box KPI automatico (`PASS/FAIL`, % in banda, max delta) *(DOC-05, DOC-34)* | Assente in `v9`. | **❌ MANCA** | Mostrare i punti fuori banda da `eval_qtg_band()` in rosso + pillola KPI nell'header del grafico (~20 LOC JS, W4 · Tier 0). |

### Grafico 3 · Inviluppi 2D con Poligoni Normativi (H–V, V–n, Conversion Corridor, Potato Plot M–T, ADS-33E)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Scatter 2D dei punti volati/simulati colorati per esito o configurazione *(DOC-03, DOC-24, DOC-34)* | Presente in `v9` (`UnifiedPlotRenderer` 2D scatter). | **✅ C'È** | Nessuna modifica necessaria. |
| 2 | Poligoni/regioni normative colorate sul piano XY (zona proibita H–V, confini L1/L2/L3 ADS-33E, poligono V–n, M–T, corridoio tilt) *(DOC-03, DOC-11, DOC-24, DOC-34, DOC-38)* | Assente in `v9` (esistono solo isolinee WAT calcolate su griglia, non poligoni dichiarativi). | **❌ MANCA** | Aggiungere `overlays[].type = 'polygon' | 'polyline'` in `Chart2D` letti da `LimitEnvelopeSpec` in `(R)` (~35 LOC JS → sblocca 5 grafici insieme, W4 · Tier 0). |
| 3 | Tooltip sul punto con ID TestPoint, Confidence Level (`CL 1–5`) e margine residuo al bordo *(DOC-34, DOC-38)* | Il tooltip v9 mostra solo `(x, y)` e ID. | **⚠️ PARZIALE** | Arricchire il tooltip di `Chart2D` con `cl` e `margin_to_limit` (~15 LOC JS, W4 · Tier 0). |

### Grafico 4 · Calibrazione Airdata, Polari Prestazioni & Parity Plot UQ (DOC-29, DOC-30, DOC-32, DOC-33)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Barre d'errore (`2-σ`) sui punti sperimentali + bisettrice 45° (`y = x`) con bande ±% *(DOC-29, DOC-30, DOC-33)* | Assente in `v9` (solo punti scatter senza barre d'errore né bisettrice). | **❌ MANCA** | Aggiungere `series.type = 'whisker'` (barre errore) e `overlays[].type = 'ray'` in `Chart2D` (~30 LOC JS, W4 · Tier 0). |
| 2 | Istogramma dei residui (`misurato − predetto`) con box Bias / RMSE / R² *(DOC-29, DOC-33)* | Assente in `v9`. | **❌ MANCA** | Aggiungere `series.type = 'bar'` in `Chart2D` + box KPI da `compute_parity_stats()` (~25 LOC JS, W4 · Tier 0). |

### Grafico 5 · Frequenza, Aeroelasticità, HQR & Polare SHOL (DOC-04, DOC-07, DOC-13, DOC-17, DOC-23)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Asse X logaritmico per Bode + Coerenza γ² (3 tracce impilate con soglia γ² = 0.70) *(DOC-07, DOC-18, DOC-24)* | Assente in `v9` (solo assi lineari; in v10 esiste solo il calcolo Python). | **❌ MANCA** | Aggiungere `scale: 'log'` sugli assi di `Chart2D` (~25 LOC JS, W4 · Tier 0; riusa lo stesso multi-track del Grafico 1). |
| 2 | Flutter `V–g / V–f` (2 tracce impilate con linea `g=0` e retta di estrapolazione a `Vf`) e Campbell Diagram (raggi 1P/2P/4P) *(DOC-13, DOC-37)* | In `v10` esiste solo un SVG statico di dimostrazione in `build_v10_full_comparison_report.py`. | **⚠️ PARZIALE** | Nessun nuovo renderer: ottenuto gratis combinando `tracks[]` + `hline(0)` + `ray` di `Chart2D` (W4 · Tier 0). |
| 3 | Cooper–Harper (HQR) / Bedford Rating Chart (asse X categoriale per MTE + whisker min/mediana/max + fasce Level 1/2/3) *(DOC-17, DOC-23)* | Assente in `v9`. | **❌ MANCA** | Aggiungere `scale: 'category'` su asse X di `Chart2D` (riusa `whisker` e `hband`, ~20 LOC JS, W4 · Tier 0). |
| 4 | Polare vento relativo SHOL (velocità × azimuth 0–360°, settori Green/Red) e Contorni WAT/Spectrogram/Acustica *(DOC-04, DOC-26, DOC-35)* | WAT 2D/3D Contour esiste già in `v8`/`v9`; mancano `Polar2D` (SHOL) e raster heatmap (Spectrogram). | **⚠️ PARZIALE** | Aggiungere mini-motore `Polar2D` (~120 LOC) e modalità heatmap/Carpet su `Field2D` (~120 LOC) in W4 · Tier 1 on-demand. |

### Report Documentali (6/7 Archetipi: Pre-Flight, Quick-Look, PFTR, QTG, Cert MoC, NCR)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Raccolta di grafici e tabelle congelabili (`ViewBook`) con tabella MoC e stato `STALE` *(DOC-01, DOC-05)* | Presente in `v9/d5_views/model.py` (`ViewBook`, `FrozenSnapshot`, MoC base). | **✅ C'È** | Nessuna modifica di base: estendere in `v10/visual/`. |
| 2 | Impaginazione guidata da `ViewTemplate` JSON (testata con `ConfigDiff` rispetto al volo precedente + KPI + grafici + note PFTR/NCR) stampabile in PDF *(DOC-19, DOC-32, DOC-34, DOC-36, DOC-38)* | In `v9` il `ViewBook` è solo una vista a schermo senza template di report né `@media print` né `ConfigDiff`. | **❌ MANCA** | Aggiungere `ReportComposer` su `VisualBook` (`ViewTemplate` da R + blocco `ConfigDiff` + CSS `@media print`, ~150 LOC, W4 · Tier 0). |

---
## `W5` · `(A)` Adapt — Traduzione pura (V) + (R) → (P') — ✅ 1 · ⚠️ 1 · ❌ 1

### Decisioni, Gate, Replan rev B, NCR & Model-Update
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Disaccoppiamento puro: le decisioni di pianificazione leggono solo i riassunti congelati in `(V)` e le regole in `(R)`, mai i dati grezzi in `(D)` *(DOC-01, DOC-05)* | In `v9/b51_adapt/engine.py` importava direttamente `D3` e `B13b`; in `v10/adapt/__init__.py` è già puro e verificato via AST (0 violazioni). | **✅ C'È** | Nessuna modifica architetturale: mantenere il vincolo AST in `tests/test_v10_arch_and_cycle.py`. |
| 2 | Valutazione Build-Up Gate (sblocco step successivo solo se margine flutter / H–V back-to-back OK) e generazione `TestPlan rev B` per punti `MISS/OFF` *(DOC-13, DOC-34)* | Presente in `v9/b51_adapt/engine.py` e prototipato in `v10/adapt/__init__.py`. | **⚠️ PARZIALE** | Unificare sotto una sola firma `AdaptRule(summary_in_V, rule_in_R) -> PlanPatch` (~60 LOC, W5 · Tier 0). |
| 3 | Ripianificazione automatica di punti con Confidence Level basso (`CL ≤ 2`, es. Flight 5 con gust in DOC-33) e apertura Discrepancy/NCR + Model-Update Proposal *(DOC-08, DOC-24, DOC-32, DOC-33, DOC-38)* | Assente: in `v9` il replan guarda solo `MISS/OFF`, non `CL ≤ 2`, e non genera `IssueRecord`/NCR né patch parametri modello strutturate. | **❌ MANCA** | Aggiungere regole `low_cl_retest`, `open_ncr` e `model_update_patch` dentro `AdaptEngine` + applicazione 1-click su `WorkspaceBus` (~120 LOC, W5 · Tier 0). |

