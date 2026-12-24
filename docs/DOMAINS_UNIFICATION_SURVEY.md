# Survey di Unificazione su Tutti gli 8 Domini DAGO v10 & Ordine di Lavoro (Wave 1 → 5)

> **Principio chiave**: Prima si congelano contratti e dati di riferimento (K, R), poi le strutture dati e il piano (D, P), poi i connettori che producono dati (C), poi i motori di visualizzazione e report (M, V), infine la chiusura d'anello (A). Applicando lo stesso principio di unificazione visto sui grafici a tutti gli 8 domini, lo sforzo del nucleo v10 scende da ~5,550 LOC (stima ingenua per-feature) a ~1,850 LOC (Tier 0 unificato).

**Impatto dell'unificazione**: da `~5,720 LOC` (stima per-feature) a **`~1,850 LOC` (Tier 0 nucleo unificato, -68%)** + `~1,100 LOC` (Tier 1 on-demand).

## 1. Ordine di Sviluppo a Onde (Dipendenze tra Domini)

| Wave | Domini | Perché in questo ordine | Exit Gate | Sforzo Naive → Tier 0 |
|---|---|---|---|---|
| **W1** | `K + R` | Senza (R) congelato, (P) non può referenziare limiti/configurazioni, (D) non ha schemi canonici/unità e [M]/(V) non hanno poligoni né ViewTemplate da disegnare. | Schemi JSON validati in (R) + ConfigAsset versionato + OverlaySpec/ToleranceSpec/ViewTemplate + WorkspaceBus in (K). | `~540` → **`~360 LOC`** |
| **W2** | `D + P` | Dipende solo da (K) e (R). Blocca [C] (che deve sapere cosa scrivere in D leggendo P) e [M] (che deve leggere D). | Modello (D) con source_tier + UserRecord (log/rosetta/waiver/★/HQR/working_limit/issue) + modello (P) con config_ref, excitation_spec, degradation_ref e profili cert/lean. | `~2480` → **`~490 LOC`** |
| **W3** | `C` | Richiede gli schemi stabili di (P) e (D). Permette di popolare (D) con dati veri prima di toccare i grafici. | Pipeline P → [C] → D funzionante su almeno 1 sim, 1 ingest FTI/UAV con auto-slicer e 1 inserimento UserRecord (HQR/Waiver/Link). | `~1480` → **`~340 LOC`** |
| **W4** | `M + V` | Legge esclusivamente (D) e (R) in sola lettura. Fatto DOPO W1-W3 evita riscritture continue dei renderer al cambiare dei dati. | 20/24 grafici + 6/7 report generati senza codice ad-hoc, con FreezeSnapshot e STALE detection. | `~970` → **`~480 LOC`** |
| **W5** | `A` | Può leggere solo i riassunti concreti prodotti in (V) e le regole di (R). Chiude il ciclo P → C → D → M → V → A → P'. | Ciclo chiuso end-to-end verificato via AST (0 import A→D/C) con generazione automatica di TestPlan rev B. | `~250` → **`~180 LOC`** |

## 2. Analisi di Unificazione per Singolo Dominio

### `K` — Kernel (Elementi implementativi comuni) (W1)
- **Dipende da**: *nessuna* · **Abilita**: `R`, `P`, `C`, `D`, `M`, `V`, `A` · **ADP coperti**: `ADP-19`
- **Sforzo rivisto**: `~390 LOC` (naive) → **`~220 LOC` (Tier 0)** + `~80 LOC` (Tier 1)
- **False differenze collassate**:
  - Sincronizzazione scenari, aggiornamento tab, invalidazione STALE e bus playhead cursor_t sembrano 4 meccanismi separati → sono UN SOLO piccolo Event/State Bus reattivo (~100 LOC) con topic tipizzati.
  - Alberi in Plan, Exec, Rosetta, ViewBook sembrano 4 widget diversi → sono già UN SOLO componente <TreeStrip> configurabile da colonne JSON.
- **Meccanismi unificati da costruire**:
  - WorkspaceBus reattivo (scenario_id, active_rev, cursor_t, dirty/stale signals) — ~120 LOC
  - UnitConverter + FormulaEvaluator + Diff/Hash deterministico (già presenti al ~85% in v9/v10) — ~60 LOC rifinitura
  - Registry pluggabile per Adapter [C], Transform [M] e Preset (R) — ~40 LOC
- **Tier 0 (subito)**: WorkspaceBus unificato + Registry leggero + rifinitura hashing/diff.
- **Tier 1 (on-demand)**: Estensione caching indici temporali per dataset >100k campioni.
- **Tier 2 (rimandato)**: Worker/streaming IPC per telemetria real-time (rimandato con RPT-02).

### `R` — Reference (Elementi informativi comuni) (W1)
- **Dipende da**: `K` · **Abilita**: `P`, `C`, `D`, `M`, `V`, `A` · **ADP coperti**: `ADP-18`
- **Sforzo rivisto**: `~150 LOC` (naive) → **`~140 LOC` (Tier 0)** + `~60 LOC` (Tier 1)
- **False differenze collassate**:
  - Norme CS-23/25/27/29/SC-VTOL/ADS-33/CS-FSTD, limiti H-V/V-n/M-T/Conversion Corridor, profili ship-deck/airwake, Δ-model ghiaccio/guasti, ConfigAsset, StylePreset e ViewTemplate sembrano 10 sottosistemi → sono TUTTI documenti JSON versionati in un UNICO ReferenceStore immutabile con flag read_only e schema_kind!
  - I 6 file JSON di defaults/ di v9 e i preset di 16 grafici + 6 report vivono tutti qui: zero codice per aggiungere una nuova normativa o un nuovo inviluppo!
- **Meccanismi unificati da costruire**:
  - ReferenceStore unificato in (R) con tipi dichiarativi: ConfigAsset (versionato + diff), LimitEnvelopeSpec (poligoni/curve), ToleranceSpec (QTG ±%/±abs), NormativeRuleSet, OverlayPreset, ViewTemplate — ~140 LOC
- **Tier 0 (subito)**: Unificare defaults/, ConfigAsset, LimitEnvelopeSpec, ToleranceSpec, OverlayPreset e ViewTemplate in ReferenceStore con diff tra revisioni.
- **Tier 1 (on-demand)**: Cataloghi extra (SHOL ship-deck profiles, Δ-model degradazioni, preset acustica).
- **Tier 2 (rimandato)**: Database normativi esterni live / import automatico DOORS.

### `D` — Data (Dati Sim · Reali · Utente) (W2)
- **Dipende da**: `K`, `R` · **Abilita**: `C`, `M`, `V` · **ADP coperti**: `ADP-10, ADP-11, ADP-12, ADP-13`
- **Sforzo rivisto**: `~1300 LOC` (naive) → **`~290 LOC` (Tier 0)** + `~220 LOC` (Tier 1)
- **False differenze collassate**:
  - Rosetta Link P↔D, Waiver, Battesimo ★, Pilot Rating (HQR/Bedford/PIO/SSR), Working Limit promosso, Log eventi e Issue/NCR sembrano 7 tabelle/ponti separati (come B13b in v9) → sono TUTTI UN SOLO tipo `UserRecord(kind, target_ref, author, timestamp, config_rev, payload)` in (D) con `source_tier='user_authored'`!
  - Dati analitici, sim low/high fidelity, HIL/Iron-Bird, subscale e full-scale flight non richiedono classi diverse → sono UN SOLO `DataRecord` con attributo ordinato `source_tier` + `config_ref`.
  - Canali elettrici/H2 (SoC, C-rate, cell_temp) e UQ metrics NON richiedono codice nuovo in (D): sono solo nomi canonici nel dizionario unità di (R) e campi opzionali nei metadati di `DataRecord`.
- **Meccanismi unificati da costruire**:
  - DataRecord unificato con `source_tier` ordinato + `config_ref` + `channels` (1D time/freq, 2D grid, scalari) + `quality_mask` — ~110 LOC
  - UserRecord unificato (`kind`: rosetta_link | waiver | baptism_star | pilot_rating | working_limit | event_log | issue_ncr) — ~100 LOC (scioglie B13b!)
  - DerivedDataset generico (time_stats | frf_bode | modal_damping | parity_uq) con cache per hash input — ~80 LOC
- **Tier 0 (subito)**: DataRecord con source_tier + UserRecord unificato (che assorbe B13b e rating pilota) + DerivedDataset base (QTG/Bode/Parity).
- **Tier 1 (on-demand)**: CompositeRecordBundle multi-sorgente asincrono su GPS time (onboard FTI + array acustico/video) + STFT Spectrogram.
- **Tier 2 (rimandato)**: Storage colonnare ad alta frequenza (>1 kHz streaming) o solver modali aeroelastici integrati.

### `P` — Plan (Lista cose da fare) (W2)
- **Dipende da**: `K`, `R` · **Abilita**: `C`, `A` · **ADP coperti**: `ADP-01, ADP-02, ADP-03, ADP-04, ADP-05`
- **Sforzo rivisto**: `~1180 LOC` (naive) → **`~200 LOC` (Tier 0)** + `~140 LOC` (Tier 1)
- **False differenze collassate**:
  - Ship-Deck/Airwake (ADP-02), Eccitazione SysID sweep/multisine (ADP-03), Degradazione ghiaccio/guasti (ADP-04) e Conversion Corridor/Tilt angle (ADP-05) sembravano 4 estensioni hard-coded e persino 1 cambio architetturale → in realtà un `TestPoint` è già un nodo con `axes: dict[str, PropSlot]` ereditabile! Aggiungere `flight_mode_deg`, `sea_state`, `excitation_ref`, `degradation_ref` come assi/slot tipizzati referenziati in (R) riduce 4 feature a UN SOLO meccanismo generico di `ConditionAxis + RefOverlay`!
  - Profili Phase-1/UAV leggeri vs CS-25/29 formali (ADP-01) non sono due modelli diversi di Plan: è un singolo campo `validation_profile: 'strict' | 'lean'` su `TestPlan` che rende opzionali i link normativi.
- **Meccanismi unificati da costruire**:
  - Generalizzazione `TestPoint.axes` (qualsiasi asse fisico/modale definito in (R), incl. nacelle_tilt_deg, cg, wind_az) + `overlays_ref[]` (degradazioni, eccitazioni, ship-deck) — ~120 LOC
  - Validation profile (`strict | lean`) + `config_ref` + `acceptance_criteria_ref` (verso limiti/tolleranze in (R)) + `BuildUpGate` — ~80 LOC
- **Tier 0 (subito)**: TestPoint con assi generici da (R), overlays_ref (eccitazioni/degradazioni), config_ref, acceptance_criteria_ref e profilo strict/lean.
- **Tier 1 (on-demand)**: Generatore parametrico di griglie multi-mode (Conversion Corridor) e profili ship-deck/airwake.
- **Tier 2 (rimandato)**: Ottimizzatore automatico di sequenza punti di volo (scheduling meteo/carburante).

### `C` — Create (Traduzione P → D) (W3)
- **Dipende da**: `K`, `R`, `P`, `D` · **Abilita**: `D` · **ADP coperti**: `ADP-06, ADP-07, ADP-08, ADP-09`
- **Sforzo rivisto**: `~1480 LOC` (naive) → **`~340 LOC` (Tier 0)** + `~240 LOC` (Tier 1)
- **False differenze collassate**:
  - Simulatore interno, co-simulazione esterna (Flightlab/Simulink/Gazebo), import FTI CSV, import PX4 ULog/ArduPilot/EFIS e inserimento manuale pilota sembrano 5 pipeline diverse → condividono TUTTE lo stesso contratto `CreateAdapter.produce(plan_ctx, source) -> list[DataRecord | UserRecord]` + una pipeline post-ingest unica (`TimeAlign → UnitNorm → QualityMask → AutoSlice`)!
  - I vari formati di log (CSV FTI, Garmin EFIS, PX4 CSV export) differiscono quasi solo per il mapping colonne/unità → gestibili da un solo `TabularImportAdapter` con `ColumnMapPreset` in (R)!
- **Meccanismi unificati da costruire**:
  - Interfaccia unica `CreateAdapter` + `TabularImportAdapter` guidato da `ColumnMapPreset` in (R) (copre FTI, EFIS, PX4 CSV, output sim esterne) — ~140 LOC
  - Post-ingest pipeline unica: `QualityMask` + `auto_slice_segments()` (steady/straight-leg/maneuver trigger) — ~110 LOC
  - Form/API unificato per creare `UserRecord` (Rosetta Link, Waiver, ★, HQR/Bedford/PIO, Log) — ~90 LOC
- **Tier 0 (subito)**: CreateAdapter unico + TabularImportAdapter con preset (R) + QualityMask/Auto-Slicer + creazione UserRecord.
- **Tier 1 (on-demand)**: Parser binario nativo PX4 ULog + Bridge Co-Sim esterna (file/CLI batch per Simulink/Flightlab/Gazebo).
- **Tier 2 (rimandato)**: ADP-09 LiveStreamAdapter real-time (10–50 Hz HIL/SaIL/Control Room) — rimandato a fase dedicata.

### `M` — Manifest (Traduzione read-only D + R → V) (W4)
- **Dipende da**: `K`, `R`, `D` · **Abilita**: `V` · **ADP coperti**: `ADP-14, ADP-15`
- **Sforzo rivisto**: `~780 LOC` (naive) → **`~330 LOC` (Tier 0)** + `~260 LOC` (Tier 1)
- **False differenze collassate**:
  - 16 dei 24 grafici aerospaziali (Stripchart, QTG POM, H-V, Polari, Conversion Corridor, Battery, ADS-33E, HQR, Control Authority, Pole-Zero, Bode, Campbell, Flutter V-g/V-f, V-n, Potato Plot M-T, Parity/Residual) sono UN SOLO motore `Chart2D` con 4 piccole generalizzazioni + preset JSON in (R)!
  - WAT 2D, Carpet Plot, Spectrogram/Waterfall e Acoustic Footprint sono UN SOLO `Field2D`.
- **Meccanismi unificati da costruire**:
  - Chart2D generalizzato (multi-track X condiviso, scale lin/log/cat, serie line/scatter/band/bar/whisker, overlays[] da R) — ~210 LOC delta su v9
  - 3 trasformazioni numeriche pure (QTG Tolerance Check, FFT/Bode+Coherence 1-in, Parity/RMSE Stats) — ~80 LOC Py
  - PivotTable color-coding heatmap — ~40 LOC delta su v9
- **Tier 0 (subito)**: Chart2D generalizzato + 3 trasformazioni pure + Pivot heatmap (sblocca 20/24 grafici).
- **Tier 1 (on-demand)**: Field2D heatmap/Carpet (~120 LOC) + Polar2D SHOL (~120 LOC) + glue cursor_t con Scene3D v8 (~30 LOC).
- **Tier 2 (rimandato)**: Solver CIFER multi-input e identificazione modale aeroelastica automatica (importare curve da tool esterni in D).

### `V` — Visual (Grafici · Tabelle · Riassunti concreti) (W4)
- **Dipende da**: `K`, `R`, `M` · **Abilita**: `A` · **ADP coperti**: `ADP-16`
- **Sforzo rivisto**: `~190 LOC` (naive) → **`~150 LOC` (Tier 0)** + `~40 LOC` (Tier 1)
- **False differenze collassate**:
  - 6 dei 7 archetipi di report (Pre-Flight Pack, Post-Flight Quick-Look, PFTR, QTG/MQTG, Cert Dossier/MoC, NCR & Model-Update Note) sono UN SOLO `VisualBook` composto da blocchi standard guidato da `ViewTemplate` JSON in (R) + `@media print` CSS!
- **Meccanismi unificati da costruire**:
  - VisualBook / ReportComposer guidato da `ViewTemplate` in (R) + `@media print` PDF + diff configurazione automatico — ~110 LOC delta su ViewBook v9
  - Artefatti concreti tipizzati letti da [A]: `PlanVsExecSummary`, `ComplianceSummary` (con CredibilityScorecard), `FrozenSnapshot` — ~40 LOC
- **Tier 0 (subito)**: VisualBook unificato + @media print + artefatti tabellari concreti congelabili (6/7 report pronti).
- **Tier 1 (on-demand)**: Export pacchetto HTML standalone firmato con allegati embeddati.
- **Tier 2 (rimandato)**: RPT-02 Control Room live dashboard (legata ad ADP-09).

### `A` — Adapt (Traduzione pura V + R → P') (W5)
- **Dipende da**: `K`, `R`, `V`, `P` · **Abilita**: `P` · **ADP coperti**: `ADP-17`
- **Sforzo rivisto**: `~250 LOC` (naive) → **`~180 LOC` (Tier 0)** + `~60 LOC` (Tier 1)
- **False differenze collassate**:
  - Sblocco Build-Up Gate (flutter/envelope), generazione Replan rev B per punti MISS/OFF, apertura Issue/NCR e proposta Model-Update/Re-Sim sono TUTTE istanze di UN SOLO pattern: `AdaptRule(summary_in_V, rule_in_R) -> PlanPatch(P -> P')` senza mai importare (D) o [C]!
- **Meccanismi unificati da costruire**:
  - AdaptEngine puro (legge solo V + R, ZERO import di D/C): valuta Gate, emette `PlanPatch` (replan rev B, envelope step, re-sim card, model_update_proposal) — ~180 LOC
- **Tier 0 (subito)**: AdaptEngine puro V+R → P' (Gate, Replan rev B, Envelope Step, Model-Update Proposal).
- **Tier 1 (on-demand)**: Regole parametriche personalizzabili in (R) per auto-proposta di punti infittiti intorno a residui alti.
- **Tier 2 (rimandato)**: Ottimizzazione bayesiana / active learning automatico del simulatore.

