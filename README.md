# Aerospace-Testing-DB

Database curato di documentazione **con autori noti** su prove di volo sperimentali, simulazione di preparazione, validazione del simulatore rispetto ai dati di volo ed estrapolazione oltre i limiti volati — mappato sui **domini di DAGO v9** per progettare la roadmap **DAGO v10**.

## Contenuto del Repository

- [`data/documents.json`](data/documents.json) — **{} documenti firmati** (NASA NTRS, AIAA, VFS/ERF, DLR, NLR, TU Delft, ETH Zurich, Univ. Liverpool, PoliMi, Leonardo, Bell, Embraer, Joby, EAA/NATO).
- [`data/dago_gap_matrix.json`](data/dago_gap_matrix.json) — **{} adattamenti** mappati sui 9 domini/ponti DAGO con `TAG: Cambiamento` e `TAG: raffinamenti`.
- [`data/v10_scenarios.json`](data/v10_scenarios.json) — **3 Scenari di evoluzione v10** (3 assiemi alternativi di modifiche per `ala rotante`, `ala fissa`, `ala fissa + ala rotante`).
- [`docs/DAGO_GAP_MATRIX.md`](docs/DAGO_GAP_MATRIX.md) — Matrice leggibile Domini DAGO × TAG.
- [`docs/V10_SCENARIOS.md`](docs/V10_SCENARIOS.md) — Confronto dettagliato dei 3 scenari v10 (cosa sblocca vs cosa rimanda ciascun pacchetto).
- [`docs/interactive_matrix.html`](docs/interactive_matrix.html) — Explorer HTML interattivo 100% offline con filtri multi-TAG e comparatore scenari v10.

## Statistiche del Database

### Distribuzione per Classe di Portanza
| Classe (`portanza`) | Documenti |
|---|---|
| `ala fissa` | **14** |
| `ala fissa + ala rotante` | **5** |
| `ala rotante` | **9** |

### Distribuzione per Origine
| Origine | Documenti |
|---|---|
| `azienda privata` | **10** |
| `piccolo gruppo di lavoro o individuo` | **4** |
| `università/centro di ricerca` | **14** |

### Distribuzione Adattamenti DAGO (`TAG: Cambiamento`)
| Livello Cambiamento | Numero Adattamenti |
|---|---|
| `piccolo` | **13** |
| `medio` | **3** |
| `grande` | **0** |
| `architetturale` | **3** |

## Indice Completo dei Documenti

| ID | Anno | Autori / Ente | Classe (Portanza × Peso) | Contesto | Origine |
|---|---|---|---|---|---|
| [DOC-01](https://elib.dlr.de/223114/1/RCbS-Springer_978-3-031-86398-1.pdf) | 2025 | **Gareth D. Padfield, Mark D. White et al.** (University of Liverpool / Politecnico di Milano / DLR / NLR / Leonardo Helicopters (Springer)) | ala rotante × medium/heavy heli & regional (3175-19000 kg) | validazioni del simulatore rispetto ai dati di volo; simulazioni per estrapolazione oltre a dove si arriva con i dati di volo | università/centro di ricerca |
| [DOC-02](https://re.public.polimi.it/retrieve/4fddf88e-ce88-4bb9-b7d3-f46040355a84/LULIN01-23.pdf) | 2023 | **Linghai Lu, Gareth D. Padfield et al.** (University of Liverpool / DLR / Politecnico di Milano / NLR (ERF 2023)) | ala rotante × medium/heavy heli & regional (3175-19000 kg) | validazioni del simulatore rispetto ai dati di volo; simulazioni per estrapolazione oltre a dove si arriva con i dati di volo | università/centro di ricerca |
| [DOC-03](https://dspace-erf.nlr.nl/server/api/core/bitstreams/111fcfa9-753e-4dc4-9c6f-91ec958a11c7/content) | 2016 | **Andrea Ragazzi, Riccardo Bianco Mengotti et al.** (Leonardo Helicopters (European Rotorcraft Forum)) | ala rotante × medium/heavy heli & regional (3175-19000 kg) | validazioni del simulatore rispetto ai dati di volo; simulazioni per estrapolazione oltre a dove si arriva con i dati di volo | azienda privata |
| [DOC-04](https://www.researchgate.net/publication/408798011_AW139_Ship_Interface_Experimental_Trials_And_Simulations) | 2013 | **Giuseppe Quaranta, Stefan van 't Hoff** (AgustaWestland / Leonardo Helicopters & NLR) | ala rotante × medium/heavy heli & regional (3175-19000 kg) | prove sperimentali di volo; validazioni del simulatore rispetto ai dati di volo; simulazioni per estrapolazione oltre a dove si arriva con i dati di volo | azienda privata |
| [DOC-05](https://www.researchgate.net/publication/280108219_Validation_of_mathematical_models_for_helicopter_flight_simulators_current_and_future_challenges) | 2015 | **Gareth D. Padfield, Mark D. White** (University of Liverpool (Aeronautical Journal / JAR-FSTD H)) | ala rotante × medium/heavy heli & regional (3175-19000 kg) | validazioni del simulatore rispetto ai dati di volo | università/centro di ricerca |
| [DOC-06](https://www.sjsu.edu/researchfoundation/docs/VFS_2023_Nadell.pdf) | 2023 | **Steven Nadell, Mark B. Tischler et al.** (U.S. Army DEVCOM AvMC / SJSU Research Foundation (VFS Forum 79)) | ala rotante × light GA / eVTOL / light heli (600-3175 kg) | simulazioni per preparare le prove di volo sperimentale; prove sperimentali di volo | università/centro di ricerca |
| [DOC-07](https://arc.aiaa.org/doi/10.2514/4.868207) | 2012 | **Mark B. Tischler, Robert K. Remple** (U.S. Army Aeroflightdynamics Directorate / NASA Ames (AIAA Education Series)) | ala rotante × medium/heavy heli & regional (3175-19000 kg) | prove sperimentali di volo; validazioni del simulatore rispetto ai dati di volo | università/centro di ricerca |
| [DOC-08](https://arxiv.org/html/2604.12916v1) | 2026 | **E2E-Fly Research Team (arXiv:2604.12916)** (Academic Robotics Lab (arXiv preprint)) | ala rotante × micro/mini drone (<25 kg) | simulazioni per preparare le prove di volo sperimentale; validazioni del simulatore rispetto ai dati di volo; prove sperimentali di volo | università/centro di ricerca |
| [DOC-09](https://ntrs.nasa.gov/api/citations/19930021485/downloads/19930021485.pdf) | 1993 | **William E. Larsen, Robert J. Randle et al.** (NASA Ames / FAA / FlightSafety International) | ala rotante × medium/heavy heli & regional (3175-19000 kg) | validazioni del simulatore rispetto ai dati di volo | azienda privata |
| [DOC-10](https://ntrs.nasa.gov/api/citations/20260003530/downloads/20260003530%20FINAL.pdf) | 2026 | **NASA Armstrong & Lockheed Martin X-59 Aeroelasticity Team** (NASA Neil A. Armstrong Flight Research Center / Lockheed Martin (IFASD-2026-0044)) | ala fissa × medium/heavy heli & regional (3175-19000 kg) | simulazioni per preparare le prove di volo sperimentale; simulazioni per estrapolazione oltre a dove si arriva con i dati di volo | azienda privata |
| [DOC-11](https://ntrs.nasa.gov/api/citations/19890004053/downloads/19890004053.pdf) | 1989 | **NASA Ames-Dryden X-29A Flight Test Team** (NASA Ames-Dryden Flight Research Facility (NASA TM)) | ala fissa × medium/heavy heli & regional (3175-19000 kg) | prove sperimentali di volo; simulazioni per estrapolazione oltre a dove si arriva con i dati di volo | università/centro di ricerca |
| [DOC-12](https://arc.aiaa.org/doi/10.2514/1.C034390) | 2017 | **Christoph Deiler, Patrick Ohme et al.** (DLR German Aerospace Center & Embraer (AIAA Journal of Aircraft)) | ala fissa × medium/heavy heli & regional (3175-19000 kg) | validazioni del simulatore rispetto ai dati di volo; simulazioni per estrapolazione oltre a dove si arriva con i dati di volo | azienda privata |
| [DOC-13](https://arc.aiaa.org/doi/abs/10.2514/1.C035203) | 2018 | **Michael Iovnovich, Tzlil Nahom et al.** (Israel Aerospace Industries / Technion (AIAA Journal of Aircraft)) | ala fissa × medium/heavy heli & regional (3175-19000 kg) | prove sperimentali di volo; simulazioni per estrapolazione oltre a dove si arriva con i dati di volo | azienda privata |
| [DOC-14](https://arc.aiaa.org/doi/10.2514/1.C034442) | 2018 | **Eli Livne** (University of Washington (AIAA Journal of Aircraft)) | ala fissa × large transport / airliner (>19000 kg) | simulazioni per preparare le prove di volo sperimentale; prove sperimentali di volo | università/centro di ricerca |
| [DOC-15](https://www.researchgate.net/publication/330200907_Design_and_Piloted_Simulator_Evaluation_Results_of_Model_Independent_Stall_Recovery_Guidance) | 2019 | **NASA Langley & FAA UPRT Research Team** (NASA Langley Research Center / FAA (26 Airline Pilots, Boeing & Airbus)) | ala fissa × large transport / airliner (>19000 kg) | simulazioni per preparare le prove di volo sperimentale; simulazioni per estrapolazione oltre a dove si arriva con i dati di volo | università/centro di ricerca |
| [DOC-16](https://research.tudelft.nl/files/285328098/atmaca-et-al-2026-design-and-piloted-simulation-of-envelope-protected-control-for-flying-wing-aircraft.pdf) | 2026 | **Atmaca et al. (TU Delft Flight Performance & Propulsion)** (Delft University of Technology (SIMONA Research Simulator)) | ala fissa × large transport / airliner (>19000 kg) | simulazioni per preparare le prove di volo sperimentale | università/centro di ricerca |
| [DOC-17](https://www.sesarju.eu/sites/default/files/documents/sid/2026/papers/SIDS_2026_paper__76%20v1.pdf) | 2026 | **SESAR3 DARWIN Consortium & Pipistrel Italia Flight Test Team** (SESAR 3 JU / Pipistrel Italia (Gorizia Airport)) | ala fissa × light GA / eVTOL / light heli (600-3175 kg) | prove sperimentali di volo | azienda privata |
| [DOC-18](https://arc.aiaa.org/doi/10.2514/1.C037274) | 2023 | **Eugene A. Morelli, Jared A. Grauer** (NASA Langley Research Center (AIAA Journal of Aircraft)) | ala fissa × light GA / eVTOL / light heli (600-3175 kg) | prove sperimentali di volo; validazioni del simulatore rispetto ai dati di volo | università/centro di ricerca |
| [DOC-19](https://mediatum.ub.tum.de/doc/1639237/s4bo3lqu265ii6jauc03cs8i2.ICAS2020_0707_paper.pdf) | 2020 | **TUM Flight System Dynamics Team (referencing Sobron, Lundström, Krus)** (Technical University of Munich / FLEXOP Consortium (ICAS 2020)) | ala fissa × medium UAV / LSA (25-600 kg) | prove sperimentali di volo; validazioni del simulatore rispetto ai dati di volo | università/centro di ricerca |
| [DOC-20](https://arc.aiaa.org/doi/10.2514/1.C037260) | 2023 | **Benjamin M. Simmons** (NASA Langley Research Center (AIAA Journal of Aircraft)) | ala fissa × micro/mini drone (<25 kg) | prove sperimentali di volo; validazioni del simulatore rispetto ai dati di volo | piccolo gruppo di lavoro o individuo |
| [DOC-21](https://www.researchgate.net/publication/319024815_Flight_test_instrumentation_system_for_small_UAS_system_identification) | 2017 | **Vinicius G. Goecks, John Valasek** (Texas A&M University (Small UAS Research Group)) | ala fissa × micro/mini drone (<25 kg) | prove sperimentali di volo | piccolo gruppo di lavoro o individuo |
| [DOC-22](https://www.researchgate.net/profile/Desmond-Barker/publication/261136416_Flight_Test_Guidelines_for_HomebuiltExperimental_Aircraft/links/577e334508aed807ae7ae56e/Flight-Test-Guidelines-for-HomebuiltExperimental-Aircraft.pdf) | 2015 | **Desmond Barker, Vaughan Askue et al.** (Independent / Experimental Aircraft Association (EAA) & FAA AC 90-89B) | ala fissa × light GA / eVTOL / light heli (600-3175 kg) | prove sperimentali di volo | piccolo gruppo di lavoro o individuo |
| [DOC-23](https://publications.sto.nato.int/publications/STO%20Technical%20Reports/STO-AG-300-V33/$$AG-300-V33-ALL.pdf) | 2020 | **NATO STO SCI-256 / USAF Test Pilot School Authors** (NATO Science and Technology Organization / USAF TPS) | ala fissa × medium/heavy heli & regional (3175-19000 kg) | simulazioni per preparare le prove di volo sperimentale; prove sperimentali di volo | università/centro di ricerca |
| [DOC-24](https://www.sjsu.edu/researchfoundation/docs/VFS_2021_Lopez.pdf) | 2021 | **Mark J. S. Lopez, Mark B. Tischler et al.** (Bell Textron / U.S. Army DEVCOM AvMC / SJSU (VFS Forum 77)) | ala fissa + ala rotante × medium/heavy heli & regional (3175-19000 kg) | prove sperimentali di volo; validazioni del simulatore rispetto ai dati di volo | azienda privata |
| [DOC-25](https://saemobilus.sae.org/papers/simulation-integration-laboratory-sail-testing-integrated-cockpit-fly-wire-sm-2022-cmplx-1157) | 2022 | **Leonardo Helicopters AW609 VMS & SaIL Team** (Leonardo Helicopters (SAE Technical Paper SM-2022-CMPLX-1157)) | ala fissa + ala rotante × medium/heavy heli & regional (3175-19000 kg) | simulazioni per preparare le prove di volo sperimentale; simulazioni per estrapolazione oltre a dove si arriva con i dati di volo | azienda privata |
| [DOC-26](https://arc.aiaa.org/doi/10.2514/6.2022-3036) | 2022 | **Kyle A. Pascioni, Michael E. Watts et al.** (NASA Langley Research Center & Joby Aviation (AIAA/CEAS Aeroacoustics)) | ala fissa + ala rotante × light GA / eVTOL / light heli (600-3175 kg) | prove sperimentali di volo; validazioni del simulatore rispetto ai dati di volo | azienda privata |
| [DOC-27](https://www.researchgate.net/publication/348241644_Full_Envelope_System_Identification_of_a_VTOL_Tailsitter_UAV) | 2020 | **Thomas Stastny, Roland Siegwart** (ETH Zurich Autonomous Systems Lab) | ala fissa + ala rotante × micro/mini drone (<25 kg) | prove sperimentali di volo; validazioni del simulatore rispetto ai dati di volo | università/centro di ricerca |
| [DOC-28](https://www.imavs.org/papers/2019/6.pdf) | 2019 | **Christophe De Wagter, Bart D. W. Remes et al.** (TU Delft Micro Air Vehicle Lab (IMAV 2019)) | ala fissa + ala rotante × micro/mini drone (<25 kg) | simulazioni per preparare le prove di volo sperimentale; prove sperimentali di volo | piccolo gruppo di lavoro o individuo |
