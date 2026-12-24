# Survey Tipologie di Grafici e Reporting Aerospaziale

Catalogo sistematico di **24 archetipi di grafici** (in 7 famiglie) e **7 archetipi di report** usati nelle prove di volo e nella validazione/estrapolazione dei simulatori, mappati su **6 sole primitive di rendering** per DAGO v10 (`[M] Manifest` → `(V) Visual`).

## 1. Unificazione Architetturale: 24 Grafici → 6 Primitive di Rendering in `[M]`

| Primitiva | Nome | Ruolo in DAGO v10 `[M]` |
|---|---|---|
| `PRIM-XY` | **Cartesian Multi-Track / XY** | Assi lineari o log (Bode), multi-traccia sincronizzata, bande di tolleranza, cursori, marker eventi. |
| `PRIM-POLAR` | **Polar / Rose / Hemisphere** | Coordinate polari (vento relativo SHOL, directivity acustica, azimuth/elevazione). |
| `PRIM-CONTOUR` | **Contour / Heatmap / Carpet / 2D** | Isolinee WAT, Carpet Plot, spettrogrammi/waterfall, impronte acustiche al suolo. |
| `PRIM-3D` | **3D Surface / Trajectory / Body** | Superfici inviluppo 3D, traiettorie georeferenziate su DEM, BodyViz assetto/comandi. |
| `PRIM-MATRIX` | **Categorical / Matrix / Pivot** | Tabelle Pivot ricorsive, Plan↔Exec, HQR/Bedford bar/box plots, Compliance Matrix MoC. |
| `PRIM-OVERLAY` | **Boundary / Tolerance Layer** | Strato componibile sopra le altre primitive: poligoni inviluppo (V-n, M-T, H-V, ADS-33), tubi QTG ±%, zone QualityMask. |

## 2. Tassonomia dei 24 Archetipi di Grafici

### 1. Dominio del Tempo & Telemetria
| ID | Grafico | Primitiva `[M]` | Classi | Standard / Rif. | Stato v9 | Priorità v10 |
|---|---|---|---|---|---|---|
| `PLT-01` | **1D Multi-Track Stripchart** | `PRIM-XY + PRIM-OVERLAY` | ala fissa, ala rotante, ibridi | Universale (FTI / PX4 / EFIS) | Parziale (1 canale) | **Alta (Nucleo)** |
| `PLT-02` | **QTG Proof-of-Match (POM) con Tubo Tolleranza** | `PRIM-XY + PRIM-OVERLAY` | ala fissa, ala rotante | CS-FSTD(A/H), 14 CFR Part 60 | Assente | **Alta (V10-A/B)** |
| `PLT-03` | **Time Playback + BodyViz / Cockpit HUD** | `PRIM-XY + PRIM-3D` | ala fissa, ala rotante, ibridi | NASA / NTPS / Debriefing | Presente in v8, non in v9 | **Media** |

### 2. Prestazioni & Inviluppi Operativi
| ID | Grafico | Primitiva `[M]` | Classi | Standard / Rif. | Stato v9 | Priorità v10 |
|---|---|---|---|---|---|---|
| `PLT-04` | **WAT 2D/3D Contours & Carpet Plot** | `PRIM-CONTOUR + PRIM-3D` | ala rotante, ibridi | CS-27/29, RFM | Presente (base) | **Alta (Nucleo)** |
| `PLT-05` | **Height–Velocity (H–V) Avoid Diagram** | `PRIM-XY + PRIM-OVERLAY` | ala rotante, ibridi | CS-27.87 / CS-29.87 | Assente | **Alta (V10-A)** |
| `PLT-06` | **Polare di Potenza / Drag Adimensionale (Cp–μ, W/σ, CL–CD)** | `PRIM-XY` | ala rotante, ala fissa | NTPS / USNTPS FTM-108 / CVSDR | Assente | **Media (V10-A/B)** |
| `PLT-07` | **Conversion Corridor (IAS vs Nacelle/Tilt Angle)** | `PRIM-XY + PRIM-OVERLAY` | ibridi | SC-VTOL / Bell V-280 / AW609 | Assente | **Alta (V10-C)** |
| `PLT-08` | **Energy / Battery SoC & Thermal Envelope** | `PRIM-XY + PRIM-OVERLAY` | ibridi, ala rotante | AAM / eVTOL / UAV elettrici | Assente | **Media (V10-C)** |

### 3. Qualità di Volo & Controllo (Handling Qualities)
| ID | Grafico | Primitiva `[M]` | Classi | Standard / Rif. | Stato v9 | Priorità v10 |
|---|---|---|---|---|---|---|
| `PLT-09` | **ADS-33E Bandwidth vs Phase Delay (ω_BW vs τ_p)** | `PRIM-XY + PRIM-OVERLAY` | ala rotante, ibridi | ADS-33E-PRF | Assente | **Alta (V10-A/C)** |
| `PLT-10` | **Cooper–Harper (HQR) / Bedford / PIO Rating Chart** | `PRIM-MATRIX` | ala fissa, ala rotante, ibridi | ADS-33E / MIL-STD-1797 / DARWIN | Assente | **Alta (Nucleo)** |
| `PLT-11` | **Control Authority & Trim Cross-Plot** | `PRIM-XY + PRIM-OVERLAY` | ala fissa, ala rotante, ibridi | CS-23/25/27/29 | Assente | **Media (V10-A/B)** |
| `PLT-12` | **Eigenvalue / Pole–Zero Map (s-plane)** | `PRIM-XY + PRIM-OVERLAY` | ala fissa, ala rotante, ibridi | MIL-STD-1797 / CS-25/29 | Assente | **Bassa (SysID)** |

### 4. Frequenza, Vibrazioni & System Identification
| ID | Grafico | Primitiva `[M]` | Classi | Standard / Rif. | Stato v9 | Priorità v10 |
|---|---|---|---|---|---|---|
| `PLT-13` | **CIFER Bode + Coherence (Mag dB, Phase deg, γ²)** | `PRIM-XY + PRIM-OVERLAY` | ala fissa, ala rotante, ibridi | Tischler CIFER / NASA Morelli | Assente | **Alta (Nucleo)** |
| `PLT-14` | **PSD / Spectrogram & Waterfall** | `PRIM-CONTOUR` | ala fissa, ala rotante, ibridi | Vibration / Aeroacoustics | Assente | **Media** |
| `PLT-15` | **Campbell Diagram** | `PRIM-XY + PRIM-OVERLAY` | ala rotante, ibridi | Rotor Dynamics / Propulsion | Assente | **Media (V10-A/C)** |

### 5. Aeroelasticità & Carichi Strutturali
| ID | Grafico | Primitiva `[M]` | Classi | Standard / Rif. | Stato v9 | Priorità v10 |
|---|---|---|---|---|---|---|
| `PLT-16` | **Flutter V–g / V–f & Flutter Margin (FM vs q)** | `PRIM-XY + PRIM-OVERLAY` | ala fissa, ibridi | CS-25.629 / X-59 / FLEXOP | Assente | **Alta (V10-B)** |
| `PLT-17` | **V–n Maneuver & Gust Envelope** | `PRIM-XY + PRIM-OVERLAY` | ala fissa | CS-23 / CS-25 | Assente | **Alta (V10-B)** |
| `PLT-18` | **Structural Loads Cross-Plot ('Potato Plot': M vs T)** | `PRIM-XY + PRIM-OVERLAY` | ala fissa, ala rotante | X-29A / Loads Clearance | Assente | **Media (V10-B)** |

### 6. Ambiente, Traiettoria & Acustica
| ID | Grafico | Primitiva `[M]` | Classi | Standard / Rif. | Stato v9 | Priorità v10 |
|---|---|---|---|---|---|---|
| `PLT-19` | **SHOL Wind Polar (Relative Wind Speed × Azimuth)** | `PRIM-POLAR + PRIM-OVERLAY` | ala rotante | NATO / AW139 SHOL | Assente | **Alta (V10-A)** |
| `PLT-20` | **Geo-Trajectory 2D/3D su DEM & Geofence** | `PRIM-3D + PRIM-OVERLAY` | ala fissa, ala rotante, ibridi | T-FLEX / LIMC / UAV | Presente in v8, parziale v9 | **Media (Nucleo)** |
| `PLT-21` | **Acoustic Ground Footprint / Hemisphere Contour** | `PRIM-CONTOUR + PRIM-POLAR` | ibridi, ala rotante | ICAO Annex 16 / Joby S4 | Assente | **Bassa (V10-C)** |

### 7. Statistica, Copertura & Credibilità (UQ)
| ID | Grafico | Primitiva `[M]` | Classi | Standard / Rif. | Stato v9 | Priorità v10 |
|---|---|---|---|---|---|---|
| `PLT-22` | **Plan ↔ Exec Coverage Matrix & Campaign Burn-Down** | `PRIM-MATRIX` | ala fissa, ala rotante, ibridi | SFTE / DAGO | Presente (v9.0) | **Alta (Nucleo)** |
| `PLT-23` | **Parity Plot (Predicted vs Measured) & Residual Histogram** | `PRIM-XY + PRIM-OVERLAY` | ala fissa, ala rotante, ibridi | RoCS CbS / UQ | Assente | **Alta (Nucleo)** |
| `PLT-24` | **Recursive Pivot Table & Multi-Dim Heatmap** | `PRIM-MATRIX` | ala fissa, ala rotante, ibridi | DAGO Pivot | Presente (v9.0) | **Alta (Nucleo)** |

## 3. Tassonomia dei 7 Archetipi di Reporting

| ID | Tipo Report | Fase | Destinatari | Standard / Rif. | Stato v9 | Ruolo in DAGO v10 |
|---|---|---|---|---|---|---|
| `RPT-01` | **Pre-Flight Briefing & Test Card Pack** | Prima del volo (da P + R) | Equipaggio, FTE, Flight Safety Officer | FAA Order 4040.26B, EAA Phase 1, NESC | Parziale (solo export JSON TestPlan) | Template (R) generato da (P) in formato stampabile HTML/PDF |
| `RPT-02` | **Real-Time Control Room Clearance View** | Durante il volo (da C live → D → M → V) | Test Director, Specialisti Strutture/Flutter/Propulsione | NASA X-29A / X-59, AW609 SaIL | Assente | Rimandato a V10-C (richiede ADP-09 streaming real-time) |
| `RPT-03` | **Post-Flight Quick-Look & Crew Debrief Report** | Subito dopo l'atterraggio (minuti) | Pilota, FTE, Team Manutenzione | T-FLEX ICAS 2020, DLR G550 HALO (Burwitz 2014) | Assente (solo vista live non strutturata) | Alta priorità (Nucleo): ViewTemplate automatico 1-click in (V) |
| `RPT-04` | **Pilot Flight Test Report (PFTR) & Qualitative Sheet** | Post-volo (valutazione qualitativa) | Test Pilot, Handling Qualities Engineer | ADS-33E, MIL-STD-1797, SESAR DARWIN | Assente | Alta priorità (Nucleo): dati in (D) `UserRecord`, report in (V) |
| `RPT-05` | **Qualification Test Guide (QTG / MQTG) & Proof-of-Match Book** | Validazione Simulatore (FSTD) | Authority Inspector (EASA / FAA), Simulator Sponsor | CS-FSTD(A/H), 14 CFR Part 60 | Parziale (ViewBook congelabile ma senza tubi QTG) | Alta priorità (V10-A/B): ViewTemplate QTG + FrozenSnapshot |
| `RPT-06` | **Certification Compliance Dossier & MoC Report (incl. RoCS CbS)** | Chiusura Certificazione | CVE, EASA / FAA Certification Team | CS-23 / CS-25 / CS-27 / CS-29 / SC-VTOL / RoCS | Parziale (MoC base in D5) | Alta priorità (Nucleo/V10-A): estensione `VisualBook` + `CredibilityScorecard` |
| `RPT-07` | **Discrepancy / NCR & Model-Update Engineering Note** | Iterazione Ingegneristica (V → A → P') | Flight Mechanics, Modelling Team, FTE | DLR–Embraer, Bell V-280, NASA Product Verification | Parziale (JSON Adapt non impaginato) | Alta priorità (Nucleo): ponte documentale tra (V) e [A] |
