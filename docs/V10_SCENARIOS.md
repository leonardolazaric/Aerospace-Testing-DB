# 3 Scenari Strategici per DAGO v10

> DAGO deve restare generico su tutte le classi, ma nella v10 conviene scegliere un assieme mirato di modifiche: ogni scenario qui sotto rappresenta una strategia di investimento (piccolo/medio vs grande/architetturale), mostrando esplicitamente quali casi reali del database sblocca e quali rimanda.

## Confronto Rapido

| Scenario | Classe Target | Piccolo | Medio | Grande | Architetturale | Doc Sbloccati | Doc Rimandati |
|---|---|---|---|---|---|---|---|
| **V10-A** | `ala rotante` | 3 | 5 | 2 | 0 | **8** | 8 |
| **V10-B** | `ala fissa` | 4 | 5 | 2 | 0 | **12** | 8 |
| **V10-C** | `ala fissa + ala rotante` | 2 | 4 | 3 | 2 | **6** | 8 |

## Nucleo Comune Trasversale (presente in tutti e 3 gli scenari)

- **`ADP-03`** (`D1` · `medio`): **Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint** — Aggiungere `excitation_spec` (`doublet | freq_sweep | multisine`, `f_range_hz`, `injection_point: stick | effector`) su `ReqItem` e `TestPoint`.
- **`ADP-13`** (`D3` · `grande`): **Motore di Analisi in Frequenza & SysID (Bode, Coerenza, JIO, ARMA Flutter Margin)** — Aggiungere `DerivedOutput.kind = 'frf_bode' | 'modal_damping'` e blocchi `BlockEngine` per FFT/coerenza, Flutter Margin e stima smorzamento modale con bande di confidenza.
- **`ADP-20`** (`K` · `grande`): **Single Reactive Workspace Store (unificazione live D1 + D3 + B13b + D5 + B51 su CommandBus)** — Consolidare `WorkspaceStore` nel Kernel con sottoscrizione eventi `CommandBus` (es. `d3.pipeline.done → d5.mark_stale`, `b51.gate.cleared → d1.gate.unlock`).

---
## Scenario v10-A · Rotorcraft Certification-by-Simulation, SHOL & FSTD Level D
*Evoluzione pragmatica a basso rischio (zero rotture architetturali): trasforma DAGO v9 in una piattaforma completa per certificazione CS-27/29, FSTD(H) QTG, SHOL e fault-extrapolation.*

### Pacchetto di Modifiche Incluse
- **`ADP-02`** (`D1` · `medio`): Estensione Slot 3/4 per Ship-Deck mobile & CFD Airwake (SHOL)
- **`ADP-03`** (`D1` · `medio`): Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint
- **`ADP-04`** (`D1` · `medio`): Overlay Δ-Model per degradazioni (Ghiaccio asimmetrico, Ice-Shedding, Danni/Hardover)
- **`ADP-10`** (`B13b` · `piccolo`): Profili di tolleranza FSTD QTG (±10% / Proof-of-Match) e Multi-Prototype (AC1/AC2)
- **`ADP-12`** (`D3` · `piccolo`): Tabella Log dedicata ai Rating Soggettivi Pilota (Cooper-Harper, Bedford, SSR/IFES)
- **`ADP-13`** (`D3` · `grande`): Motore di Analisi in Frequenza & SysID (Bode, Coerenza, JIO, ARMA Flutter Margin)
- **`ADP-15`** (`D3` · `medio`): Quantificazione dell'Incertezza & Credibilità del Modello (RoCS UQ / Sensitivity)
- **`ADP-16`** (`B35` · `medio`): Plot Specialistici: Bode/Coerenza, Flutter V-g / V-f, Cross-Plot Carichi (M vs T) e Polare SHOL
- **`ADP-17`** (`D5` · `piccolo`): Template Report Automatici: QTG Proof-of-Match, Preliminary Debriefing & Compliance CbS
- **`ADP-20`** (`K` · `grande`): Single Reactive Workspace Store (unificazione live D1 + D3 + B13b + D5 + B51 su CommandBus)

### Cosa Sblocca (Capacità & Documenti DB)
- ✅ Certification by Simulation (RoCS) con CredibilityScorecard e quantificazione incertezza (CS-27/29 Cat.A, stabilità dinamica).
- ✅ Validazione FSTD(H) Level D con tolleranze QTG (±10% / banda) e report Proof-of-Match automatici.
- ✅ Campagne nave-elicottero SHOL (moving-deck + airwake CFD + polari vento SHOL).
- ✅ Estrapolazione guasti non volabili (Loss of Tail Rotor Effectiveness, hardover) con Δ-model, rating pilota SSR/HQR e Bode/coerenza (stile CIFER).
- **Documenti coperti**: `DOC-01` (Rotorcraft Certification by Simulation and…), `DOC-02` (Case Studies to Illustrate the Rotorcraft …), `DOC-03` (AW169 Loss of Tail Rotor Effectiveness Sim…), `DOC-04` (AW139 Ship Interface: Experimental Trials …), `DOC-05` (Validation of Mathematical Models for Heli…), `DOC-06` (Development, Simulation, and Flight Testin…), `DOC-07` (Aircraft and Rotorcraft System Identificat…), `DOC-09` (NASA/FAA Helicopter Simulator Workshop Par…)

### Cosa Rimanda Consapevolmente
- ⏸ Rimanda lo streaming real-time da sala telemetria / HIL SaIL (ADP-09, architetturale).
- ⏸ Rimanda l'asse Multi-Mode / Conversion Corridor per tiltrotor ed eVTOL (ADP-05, architetturale).
- ⏸ Rimanda gli adapter UAV PX4/ArduPilot e lo stato batteria/idrogeno (ADP-06, ADP-14).

---
## Scenario v10-B · Fixed-Wing Envelope Expansion, Aeroelastic Flutter, Icing & Small UAV/Phase-1
*Espansione ad ampio spettro sull'ala fissa (dal micro-UAV PX4 e Phase-1 amatoriale fino al business jet ghiacciato e all'airliner/X-plane aeroelastico).*

### Pacchetto di Modifiche Incluse
- **`ADP-01`** (`D1` · `piccolo`): Template TestCard leggeri Phase-1 / UAV (EFIS, PX4, kneeboard)
- **`ADP-03`** (`D1` · `medio`): Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint
- **`ADP-04`** (`D1` · `medio`): Overlay Δ-Model per degradazioni (Ghiaccio asimmetrico, Ice-Shedding, Danni/Hardover)
- **`ADP-06`** (`B13a` · `piccolo`): Adapter di Ingest nativi per log UAV (PX4 ULog, ArduPilot DataFlash) ed EFIS GA
- **`ADP-07`** (`B13a` · `medio`): Segmentazione automatica dei voli continui in Leg/Manovre (Turn-Rate Slicer)
- **`ADP-12`** (`D3` · `piccolo`): Tabella Log dedicata ai Rating Soggettivi Pilota (Cooper-Harper, Bedford, SSR/IFES)
- **`ADP-13`** (`D3` · `grande`): Motore di Analisi in Frequenza & SysID (Bode, Coerenza, JIO, ARMA Flutter Margin)
- **`ADP-16`** (`B35` · `medio`): Plot Specialistici: Bode/Coerenza, Flutter V-g / V-f, Cross-Plot Carichi (M vs T) e Polare SHOL
- **`ADP-17`** (`D5` · `piccolo`): Template Report Automatici: QTG Proof-of-Match, Preliminary Debriefing & Compliance CbS
- **`ADP-19`** (`R` · `piccolo`): Catalogo R multi-normativa (CS-23, CS-25, CS-27, CS-29, CS-FSTD, SC-VTOL, GVT/FEM Baseline)
- **`ADP-20`** (`K` · `grande`): Single Reactive Workspace Store (unificazione live D1 + D3 + B13b + D5 + B51 su CommandBus)

### Cosa Sblocca (Capacità & Documenti DB)
- ✅ Flutter envelope expansion subcritica (ARMA / Zimmerman Flutter Margin, grafici V-g/V-f e cross-plot carichi M vs T).
- ✅ Modellazione Δ-model per ghiaccio asimmetrico / ice-shedding (DLR–Embraer) e UPRT/post-stall CS-25.
- ✅ Workflow leggero per piccoli team e ricerca: TestCard Phase 1 / UAV, ingest nativo PX4/ArduPilot/EFIS, segmentazione automatica straight-legs e Preliminary Report post-volo.
- ✅ Handling Qualities 3-step (open-loop, PIO, Cooper-Harper) e multisine SysID multi-asse (NASA Langley).
- **Documenti coperti**: `DOC-10` (The X-59 Journey to Aeroelastic Airworthin…), `DOC-12` (Aerodynamic Modeling, System Identificatio…), `DOC-13` (Assessment of Advanced Flutter Flight-Test…), `DOC-14` (Aircraft Active Flutter Suppression: State…), `DOC-15` (Design and Piloted Simulator Evaluation of…), `DOC-16` (Design and Piloted Simulation of Envelope-…), `DOC-18` (Advances in Aircraft System Identification…), `DOC-19` (Flight Testing of 65 kg T-FLEX Subscale Fl…), `DOC-20` (Flight-Test System Identification Techniqu…), `DOC-21` (Flight Test Instrumentation System for Sma…), `DOC-22` (Flight Test Guidelines for Homebuilt / Exp…), `DOC-23` (Flight Test Techniques for the Assessment …)

### Cosa Rimanda Consapevolmente
- ⏸ Rimanda la sala telemetria live real-time X-29A (ADP-09, architetturale — l'analisi flutter resta post-volo / near-real-time a batch).
- ⏸ Rimanda la sincronizzazione multi-sorgente eterogenea video/audio a terra (ADP-11) e il corridoio di conversione VTOL (ADP-05).
- ⏸ Rimanda la co-simulazione esterna pesante Flightlab/Gazebo (ADP-08).

---
## Scenario v10-C · Hybrid eVTOL, Tiltrotor & Compound (Transition Corridor, Redundant Effectors & HIL/SaIL)
*Salto architetturale mirato alla nuova generazione (Bell V-280, AW609, Joby S4, VTOL UAV): gestisce nativamente la transizione hover↔cruise, gli effettori ridondanti, l'energia elettrica/H2 e il bridge HIL/SaIL.*

### Pacchetto di Modifiche Incluse
- **`ADP-03`** (`D1` · `medio`): Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint
- **`ADP-05`** (`D1` · `architetturale`): Asse di stato Multi-Mode & Conversion Corridor (Tiltrotor / Tiltwing / eVTOL)
- **`ADP-06`** (`B13a` · `piccolo`): Adapter di Ingest nativi per log UAV (PX4 ULog, ArduPilot DataFlash) ed EFIS GA
- **`ADP-08`** (`B13a` · `grande`): Bridge Co-Simulazione esterna (Flightlab / Simulink / Gazebo / VisFly) oltre al SIM interno
- **`ADP-09`** (`B13a` · `architetturale`): Interfaccia Real-Time HIL / Iron-Bird / SaIL & Telemetria Live Control Room
- **`ADP-11`** (`B13b` · `medio`): Corrispondenza Multi-Sorgente Asincrona (Onboard FTI + Ground Acoustic Array + Video)
- **`ADP-13`** (`D3` · `grande`): Motore di Analisi in Frequenza & SysID (Bode, Coerenza, JIO, ARMA Flutter Margin)
- **`ADP-14`** (`D3` · `medio`): Stato Energetico & Termico Elettrico/Idrogeno (Battery SoC, C-Rate, Fuel Cell) come canali first-class
- **`ADP-18`** (`B51` · `medio`): Model Tuning Automatico (Gain/Delay & Force/Moment Increment Update) + Sim-to-Real Alignment
- **`ADP-19`** (`R` · `piccolo`): Catalogo R multi-normativa (CS-23, CS-25, CS-27, CS-29, CS-FSTD, SC-VTOL, GVT/FEM Baseline)
- **`ADP-20`** (`K` · `grande`): Single Reactive Workspace Store (unificazione live D1 + D3 + B13b + D5 + B51 su CommandBus)

### Cosa Sblocca (Capacità & Documenti DB)
- ✅ Asse nativo Multi-Mode & Conversion Corridor (hover → tilt/conversion angle → cruise) in Plan, Sweep, PreCheck e Plot.
- ✅ System Identification JIO su effettori ridondanti a valle del mixer (Bell V-280) + Model Update automatico (gain/delay & force/moment increments).
- ✅ Co-simulazione esterna (Simulink/Gazebo/VisFly) + interfaccia Real-Time HIL/SaIL per verificare transitori di guasto FBW (AW609).
- ✅ Canali energetici elettrici/H2 (SoC, C-rate, temp celle) e sincronizzazione onboard FTI + array microfoni a terra (Joby S4, NederDrone, ETH tailsitter).
- **Documenti coperti**: `DOC-08` (E2E-Fly: An Integrated Training-to-Deploym…), `DOC-24` (Bell V-280 Valor Hover Flight Dynamics Mod…), `DOC-25` (AW609 Simulation and Integration Laborator…), `DOC-26` (Acoustic Flight Test of the Joby Aviation …), `DOC-27` (Full Envelope System Identification of a V…), `DOC-28` (Design and Testing of a Hydrogen Fuel-Cell…)

### Cosa Rimanda Consapevolmente
- ⏸ Richiede 2 cambi architetturali (ADP-05 e ADP-09): investimento più alto rispetto a v10-A e v10-B.
- ⏸ Rimanda le specializzazioni tradizionali QTG FSTD(H) (ADP-10), SHOL nave-elicottero (ADP-02) e flutter subcritico CS-25 (ADP-16 V-g/V-f).
