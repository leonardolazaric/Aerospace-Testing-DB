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
## `W1` · `(R)` Reference — Elementi informativi comuni (Rivisto con Definizioni FAR 25/29) — ✅ 0 · ⚠️ 5 · ❌ 2

### Configurazione Velivolo come Albero + Varianti, Mesh Mobile & Modello Aria
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Configurazione completa del velivolo (parti, masse, carrello, appendici, setting FCS/avionica, FTI) con baseline di default + varianti per ereditarietà e parametri calcolati (`weight`, `CG`) o override *(DOC-10, DOC-32, DOC-34, DOC-37)* | Esiste `ConfigAsset` in `v9/d1_plan/model.py` (fuori da `R`), mentre il motore `Tree + PropSlot + BlockEngine` esiste già in `(K)`. | **⚠️ PARZIALE** | Spostare `ConfigAsset` in `v10/reference/` sullo stesso `Tree + PropSlot` (baseline → varianti figlie; `weight`/`CG` `computed` da formule sulle parti o `override`) + `config_diff()` (~50 LOC, W1 · Tier 0). |
| 2 | Geometria del mondo esterno (terreno, pista con V-slope, ponte nave mobile SHOL, camion, altro velivolo) *(DOC-04, DOC-33)* | L'oggetto terreno esiste già come **mesh di punti 3D**; manca solo la possibilità che una sotto-mesh sia mobile nel tempo (stesso principio della mesh deformabile del velivolo). | **⚠️ PARZIALE** | Nessun nuovo oggetto 'pista/nave': permettere che una sotto-mesh del terreno abbia posa/punti variabili per snapshot (`static | moving_mesh`, ~30 LOC, W1/W4 · Tier 1). |
| 3 | Condizioni di ghiaccio (FAR 25 App. C / App. O SLD: umidità, LWC, MVD, OAT + tempo di esposizione) *(DOC-12, DOC-36, DOC-39)* | L'oggetto `Air / Atmosphere` esiste già in DAGO (`physics.py` / `refs`), ma modella solo quota/pressione/temperatura/vento. | **⚠️ PARZIALE** | Nessun nuovo oggetto 'ghiaccio': estendere i parametri dell'oggetto `Air / Atmosphere` esistente (umidità, LWC, MVD) + evoluzione temporale nel modello aerodinamico (Tier 1). |
| 4 | Database definizioni e normative `read_only` (FAR 25 / FAR 29, AC 25-7D / AC 29-2C, `defaults/`) *(DOC-01, DOC-39, DOC-40, DOC-41, DOC-42)* | 6 JSON in `v9/defaults/` sparsi fuori da `(R)`; ora censite anche le definizioni ufficiali in `far_definitions.json`. | **⚠️ PARZIALE** | Assorbire i 6 JSON di `defaults/` e `far_definitions.json` dentro `v10/reference/` con flag `read_only: true` (~30 LOC, W1 · Tier 0). |

### Poligoni Taggati FAR, Calibrazioni FTI & Tema Aperto Tolleranze
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Poligoni/soglie di inviluppo (`H–V`, `V–n`, `M–T`, `ADS-33E`, `Conversion`) taggati secondo FAR 25/29 per automazione (`NFE / OFE / LFE` e `NORMAL / ADVISORY / CAUTION / WARNING`) *(DOC-03, DOC-11, DOC-34, DOC-39, DOC-40, DOC-41)* | I poligoni sono geometrie standard (senza logica dentro/fuori interna); mancano i tag FAR canonici su poligoni/formule per iscriverli automaticamente in contesti e lista allarmi. | **⚠️ PARZIALE** | Aggiungere tag canonici FAR (`envelope: NFE|OFE|LFE`, `severity: NORMAL|ADVISORY|CAUTION|WARNING`) ai poligoni/soglie in `(R)` (~20 LOC, W1 · Tier 0). |
| 2 | Curve di calibrazione sensori FTI (polinomi Pitot-Static ΔPs/qc, polinomi α/β per flap, lag pneumatico, matrice Skopinski strain→carichi) *(DOC-29, DOC-30, DOC-31, DOC-37)* | Non ne avevamo ancora discusso il design prima dell'ampliamento prove di volo; assenti in `v9`. | **❌ MANCA** | Da confermare insieme: se modellare le calibrazioni come formule/matrici `BlockEngine` salvate in `(R)` (`SensorCalibrationSpec`) applicate in `[C]` (~30 LOC, W1 · Tier 0). |
| 3 | Gestione generale delle Tolleranze (es. QTG `±%` / `±abs`, tolleranze di accettazione TestPoint, tolleranze sensori) + `ViewTemplate` (ViewBook vuoti in R) *(DOC-05, DOC-19, DOC-38)* | In `v9` esistono tolleranze locali solo nei `TestPoint` di `(P)`; manca un modello unificato e condiviso di 'Tolleranza' tra `(P)`, `(R)`, `[M]` e `(V)`. | **❌ MANCA** | TEMA APERTO DA CHIARIRE INSIEME: prima di scrivere codice, allinearci su cos'è una tolleranza in senso generale in DAGO (es. banda derivata `{lo, hi}` vs criterio di accettazione su `PropSlot` vs fascia QTG). |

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
## `W4` · `(M)` Manifest — Traduzione read-only (D) + (R) → (V) (Unificazione Ortogonale) — ✅ 0 · ⚠️ 3 · ❌ 2

### Architettura Read-Only, Associazione Dati Multi-Sorgente (OverlayJoin) & Formule Geometriche
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Separazione netta read-only tra preparazione viste e archivio dati (nessuna scrittura nascosta indietro sui dati) *(DOC-01, DOC-05)* | In `v9/b35_present/engine.py` esisteva `promote_to_data` che scriveva su `D3`; in `v10/manifest/` è già impostato read-only. | **⚠️ PARZIALE** | Completare migrazione read-only in `v10/manifest/` eliminando qualsiasi mutazione su `(D)` (~50 LOC, W4 · Tier 0). |
| 2 | Sovrapposizione/associazione di curve (temporali o non-temporali) da TestPoint diversi, TestResult diversi o File diversi (es. Flight vs SIM in QTG, Clean vs Basket STC, Flight #13 vs #14) — manualmente o tramite regola logica *(DOC-05, DOC-32, DOC-34)* | In `v9` si sovrappongono serie solo dello stesso dataset attivo; manca un motore generale di associazione/allineamento multi-sorgente (`DataOverlayJoin`). | **❌ MANCA** | TEMATICA CHIAVE DA MAPPARE IN `[M]`: definire `OverlayJoinSpec` (selezione manuale N-serie o regola logica: es. allinea su `t_trigger`, raggruppa per `config_rev`/`flap_deg`, normalizza su asse comune) prima di disegnare o tabellare (W4 · Tier 0). |
| 3 | Valutazione sopra/sotto/dentro/fuori e distanza dal bordo rispetto a linee soglia, bande (QTG, QualityMask, ±2σ) e poligoni (H–V, V–n, ADS-33E, M–T) + iscrizione a lista Allarmi *(DOC-03, DOC-05, DOC-11, DOC-34, DOC-38)* | Non esiste una funzione geometrica unica (`in_band`, `in_polygon`, `signed_distance`) in `BlockEngine`; i poligoni non devono possedere logica dentro/fuori. | **❌ MANCA** | Aggiungere 3 funzioni pure in `v10/kernel/blocks.py` (`in_band(y, lo, hi)`, `in_polygon(x, y, poly)`, `signed_distance(x, y, geom)`) + flag `register_as_alarm` (~50 LOC Py, W1/W4 · Tier 0). Sblocca QTG, H–V, V–n, ADS-33E, M–T e allarmi in un colpo solo! |
| 4 | Parametri derivati strutturati per bande (`[lo, hi]`, `[min, med, max]`) calcolati da costanti, tabelle `(R)`, slider utente nella formula o espressioni dinamiche sui dati *(DOC-05, DOC-29, DOC-33, DOC-38)* | `BlockEngine` (`v9/kernel/blocks.py`) calcola oggi parametri scalari/vettoriali 1D, non ancora strutture `[lo, hi]` con input da slider utente. | **⚠️ PARZIALE** | Estendere `BlockEngine` per restituire canali strutturati `{lo, hi}` / `{min, med, max}` con parametri leggibili sia da `(R)` che da slider GUI (~45 LOC, W4 · Tier 0). |
| 5 | Tabella Pivot ricorsiva multi-dimensionale con color-coding condizionale (heatmap) + trasformate pure (FFT/Bode 1-in, Parity RMSE/R²) *(DOC-07, DOC-18, DOC-29, DOC-32)* | `PivotEngine` ricorsivo + `StyleEvaluator` già presenti in `v9/b35_present/engine.py`; prototipo Bode in `v10/data/spectral.py`. | **⚠️ PARZIALE** | Applicare lo `StyleEvaluator` condizionale già esistente alle celle del Pivot + consolidare `compute_bode_coherence()` e `compute_parity_stats()` (~70 LOC, W4 · Tier 0). |

---
## `W4` · `(V)` Visual — Grafici, Tabelle e Riassunti (Rivisto per Somiglianze & Riuso v8/v9) — ✅ 6 · ⚠️ 7 · ❌ 6

### Grafico 1 · Multi-Track / Layer su Asse Agnostico (Tempo, Distanza, Carico…) & Marker Universali (DOC-19, DOC-32, DOC-33, DOC-36)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Curva 1D di un canale su qualsiasi asse X (tempo `t`, distanza pista `s`, `EAS`, `RPM`, carico) con zoom e tooltip *(DOC-19, DOC-32)* | Già presente in `v9` (`UnifiedPlotRenderer` 1D): per il grafico un asse vale l'altro. | **✅ C'È** | Nessuna modifica necessaria. |
| 2 | Linee di soglia orizzontali/verticali (es. red-line EGT 650 °C) con segnalazione di superamento *(DOC-33, DOC-36)* | Le linee/polilinee sono già graficabili in `v9`; il superamento NON è codice del grafico ma una formula (`y > limit`) iscritta agli allarmi. | **✅ C'È** | Nessun codice grafico nuovo: trattare le soglie come polilinee/poligoni standard + formula di superamento in `BlockEngine`. |
| 3 | Stack di N parametri sullo stesso asse X (3–6 tracce sincronizzate con cursore verticale unico) *(DOC-19, DOC-32, DOC-33)* | Esisteva GIÀ in `v8/visual.py` tramite **Layer / Multi-Track** (più layer sovrapposti/impilati con un parametro per layer), non ancora portato in `v9`. | **⚠️ PARZIALE** | Portare il meccanismo Layer/Stack di `v8/visual.py` in `v10/manifest/` e agganciarlo al `cursor_t` di `WorkspaceBus` (~50 LOC, W4 · Tier 0). |
| 4 | Marker discreti (`V_MCG`, `V_R`, liftoff, 35 ft, stall, buffet, ice-trigger) su asse temporale o qualsiasi altra variabile (`Z`, `torque`, `s`) *(DOC-32, DOC-33, DOC-36)* | `LogTable` eventi esiste già in `v9/d3_data`, ma legata solo al tempo `t` e non ancora disegnata come polilinea/croce sul grafico. | **⚠️ PARZIALE** | Unificare tutti i marker in una sola `LogTable(axis, value, tag, label)` (stessa tabella con `tag` specifico) e disegnarli come linee/croci derivate (~25 LOC, W4 · Tier 0). |
| 5 | Bande verticali ombreggiate (`QualityMask`: turbolenza, dropout, gust headwind) *(DOC-31, DOC-33, DOC-38)* | `QualityMask` esiste già in `(D)`, ma manca il rendering generico di un parametro derivato strutturato `{lo, hi}` come banda/poligono. | **⚠️ PARZIALE** | Usare lo STESSO renderer generico `band/polygon` del Grafico 2 e 3 (zero codice dedicato a `QualityMask`!). |

### Grafico 2 · QTG Proof-of-Match & Back-to-Back (Sovrapposizione `[M]` + Banda Derivata + Stile Condizionale) (DOC-05, DOC-32, DOC-34)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Sovrapposizione di 2+ curve provenienti da TestPoint/TestResult/File diversi (Flight vs SIM, Clean vs Basket) + congelamento snapshot *(DOC-05, DOC-32, DOC-34)* | Il disegno di N serie sovrapposte + `FrozenSnapshot` **c'è già** in `v9`; manca in `[M]` la funzione generale di associazione/allineamento (`DataOverlayJoin`). | **⚠️ PARZIALE** | Nessun nuovo codice di disegno: dipende dalla funzione `OverlayJoinSpec` di `[M]` (da mappare a parte). |
| 2 | Tubo di tolleranza ombreggiato (`y_ref ± tol` da tabella CS-FSTD, slider utente o formula dinamica) *(DOC-05)* | Manca il rendering generico di una serie strutturata `{lo, hi}` (un poligono chiuso tra le due curve `lo(x)` e `hi(x)`). | **❌ MANCA** | Un solo renderer `band(lo[], hi[], fill, stroke)` in `Chart2D` (~25 LOC JS, W4 · Tier 0) — identico per QTG, `QualityMask`, bande `±%` e error-bar! |
| 3 | Evidenziazione in rosso dei campioni fuori banda + verdetto PASS/FAIL *(DOC-05, DOC-34)* | La **Formattazione Condizionale** (`StyleEvaluator` + `v9/defaults/style_presets.json`) **C'È GIÀ** in `v9`! Basta darle in pasto la formula `in_band(y, lo, hi)`. | **✅ C'È** | Nessun codice grafico nuovo: configurare 1 regola di formattazione condizionale (`in_band == false → red`) + KPI da `BlockEngine`. |

### Grafico 3 · Inviluppi 2D (H–V, V–n, Conversion Corridor, Potato Plot M–T, ADS-33E) = Poligono + Formula + Template Tooltip (DOC-03, DOC-11, DOC-24, DOC-34)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Scatter 2D dei punti volati/simulati con formattazione statica o condizionale *(DOC-03, DOC-24, DOC-34)* | Già presente in `v9` (`UnifiedPlotRenderer` 2D + `StyleEvaluator`). | **✅ C'È** | Nessuna modifica necessaria. |
| 2 | Poligoni normativi sul piano XY (`H–V`, `V–n`, `ADS-33E`, `M–T`, `Conversion Corridor`) con proprietà grafiche (colore interno `fill`, bordo `stroke`) e formula associabile `in_polygon` / `signed_distance` *(DOC-03, DOC-11, DOC-24, DOC-34, DOC-38)* | Il poligono non ha ancora un'entità grafica con `fill_color`/`stroke` in `Chart2D` (mentre dentro/fuori è una formula pura, non una proprietà del poligono!). | **❌ MANCA** | Aggiungere primitiva grafica `polygon(pts, fill_color, stroke)` in `Chart2D` (~25 LOC JS) + opzione GUI per salvare il poligono insieme alla sua formula `in_polygon`/`signed_distance` (W4 · Tier 0). |
| 3 | Tooltip dinamico sul punto con ID, Confidence Level (`CL`) e distanza dal bordo del poligono *(DOC-34, DOC-38)* | Il meccanismo di testo dinamico con variabili/formule esiste già per titoli e query in `v9`, ma il tooltip oggi ha testo fisso `(x, y)`. | **⚠️ PARZIALE** | Riusare lo stesso motore `eval_text_template()` dei titoli/query anche per la stringa del tooltip (es. `"{tp_id} · CL={cl} · Δ={signed_distance:.1f}"`, ~15 LOC, W4 · Tier 0). |

### Grafico 4 · Calibrazione Airdata, Polari Prestazioni & Parity Plot UQ (DOC-29, DOC-30, DOC-32, DOC-33)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Barre d'errore (`±2σ`) sui punti sperimentali + bisettrice 45° (`y = x`) con bande `±%` *(DOC-29, DOC-30, DOC-33)* | La bisettrice 45° e le bande `±%` sono solo polilinee/`band` già coperte sopra; manca lo stile di disegno `whisker` su un parametro derivato `{lo, hi}`. | **⚠️ PARZIALE** | Aggiungere variante di rendering `whisker` sullo stesso parametro derivato `{lo, hi}` di `band` (~15 LOC JS, W4 · Tier 0). |
| 2 | Istogramma dei residui (`misurato − predetto`) con box Bias / RMSE / R² *(DOC-29, DOC-33)* | Manca il tipo di serie `bar` in `Chart2D` (mentre il box Bias/RMSE/R² è un normale template testo su formule di `BlockEngine`!). | **❌ MANCA** | Aggiungere `series.type = 'bar'` in `Chart2D` (~20 LOC JS, W4 · Tier 0). |

### Grafico 5 · Frequenza, Aeroelasticità, HQR & Polare SHOL (DOC-04, DOC-07, DOC-13, DOC-17, DOC-23)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Asse X logaritmico per Bode + Coerenza γ² (3 layer/tracce impilate con soglia γ² = 0.70) *(DOC-07, DOC-18, DOC-24)* | Manca solo `scale: 'log'` sugli assi di `Chart2D` (lo stack multi-layer e la linea soglia sono già coperti dal Grafico 1!). | **❌ MANCA** | Aggiungere `scale: 'log'` su asse X/Y di `Chart2D` (~25 LOC JS, W4 · Tier 0). |
| 2 | Flutter `V–g / V–f` (2 tracce impilate + linea `g=0` + retta estrapolazione) e Campbell Diagram (raggi 1P/2P/4P) *(DOC-13, DOC-37)* | Nessuna primitiva nuova necessaria: è una combinazione pura di Layer/Stack + polilinee (`g=0`, raggi 1P/2P/4P) + formattazione condizionale. | **✅ C'È** | Nessun codice grafico nuovo: solo preset JSON in `(R)` + calcolo/import curve in `(D)`. |
| 3 | Cooper–Harper (HQR) / Bedford Rating Chart (asse X categoriale per MTE + whisker min/med/max + bande Level 1/2/3) *(DOC-17, DOC-23)* | Bande Level 1/2/3 e whisker `{min, med, max}` sono già coperti da `polygon/band/whisker`; manca solo `scale: 'category'` sull'asse X. | **❌ MANCA** | Aggiungere `scale: 'category'` sull'asse di `Chart2D` (~20 LOC JS, W4 · Tier 0). |
| 4 | Polare vento relativo SHOL (`r, θ`) e Contorni 2D (WAT / Spectrogram / Acustica) *(DOC-04, DOC-26, DOC-35)* | WAT 2D/3D Contour c'è già in `v8`/`v9`; mancano proiezione `Polar2D` (che riusa poligoni e formattazione condizionale!) e modalità heatmap/Carpet su `Field2D`. | **⚠️ PARZIALE** | Aggiungere `Polar2D` (~120 LOC) e heatmap/Carpet su `Field2D` (~120 LOC) in W4 · Tier 1 on-demand. |

### Report Documentali (6/7 Archetipi: Pre-Flight, Quick-Look, PFTR, QTG, Cert MoC, NCR)
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Raccolta di grafici e tabelle congelabili (`ViewBook`) con tabella MoC e stato `STALE` *(DOC-01, DOC-05)* | Già presente in `v9/d5_views/model.py` (`ViewBook`, `FrozenSnapshot`, MoC base). | **✅ C'È** | Nessuna modifica di base. |
| 2 | Impaginazione guidata da `ViewTemplate` JSON (testata con `ConfigDiff` + KPI + grafici + note PFTR/NCR) stampabile in PDF *(DOC-19, DOC-32, DOC-34, DOC-36, DOC-38)* | In `v9` il `ViewBook` è solo a schermo senza template di report né `@media print` né `ConfigDiff`. | **❌ MANCA** | Estendere `VisualBook` in `v10/visual/` con `ViewTemplate` da `(R)` + blocco `ConfigDiff` + CSS `@media print` (~130 LOC, W4 · Tier 0). |

---
## `W5` · `(A)` Adapt — Traduzione pura (V) + (R) → (P') — ✅ 1 · ⚠️ 1 · ❌ 1

### Decisioni, Gate, Replan rev B, NCR & Model-Update
| # | 1. Trovato nei documenti DB | 2. Trovato oggi in DAGO | 3. Stato | 4. Modifica esatta al codice (scopo) |
|---|---|---|---|---|
| 1 | Disaccoppiamento puro: le decisioni di pianificazione leggono solo i riassunti congelati in `(V)` e le regole in `(R)`, mai i dati grezzi in `(D)` *(DOC-01, DOC-05)* | In `v9/b51_adapt/engine.py` importava direttamente `D3` e `B13b`; in `v10/adapt/__init__.py` è già puro e verificato via AST (0 violazioni). | **✅ C'È** | Nessuna modifica architetturale: mantenere il vincolo AST in `tests/test_v10_arch_and_cycle.py`. |
| 2 | Valutazione Build-Up Gate (sblocco step successivo solo se margine flutter / H–V back-to-back OK) e generazione `TestPlan rev B` per punti `MISS/OFF` *(DOC-13, DOC-34)* | Presente in `v9/b51_adapt/engine.py` e prototipato in `v10/adapt/__init__.py`. | **⚠️ PARZIALE** | Unificare sotto una sola firma `AdaptRule(summary_in_V, rule_in_R) -> PlanPatch` (~60 LOC, W5 · Tier 0). |
| 3 | Ripianificazione automatica di punti con Confidence Level basso (`CL ≤ 2`, es. Flight 5 con gust in DOC-33) e apertura Discrepancy/NCR + Model-Update Proposal *(DOC-08, DOC-24, DOC-32, DOC-33, DOC-38)* | Assente: in `v9` il replan guarda solo `MISS/OFF`, non `CL ≤ 2`, e non genera `IssueRecord`/NCR né patch parametri modello strutturate. | **❌ MANCA** | Aggiungere regole `low_cl_retest`, `open_ncr` e `model_update_patch` dentro `AdaptEngine` + applicazione 1-click su `WorkspaceBus` (~120 LOC, W5 · Tier 0). |

