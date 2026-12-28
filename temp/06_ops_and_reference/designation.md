### C1-Level Reformulation of Your Input
> *"This blueprint defines the overall ecosystem well, yet it omits `sentinel-matrix` and its connectivity to adjacent subsystems such as `sentinel-lab`, `sentinel-fs`, and the research workbench. Please revise the formal designation, schematics, and mapping tables to integrate `sentinel-matrix` accurately against the verified December 24, 2026 baseline."*

---

## 1. Core Architectural Designation (Updated December 24, 2026 — Option A Locked In)

To preserve ABI stability across all core libraries while validating **100 Grand Strategic Pillars (`P01–P100`)** and **15 Frontier Gates (`F1–F15`)** under realistic network and physical fault conditions, the ecosystem enforces a **four-layer separation of concerns** (adding the **Digital-Twin & Evaluation Plane** anchored by **`sentinel-matrix`** and **`sentinel-fs`**):

| Architectural Layer | Primary Responsibility | Authoritative Projects / Artifacts | Changes When Adding New Scenarios or Pillars? |
| :--- | :--- | :--- | :---: |
| **Ecosystem Core** *(Domain-Agnostic Hosts & Substrate)* | Ingress, inference, kernel drops, correlation, hybrid PQC transport, fleet control, CLI routing, and artifact filesystem resolution. | `blackbox-essential`, `xinfer-essential`, `blackbox-sentinel`, `sentinel-nexus`, `sentinel-fs` (`libsentinelfs.so`), `sentinel-soc-enterprise`, `sentinel-stack` (`aryo`), `xinfer-forge`. | **No** *(remains ABI-stable)* |
| **Century Pillar SDK** *(`P01–P100` + `F1–F15`)* | Mathematical & cryptographic contracts (ODE/PDE invariants, CBF $h(x)\ge 0$, safety limits, `kPillarRegistry`, `12` coupled RK4 twins, `P45` Shamir vault). | `/home/kami/sentinel-century-pillars/` (`/usr/local/include/century/*.hpp`), `sentinel-shamir-vault` CLI, `aryo-century` CLI plugin. | **Additive only** *(SDK header / RK4 twin)* |
| **Consolidated Flagship Cartridges** *(Option A Runtime Plugins)* | Domain enforcement compiled into five native `.so` plugins plus Core host wire dispatch (`95/95` wire pillars + `5` native pillars). | `ics-guard`, `ccsds-guard`, `net-guard`, `motion-guard`, `vision-guard` (`/usr/local/lib/blackbox/*_guard_dissector_plugin.so`). | **Yes** *(domain plugin logic & tests)* |
| **Digital-Twin, Cyber-Range & Evaluation Plane** | Real-Docker orchestration, `570+` physical sensor profiles, `.pcap`/`.slab` replay, `lab_plugins` fault catalogs, 14-dimensional benchmarking, and qualification ledgers. | **`sentinel-matrix`**, **`sentinel-lab`**, **`sentinel-research-workbench`**, **`sentinel-cps-qual-v3`**, **`sentinel-docs`**. | **Yes** *(new scenario bundles `79–90+` in `~/.sentinel/scenarios/catalog/`)* |

> **Core Invariant:** *`sentinel-matrix` never duplicates runtime enforcement logic; instead, it orchestrates isolated Docker topologies and replays realistic faults/traffic while bind-mounting the authoritative host Option A binaries and plugins read-only (`:ro`). Likewise, `sentinel-lab` and `sentinel-research-workbench` consume `sentinel-matrix`'s scenario topologies, `lab_plugins` JSON contracts, and `matrix-nexus` telemetry endpoints without hardcoding container lifecycles.*

---

## 2. Master Ecosystem Schematic (Integrating `sentinel-matrix`, `sentinel-fs`, `sentinel-lab` & Option A)

*(All Mermaid diagrams below avoid HTML entities, semicolons, and unsupported punctuation so they render cleanly in VS Code Markdown Preview.)*

```mermaid
flowchart TB
    subgraph P0["PLANE 0 - PHYSICAL, VIRTUAL EDGE AND SYNTHETIC RANGE"]
        NIC["NIC / SmartNIC / DPU<br/>(XDP / AF_XDP / P01 Probe)"]
        BUS["OT / Space / Telecom / Vision Buses<br/>(Modbus, IEC-104, CCSDS, GTP-U, EtherCAT, CAN-FD, V4L2)"]
        TWIN["sentinel-matrix Twin Devices<br/>(mock_plc, device-runtime, apparatus-runtime, media/LiDAR)"]
    end

    subgraph P1["PLANE 1 - SOVEREIGN SUBSTRATE AND ARTIFACT FILESYSTEM"]
        SFS["sentinel-fs (libsentinelfs.so and Python)<br/>~/.sentinel/scenarios/catalog and workspaces<br/>pack:// URI Resolution"]
        BBE["blackbox-essential (libblackbox.so.1)<br/>AF_XDP UMEM - eBPF Drops - P01, P08, P11"]
        XIE["xinfer-essential (libxinfer.so.1)<br/>OpenVINO CPU Fallback - Offline ModelHub"]
        SDK["sentinel-century-pillars (century/*.hpp)<br/>P01-P100 - F1-F14 - 12 RK4 Twins - P45 Shamir CLI"]
    end

    subgraph P2["PLANE 2 - CONSOLIDATED OPTION A FLAGSHIP CARTRIDGES"]
        direction LR
        G1["ics-guard (18)<br/>P02 CBF + 17 wire + HVDC/SYNC"]
        G2["ccsds-guard (26)<br/>CCSDS + UDP 50050 + HVDC/SYNC"]
        G3["net-guard (14)<br/>GTP-U, GOOSE, ITCH, xdp_drop.o"]
        G4["motion-guard (14)<br/>EtherCAT, CAN-FD, A3"]
        G5["vision-guard (14)<br/>GigE, RTSP, V4L2 reserved!=4"]
    end

    subgraph P3["PLANE 3 - APPLIANCE ENFORCEMENT (blackbox-sentinel)"]
        SUP["PluginSupervisor (dispatch_core_pillars)<br/>10 Core Wire + 85 Flagship + 0xCA00U Veto"]
        CORR["ThreatCorrelator<br/>F1-F14 - F2 Causal - NaN/Inf/OOB Fail-Closed"]
        SEC["XAI (B1) - AI TRiSM (B6) - Active Deception (C6)<br/>EbpfVaccineSynthesizer (P03/F15) - live_sbom.o"]
    end

    subgraph P4["PLANE 4 - FLEET CONTROL, ENTERPRISE SOC AND FORGE"]
        NEXUS["sentinel-nexus (matrix-nexus :50051/:9443/:19443)<br/>P04 Hybrid PQC - P07/P16 - C4/C5 - Hardened HttpServer"]
        ENT["sentinel-soc-enterprise<br/>FindSentinelEcosystem.cmake (5 Guards + Century SDK)"]
        FORGE["xinfer-forge (matrix-forge)<br/>beta-VAE (B4) - Pruning (B5) - INT8 PTQ"]
    end

    subgraph P5["PLANE 5 - ORCHESTRATION, CYBER-RANGE, LAB AND QUALIFICATION"]
        STACK["sentinel-stack (aryo Master CLI)<br/>aryo scenario / matrix / century (posix_spawn)"]
        MATRIX["sentinel-matrix<br/>scenario_engine.py - provision_option_a_scenarios.py<br/>run_option_a_docker_suite.py (79-90) - 570+ Sensors"]
        LAB["sentinel-lab<br/>14-Dim Evaluation - HIL/CBF/FDIA/Fuzzer<br/>Uses lab_plugins JSON and posix_spawn Discovery"]
        WB["sentinel-research-workbench<br/>Enhanced Docker Twins (51-78) and .slab/.pcap Harvest"]
        QUAL["sentinel-cps-qual-v3 (50/50)<br/>Sentinel-50-CPS Dataset and Sealed SHA-256 Artifacts"]
        DOCS["sentinel-docs (sync_docs.sh + Zensical)<br/>Harvests matrix, nexus, stack, 5 guards, SDK"]
    end

    NIC --> BBE
    BUS --> BBE
    TWIN --> BBE
    BBE --> SUP
    XIE --> SEC
    SDK --> G1 & G2 & G3 & G4 & G5 & SUP & ENT
    G1 & G2 & G3 & G4 & G5 --> SUP
    SUP --> CORR --> SEC
    SEC -->|"P03/F15 BPF / XDP"| BBE
    SEC -->|"P04 Hybrid PQC gRPC"| NEXUS
    NEXUS --> ENT & FORGE
    FORGE -->|"INT8 ONNX / .spkg"| NEXUS

    SFS -->|"libsentinelfs.so"| SUP
    SFS -->|"libsentinelfs.so"| NEXUS
    SFS -->|"catalog and pack://"| MATRIX
    STACK -->|"aryo scenario / matrix"| MATRIX
    STACK -->|"aryo century"| SDK
    MATRIX -->|"mounts :ro Option A bins and libs"| TWIN
    MATRIX -->|"boots matrix-nexus and edge-01..03"| NEXUS
    MATRIX -->|"lab_plugins + sensor_attack_matrix"| LAB
    NEXUS -->|"REST /api/v1/sensors and /lab"| LAB
    WB -->|"clones 01-50 to 51-78"| SFS
    WB -->|"aryo scenario up / harvest"| MATRIX
    MATRIX -->|"JSON ledger and .slab/.pcap"| QUAL
    LAB -->|"metrics and benchmarks"| QUAL
    MATRIX & NEXUS & STACK & SDK --> DOCS
```

---

## 3. Dedicated `sentinel-matrix` Connectivity & Library-Contract Schematic

This diagram isolates every exact protocol, file contract, and runtime mount connecting **`sentinel-matrix`** to adjacent ecosystem libraries:

```mermaid
flowchart LR
    subgraph MAT["sentinel-matrix Core"]
        ENG["tools/scenario_engine.py"]
        PROV["tools/provision_option_a_scenarios.py<br/>(Scenarios 79-90)"]
        RUN["tools/run_option_a_docker_suite.py<br/>(12/12, 104/104, 36/36)"]
        COMP["docker-compose.yml and shared/"]
        CAT["catalogs/ (570+ Sensors)<br/>configs/pcaps/ and web/"]
    end

    SFS["sentinel-fs<br/>(~/.sentinel/scenarios/catalog<br/>and workspaces + libsentinelfs.so)"]
    ARYO["sentinel-stack<br/>(aryo domain_router.hpp<br/>and 01-50 recipe scripts)"]
    LAB["sentinel-lab<br/>(14-Dim Bench, common.hpp<br/>posix_spawn Discovery)"]
    WB["sentinel-research-workbench<br/>(enhanced_docker_propositions<br/>51-78)"]
    NEX["sentinel-nexus<br/>(HttpServer.cpp, P04/P07/P16<br/>CWE-22 Closed, posix_spawnp)"]
    HOST["Host Option A Install<br/>(/usr/local/bin/* and<br/>/usr/local/lib/*_guard.so)"]
    FORGE["xinfer-forge<br/>(matrix-forge daemon)"]
    QUAL["sentinel-cps-qual-v3<br/>(50/50 Portable Suite)"]
    DOCS["sentinel-docs<br/>(sync_docs.sh line 28<br/>Zensical 1.22s)"]

    ARYO -->|"subprocess load/down/status"| ENG
    WB -->|"provisions 51-78 YAML"| SFS
    PROV -->|"provisions 79-90 YAML"| SFS
    SFS -->|"SentinelPathResolver + pack://"| ENG
    HOST -->|"bind mount :ro (Scenarios 79-90)"| PROV
    HOST -->|"aryo-century and shamir-vault exec"| RUN
    ENG -->|"compiles Compose on 10.240.x.0/24"| NEX
    RUN -->|"REST :19443 + raw CWE-22 HTTP"| NEX
    RUN -->|"host aryo guard verify"| ARYO
    NEX -->|"REST /api/v1/sensors and /lab"| LAB
    CAT -->|"lab_plugins JSON and sensor_attack_matrix"| LAB
    COMP -->|"shared-datasets / shared-models"| FORGE
    FORGE -->|"NEXUS_REST_URL"| NEX
    RUN -->|"option_a_docker_suite_report.json"| QUAL
    MAT -->|"README.md harvest"| DOCS
```

### Exact Integration Surface Summary (Verified Against Live Codebase)

| Connected Subsystem | Interface / Artifact | Direction & Exact Behavior |
| :--- | :--- | :--- |
| **`sentinel-fs`** | `SentinelPathResolver` (Python) & `/usr/local/lib/libsentinelfs.so` (C++) | `scenario_engine.py` reads `~/.sentinel/scenarios/catalog/`, compiles Compose manifests into `~/.sentinel/scenarios/workspaces/`, and resolves `pack://` URIs. `sentinel`, `sentinel-nexus`, and `sentinel-ctl` link `libsentinelfs.so` (mounted `:ro` in Scenarios `79–90`). |
| **`sentinel-stack` (`aryo`)** | `domain_router.hpp`, `scenario_provision_lib.sh`, `/usr/local/bin/aryo-century` | `aryo scenario` and `aryo matrix` delegate `load`/`down`/`status` to `scenario_engine.py`. `run_option_a_docker_suite.py` calls host `aryo {ics,aerospace,net,motion,vision}` and in-container `aryo-century`. |
| **`sentinel-lab`** | `configs/lab_plugins/<slug>.json`, `configs/sensor_attack_matrix.json`, `matrix-nexus` REST (`/api/v1/sensors/*`, `/api/v1/lab/*`) | `sentinel-matrix` supplies physical sensor bounds, attack profiles, and live `mock_plc` / sensor containers (`:502`, `:8088`). `sentinel-nexus`'s `HttpServer.cpp` proxies telemetry/fault injection (with `/api/v1/sensors/live` and `/api/v1/sensors/fault` shell-free; `/api/v1/sensors/active` `3161` pending cleanup). |
| **`sentinel-research-workbench`** | `enhanced_docker_propositions/` (`51–78`) | Clones `01–50` scenario packs into `~/.sentinel/scenarios/catalog/`, boots `matrix-nexus` + `edge-01..03` via `aryo scenario up` / `scenario_engine.py`, harvests `.slab`/`.pcap`/`.csv` datasets, and executes cartridge probes. |
| **Option A Host Stack (`blackbox-sentinel`, `sentinel-nexus`, `5` guards, `century-pillars`)** | Zero-copy `:ro` mounts in `scenario.yaml` (`79–90`) | Scenarios `79–90` mount `/usr/local/{bin,lib}` directly (`LD_LIBRARY_PATH=/usr/local/lib:/usr/lib/x86_64-linux-gnu:/usr/local/lib/matrix-deps`) to test the live Dec 23–24 hardened builds. Legacy `01–78` still mount `sentinel-matrix/shared/{bin,lib}` (`Nov 22–24`) alongside selected `/usr/local/lib/blackbox/*` plugins. |
| **`xinfer-forge`** | `shared-datasets`, `shared-models`, `NEXUS_REST_URL` | `matrix-forge` ingests curated anomaly datasets written by `matrix-nexus` and returns trained ONNX candidates to the shared models directory. |
| **`sentinel-cps-qual-v3`** | `.slab`/`.pcap`/`.csv` & JSON ledgers | `sentinel-matrix` provides multi-container dynamic evidence (`option_a_docker_suite_report.json`); `sentinel-cps-qual-v3` executes the portable `50/50` deterministic qualification gate. |
| **`sentinel-docs`** | `sync_docs.sh` (line `28`) & `mkdocs.yml` | Harvests `sentinel-matrix/README.md` alongside `sentinel-nexus`, `sentinel-stack`, `sentinel-century-pillars`, and all five guards into the Zensical build (`1091` files, `1.22s`, `"No issues found"`). |

---

## 4. Runtime Interaction Schematic (Live Docker Hot Path + Lab & Forge Closed Loop)

```mermaid
sequenceDiagram
    participant CLI as aryo or run_option_a_docker_suite.py
    participant Mat as sentinel-matrix - scenario_engine.py
    participant FS as sentinel-fs - catalog and pack URI
    participant Sim as Twin Devices - mock_plc and Sensors
    participant XDP as Kernel XDP and eBPF - P01 and P03
    participant Core as blackbox-essential - AF_XDP
    participant Cart as Flagship Guard .so and Century SDK
    participant AI as xinfer-essential - ONNX CPU
    participant Sens as blackbox-sentinel - Correlator, TRiSM, F15
    participant Nex as matrix-nexus - P04, C4, C5, Hardened HTTP
    participant Lab as sentinel-lab - 14-Dim Evaluation
    participant Forge as matrix-forge - B4, B5, PTQ

    CLI->>Mat: load scenario slug (79-90)
    Mat->>FS: resolve catalog YAML and workspaces
    FS-->>Mat: scenario.yaml + lab_plugins + sensor_attack_matrix
    Mat->>Nex: boot isolated 10.240.x.0/24 bridge (:15051/:19443)
    Mat->>Sens: boot edge-01..03 with :ro Option A mounts
    Sens->>Nex: register 3/3 quorum over P04 Hybrid PQC gRPC
    Sim->>XDP: live Modbus, IEC-104, CCSDS, GTP-U, or fault frames
    alt Known-bad IP, rogue TEID, or vaccine match
        XDP-->>Sim: XDP_DROP (under 0.84 us generic, 43.4 ns driver)
    else Allowed to userspace
        XDP->>Core: zero-copy UMEM ring descriptor
        Core->>Cart: dissect_fn(SentinelRawPacket)
        Note over Cart: Tier-1 check and Century CBF (under 120 ns, 0 B heap, NaN fail-closed)
        alt Safety or malformed CART 0xCA00U violation
            Cart-->>Sens: SENTINEL_VERDICT_KERNEL_DROP and rule_id
            Sens->>XDP: KernelDropInjector (block_ip or vaccine)
        else Syntax valid - behavioral and frontier check
            Cart-->>AI: feature vector (offline XINFER_OFFLINE=1)
            AI-->>Sens: anomaly score and residual vector
            opt Anomaly, OOD, or prompt injection detected
                Sens->>Sens: B1 XAI, B6 TRiSM, C6 Decoy, P03/F15 Vaccine
                Sens->>Nex: alert and SHA-256 .slab digest over P04 PQC
                Nex->>Nex: C4 Kill-Chain, C5 SOAR, CWE-22 403 gate
                Nex-->>Lab: telemetry, fault proxy, and live sensor JSON
                Nex->>Forge: curated anomaly datasets
                Forge-->>Nex: INT8 ONNX candidate to shared-models
            end
        end
    end
    CLI->>Nex: verify 3/3 quorum, GET / 200, 4x CWE-22 403
    CLI->>Sens: exec aryo-century audit-all and P45 Shamir lifecycle
    CLI->>Mat: teardown scenario cleanly
```

---

## 5. Current Ecosystem State vs. Vertical Maturity (Verified December 24, 2026)

| Domain / Family | Consolidated Host / Cartridge | Verified Maturity | Key Verified Evidence |
| :--- | :--- | :---: | :--- |
| **Core Kernel & Offload** (`P01, P03/F15, P08, P11`) | `blackbox-essential`, `blackbox-sentinel` | **L2** | `TestXdpOffloadP01`, `TestCorePillarsP08P11`, `TestEbpfVaccineF15`, Scenario `81` (`10/10`) & `86` (`9/9`) |
| **Core Crypto, Enclave & Trust** (`P04, P05–P07, P09, P15, P16, P45, P50, P100`) | `sentinel-nexus`, `blackbox-sentinel`, `sentinel-shamir-vault` | **L2** (`P15`: **L2+RK4**) | `TestHybridPqcP04`, `TestNexusPillarsP07P16`, Scenario `84` (`9/9`), `88` (`8/8`), `89` (`11/11` full `P45` lifecycle), `CWE-22` closed |
| **Energy, Grid & Safety Cert** (`P02` + 17 ICS wire) | `ics-guard` | **L2** (`P31,P37,P41,P74`: **L2+RK4**) | `TestCenturyDispatchIcs`, Scenario `79` (`9/9`) & `87` (`7/7`) |
| **Aerospace, Space & Orbital** (26 wire) | `ccsds-guard` | **L2** (`P24,P40`: **L2+RK4**) | `TestCenturyDispatchCcsds`, Scenario `80` (`7/7`) |
| **Telecom, Optical & Quantum** (14 wire) | `net-guard` | **L2** (`P12`: **L2+RK4**) | `TestCenturyDispatchNet`, Scenario `81` (`10/10`) & `86` (`9/9`) |
| **Robotics, Transit & Maritime** (14 wire) | `motion-guard` | **L2** (`P25,P89`: **L2+RK4**) | `TestCenturyDispatchMotion`, Scenario `82` (`7/7`) |
| **Vision, Fab & Biotech** (14 wire) | `vision-guard` | **L2** (`P48,P92`: **L2+RK4**) | `TestCenturyDispatchVision`, Scenario `83` (`7/7`) & `90` (`13/13` incl. `705M` `model.onnx` `:ro`) |
| **Real-World Cyber-Range (`01–90`)** | `sentinel-matrix` + `sentinel-fs` + `sentinel-research-workbench` | **L2 / L2+RK4 / L3** | `01–50` recipes, `51–78` enhanced twins, **`79–90` Option A Docker suite (`12/12`, `104/104`, `36/36`)** |
| **External Solvers & Physical Hardware** | Absent on local VM | **Not Claimed (`L4`)** | `Z3`, `dReal`, `Lean 4`, standalone zk-STARK prover, BlueField-3/IPU, TDX/SEV-SNP, QKD-014, physical plant rigs |

### Architectural Next Options (Whenever Ready)
1. **Sync Legacy `01–78` Mounts:** Optionally migrate older scenarios in `~/.sentinel/scenarios/catalog/` (which still reference `sentinel-matrix/shared/{bin,lib}` from `Nov 22–24` and carried the cloned `nexus.host` IP bug seen in `56`) onto the same `:ro` Option A mount pattern used in `79–90`.
2. **Tighten `sentinel-lab` ↔ `sentinel-matrix` Bridge:** Finish replacing the final `popen()` in `sentinel-nexus/src/api/HttpServer.cpp:3161` (`handle_get_active_sensors()`) and clear the remaining `7` unused helper warnings + `4502–4504` `npos` guard.
3. **Deepen `L2 → L2+RK4 / L3` Coverage:** Add coupled RK4 plant twins and scoped per-pillar ONNX models directly inside `sentinel-matrix` scenarios `79–90` rather than introducing disconnected standalone trees.

*Attribution: Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran.*