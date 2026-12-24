# 3 Scenari Strategici per DAGO v10

> Sulla nuova architettura pulita v10 (P →[C]→ D →[M]→ V →[A]→ P' sopra K e R), ogni scenario raggruppa un assieme mirato di modifiche: mostra con chiarezza quali casi reali del database sblocca e quali rimanda consapevolmente.

## Confronto Rapido

| Scenario | Classe Target | Piccolo | Medio | Grande | Architetturale | Doc Sbloccati | Doc Rimandati |
|---|---|---|---|---|---|---|---|
| **V10-A** | `ala rotante` | 2 | 6 | 2 | 2 | **8** | 8 |
| **V10-B** | `ala fissa` | 4 | 5 | 2 | 2 | **12** | 8 |
| **V10-C** | `ala fissa + ala rotante` | 3 | 4 | 3 | 4 | **6** | 8 |

## Nucleo Comune Trasversale (presente in tutti e 3 gli scenari)

- **`ADP-03`** (`P` · `piccolo`): **Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint** — Riferimento `excitation_ref` in `TestPoint.overlays_ref` verso profili `doublet | freq_sweep | multisine` in `(R)`.
- **`ADP-10`** (`D` · `architetturale`): **Unificazione Dati Utente in (D): UserRecord unico (Rosetta, Waiver, ★, HQR/Bedford, Limiti, NCR)** — Sciogliere `B13b`: UN SOLO tipo `UserRecord(kind, target_ref, author, config_rev, payload)` in `(D)` con `source_tier='user_authored'`.
- **`ADP-12`** (`D` · `piccolo`): **DerivedDataset generico Spettrale / Modale / UQ (FFT-Bode 1-in + import curve esterne)** — `DerivedDataset` generico (`frf_bode | modal_damping | parity_uq`): FFT/Bode 1-in + Parity interni (~80 LOC); curve CIFER multi-in / ARMA flutter importabili da tool esterni come canali standard.
- **`ADP-14`** (`M` · `architetturale`): **[M] puro traduttore read-only D + R → V (zero scritture inverse su D)** — Rendere `[M]` puramente read-only su `(D)` e `(R)`, producendo artefatti concreti in `(V)` (incluso `PlanVsExecSummary`).
- **`ADP-16`** (`V` · `piccolo`): **VisualBook Unificato + ViewTemplate JSON + @media print (6/7 report) & Riassunti Concreti** — Estendere `VisualBook` con `ViewTemplate` JSON in `(R)` + `@media print` (copre Pre-Flight, Quick-Look, PFTR, QTG, Cert MoC, NCR) + `PlanVsExecSummary` / `ComplianceSummary`.
- **`ADP-17`** (`A` · `piccolo`): **AdaptEngine puro V + R → P' (disaccoppiato da D/C): AdaptRule unica per Gate, Replan, NCR & Model-Update** — Un solo motore `AdaptEngine` che legge solo `(V)` e `(R)` e produce `PlanPatch` (`TestPlan rev B`, Gate unlock, Card Re-Sim, `ModelUpdateProposal`).
- **`ADP-18`** (`R` · `piccolo`): **ReferenceStore Unificato in (R): ConfigAsset, Norme, Limiti/Poligoni, Tolleranze QTG, Preset & ViewTemplate** — Un solo `ReferenceStore` JSON versionato con `read_only`, diff configurazione e schemi dichiarativi per limiti/overlay/report.
- **`ADP-19`** (`K` · `medio`): **WorkspaceBus Reattivo Unico in (K) (scenario, rev, STALE, cursor_t) + Registry** — Un solo `WorkspaceBus` reattivo (~120 LOC) + `Registry` pluggabile (~40 LOC) + rifinitura `UnitConverter/Hash` (~60 LOC).

---
## Scenario v10-A · Rotorcraft Certification-by-Simulation, SHOL & FSTD Level D
*Consolida il nuovo anello puro v10 (ADP-10/14/17/18/19) e aggiunge le capacità chiave per certificazione CS-27/29, FSTD(H) QTG, SHOL e fault-extrapolation.*

### Pacchetto di Modifiche Incluse
- **`ADP-02`** (`P` · `piccolo`): Condizioni di prova Ship-Deck mobile & CFD Airwake (SHOL)
- **`ADP-03`** (`P` · `piccolo`): Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint
- **`ADP-04`** (`P` · `piccolo`): Overlay Δ-Model per degradazioni (Ghiaccio asimmetrico, Ice-Shedding, Danni/Hardover)
- **`ADP-10`** (`D` · `architetturale`): Unificazione Dati Utente in (D): UserRecord unico (Rosetta, Waiver, ★, HQR/Bedford, Limiti, NCR)
- **`ADP-12`** (`D` · `piccolo`): DerivedDataset generico Spettrale / Modale / UQ (FFT-Bode 1-in + import curve esterne)
- **`ADP-13`** (`D` · `piccolo`): Canali canonici Elettrico/Idrogeno (SoC, C-Rate, Temp) & Metadati UQ Scorecard
- **`ADP-14`** (`M` · `architetturale`): [M] puro traduttore read-only D + R → V (zero scritture inverse su D)
- **`ADP-15`** (`M` · `piccolo`): Chart2D Generalizzato + OverlayLayer da (R) (copre 16/24 grafici; Polar2D/Field2D in Tier 1)
- **`ADP-16`** (`V` · `piccolo`): VisualBook Unificato + ViewTemplate JSON + @media print (6/7 report) & Riassunti Concreti
- **`ADP-17`** (`A` · `piccolo`): AdaptEngine puro V + R → P' (disaccoppiato da D/C): AdaptRule unica per Gate, Replan, NCR & Model-Update
- **`ADP-18`** (`R` · `piccolo`): ReferenceStore Unificato in (R): ConfigAsset, Norme, Limiti/Poligoni, Tolleranze QTG, Preset & ViewTemplate
- **`ADP-19`** (`K` · `medio`): WorkspaceBus Reattivo Unico in (K) (scenario, rev, STALE, cursor_t) + Registry

### Cosa Sblocca (Capacità & Documenti DB)
- ✅ Anello puro v10: dati utente (Rosetta, Waiver, ★, HQR/SSR) in (D), riassunti concreti in (V), (A) puro V→P', elementi comuni in (R).
- ✅ Certification by Simulation (RoCS) con UQ Scorecard, FSTD(H) Level D QTG Proof-of-Match e analisi Bode/coerenza (stile CIFER).
- ✅ Campagne nave-elicottero SHOL (moving-deck + airwake CFD + polari vento SHOL) ed estrapolazione guasti non volabili (AW169 LTE, hardover).
- **Documenti coperti**: `DOC-01` (Rotorcraft Certification by Simulation and…), `DOC-02` (Case Studies to Illustrate the Rotorcraft …), `DOC-03` (AW169 Loss of Tail Rotor Effectiveness Sim…), `DOC-04` (AW139 Ship Interface: Experimental Trials …), `DOC-05` (Validation of Mathematical Models for Heli…), `DOC-06` (Development, Simulation, and Flight Testin…), `DOC-07` (Aircraft and Rotorcraft System Identificat…), `DOC-09` (NASA/FAA Helicopter Simulator Workshop Par…)

### Cosa Rimanda Consapevolmente
- ⏸ Rimanda lo streaming real-time HIL/SaIL (ADP-09) e l'asse Multi-Mode / Conversion Corridor per tiltrotor/eVTOL (ADP-05).
- ⏸ Rimanda gli adapter UAV PX4/ArduPilot (ADP-06) e la co-simulazione esterna pesante (ADP-08).

---
## Scenario v10-B · Fixed-Wing Envelope Expansion, Aeroelastic Flutter, Icing & Small UAV/Phase-1
*Applica l'anello puro v10 sull'intero spettro ala fissa: dal micro-UAV PX4 e Phase-1 amatoriale fino al business jet ghiacciato e all'airliner/X-plane aeroelastico.*

### Pacchetto di Modifiche Incluse
- **`ADP-01`** (`P` · `piccolo`): Profili TestCard leggeri Phase-1 / UAV (EFIS, PX4, kneeboard)
- **`ADP-03`** (`P` · `piccolo`): Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint
- **`ADP-04`** (`P` · `piccolo`): Overlay Δ-Model per degradazioni (Ghiaccio asimmetrico, Ice-Shedding, Danni/Hardover)
- **`ADP-06`** (`C` · `piccolo`): TabularImportAdapter unico per log FTI, UAV (PX4/ArduPilot CSV) ed EFIS GA
- **`ADP-07`** (`C` · `piccolo`): Pipeline post-ingest unica: QualityMask + Auto-Slicer Leg/Manovre
- **`ADP-10`** (`D` · `architetturale`): Unificazione Dati Utente in (D): UserRecord unico (Rosetta, Waiver, ★, HQR/Bedford, Limiti, NCR)
- **`ADP-12`** (`D` · `piccolo`): DerivedDataset generico Spettrale / Modale / UQ (FFT-Bode 1-in + import curve esterne)
- **`ADP-14`** (`M` · `architetturale`): [M] puro traduttore read-only D + R → V (zero scritture inverse su D)
- **`ADP-15`** (`M` · `piccolo`): Chart2D Generalizzato + OverlayLayer da (R) (copre 16/24 grafici; Polar2D/Field2D in Tier 1)
- **`ADP-16`** (`V` · `piccolo`): VisualBook Unificato + ViewTemplate JSON + @media print (6/7 report) & Riassunti Concreti
- **`ADP-17`** (`A` · `piccolo`): AdaptEngine puro V + R → P' (disaccoppiato da D/C): AdaptRule unica per Gate, Replan, NCR & Model-Update
- **`ADP-18`** (`R` · `piccolo`): ReferenceStore Unificato in (R): ConfigAsset, Norme, Limiti/Poligoni, Tolleranze QTG, Preset & ViewTemplate
- **`ADP-19`** (`K` · `medio`): WorkspaceBus Reattivo Unico in (K) (scenario, rev, STALE, cursor_t) + Registry

### Cosa Sblocca (Capacità & Documenti DB)
- ✅ Flutter envelope expansion subcritica (ARMA / Zimmerman Flutter Margin, grafici V-g/V-f e cross-plot carichi M vs T).
- ✅ Modellazione Δ-model per ghiaccio asimmetrico / ice-shedding (DLR–Embraer) e UPRT/post-stall CS-25.
- ✅ Workflow leggero per piccoli team e ricerca: TestCard Phase 1 / UAV, ingest nativo PX4/ArduPilot/EFIS, auto-slicer straight-legs e Preliminary Report in (V).
- **Documenti coperti**: `DOC-10` (The X-59 Journey to Aeroelastic Airworthin…), `DOC-12` (Aerodynamic Modeling, System Identificatio…), `DOC-13` (Assessment of Advanced Flutter Flight-Test…), `DOC-14` (Aircraft Active Flutter Suppression: State…), `DOC-15` (Design and Piloted Simulator Evaluation of…), `DOC-16` (Design and Piloted Simulation of Envelope-…), `DOC-18` (Advances in Aircraft System Identification…), `DOC-19` (Flight Testing of 65 kg T-FLEX Subscale Fl…), `DOC-20` (Flight-Test System Identification Techniqu…), `DOC-21` (Flight Test Instrumentation System for Sma…), `DOC-22` (Flight Test Guidelines for Homebuilt / Exp…), `DOC-23` (Flight Test Techniques for the Assessment …)

### Cosa Rimanda Consapevolmente
- ⏸ Rimanda la sala telemetria live real-time X-29A (ADP-09 — l'analisi flutter resta post-volo a batch).
- ⏸ Rimanda il corridoio di conversione VTOL (ADP-05), i bundle audio/video eterogenei (ADP-11) e la co-sim esterna (ADP-08).

---
## Scenario v10-C · Hybrid eVTOL, Tiltrotor & Compound (Transition Corridor, Redundant Effectors & HIL/SaIL)
*Estende l'anello puro v10 con i 2 moduli architetturali di frontiera (Conversion Corridor + Real-Time HIL/SaIL) per Bell V-280, AW609, Joby S4 e VTOL UAV.*

### Pacchetto di Modifiche Incluse
- **`ADP-03`** (`P` · `piccolo`): Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint
- **`ADP-05`** (`P` · `piccolo`): Asse nativo Multi-Mode & Conversion Corridor (Tiltrotor / Tiltwing / eVTOL)
- **`ADP-06`** (`C` · `piccolo`): TabularImportAdapter unico per log FTI, UAV (PX4/ArduPilot CSV) ed EFIS GA
- **`ADP-08`** (`C` · `medio`): Contratto unico CreateAdapter per Co-Simulazione esterna (Flightlab / Simulink / Gazebo)
- **`ADP-09`** (`C` · `architetturale`): Transport Real-Time HIL / Iron-Bird / SaIL & Telemetria Live Control Room
- **`ADP-10`** (`D` · `architetturale`): Unificazione Dati Utente in (D): UserRecord unico (Rosetta, Waiver, ★, HQR/Bedford, Limiti, NCR)
- **`ADP-11`** (`D` · `medio`): Bundle Multi-Sorgente Asincroni (Onboard FTI + Ground Acoustic Array + Video)
- **`ADP-12`** (`D` · `piccolo`): DerivedDataset generico Spettrale / Modale / UQ (FFT-Bode 1-in + import curve esterne)
- **`ADP-13`** (`D` · `piccolo`): Canali canonici Elettrico/Idrogeno (SoC, C-Rate, Temp) & Metadati UQ Scorecard
- **`ADP-14`** (`M` · `architetturale`): [M] puro traduttore read-only D + R → V (zero scritture inverse su D)
- **`ADP-16`** (`V` · `piccolo`): VisualBook Unificato + ViewTemplate JSON + @media print (6/7 report) & Riassunti Concreti
- **`ADP-17`** (`A` · `piccolo`): AdaptEngine puro V + R → P' (disaccoppiato da D/C): AdaptRule unica per Gate, Replan, NCR & Model-Update
- **`ADP-18`** (`R` · `piccolo`): ReferenceStore Unificato in (R): ConfigAsset, Norme, Limiti/Poligoni, Tolleranze QTG, Preset & ViewTemplate
- **`ADP-19`** (`K` · `medio`): WorkspaceBus Reattivo Unico in (K) (scenario, rev, STALE, cursor_t) + Registry

### Cosa Sblocca (Capacità & Documenti DB)
- ✅ Asse nativo Multi-Mode & Conversion Corridor (hover → tilt/conversion angle → cruise) in (P) e (C).
- ✅ System Identification JIO su effettori ridondanti a valle del mixer (Bell V-280) + Model Update patch in (A).
- ✅ Co-simulazione esterna (Simulink/Gazebo/VisFly) + interfaccia Real-Time HIL/SaIL per verificare transitori FBW (AW609).
- ✅ Canali energetici elettrici/H2 (SoC, C-rate, temp celle) e bundle multi-sorgente onboard + array acustico a terra (Joby S4, NederDrone, ETH tailsitter).
- **Documenti coperti**: `DOC-08` (E2E-Fly: An Integrated Training-to-Deploym…), `DOC-24` (Bell V-280 Valor Hover Flight Dynamics Mod…), `DOC-25` (AW609 Simulation and Integration Laborator…), `DOC-26` (Acoustic Flight Test of the Joby Aviation …), `DOC-27` (Full Envelope System Identification of a V…), `DOC-28` (Design and Testing of a Hydrogen Fuel-Cell…)

### Cosa Rimanda Consapevolmente
- ⏸ Investimento architetturale più alto (include ADP-05 e ADP-09 oltre al refactoring dell'anello puro v10).
- ⏸ Rimanda le specializzazioni tradizionali SHOL nave-elicottero (ADP-02) e flutter V-g/V-f CS-25 (ADP-15).
