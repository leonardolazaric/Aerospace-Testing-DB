# 3 Scenari Strategici per DAGO v10

> Sulla nuova architettura pulita v10 (P →[C]→ D →[M]→ V →[A]→ P' sopra K e R), dopo l'analisi di unificazione quasi tutte le differenze tra scenari collassano in piccoli adattamenti + preset in (R). L'unico vero cambio architetturale extra resta ADP-09 (streaming live real-time, isolato in Tier 2).

## Confronto Rapido

| Scenario | Classe Target | Piccolo | Medio | Grande | Architetturale | Doc Sbloccati | Doc Rimandati |
|---|---|---|---|---|---|---|---|
| **V10-A** | `ala rotante` | 10 | 1 | 0 | 2 | **10** | 8 |
| **V10-B** | `ala fissa` | 11 | 1 | 0 | 2 | **20** | 8 |
| **V10-C** | `ala fissa + ala rotante` | 9 | 3 | 0 | 3 | **6** | 8 |

## Nucleo Comune Trasversale (presente in tutti e 3 gli scenari)

- **`ADP-03`** (`P` · `piccolo`): **Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint** — Riferimento `excitation_ref` in `TestPoint.overlays_ref` verso profili `doublet | freq_sweep | multisine` in `(R)`.
- **`ADP-10`** (`D` · `architetturale`): **Unificazione Dati Utente in (D) nel LogRegistry esistente (Rosetta, Waiver, ★, HQR/Bedford, CL 1–5, Limiti, SQUAWKS multi-layer)** — Sciogliere `B13b`: tutto confluisce in `LogEntry` / `LogRegistry` già presente in `(D)` (nessuna classe `UserRecord` parallela) + campi `status`, `resolution`, `merged_into`, `linked_ids` per SQUAWKS multi-layer con Merge/Split reversibile.
- **`ADP-12`** (`D` · `piccolo`): **DerivedDataset generico Spettrale / Modale / UQ (FFT-Bode 1-in + import curve esterne)** — `DerivedDataset` generico (`frf_bode | modal_damping | parity_uq`): FFT/Bode 1-in + Parity interni (~80 LOC); curve CIFER multi-in / ARMA flutter importabili da tool esterni come canali standard.
- **`ADP-14`** (`M` · `architetturale`): **[M] puro traduttore read-only D + R → V (zero scritture inverse su D)** — Rendere `[M]` puramente read-only su `(D)` e `(R)`, producendo artefatti concreti in `(V)` (incluso `PlanVsExecSummary`).
- **`ADP-16`** (`V` · `piccolo`): **VisualBook Unificato + ViewTemplate JSON + @media print (6/7 report) & Riassunti Concreti** — Estendere `VisualBook` con `ViewTemplate` JSON in `(R)` + `@media print` (copre Pre-Flight, Quick-Look, PFTR, QTG, Cert MoC, NCR) + `PlanVsExecSummary` / `ComplianceSummary`.
- **`ADP-17`** (`A` · `piccolo`): **AdaptEngine puro V + R → P' (disaccoppiato da D/C): AdaptRule unica per Gate, Replan, NCR & Model-Update** — Un solo motore `AdaptEngine` che legge solo `(V)` e `(R)` e produce `PlanPatch` (`TestPlan rev B`, Gate unlock, Card Re-Sim, `ModelUpdateProposal`).
- **`ADP-18`** (`R` · `piccolo`): **ReferenceStore Unificato in (R): ConfigAsset, Definizioni FAR 25/29, Poligoni (NFE/OFE/LFE + Alerting), Preset & ViewTemplate** — Un solo `ReferenceStore` JSON versionato con `read_only`, ConfigAsset gerarchico (albero velivolo + varianti), dizionario FAR 25/29 e tag canonici su poligoni/soglie/report.
- **`ADP-19`** (`K` · `medio`): **WorkspaceBus Reattivo Unico in (K) (scenario, rev, STALE, cursor_t) + Registry** — Un solo `WorkspaceBus` reattivo (~120 LOC) + `Registry` pluggabile (~40 LOC) + rifinitura `UnitConverter/Hash` (~60 LOC).
- **`ADP-20`** (`C` · `piccolo`): **Calibrazione Sensori FTI (Pitot-Static, α/β, Skopinski Strain→Carichi), DCC & Confidence Level (CL 1–5)** — Salvare `SensorCalibrationSpec` (polinomi, ritardi, matrice lineare) in `(R)`, applicarli nella pipeline di `[C]` prima di scrivere `(D)`, e registrare `confidence_level (1..5)` come campo standard di `UserRecord` in `(D)`.

---
## Scenario v10-A · Rotorcraft Certification-by-Simulation, SHOL & FSTD Level D
*Consolida il nuovo anello puro v10 (ADP-10/14/17/18/19) e aggiunge le capacità chiave per certificazione CS-27/29, FSTD(H) QTG, SHOL e fault-extrapolation.*

### Pacchetto di Modifiche Incluse
- **`ADP-02`** (`P` · `piccolo`): Condizioni di prova Ship-Deck mobile & CFD Airwake (SHOL)
- **`ADP-03`** (`P` · `piccolo`): Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint
- **`ADP-04`** (`P` · `piccolo`): Overlay Δ-Model per degradazioni (Ghiaccio asimmetrico, Ice-Shedding, Danni/Hardover)
- **`ADP-10`** (`D` · `architetturale`): Unificazione Dati Utente in (D) nel LogRegistry esistente (Rosetta, Waiver, ★, HQR/Bedford, CL 1–5, Limiti, SQUAWKS multi-layer)
- **`ADP-12`** (`D` · `piccolo`): DerivedDataset generico Spettrale / Modale / UQ (FFT-Bode 1-in + import curve esterne)
- **`ADP-13`** (`D` · `piccolo`): Canali canonici Elettrico/Idrogeno (SoC, C-Rate, Temp) & Metadati UQ Scorecard
- **`ADP-14`** (`M` · `architetturale`): [M] puro traduttore read-only D + R → V (zero scritture inverse su D)
- **`ADP-15`** (`M` · `piccolo`): Chart2D Generalizzato + OverlayLayer da (R) (copre 16/24 grafici; Polar2D/Field2D in Tier 1)
- **`ADP-16`** (`V` · `piccolo`): VisualBook Unificato + ViewTemplate JSON + @media print (6/7 report) & Riassunti Concreti
- **`ADP-17`** (`A` · `piccolo`): AdaptEngine puro V + R → P' (disaccoppiato da D/C): AdaptRule unica per Gate, Replan, NCR & Model-Update
- **`ADP-18`** (`R` · `piccolo`): ReferenceStore Unificato in (R): ConfigAsset, Definizioni FAR 25/29, Poligoni (NFE/OFE/LFE + Alerting), Preset & ViewTemplate
- **`ADP-19`** (`K` · `medio`): WorkspaceBus Reattivo Unico in (K) (scenario, rev, STALE, cursor_t) + Registry
- **`ADP-20`** (`C` · `piccolo`): Calibrazione Sensori FTI (Pitot-Static, α/β, Skopinski Strain→Carichi), DCC & Confidence Level (CL 1–5)

### Cosa Sblocca (Capacità & Documenti DB)
- ✅ Anello puro v10: UserRecord unico (Rosetta, Waiver, ★, HQR/SSR, CL 1-5) in (D), VisualBook stampabile in (V), [A] puro V→P', ReferenceStore in (R).
- ✅ Certification by Simulation (RoCS) con UQ Scorecard, FSTD(H) Level D QTG Proof-of-Match e Bode/coerenza via Chart2D generalizzato.
- ✅ Prove reali elicottero: H-V back-to-back STC (DOC-34), acustica manovre Bell 430 (DOC-35), SHOL nave-elicottero e calibrazione FTI (ADP-20).
- **Documenti coperti**: `DOC-01` (Rotorcraft Certification by Simulation and…), `DOC-02` (Case Studies to Illustrate the Rotorcraft …), `DOC-03` (AW169 Loss of Tail Rotor Effectiveness Sim…), `DOC-04` (AW139 Ship Interface: Experimental Trials …), `DOC-05` (Validation of Mathematical Models for Heli…), `DOC-06` (Development, Simulation, and Flight Testin…), `DOC-07` (Aircraft and Rotorcraft System Identificat…), `DOC-09` (NASA/FAA Helicopter Simulator Workshop Par…), `DOC-34` (Alternative Procedure to Verify the H–V Di…), `DOC-35` (Maneuver Acoustic Flight Test of the Bell …)

### Cosa Rimanda Consapevolmente
- ⏸ Rimanda lo streaming real-time HIL/SaIL (ADP-09 · Tier 2) e la co-simulazione esterna (ADP-08 · Tier 1).
- ⏸ Rimanda il profilo leggero UAV/Phase-1 (ADP-01) e gli adapter tabellari PX4/EFIS (ADP-06, comunque piccoli preset in R).

---
## Scenario v10-B · Fixed-Wing Envelope Expansion, Aeroelastic Flutter, Icing & Small UAV/Phase-1
*Applica l'anello puro v10 sull'intero spettro ala fissa: calibrazione Pitot-Static/DCC, certificazione stallo/decollo CS-23/25, ghiaccio naturale, flutter e UAV.*

### Pacchetto di Modifiche Incluse
- **`ADP-01`** (`P` · `piccolo`): Profili TestCard leggeri Phase-1 / UAV (EFIS, PX4, kneeboard)
- **`ADP-03`** (`P` · `piccolo`): Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint
- **`ADP-04`** (`P` · `piccolo`): Overlay Δ-Model per degradazioni (Ghiaccio asimmetrico, Ice-Shedding, Danni/Hardover)
- **`ADP-06`** (`C` · `piccolo`): TabularImportAdapter unico per log FTI, UAV (PX4/ArduPilot CSV) ed EFIS GA
- **`ADP-07`** (`C` · `piccolo`): Pipeline post-ingest unica: QualityMask + Auto-Slicer Leg/Manovre
- **`ADP-10`** (`D` · `architetturale`): Unificazione Dati Utente in (D) nel LogRegistry esistente (Rosetta, Waiver, ★, HQR/Bedford, CL 1–5, Limiti, SQUAWKS multi-layer)
- **`ADP-12`** (`D` · `piccolo`): DerivedDataset generico Spettrale / Modale / UQ (FFT-Bode 1-in + import curve esterne)
- **`ADP-14`** (`M` · `architetturale`): [M] puro traduttore read-only D + R → V (zero scritture inverse su D)
- **`ADP-15`** (`M` · `piccolo`): Chart2D Generalizzato + OverlayLayer da (R) (copre 16/24 grafici; Polar2D/Field2D in Tier 1)
- **`ADP-16`** (`V` · `piccolo`): VisualBook Unificato + ViewTemplate JSON + @media print (6/7 report) & Riassunti Concreti
- **`ADP-17`** (`A` · `piccolo`): AdaptEngine puro V + R → P' (disaccoppiato da D/C): AdaptRule unica per Gate, Replan, NCR & Model-Update
- **`ADP-18`** (`R` · `piccolo`): ReferenceStore Unificato in (R): ConfigAsset, Definizioni FAR 25/29, Poligoni (NFE/OFE/LFE + Alerting), Preset & ViewTemplate
- **`ADP-19`** (`K` · `medio`): WorkspaceBus Reattivo Unico in (K) (scenario, rev, STALE, cursor_t) + Registry
- **`ADP-20`** (`C` · `piccolo`): Calibrazione Sensori FTI (Pitot-Static, α/β, Skopinski Strain→Carichi), DCC & Confidence Level (CL 1–5)

### Cosa Sblocca (Capacità & Documenti DB)
- ✅ Prove di volo reali complete: calibrazione Pitot-Static/α-β/DCC e matrice Skopinski (ADP-20 · DOC-29/30/31/37), certificazione stallo/salita/decollo CS-23/25 (DOC-32/33/38) e campagne natural icing SLD (DOC-36).
- ✅ Flutter V-g/V-f, V-n e carichi M-T generati gratis dal solo Chart2D + poligoni in (R) (import curve modali da tool esterni in D).
- ✅ Workflow leggero per piccoli team: flag profilo lean/strict, TabularImportAdapter con preset PX4/EFIS, Auto-Slicer straight-legs e VisualBook Quick-Look.
- **Documenti coperti**: `DOC-10` (The X-59 Journey to Aeroelastic Airworthin…), `DOC-12` (Aerodynamic Modeling, System Identificatio…), `DOC-13` (Assessment of Advanced Flutter Flight-Test…), `DOC-14` (Aircraft Active Flutter Suppression: State…), `DOC-15` (Design and Piloted Simulator Evaluation of…), `DOC-16` (Design and Piloted Simulation of Envelope-…), `DOC-18` (Advances in Aircraft System Identification…), `DOC-19` (Flight Testing of 65 kg T-FLEX Subscale Fl…), `DOC-20` (Flight-Test System Identification Techniqu…), `DOC-21` (Flight Test Instrumentation System for Sma…), `DOC-22` (Flight Test Guidelines for Homebuilt / Exp…), `DOC-23` (Flight Test Techniques for the Assessment …), `DOC-29` (Flight Test Results of a GPS-Based Pitot-S…), `DOC-30` (Novel Approach for Angles Calibration of A…), `DOC-31` (Practical Examples for the Flight Data Com…), `DOC-32` (Flight Tests, Performances, and Flight Cer…), `DOC-33` (Flight-Test Validation of a Takeoff Perfor…), `DOC-36` (SENS4ICE EU Project: Icing Detection Techn…), `DOC-37` (Flight Test Instrumentation for Loads and …), `DOC-38` (Flight Testing of Fixed-Wing Aircraft (AIA…)

### Cosa Rimanda Consapevolmente
- ⏸ Rimanda la sala telemetria live real-time X-29A (ADP-09 · Tier 2 — l'analisi flutter resta post-volo a batch).
- ⏸ Rimanda i bundle audio/video eterogenei (ADP-11 · Tier 1) e la co-sim esterna (ADP-08 · Tier 1).

---
## Scenario v10-C · Hybrid eVTOL, Tiltrotor & Compound (Transition Corridor, Co-Sim & Optional HIL/SaIL)
*Dopo l'unificazione, ADP-05 (Conversion Corridor) è solo un piccolo adattamento su TestPoint.axes + preset (R); l'unico vero costo architetturale extra resta ADP-09 (streaming live HIL/SaIL, isolabile in Tier 2).*

### Pacchetto di Modifiche Incluse
- **`ADP-03`** (`P` · `piccolo`): Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint
- **`ADP-05`** (`P` · `piccolo`): Asse nativo Multi-Mode & Conversion Corridor (Tiltrotor / Tiltwing / eVTOL)
- **`ADP-06`** (`C` · `piccolo`): TabularImportAdapter unico per log FTI, UAV (PX4/ArduPilot CSV) ed EFIS GA
- **`ADP-08`** (`C` · `medio`): Contratto unico CreateAdapter per Co-Simulazione esterna (Flightlab / Simulink / Gazebo)
- **`ADP-09`** (`C` · `architetturale`): Transport Real-Time HIL / Iron-Bird / SaIL & Telemetria Live Control Room
- **`ADP-10`** (`D` · `architetturale`): Unificazione Dati Utente in (D) nel LogRegistry esistente (Rosetta, Waiver, ★, HQR/Bedford, CL 1–5, Limiti, SQUAWKS multi-layer)
- **`ADP-11`** (`D` · `piccolo`): Multi-Sorgente Asincroni (FTI + Microfoni + Video) via `ParameterObject.clock_id` zero-copy
- **`ADP-12`** (`D` · `piccolo`): DerivedDataset generico Spettrale / Modale / UQ (FFT-Bode 1-in + import curve esterne)
- **`ADP-13`** (`D` · `piccolo`): Canali canonici Elettrico/Idrogeno (SoC, C-Rate, Temp) & Metadati UQ Scorecard
- **`ADP-14`** (`M` · `architetturale`): [M] puro traduttore read-only D + R → V (zero scritture inverse su D)
- **`ADP-16`** (`V` · `piccolo`): VisualBook Unificato + ViewTemplate JSON + @media print (6/7 report) & Riassunti Concreti
- **`ADP-17`** (`A` · `piccolo`): AdaptEngine puro V + R → P' (disaccoppiato da D/C): AdaptRule unica per Gate, Replan, NCR & Model-Update
- **`ADP-18`** (`R` · `piccolo`): ReferenceStore Unificato in (R): ConfigAsset, Definizioni FAR 25/29, Poligoni (NFE/OFE/LFE + Alerting), Preset & ViewTemplate
- **`ADP-19`** (`K` · `medio`): WorkspaceBus Reattivo Unico in (K) (scenario, rev, STALE, cursor_t) + Registry
- **`ADP-20`** (`C` · `piccolo`): Calibrazione Sensori FTI (Pitot-Static, α/β, Skopinski Strain→Carichi), DCC & Confidence Level (CL 1–5)

### Cosa Sblocca (Capacità & Documenti DB)
- ✅ Asse Multi-Mode & Conversion Corridor (hover → tilt → cruise) ottenuto a basso costo rendendo TestPoint.axes data-driven da (R) (ADP-05 declassato da architetturale → piccolo).
- ✅ System Identification Bode/JIO + Model Update patch in [A] + canali energetici elettrici/H2 (solo dizionario in R).
- ✅ Co-simulazione batch esterna (ADP-08 · Tier 1) e bundle multi-sorgente onboard + array acustico a terra (ADP-11 · Tier 1).
- ✅ Opzionale (Tier 2): transport Real-Time HIL/SaIL live (ADP-09) — unico vero investimento architetturale oltre l'anello puro v10.
- **Documenti coperti**: `DOC-08` (E2E-Fly: An Integrated Training-to-Deploym…), `DOC-24` (Bell V-280 Valor Hover Flight Dynamics Mod…), `DOC-25` (AW609 Simulation and Integration Laborator…), `DOC-26` (Acoustic Flight Test of the Joby Aviation …), `DOC-27` (Full Envelope System Identification of a V…), `DOC-28` (Design and Testing of a Hydrogen Fuel-Cell…)

### Cosa Rimanda Consapevolmente
- ⏸ Unico vero investimento architetturale extra: ADP-09 (streaming real-time 10–50 Hz per banchi HIL/SaIL live), isolabile in Tier 2 lavorando a batch/post-run.
- ⏸ Nota post-unificazione: ADP-05 (Conversion Corridor) NON è più architetturale (collassato in TestPoint.axes generici + poligono limite in R).
