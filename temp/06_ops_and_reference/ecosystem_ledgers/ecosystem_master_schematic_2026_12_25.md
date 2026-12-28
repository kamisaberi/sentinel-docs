# Master Ecosystem Schematic: `sentinel-matrix`, `sentinel-lab`, `sentinel-fs`, `.spkg` & Option A

* **Author & Chief Systems Architect:** Kamran Saberifard
* **Affiliation:** Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran
* **Verified Baseline:** December 25, 2026 (Option A consolidated; real-world Docker suite `79–90` `PASS=12 FAIL=0 DRY_RUN=0`, `104 / 104` checks, `36 / 36` quorum; `blackbox-sentinel` `30 / 30` plugins hardened + `34` hardened module files, `6 / 6` CTest, `127 / 127` `TestModulesHardened` assertions; `xinfer-essential` `15 / 15` backends wired + `4` hardened plugins, `3 / 3` CTest; `blackbox-essential` hardened `gpio_relay`, `6 / 6` CTest; `sentinel-nexus` `CWE-22` closed + hardened extension deploy, `4 / 4` CTest; unified artifact proof catalog `12` `.spkg` + `.splugin` + `3` `.slab` + `2` `.spcap` + `2` `.blueprint` + snapshot + Forge ref + `.pshard` + `.aryopack` + PKI CA)

---

<!-- BEGIN PDF-DOWNLOADS-2026-12-25 -->

### Vector PDF Downloads (Native LaTeX / TikZ, December 25, 2026)

| Document | Scope | Download |
| :--- | :--- | :--- |
| **Combined Booklet (`all_ecosystem_schematics.pdf`)** | All three schematics in one multi-page vector PDF | [Download Combined PDF](pdf/all_ecosystem_schematics.pdf) |
| **Master Architecture (`01_master_ecosystem.pdf`)** | 6-Plane ecosystem, `sentinel-fs`, Option A cartridges, `30/30` plugins & `34` modules | [Download Diagram 1 PDF](pdf/01_master_ecosystem.pdf) |
| **Matrix & Artifact Map (`02_sentinel_matrix_connectivity.pdf`)** | `sentinel-matrix`, `23` `ObjectClass` paths, `.spkg`/`.slab`/`.spcap`/`.aryopack` bridges | [Download Diagram 2 PDF](pdf/02_sentinel_matrix_connectivity.pdf) |
| **Runtime & `.spkg` Sequence (`03_runtime_sequence.pdf`)** | End-to-end hot path, 4-way Merkle `.spkg` lifecycle, `P04` PQC & `sentinel-lab` | [Download Diagram 3 PDF](pdf/03_runtime_sequence.pdf) |

<!-- END PDF-DOWNLOADS-2026-12-25 -->
## 1. Core Architectural Designation (Four-Layer Separation + Signed Artifact Contract)

| Architectural Layer | Primary Responsibility | Authoritative Projects / Artifacts | Changes When Adding New Scenarios, Policies or Pillars? |
| :--- | :--- | :--- | :---: |
| **Ecosystem Core** *(Domain-Agnostic Hosts & Substrate)* | Ingress, inference (`15/15` targets), kernel drops, `30/30` hardened plugins, `34` hardened security modules, hybrid PQC transport, fleet control, CLI routing, and traversal-confined artifact resolution. | `blackbox-essential` (`6/6`), `xinfer-essential` (`3/3`), `blackbox-sentinel` (`6/6`, `127/127`), `sentinel-nexus` (`4/4`), `sentinel-fs` (`23` `ObjectClass` paths), `sentinel-soc-enterprise`, `sentinel-stack` (`aryo`), `xinfer-forge`. | **No** *(remains ABI-stable)* |
| **Century Pillar SDK** *(`P01–P100` + `F1–F15`)* | Mathematical & cryptographic contracts (ODE/PDE invariants, CBF `h(x) >= 0`, `kPillarRegistry`, `12` coupled RK4 twins, `P45` Shamir vault). | `/home/kami/sentinel-century-pillars/` (`/usr/local/include/century/*.hpp`), `sentinel-shamir-vault` CLI, `aryo-century` CLI plugin. | **Additive only** *(SDK header / RK4 twin)* |
| **Consolidated Flagship Cartridges** *(Option A Runtime Plugins)* | Authoritative Tier-1 wire enforcement compiled into five native `.so` plugins plus Core host wire dispatch (`95/95` wire pillars + `5` native pillars). | `ics-guard`, `ccsds-guard`, `net-guard`, `motion-guard`, `vision-guard` (`/usr/local/lib/blackbox/*_guard_dissector_plugin.so`). | **Yes** *(domain plugin logic & tests)* |
| **Signed Artifact & OTA Envelope** *(`.spkg` / `.splugin`)* | Zero-downtime signed delivery & air-gap portability across `6` typed kinds (`ebpf_vaccine`, `hot_rule`, `onnx_model`, `cbf_policy`, `ui_plugin`, `cartridge_release`). | `sentinel-artifact` (`ARYOSPKG` 4-way Merkle + Ed25519), `sentinel-plugin-pack` (`ARYOSPL1`, `0600` keygen), `nexus-rule-broadcaster`, `spkg.schema.json`. | **Yes** *(signed hot patches & OTA bundles)* |
| **Digital-Twin, Cyber-Range & Evaluation Plane** | Real-Docker orchestration (`01–90`), `570+` physical sensor profiles, `.pcap`/`.slab`/`.spcap` replay, `lab_plugins` fault catalogs, and qualification ledgers. | **`sentinel-matrix`**, **`sentinel-lab`**, **`sentinel-research-workbench`**, **`sentinel-cps-qual-v3`**, **`sentinel-docs`**. | **Yes** *(new scenario bundles & proof artifacts)* |

---

## 2. Master Ecosystem Schematic (December 25, 2026)

```mermaid
flowchart TB
    subgraph P0["PLANE 0 - PHYSICAL, VIRTUAL EDGE AND SYNTHETIC RANGE"]
        NIC["NIC / SmartNIC / DPU<br/>(XDP / AF_XDP / P01 Probe)"]
        BUS["OT / Space / Telecom / Vision Buses<br/>(Modbus, IEC-104, CCSDS, GTP-U, EtherCAT, CAN-FD, V4L2)"]
        TWIN["sentinel-matrix Twin Devices<br/>(mock_plc, device-runtime, apparatus-runtime, media/LiDAR)"]
    end

    subgraph P1["PLANE 1 - SOVEREIGN SUBSTRATE AND ARTIFACT FILESYSTEM"]
        SFS["sentinel-fs (23 ObjectClass Paths / 9 Families)<br/>libsentinelfs.so + CWE-22-Confined resolver.py<br/>spkg.schema.json + pack:// URI"]
        BBE["blackbox-essential (libblackbox.so.1, 6/6 CTest)<br/>AF_XDP UMEM - eBPF Drops - P01/P08/P11 - Hardened gpio_relay"]
        XIE["xinfer-essential (libxinfer.so.1, 3/3 CTest)<br/>15/15 Wired Backends - OpenVINO CPU - 4 Hardened Sec Plugins"]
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

    subgraph P3["PLANE 3 - APPLIANCE ENFORCEMENT (blackbox-sentinel, 6/6 CTest)"]
        SUP["PluginSupervisor (dispatch_core_pillars)<br/>10 Core Wire + 85 Flagship + 0xCA00U Veto"]
        MODS["30/30 Hardened Plugins + 34 Hardened Modules<br/>127/127 TestModulesHardened Assertions<br/>F1-F14 Correlator - NaN/Inf/OOB Fail-Closed"]
        PKG["Signed .spkg / .splugin Toolchain<br/>sentinel-artifact (ARYOSPKG 4-Way Merkle Ed25519)<br/>sentinel-plugin-pack (ARYOSPL1 0600) - P03/F15 Vaccine"]
    end

    subgraph P4["PLANE 4 - FLEET CONTROL, ENTERPRISE SOC AND FORGE"]
        NEXUS["sentinel-nexus (4/4 CTest, :50051/:9443/:19443)<br/>P04 Hybrid PQC - P07/P16 - C4/C5<br/>CWE-22 Closed - Hardened Ext Deploy - posix_spawnp"]
        ENT["sentinel-soc-enterprise<br/>FindSentinelEcosystem.cmake (5 Guards + Century SDK)"]
        FORGE["xinfer-forge (matrix-forge)<br/>beta-VAE (B4) - Pruning (B5) - INT8 PTQ"]
    end

    subgraph P5["PLANE 5 - ORCHESTRATION, CYBER-RANGE, LAB AND QUALIFICATION"]
        STACK["sentinel-stack (aryo Master CLI)<br/>aryo scenario / matrix / century / artifact"]
        MATRIX["sentinel-matrix (Cyber-Range)<br/>scenario_engine.py - 79-90 Docker (12/12, 104/104, 36/36)<br/>build_and_verify_artifact_catalog.py (All 9 Families)"]
        LAB["sentinel-lab<br/>14-Dim Evaluation - HIL/CBF/FDIA/Fuzzer<br/>lab_plugins JSON and posix_spawn Discovery"]
        WB["sentinel-research-workbench<br/>Enhanced Docker Twins (51-78) and .slab/.pcap Harvest"]
        QUAL["sentinel-cps-qual-v3 (50/50)<br/>Sentinel-50-CPS and 24/24 SHA-256 Sealed Artifacts"]
        DOCS["sentinel-docs (sync_docs.sh + Zensical)<br/>Harvests matrix, nexus, stack, 5 guards, SDK"]
    end

    NIC --> BBE
    BUS --> BBE
    TWIN --> BBE
    BBE --> SUP
    XIE --> MODS
    SDK --> G1 & G2 & G3 & G4 & G5 & SUP & ENT
    G1 & G2 & G3 & G4 & G5 --> SUP
    SUP --> MODS --> PKG
    PKG -->|"P03/F15 BPF / XDP"| BBE
    PKG -->|"Signed .spkg / .slab over P04 PQC"| NEXUS
    NEXUS --> ENT & FORGE
    FORGE -->|"INT8 ONNX / .spkg"| NEXUS

    SFS -->|"libsentinelfs.so + schemas"| SUP
    SFS -->|"libsentinelfs.so"| NEXUS
    SFS -->|"23 ObjectClass dirs and pack://"| MATRIX
    STACK -->|"aryo scenario / matrix"| MATRIX
    STACK -->|"aryo century"| SDK
    MATRIX -->|"mounts :ro Option A bins and libs"| TWIN
    MATRIX -->|"boots matrix-nexus and edge-01..03"| NEXUS
    MATRIX -->|"lab_plugins + sensor_attack_matrix"| LAB
    NEXUS -->|"REST /api/v1/sensors and /lab"| LAB
    WB -->|"clones 01-50 to 51-78"| SFS
    WB -->|"aryo scenario up / harvest"| MATRIX
    MATRIX -->|"JSON ledgers and proof artifacts"| QUAL
    LAB -->|"metrics and benchmarks"| QUAL
    MATRIX & NEXUS & STACK & SDK --> DOCS
```

---

## 3. Unified Artifact & `sentinel-matrix` Connectivity Map

```mermaid
flowchart LR
    subgraph ART["9 ObjectClass Families (23 Dirs in ~/.sentinel)"]
        A1[".spkg / .splugin<br/>(ARYOSPKG + ARYOSPL1, Ed25519)"]
        A2[".slab (0x534C4142)<br/>experiments, benchmarks, trajectories"]
        A3[".pcap / .spcap / .csv<br/>raw and signed captures"]
        A4[".onnx (+ .onnx.data)<br/>registry, calibrated, forge"]
        A5[".blueprint + scenario<br/>hardware, apparatus, tsn, 01-90"]
        A6[".aryopack + .pshard + PKI<br/>portability, P45 custody, root CA"]
    end

    SFS["sentinel-fs<br/>resolver.py (confined)<br/>spkg.schema.json"]
    TOOLS["Native Proof Toolchain<br/>sentinel-artifact - sentinel-plugin-pack<br/>nexus-rule-broadcaster - shamir-vault"]
    MAT["sentinel-matrix<br/>scenario_engine.py<br/>run_option_a_docker_suite.py<br/>build_and_verify_artifact_catalog.py"]
    NEX["sentinel-nexus<br/>handle_post_extension_deploy<br/>build_dynamic_extensions_json"]
    LAB["sentinel-lab<br/>14-Dim Evaluation"]
    DOCS["sentinel-docs<br/>03-binary-formats-spec.md<br/>06-ecosystem-schematic.md"]

    A1 & A2 & A3 & A4 & A5 & A6 --> SFS
    TOOLS -->|"sign, verify, tamper-reject"| A1 & A2 & A3 & A6
    MAT -->|"executes proof catalog"| TOOLS
    SFS -->|"ObjectClass + pack://"| MAT
    MAT -->|"boots 79-90 on 10.240.x.0/24"| NEX
    NEX -->|"REST /extensions/status and /deploy"| MAT
    NEX -->|"REST /sensors and /lab"| LAB
    MAT -->|"lab_plugins JSON"| LAB
    MAT & NEX & SFS --> DOCS
```

---

## 4. Runtime Hot Path & Signed `.spkg` Lifecycle Sequence

```mermaid
sequenceDiagram
    participant Dev as Authoring / Forge / Vaccine
    participant Pack as sentinel-artifact or plugin-pack
    participant FS as sentinel-fs (confined resolver.py)
    participant Nex as matrix-nexus (:15051/:19443)
    participant Edge as edge-01..03 (blackbox-sentinel)
    participant XDP as Kernel XDP / eBPF (P01, P03)
    participant Cart as Flagship .so (5) + Century SDK
    participant Lab as sentinel-lab (14-Dim Bench)

    Dev->>Pack: manifest + payload + source + test vector
    Pack->>Pack: 4-way Merkle SHA-256 + Ed25519 sign (0600 key)
    Pack->>FS: stage signed .spkg into spkg/staging then spkg/installed
    FS-->>Nex: expose catalog + ObjectClass::SpkgInstalled
    Nex->>Nex: validate magic (ARYOSPKG/ARYOSPL1), SHA-256, safe path
    Nex->>Edge: P04 Hybrid PQC gRPC control channel (3/3 quorum)
    Edge->>Edge: verify signature + reject 1-byte tamper
    Edge->>XDP: inject P03/F15 eBPF drop / vaccine
    XDP->>Cart: allowed frames -> Tier-1 check (under 120 ns, 0 B heap)
    Cart-->>Edge: verdict / 0xCA00U veto -> 30 plugins + 34 hardened modules
    Edge-->>Nex: .slab digest + alert JSON over P04 PQC
    Nex-->>Lab: telemetry / fault proxy JSON
```

---

## 5. Honest Verification & Remaining Backlog Snapshot (December 25, 2026)

| Component / Suite | Verified Standing | Notes / Remaining Debt |
| :--- | :---: | :--- |
| **`blackbox-sentinel`** | **`6 / 6` CTest (`0.33 sec`)** | `30 / 30` plugins hardened (`0` `THIN/SCAFFOLD`), `34` hardened modules, **`127 / 127` `TestModulesHardened` assertions**, hardened `sentinel-plugin-pack` & `nexus-rule-broadcaster`. Minor: `third_party/wasm3/source` not yet marked `SYSTEM` in `CMakeLists.txt`. |
| **`xinfer-essential`** | **`3 / 3` CTest (`0.01 sec`)** | `15 / 15` `Target` backends wired, `4` hardened/honest security/SHM plugins (`OpenSSL 3.5.5`, `OpenVINO 2024.0.0`). |
| **`blackbox-essential`** | **`6 / 6` CTest (`2.10 sec`)** | Real sysfs + honest fallback in `gpio_relay.cpp`; `libblackbox.so.1.0.0` installed. |
| **`sentinel-nexus`** | **`4 / 4` CTest (`0.02 sec`)** | `CWE-22` closed (`4/4` `HTTP 403`, `GET /` `HTTP 200` `93425` B), hardened `handle_post_extension_deploy()`, shell-free `/api/v1/sensors/fault` & `/live`, `NodeRegistry.cpp:37` cleared. Minor: `HttpServer.cpp:3161` `popen()`, `7` unused warnings (`746`, `4742–4837`). |
| **`sentinel-matrix` Option A Docker (`79–90`)** | **`12 / 12` (`104 / 104`, `36 / 36`)** | Zero image bloat; isolated `15051/19443/19444`; full `P45` Shamir lifecycle in Scenario `89`. |
| **Unified Artifact Proof Catalog** | **`26` checks (`12` `.spkg` + all families)** | `spkg.schema.json` populated; `resolver.py` traversal-confined; `pki/tpm` honestly empty (no physical TPM). |
| **Absent Local `L4` Solvers / Hardware** | **Not Claimed** | `Z3`, `dReal`, `Lean 4`, standalone zk-STARK prover, BlueField-3/IPU, TDX/SEV-SNP, QKD-014, TPM 2.0 chip, physical plant rigs. |
