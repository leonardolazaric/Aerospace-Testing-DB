# Matrice Adattamenti DAGO v10 (Domini ordinati per Wave W1→W5 × TAG · Post-Unificazione)

Mappatura sistematica tra gli **8 domini dell'anello puro DAGO v10** (ordinati per dipendenza `W1: K+R → W2: D+P → W3: C → W4: M+V → W5: A`) e i cluster di documenti raggruppati per `TAG: contesto`, `TAG: origine`, `TAG: classe` e `TAG: raffinamenti`, aggiornata dopo l'analisi di unificazione.

## Riepilogo per Dominio DAGO (Ordinato per Wave)

| Wave | Dominio | Modulo | Piccolo | Medio | Grande | Architetturale | LOC Naive → Unificate | IDs |
|---|---|---|---|---|---|---|---|---|
| `W1` | **K · Kernel (Elementi implementativi comuni)** | `v10/kernel/` | 0 | 1 | 0 | 0 | `~390` → **`~220 LOC`** | ADP-19 |
| `W1` | **R · Reference (Elementi informativi comuni)** | `v10/reference/` | 1 | 0 | 0 | 0 | `~150` → **`~140 LOC`** | ADP-18 |
| `W2` | **D · Data (Dati Sim · Reali · Utente)** | `v10/data/` | 3 | 0 | 0 | 1 | `~1300` → **`~330 LOC`** | ADP-10, ADP-11, ADP-12, ADP-13 |
| `W2` | **P · Plan (Lista cose da fare)** | `v10/plan/` | 5 | 0 | 0 | 0 | `~1180` → **`~240 LOC`** | ADP-01, ADP-02, ADP-03, ADP-04, ADP-05 |
| `W3` | **C · Create (Traduzione P → D)** | `v10/create/` | 3 | 1 | 0 | 1 | `~1740` → **`~540 LOC`** | ADP-06, ADP-07, ADP-08, ADP-09, ADP-20 |
| `W4` | **M · Manifest (Traduzione read-only D + R → V)** | `v10/manifest/` | 1 | 0 | 0 | 1 | `~780` → **`~330 LOC`** | ADP-14, ADP-15 |
| `W4` | **V · Visual (Grafici · Tabelle · Riassunti)** | `v10/visual/` | 1 | 0 | 0 | 0 | `~190` → **`~150 LOC`** | ADP-16 |
| `W5` | **A · Adapt (Traduzione pura V + R → P')** | `v10/adapt/` | 1 | 0 | 0 | 0 | `~250` → **`~180 LOC`** | ADP-17 |

## Dettaglio Adattamenti (`Wave`, `Tier`, `Cambiamento Pre → Post` & `Unificazione`)

| ID | Wave · Dom | Tier | Cambiamento (Pre → Post) | LOC | Titolo & Nota di Unificazione | Documenti |
|---|---|---|---|---|---|---|
| **ADP-01** | `W2 · P` | `Tier 0` | `piccolo` | `~140→40` | **Profili TestCard leggeri Phase-1 / UAV (EFIS, PX4, kneeboard)** — Nessun modello parallelo di Plan: solo 1 flag di validazione + ViewTemplate RPT-01 in (R). | DOC-20, DOC-21, DOC-22 |
| **ADP-02** | `W2 · P` | `Tier 1` | ~~medio~~ → **`piccolo`** | `~180→40` | **Condizioni di prova Ship-Deck mobile & CFD Airwake (SHOL)** — Collassato nel meccanismo unico `TestPoint.axes + overlays_ref` verso (R) (zero codice SHOL-specifico in P). | DOC-04 |
| **ADP-03** | `W2 · P` | `Tier 0` | ~~medio~~ → **`piccolo`** | `~160→40` | **Profili di eccitazione SysID (Frequency Sweep & Orthogonal Multisine) nei TestPoint** — Collassato nel meccanismo unico `overlays_ref` verso (R) (stesso codice di ADP-02 e ADP-04). | DOC-07, DOC-18, DOC-24 |
| **ADP-04** | `W2 · P` | `Tier 0` | ~~medio~~ → **`piccolo`** | `~220→40` | **Overlay Δ-Model per degradazioni (Ghiaccio asimmetrico, Ice-Shedding, Danni/Hardover)** — Collassato nel meccanismo unico `overlays_ref` verso (R) (stesso codice di ADP-02 e ADP-03). | DOC-03, DOC-06, DOC-12 |
| **ADP-05** | `W2 · P` | `Tier 0` | ~~architetturale~~ → **`piccolo`** | `~480→80` | **Asse nativo Multi-Mode & Conversion Corridor (Tiltrotor / Tiltwing / eVTOL)** — Declassato da architetturale → piccolo: non serve un modello separato per ibridi, basta rendere `TestPoint.axes` data-driven da (R). | DOC-24, DOC-25, DOC-26, DOC-27, DOC-28 |
| **ADP-06** | `W3 · C` | `Tier 0` | `piccolo` | `~240→140` | **TabularImportAdapter unico per log FTI, UAV (PX4/ArduPilot CSV) ed EFIS GA** — FTI, EFIS e PX4 CSV sono lo stesso importatore tabellare: cambiano solo i preset di mapping colonne/unità in (R). | DOC-20, DOC-21, DOC-22, DOC-27, DOC-28 |
| **ADP-07** | `W3 · C` | `Tier 0` | ~~medio~~ → **`piccolo`** | `~170→110` | **Pipeline post-ingest unica: QualityMask + Auto-Slicer Leg/Manovre** — Riusata da tutti gli adapter di `[C]` (FTI, UAV, sim), non solo sui droni. | DOC-19, DOC-20 |
| **ADP-08** | `W3 · C` | `Tier 1` | ~~grande~~ → **`medio`** | `~420→180` | **Contratto unico CreateAdapter per Co-Simulazione esterna (Flightlab / Simulink / Gazebo)** — Declassato da grande → medio: l'output di Flightlab/Simulink entra dallo stesso importatore tabellare + metadata `source_tier`. | DOC-03, DOC-08, DOC-16, DOC-24 |
| **ADP-09** | `W3 · C` | `Tier 2` | `architetturale` | `~650→650` | **Transport Real-Time HIL / Iron-Bird / SaIL & Telemetria Live Control Room** — Unico vero cambio architetturale fuori scala: isolato in Tier 2 così non rallenta né complica il nucleo v10. | DOC-11, DOC-25 |
| **ADP-10** | `W2 · D` | `Tier 0` | `architetturale` | `~380→180` | **Unificazione Dati Utente in (D) nel LogRegistry esistente (Rosetta, Waiver, ★, HQR/Bedford, CL 1–5, Limiti, SQUAWKS multi-layer)** — Resta architetturale perché scioglie B13b e ripulisce l'anello, ma 9 entità apparenti collassano sul solo `LogEntry` esistente (~120 LOC). | DOC-03, DOC-05, DOC-06, DOC-09, DOC-16, DOC-17, DOC-23, DOC-33, DOC-38 |
| **ADP-11** | `W2 · D` | `Tier 1` | ~~medio~~ → **`piccolo`** | `~260→40` | **Multi-Sorgente Asincroni (FTI + Microfoni + Video) via `ParameterObject.clock_id` zero-copy** — Declassato da medio → piccolo (~40 LOC): zero duplicazione di array ricampionati in memoria. | DOC-17, DOC-26, DOC-35 |
| **ADP-12** | `W2 · D` | `Tier 0` | ~~grande~~ → **`piccolo`** | `~450→80` | **DerivedDataset generico Spettrale / Modale / UQ (FFT-Bode 1-in + import curve esterne)** — Declassato da grande → piccolo: separando il calcolo pesante (importabile da CIFER/NASTRAN) dal contenitore `DerivedDataset`. | DOC-03, DOC-07, DOC-13, DOC-18, DOC-24 |
| **ADP-13** | `W2 · D` | `Tier 0` | ~~medio~~ → **`piccolo`** | `~210→30` | **Canali canonici Elettrico/Idrogeno (SoC, C-Rate, Temp) & Metadati UQ Scorecard** — Declassato da medio → piccolo: quasi 100% configurazione dichiarativa in `(R)` (~30 LOC). | DOC-01, DOC-02, DOC-14, DOC-26, DOC-28 |
| **ADP-14** | `W4 · M` | `Tier 0` | `architetturale` | `~360→120` | **[M] puro traduttore read-only D + R → V (zero scritture inverse su D)** — Resta architetturale per la purezza dell'anello, ma semplifica il codice rispetto a v9 (~120 LOC). | DOC-01, DOC-05, DOC-19 |
| **ADP-15** | `W4 · M` | `Tier 0` | ~~medio~~ → **`piccolo`** | `~420→210` | **Chart2D Generalizzato + OverlayLayer da (R) (copre 16/24 grafici; Polar2D/Field2D in Tier 1)** — Declassato da medio → piccolo: non servono renderer ad-hoc per ogni grafico, solo `Chart2D` + JSON in `(R)`! | DOC-04, DOC-07, DOC-11, DOC-13, DOC-24 |
| **ADP-16** | `W4 · V` | `Tier 0` | `piccolo` | `~190→150` | **VisualBook Unificato + ViewTemplate JSON + @media print (6/7 report) & Riassunti Concreti** — 6 archetipi di report collassano in UN SOLO `VisualBook` stampabile (~150 LOC delta su v9). | DOC-01, DOC-05, DOC-19 |
| **ADP-17** | `W5 · A` | `Tier 0` | ~~medio~~ → **`piccolo`** | `~250→180` | **AdaptEngine puro V + R → P' (disaccoppiato da D/C): AdaptRule unica per Gate, Replan, NCR & Model-Update** — Declassato da medio → piccolo: Gate, Replan, NCR e Model-Update usano la stessa firma `AdaptRule(V, R) -> PlanPatch`. | DOC-08, DOC-12, DOC-24 |
| **ADP-18** | `W1 · R` | `Tier 0` | `piccolo` | `~150→140` | **ReferenceStore Unificato in (R): ConfigAsset, Definizioni FAR 25/29, Poligoni (NFE/OFE/LFE + Alerting), Preset & ViewTemplate** — Chiave di volta di tutta la v10 (Wave 1): assorbe 10 presunti sottosistemi come documenti JSON dichiarativi. | DOC-01, DOC-10, DOC-15, DOC-17, DOC-25, DOC-39, DOC-40, DOC-41, DOC-42 |
| **ADP-19** | `W1 · K` | `Tier 0` | ~~grande~~ → **`medio`** | `~390→220` | **WorkspaceBus Reattivo Unico in (K) (scenario, rev, STALE, cursor_t) + Registry** — Declassato da grande → medio: un solo bus copre sync scenari, STALE detection e playhead `cursor_t` tra Chart2D e Scene3D. | DOC-01, DOC-05, DOC-13, DOC-19, DOC-24, DOC-32, DOC-34 |
| **ADP-20** | `W3 · C` | `Tier 0` | ~~medio~~ → **`piccolo`** | `~260→110` | **Calibrazione Sensori FTI (Pitot-Static, α/β, Skopinski Strain→Carichi), DCC & Confidence Level (CL 1–5)** — Polinomi airdata, calibrazione α/β e matrice Skopinski sono tutti una sola trasformazione lineare/polinomiale parametrica da `(R)` applicata in `[C]` (~110 LOC). | DOC-29, DOC-30, DOC-31, DOC-32, DOC-33, DOC-34, DOC-36, DOC-37, DOC-38 |
