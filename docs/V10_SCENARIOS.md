# 3 Scenari Strategici per DAGO v10

> Sulla nuova architettura pulita v10 (P →[C]→ D →[M]→ V →[A]→ P' sopra K e R), ogni scenario raggruppa un assieme mirato di modifiche: mostra con chiarezza quali casi reali del database sblocca e quali rimanda consapevolmente.

## Confronto Rapido

| Scenario | Classe Target | Piccolo | Medio | Grande | Architetturale | Doc Sbloccati | Doc Rimandati |
|---|---|---|---|---|---|---|---|
| **V10-A** | `ala rotante` | 2 | 6 | 2 | 2 | **8** | 8 |
| **V10-B** | `ala fissa` | 4 | 5 | 2 | 2 | **12** | 8 |
| **V10-C** | `ala fissa + ala rotante` | 3 | 4 | 3 | 4 | **6** | 8 |

## Nucleo Comune Trasversale (presente in tutti e 3 gli scenari)

- **`ADP-03`** (`P` · `medio`): **Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint** — Aggiungere `excitation_spec` (`doublet | freq_sweep | multisine`) direttamente nei `TestPoint` di `(P)`.
- **`ADP-10`** (`D` · `architetturale`): **Unificazione Dati Utente in (D): Corrispondenze P↔D, Waiver, ★, Rating Pilota e Limiti Promossi** — Sciogliere `B13b`: tutti i dati scritti dagli utenti (`UserRecord`: link P↔D, waiver, ★, HQR/Bedford/SSR, working limits, log) diventano record immutabili/versionati in `(D)` con `source_tier = user_authored`.
- **`ADP-12`** (`D` · `grande`): **Motore Derivato Spettrale & SysID (Bode, Coerenza, JIO, ARMA Flutter Margin)** — Aggiungere `DerivedDataset.kind = 'frf_bode' | 'modal_damping'` calcolato tramite `BlockEngine` di `(K)`.
- **`ADP-14`** (`M` · `architetturale`): **(M) puro traduttore read-only D → V (legge preset/template da R, produce V concreti)** — Rendere `(M)` puramente read-only su `(D)` e `(R)`, eliminando la dipendenza inversa `M→D` in scrittura e generando output concreti in `(V)` (inclusa la tabella `Plan↔Exec`).
- **`ADP-16`** (`V` · `piccolo`): **Output Concreti in (V): Tabelle Plan↔Exec, QTG Proof-of-Match, Debriefing & Compliance CbS** — Definire in `(V)` gli artefatti concreti (`PlotArtifact`, `TableArtifact` inclusa `PlanVsExecSummary`, `ComplianceSummary`, `VisualBook` congelabile) come unica interfaccia verso `(A)`.
- **`ADP-17`** (`A` · `medio`): **(A) puro traduttore V → P' (disaccoppiato da D/C) + Model Tuning Patch** — Far leggere a `(A)` **solo `(V)` e `(R)`** per produrre `TestPlan rev B`, sblocco `BuildUpGate`, Card Re-Sim e `ModelUpdateProposal` (gain/delay/Δ-model).
- **`ADP-18`** (`R` · `piccolo`): **Convergenza in (R) di tutti gli elementi informativi comuni (defaults, ConfigAsset, Style/Unit/Template, Normative)** — Riunire in `(R)` tutti gli elementi informativi comuni (con flag `read_only` per norme CS-23/25/27/29/FSTD/SC-VTOL e baseline GVT/FEM).
- **`ADP-19`** (`K` · `grande`): **Single Reactive Workspace Bus in (K) (unificazione live P → C → D → M → V → A → P')** — Consolidare `WorkspaceBus` + `TreeStore` + `<TreeStrip>` in `(K)` così ogni transizione dell'anello aggiorna istantaneamente i nodi a valle.

---
## Scenario v10-A · Rotorcraft Certification-by-Simulation, SHOL & FSTD Level D
*Consolida il nuovo anello puro v10 (ADP-10/14/17/18/19) e aggiunge le capacità chiave per certificazione CS-27/29, FSTD(H) QTG, SHOL e fault-extrapolation.*

### Pacchetto di Modifiche Incluse
- **`ADP-02`** (`P` · `medio`): Estensione condizioni di prova per Ship-Deck mobile & CFD Airwake (SHOL)
- **`ADP-03`** (`P` · `medio`): Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint
- **`ADP-04`** (`P` · `medio`): Overlay Δ-Model per degradazioni (Ghiaccio asimmetrico, Ice-Shedding, Danni/Hardover)
- **`ADP-10`** (`D` · `architetturale`): Unificazione Dati Utente in (D): Corrispondenze P↔D, Waiver, ★, Rating Pilota e Limiti Promossi
- **`ADP-12`** (`D` · `grande`): Motore Derivato Spettrale & SysID (Bode, Coerenza, JIO, ARMA Flutter Margin)
- **`ADP-13`** (`D` · `medio`): Stato Energetico & Termico Elettrico/Idrogeno (SoC, C-Rate, Fuel Cell) + UQ Scorecard
- **`ADP-14`** (`M` · `architetturale`): (M) puro traduttore read-only D → V (legge preset/template da R, produce V concreti)
- **`ADP-15`** (`M` · `medio`): Renderer Specialistici: Bode/Coerenza, Flutter V-g/V-f, Carichi M-T e Polare SHOL
- **`ADP-16`** (`V` · `piccolo`): Output Concreti in (V): Tabelle Plan↔Exec, QTG Proof-of-Match, Debriefing & Compliance CbS
- **`ADP-17`** (`A` · `medio`): (A) puro traduttore V → P' (disaccoppiato da D/C) + Model Tuning Patch
- **`ADP-18`** (`R` · `piccolo`): Convergenza in (R) di tutti gli elementi informativi comuni (defaults, ConfigAsset, Style/Unit/Template, Normative)
- **`ADP-19`** (`K` · `grande`): Single Reactive Workspace Bus in (K) (unificazione live P → C → D → M → V → A → P')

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
- **`ADP-03`** (`P` · `medio`): Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint
- **`ADP-04`** (`P` · `medio`): Overlay Δ-Model per degradazioni (Ghiaccio asimmetrico, Ice-Shedding, Danni/Hardover)
- **`ADP-06`** (`C` · `piccolo`): Adapter di traduzione P→D per log UAV (PX4 ULog, ArduPilot) ed EFIS GA
- **`ADP-07`** (`C` · `medio`): Segmentazione automatica dei voli continui in Leg/Manovre (Turn-Rate Slicer)
- **`ADP-10`** (`D` · `architetturale`): Unificazione Dati Utente in (D): Corrispondenze P↔D, Waiver, ★, Rating Pilota e Limiti Promossi
- **`ADP-12`** (`D` · `grande`): Motore Derivato Spettrale & SysID (Bode, Coerenza, JIO, ARMA Flutter Margin)
- **`ADP-14`** (`M` · `architetturale`): (M) puro traduttore read-only D → V (legge preset/template da R, produce V concreti)
- **`ADP-15`** (`M` · `medio`): Renderer Specialistici: Bode/Coerenza, Flutter V-g/V-f, Carichi M-T e Polare SHOL
- **`ADP-16`** (`V` · `piccolo`): Output Concreti in (V): Tabelle Plan↔Exec, QTG Proof-of-Match, Debriefing & Compliance CbS
- **`ADP-17`** (`A` · `medio`): (A) puro traduttore V → P' (disaccoppiato da D/C) + Model Tuning Patch
- **`ADP-18`** (`R` · `piccolo`): Convergenza in (R) di tutti gli elementi informativi comuni (defaults, ConfigAsset, Style/Unit/Template, Normative)
- **`ADP-19`** (`K` · `grande`): Single Reactive Workspace Bus in (K) (unificazione live P → C → D → M → V → A → P')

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
- **`ADP-03`** (`P` · `medio`): Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint
- **`ADP-05`** (`P` · `architetturale`): Asse nativo Multi-Mode & Conversion Corridor (Tiltrotor / Tiltwing / eVTOL)
- **`ADP-06`** (`C` · `piccolo`): Adapter di traduzione P→D per log UAV (PX4 ULog, ArduPilot) ed EFIS GA
- **`ADP-08`** (`C` · `grande`): Adapter Co-Simulazione esterna (Flightlab / Simulink / Gazebo / VisFly) nello spettro continuo P→D
- **`ADP-09`** (`C` · `architetturale`): Transport Real-Time HIL / Iron-Bird / SaIL & Telemetria Live Control Room
- **`ADP-10`** (`D` · `architetturale`): Unificazione Dati Utente in (D): Corrispondenze P↔D, Waiver, ★, Rating Pilota e Limiti Promossi
- **`ADP-11`** (`D` · `medio`): Bundle Multi-Sorgente Asincroni (Onboard FTI + Ground Acoustic Array + Video)
- **`ADP-12`** (`D` · `grande`): Motore Derivato Spettrale & SysID (Bode, Coerenza, JIO, ARMA Flutter Margin)
- **`ADP-13`** (`D` · `medio`): Stato Energetico & Termico Elettrico/Idrogeno (SoC, C-Rate, Fuel Cell) + UQ Scorecard
- **`ADP-14`** (`M` · `architetturale`): (M) puro traduttore read-only D → V (legge preset/template da R, produce V concreti)
- **`ADP-16`** (`V` · `piccolo`): Output Concreti in (V): Tabelle Plan↔Exec, QTG Proof-of-Match, Debriefing & Compliance CbS
- **`ADP-17`** (`A` · `medio`): (A) puro traduttore V → P' (disaccoppiato da D/C) + Model Tuning Patch
- **`ADP-18`** (`R` · `piccolo`): Convergenza in (R) di tutti gli elementi informativi comuni (defaults, ConfigAsset, Style/Unit/Template, Normative)
- **`ADP-19`** (`K` · `grande`): Single Reactive Workspace Bus in (K) (unificazione live P → C → D → M → V → A → P')

### Cosa Sblocca (Capacità & Documenti DB)
- ✅ Asse nativo Multi-Mode & Conversion Corridor (hover → tilt/conversion angle → cruise) in (P) e (C).
- ✅ System Identification JIO su effettori ridondanti a valle del mixer (Bell V-280) + Model Update patch in (A).
- ✅ Co-simulazione esterna (Simulink/Gazebo/VisFly) + interfaccia Real-Time HIL/SaIL per verificare transitori FBW (AW609).
- ✅ Canali energetici elettrici/H2 (SoC, C-rate, temp celle) e bundle multi-sorgente onboard + array acustico a terra (Joby S4, NederDrone, ETH tailsitter).
- **Documenti coperti**: `DOC-08` (E2E-Fly: An Integrated Training-to-Deploym…), `DOC-24` (Bell V-280 Valor Hover Flight Dynamics Mod…), `DOC-25` (AW609 Simulation and Integration Laborator…), `DOC-26` (Acoustic Flight Test of the Joby Aviation …), `DOC-27` (Full Envelope System Identification of a V…), `DOC-28` (Design and Testing of a Hydrogen Fuel-Cell…)

### Cosa Rimanda Consapevolmente
- ⏸ Investimento architetturale più alto (include ADP-05 e ADP-09 oltre al refactoring dell'anello puro v10).
- ⏸ Rimanda le specializzazioni tradizionali SHOL nave-elicottero (ADP-02) e flutter V-g/V-f CS-25 (ADP-15).
