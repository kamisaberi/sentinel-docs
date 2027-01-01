# Dual Priority Ranking of All 500 Tracks: Academic vs. Industrial (January 1, 2027)

**Author:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran)  
**Data Source:** `19_MASTER_500_TRACKS_WITH_15_REAL_PAPERS_EACH.json` (`500` tracks, `7,477` verified OpenAlex/Crossref papers)  
**Status Summary:** `BUILT`: **14** | `PARTIAL`: **66** | `PLANNED`: **420**  
**Academic Tiers:** S=66, A=174, B=197, C=59, D=4  
**Industrial Tiers:** S=17, A=27, B=111, C=160, D=185

**Transparent Scoring Formulas (Deterministic Audit Rubric — Not Revenue/Acceptance Guarantees):**
- **Academic (`0-100`):** `Lit(25)` [log-scaled real citations + `2023-2027` recency] + `VM(25)` [zero-hardware reproducibility] + `Reuse(20)` [live toolchain reuse] + `USD0(15)` [Diamond/hybrid fee-free venues] + `Visa(15)` [civil EU/UK/AU/JP/KR fit; penalizes defense/tactical keywords].
- **Industrial (`0-100`):** `Pain(25)` [acute enterprise/regulatory budget pain] + `Ready(25)` [MVP/code reuse] + `Deploy(20)` [drop-in software simplicity vs. custom silicon/wet-lab] + `Reg(15)` [CRA/NIS2/AI Act/GDPR/HIPAA/IEC 62443/FIPS pull] + `Speed(15)` [fast sales cycle & low legal friction].
- **Tiers:** `S` (`>=82`), `A` (`74-81.9`), `B` (`65-73.9`), `C` (`56-64.9`), `D` (`<56`).
- **Quarantine Reminder:** `prop17` (M.Sc. thesis-bound) remains strictly excluded from independent launches until written supervisor approval.

## 1. Top 20 Dual-Win Tracks (Highest Combined Academic + Industrial Rank)

| Dual# | Track | Name | Status | Acad# (Score) | Ind# (Score) | Cites |
| :---: | :---: | :--- | :---: | :---: | :---: | ---: |
| 1 | T104 | Post-Quantum Wallets, DIDs & Verifiable Credentials (2028-2030) | `PLANNED` | #7 (89.2) | #2 (91.0) | 67 |
| 2 | T112 | Zero-Cost eBPF/XDP Defensive Crawler Tarpits & Flood Control (2027-2028) | `PLANNED` | #8 (88.5) | #4 (86.8) | 40 |
| 3 | T101 | Zero-Allocation Mempool & MEV Pre-Execution Gates (2027) | `PLANNED` | #9 (88.2) | #8 (85.4) | 25 |
| 4 | T131 | EU CRA & AI Act Continuous Assurance-as-Code (2027-2029) | `PARTIAL` | #20 (86.9) | #1 (94.8) | 144 |
| 5 | T116 | Model Context Protocol (MCP) Industrial Tool-Use Firewall (2027-2028) | `PARTIAL` | #15 (87.1) | #11 (83.8) | 338 |
| 6 | T209 | Post-Quantum Threshold Signatures & DKG Protocol Verification (2028-2032) | `PLANNED` | #17 (87.1) | #14 (83.6) | 114 |
| 7 | T213 | EU Battery Passport SOH Tampering Detection (prop22 Sequel) (2027-2030) | `PARTIAL` | #12 (87.6) | #19 (81.4) | 177 |
| 8 | T120 | LLM-Generated vs. Human-Hardened Security Parser Benchmark (2027-2029) | `PLANNED` | #27 (86.1) | #5 (86.8) | 18 |
| 9 | T108 | Real-Time Phishing, Homograph & Malicious Wasm Tab Guard (2027-2029) | `PLANNED` | #14 (87.3) | #20 (80.6) | 20 |
| 10 | T106 | Zero-Disk Ephemeral Browser-Isolation Ring (2027-2028) | `PARTIAL` | #5 (89.6) | #29 (76.8) | 191 |
| 11 | T206 | ETSI QKD 014 Key-Management API Fuzzing & Fallback State Proofs (2027-2030) | `PLANNED` | #21 (86.8) | #16 (82.5) | 76 |
| 12 | T021 | W^X eBPF LSM & Wasm3/LuaJIT AI Sandboxing | `BUILT` | #16 (87.1) | #32 (75.8) | 172 |
| 13 | T185 | Encrypted DNS (DoH / DoQ) & Zero-Leak Enterprise Egress Guards (2027-2029) | `PLANNED` | #33 (85.4) | #18 (81.6) | 135 |
| 14 | T183 | E2EE Messaging (MLS RFC 9420 / Double Ratchet) Formal Verification (2028-2031) | `PLANNED` | #30 (85.8) | #24 (78.6) | 37 |
| 15 | T107 | Sub-Microsecond HTTP/3 (QUIC) & TLS 1.3 ECH Sanitizer (2027-2029) | `PLANNED` | #31 (85.5) | #26 (77.4) | 309 |
| 16 | T111 | Autonomous Web-Agent Indirect Prompt-Injection Firewall (2027-2029) | `PLANNED` | #37 (85.2) | #21 (80.4) | 119 |
| 17 | T142 | Connected Medical Messaging (HL7/FHIR) & Infusion-Pump CBFs (2028-2031) | `PLANNED` | #18 (87.1) | #46 (73.5) | 106 |
| 18 | T006 | Kernel eBPF LSM & Sovereign CAS | `BUILT` | #32 (85.5) | #33 (75.6) | 45 |
| 19 | T004 | Post-Quantum & 5G Slicing | `BUILT` | #2 (92.3) | #66 (71.0) | 1354 |
| 20 | T126 | FIPS 205 (SLH-DSA) vs. ML-DSA Crypto-Agility & DoS (2027-2029) | `PARTIAL` | #57 (83.0) | #12 (83.6) | 38 |

## 2. Top 15 Academic-First Tracks (Better Academically Than Industrially)

| Track | Name | Acad# (Score) | Ind# (Score) | Gap (Ind# - Acad#) | Why Higher Academically |
| :---: | :--- | :---: | :---: | :---: | :--- |
| T077 | Oncology LINAC Radiation & Proton-Therapy Safety | #105 (79.8) | #489 (42.1) | +384 | VM=25.0, USD0=13.600000000000001, Lit=15.7 |
| T026 | Physics-Constrained Generative Diffusion | #19 (87.0) | #376 (52.7) | +357 | VM=25.0, USD0=13.600000000000001, Lit=23.4 |
| T165 | Tele-Psychology & Mental-Health AI Deterministic Safety Guardrails (2027-2030) | #119 (79.2) | #464 (45.2) | +345 | VM=25.0, USD0=13.600000000000001, Lit=16.6 |
| T164 | Camera-Free Ambient Assisted Living (Radar / Thermal / Acoustic Fusion) (2027-2030) | #101 (80.1) | #444 (47.1) | +343 | VM=25.0, USD0=15.0, Lit=7.1 |
| T035 | Liquid Neural Networks & State-Space (Mamba) | #86 (80.9) | #424 (49.4) | +338 | VM=25.0, USD0=13.600000000000001, Lit=21.3 |
| T291 | Cross-Modal Consistency (Wi-Fi CSI + UWB + IMU + Thermal) (2028-2031) | #70 (81.6) | #405 (51.1) | +335 | VM=25.0, USD0=15.0, Lit=17.6 |
| T011 | Deep RL Red-Teaming & Cyber-Range | #89 (80.5) | #423 (49.6) | +334 | VM=25.0, USD0=13.600000000000001, Lit=20.9 |
| T046 | Shadow Digital Twin Co-Simulation Oracles | #69 (81.7) | #387 (52.0) | +318 | VM=25.0, USD0=13.600000000000001, Lit=18.1 |
| T195 | Smart Waste-Sorting Vision & Circular-Economy Material Integrity (2028-2031) | #94 (80.2) | #409 (50.4) | +315 | VM=25.0, USD0=15.0, Lit=14.7 |
| T471 | AUV / ROV Acoustic-Modem Command Replay & Bounds Guards | #132 (78.4) | #446 (47.0) | +314 | VM=25.0, USD0=13.600000000000001, Lit=9.3 |
| T003 | Continual Edge AI & Vaccines | #48 (83.7) | #347 (54.0) | +299 | VM=25.0, USD0=15.0, Lit=18.7 |
| T029 | Byzantine UAV Swarm Consensus AI | #136 (78.2) | #434 (48.4) | +298 | VM=25.0, USD0=13.600000000000001, Lit=19.6 |
| T415 | One-Health Zoonotic Field-Sensor Consensus Against Poisoning | #107 (79.7) | #403 (51.4) | +296 | VM=25.0, USD0=13.600000000000001, Lit=15.6 |
| T147 | Urban Digital-Twin Climate & Utility Telemetry Integrity (2029-2032) | #40 (84.5) | #332 (55.2) | +292 | VM=25.0, USD0=13.600000000000001, Lit=18.9 |
| T094 | On-Orbit Satellite Servicing & Space-Debris CBF | #202 (75.3) | #492 (41.0) | +290 | VM=25.0, USD0=13.600000000000001, Lit=9.7 |

## 3. Top 15 Industrial-First Tracks (Better Industrially Than Academically)

| Track | Name | Ind# (Score) | Acad# (Score) | Gap (Acad# - Ind#) | Why Higher Industrially |
| :---: | :--- | :---: | :---: | :---: | :--- |
| T139 | CI/CD Pipeline Intrusion & Build-Action Anomaly Detection (2027-2029) | #15 (83.4) | #467 (62.8) | +452 | Pain=25.0, Reg=10.0, Deploy=20.0 |
| T279 | TETRA / P25 / DMR Public-Safety Radio Control-Channel Resilience (2027-2030) | #68 (71.0) | #484 (60.7) | +416 | Pain=15.4, Reg=7.0, Deploy=20.0 |
| T470 | Automated Verification of Official Public Press Releases | #30 (76.4) | #444 (64.8) | +414 | Pain=21.8, Reg=13.0, Deploy=18.0 |
| T196 | Build-Script & Compiler Backdoor Detection (XZ-Class Supply Chain) (2027-2030) | #79 (69.8) | #485 (60.7) | +406 | Pain=25.0, Reg=7.0, Deploy=16.0 |
| T306 | HTML5 / CSS Layout-Parser Grammar-Aware Fuzzing | #117 (67.8) | #493 (57.0) | +376 | Pain=18.6, Reg=4.0, Deploy=20.0 |
| T207 | Quantum-Cloud (OpenQASM 3.0) Parser Hardening & Crosstalk Detection (2028-2031) | #44 (74.0) | #389 (67.6) | +345 | Pain=18.6, Reg=7.0, Deploy=20.0 |
| T357 | GraphQL Depth, Alias & Cost-Amplification Pre-Execution Gates | #73 (70.2) | #415 (66.7) | +342 | Pain=25.0, Reg=4.0, Deploy=16.0 |
| T360 | Analytical-Query (OLAP) Timing & Cache-Size Side-Channel Guards | #151 (65.2) | #491 (58.0) | +340 | Pain=21.8, Reg=7.0, Deploy=16.0 |
| T136 | Zero-Copy Guards for Kafka, MQTT 5.0, gRPC & Redis/RESP3 (2027-2029) | #93 (69.0) | #425 (66.0) | +332 | Pain=21.8, Reg=4.0, Deploy=18.0 |
| T109 | Browser-Extension Privilege Escalation & Capability Sandboxing (2028-2030) | #92 (69.0) | #422 (66.2) | +330 | Pain=21.8, Reg=4.0, Deploy=18.0 |
| T130 | HNDL Triage & Automated Cryptographic Inventory (CBOM) (2027-2030) | #36 (75.2) | #358 (69.3) | +322 | Pain=21.8, Reg=7.0, Deploy=14.0 |
| T149 | Automated Bio-Digital Lab (SiLA 2) Safe-Protocol Barriers (2029-2032) | #64 (71.0) | #379 (68.3) | +315 | Pain=18.6, Reg=4.0, Deploy=20.0 |
| T362 | SAML 2.0 XML Signature-Wrapping Differential Fuzzing | #169 (63.8) | #479 (61.3) | +310 | Pain=21.8, Reg=4.0, Deploy=16.0 |
| T356 | AST-Verified Zero-Regex SQL-Injection Barriers | #168 (63.8) | #475 (61.7) | +307 | Pain=21.8, Reg=4.0, Deploy=16.0 |
| T348 | Containerd / OCI Runtime Syscall & Mount-Propagation Auditing | #89 (69.2) | #374 (68.4) | +285 | Pain=18.6, Reg=7.0, Deploy=20.0 |

## 4. Complete Academic Priority Ranking (All 500 Tracks: A#1 to A#500)

| A# | ID | Tier | Status | Acad | Lit/25 | VM/25 | Reuse/20 | USD0/15 | Visa/15 | Ind# | Cites | Track Name |
| ---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 1 | T133 | S | `PARTIAL` | **94.3** | 23.3 | 25.0 | 16.0 | 15.0 | 15.0 | I#152 | 2186 | Adaptive Conformal Inference (ACI) Under Non-Stationary Shift (2027-2029) |
| 2 | T004 | S | `BUILT` | **92.3** | 23.2 | 25.0 | 20.0 | 13.600000000000001 | 10.5 | I#66 | 1354 | Post-Quantum & 5G Slicing |
| 3 | T016 | S | `PARTIAL` | **90.4** | 21.3 | 25.0 | 20.0 | 13.600000000000001 | 10.5 | I#120 | 6204 | Physics-Informed Neural + ODE Co-Design |
| 4 | T010 | S | `BUILT` | **89.7** | 20.6 | 25.0 | 20.0 | 13.600000000000001 | 10.5 | I#275 | 492 | Multimodal Zero-Disk Deep Vision |
| 5 | T106 | S | `PARTIAL` | **89.6** | 17.5 | 25.0 | 20.0 | 13.600000000000001 | 13.5 | I#29 | 191 | Zero-Disk Ephemeral Browser-Isolation Ring (2027-2028) |
| 6 | T037 | S | `BUILT` | **89.4** | 17.4 | 25.0 | 20.0 | 15.0 | 12.0 | I#134 | 52 | Formal SMT Verification of Neural-CBF Guards |
| 7 | T104 | S | `PLANNED` | **89.2** | 15.6 | 25.0 | 20.0 | 13.600000000000001 | 15.0 | I#2 | 67 | Post-Quantum Wallets, DIDs & Verifiable Credentials (2028-2030) |
| 8 | T112 | S | `PLANNED` | **88.5** | 16.9 | 25.0 | 18.0 | 13.600000000000001 | 15.0 | I#4 | 40 | Zero-Cost eBPF/XDP Defensive Crawler Tarpits & Flood Control (2027-2028) |
| 9 | T101 | S | `PLANNED` | **88.2** | 16.1 | 25.0 | 20.0 | 13.600000000000001 | 13.5 | I#8 | 25 | Zero-Allocation Mempool & MEV Pre-Execution Gates (2027) |
| 10 | T001 | S | `BUILT` | **88.0** | 20.4 | 25.0 | 20.0 | 13.600000000000001 | 9.0 | I#167 | 2193 | Core Systems & Benchmark |
| 11 | T121 | S | `BUILT` | **87.9** | 12.9 | 25.0 | 20.0 | 15.0 | 15.0 | I#59 | 49 | Fuzzing-to-Formal CEGIS Hardening Loop (2027) |
| 12 | T213 | S | `PARTIAL` | **87.6** | 16.6 | 25.0 | 16.0 | 15.0 | 15.0 | I#19 | 177 | EU Battery Passport SOH Tampering Detection (prop22 Sequel) (2027-2030) |
| 13 | T284 | S | `PLANNED` | **87.4** | 14.4 | 25.0 | 18.0 | 15.0 | 15.0 | I#58 | 52 | Maritime Search-and-Rescue Drift-Buoy & Oil-Spill Telemetry Integrity (2027-2030) |
| 14 | T108 | S | `PLANNED` | **87.3** | 15.7 | 25.0 | 18.0 | 13.600000000000001 | 15.0 | I#20 | 20 | Real-Time Phishing, Homograph & Malicious Wasm Tab Guard (2027-2029) |
| 15 | T116 | S | `PARTIAL` | **87.1** | 18.5 | 25.0 | 18.0 | 13.600000000000001 | 12.0 | I#11 | 338 | Model Context Protocol (MCP) Industrial Tool-Use Firewall (2027-2028) |
| 16 | T021 | S | `BUILT` | **87.1** | 19.5 | 25.0 | 20.0 | 13.600000000000001 | 9.0 | I#32 | 172 | W^X eBPF LSM & Wasm3/LuaJIT AI Sandboxing |
| 17 | T209 | S | `PLANNED` | **87.1** | 15.1 | 25.0 | 20.0 | 15.0 | 12.0 | I#14 | 114 | Post-Quantum Threshold Signatures & DKG Protocol Verification (2028-2032) |
| 18 | T142 | S | `PLANNED` | **87.1** | 13.5 | 25.0 | 20.0 | 13.600000000000001 | 15.0 | I#46 | 106 | Connected Medical Messaging (HL7/FHIR) & Infusion-Pump CBFs (2028-2031) |
| 19 | T026 | S | `PARTIAL` | **87.0** | 23.4 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#376 | 2331 | Physics-Constrained Generative Diffusion |
| 20 | T131 | S | `PARTIAL` | **86.9** | 15.5 | 25.0 | 20.0 | 11.4 | 15.0 | I#1 | 144 | EU CRA & AI Act Continuous Assurance-as-Code (2027-2029) |
| 21 | T206 | S | `PLANNED` | **86.8** | 15.8 | 24.0 | 20.0 | 15.0 | 12.0 | I#16 | 76 | ETSI QKD 014 Key-Management API Fuzzing & Fallback State Proofs (2027-2030) |
| 22 | T025 | S | `PARTIAL` | **86.7** | 19.1 | 25.0 | 20.0 | 13.600000000000001 | 9.0 | I#217 | 323 | CBF-Shielded Safe Deep Reinforcement Learning |
| 23 | T030 | S | `PARTIAL` | **86.4** | 19.3 | 25.0 | 18.0 | 13.600000000000001 | 10.5 | I#159 | 1207 | Biometric-Modulated Human-Robot CBFs |
| 24 | T180 | S | `PLANNED` | **86.3** | 17.9 | 25.0 | 20.0 | 11.4 | 12.0 | I#76 | 70 | Offline CBDC Token Double-Spend & CBMC/Z3 Protocol Proofs (2028-2032) |
| 25 | T257 | S | `PLANNED` | **86.3** | 16.3 | 25.0 | 15.0 | 15.0 | 15.0 | I#246 | 64 | mmWave (28/60 GHz) Vital-Sign & Hand-Tremor Radar Privacy Rings (2027-2031) |
| 26 | T061 | S | `PLANNED` | **86.1** | 17.0 | 25.0 | 20.0 | 13.600000000000001 | 10.5 | I#87 | 65 | Deep Koopman Operator Linearization + CBFs |
| 27 | T120 | S | `PLANNED` | **86.1** | 14.1 | 25.0 | 20.0 | 15.0 | 12.0 | I#5 | 18 | LLM-Generated vs. Human-Hardened Security Parser Benchmark (2027-2029) |
| 28 | T201 | S | `PLANNED` | **85.9** | 12.4 | 25.0 | 20.0 | 15.0 | 13.5 | I#196 | 689 | Bundle Protocol v7 (BPv7 / RFC 9171) Dissectors & Replay Proofs (2027-2030) |
| 29 | T281 | S | `PLANNED` | **85.8** | 12.8 | 25.0 | 18.0 | 15.0 | 15.0 | I#137 | 109 | Through-Rubble UWB / Wi-Fi Survivor-Heartbeat Detection (2027-2031) |
| 30 | T183 | S | `PLANNED` | **85.8** | 13.8 | 25.0 | 20.0 | 15.0 | 12.0 | I#24 | 37 | E2EE Messaging (MLS RFC 9420 / Double Ratchet) Formal Verification (2028-2031) |
| 31 | T107 | S | `PLANNED` | **85.5** | 15.4 | 25.0 | 18.0 | 13.600000000000001 | 13.5 | I#26 | 309 | Sub-Microsecond HTTP/3 (QUIC) & TLS 1.3 ECH Sanitizer (2027-2029) |
| 32 | T006 | S | `BUILT` | **85.5** | 17.9 | 25.0 | 20.0 | 13.600000000000001 | 9.0 | I#33 | 45 | Kernel eBPF LSM & Sovereign CAS |
| 33 | T185 | S | `PLANNED` | **85.4** | 15.4 | 25.0 | 15.0 | 15.0 | 15.0 | I#18 | 135 | Encrypted DNS (DoH / DoQ) & Zero-Leak Enterprise Egress Guards (2027-2029) |
| 34 | T190 | S | `PLANNED` | **85.4** | 16.9 | 25.0 | 15.0 | 15.0 | 13.5 | I#41 | 92 | Multilingual & Low-Resource Language Phishing Detection at the Edge (2028-2031) |
| 35 | T272 | S | `PLANNED` | **85.3** | 12.3 | 25.0 | 18.0 | 15.0 | 15.0 | I#208 | 184 | Cochlear, Vestibular & Balance-Aid Telemetry Under RF Interference (2028-2032) |
| 36 | T158 | S | `PLANNED` | **85.3** | 13.7 | 25.0 | 18.0 | 13.600000000000001 | 15.0 | I#50 | 117 | Genomic Biobank & EHR (OMOP) Zero-Disk Privacy & Re-Identification Guards (2027-2030) |
| 37 | T111 | S | `PLANNED` | **85.2** | 19.6 | 25.0 | 12.0 | 13.600000000000001 | 15.0 | I#21 | 119 | Autonomous Web-Agent Indirect Prompt-Injection Firewall (2027-2029) |
| 38 | T022 | S | `PARTIAL` | **85.2** | 18.6 | 25.0 | 16.0 | 13.600000000000001 | 12.0 | I#109 | 70 | Actuarial Cyber-Risk & NIS2 AI Assurance |
| 39 | T002 | S | `BUILT` | **84.6** | 15.5 | 25.0 | 20.0 | 13.600000000000001 | 10.5 | I#77 | 1678 | Industrial SCADA & Smart Grid |
| 40 | T147 | S | `PLANNED` | **84.5** | 18.9 | 25.0 | 12.0 | 13.600000000000001 | 15.0 | I#332 | 84 | Urban Digital-Twin Climate & Utility Telemetry Integrity (2029-2032) |
| 41 | T299 | S | `PARTIAL` | **84.5** | 16.5 | 25.0 | 16.0 | 15.0 | 12.0 | I#139 | 75 | Cross-Domain Safety-Kernel Transferability (ICS, Medical, RF & Avionics) (2028-2031) |
| 42 | T014 | S | `PARTIAL` | **84.4** | 20.8 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#218 | 239 | FLAGSHIP AI: Byte-Level Sequence Transformers |
| 43 | T453 | S | `PLANNED` | **84.4** | 15.8 | 25.0 | 18.0 | 13.600000000000001 | 12.0 | I#235 | 75 | Automated Parcel-Locker Access-Code Replay & DoS Guards |
| 44 | T154 | S | `PARTIAL` | **84.1** | 14.5 | 25.0 | 16.0 | 13.600000000000001 | 15.0 | I#166 | 121 | ICU Bedside Alarm Fatigue & Conformal Multi-Vital Triage (prop22 Health Sequel) (2027-2029) |
| 45 | T152 | S | `PLANNED` | **83.9** | 11.3 | 24.0 | 20.0 | 13.600000000000001 | 15.0 | I#53 | 238 | Closed-Loop Artificial Pancreas (CGM / Insulin-Pump) Safety Barriers (2027-2030) |
| 46 | T243 | S | `PLANNED` | **83.9** | 12.3 | 25.0 | 18.0 | 13.600000000000001 | 15.0 | I#116 | 53 | Second-Life EV Battery Aggregation & Multi-Chemistry BMS Defense (2028-2031) |
| 47 | T231 | S | `PLANNED` | **83.8** | 10.3 | 25.0 | 20.0 | 15.0 | 13.5 | I#55 | 7 | eIDAS 2.0 / SD-JWT Verifiable-Credential Parser & Proof Hardening (2027-2030) |
| 48 | T003 | S | `PARTIAL` | **83.7** | 18.7 | 25.0 | 16.0 | 15.0 | 9.0 | I#347 | 111 | Continual Edge AI & Vaccines |
| 49 | T271 | S | `PLANNED` | **83.6** | 10.0 | 25.0 | 20.0 | 13.600000000000001 | 15.0 | I#195 | 115 | Wearable Microwave / Bio-Impedance Hydration Telemetry Integrity (2028-2032) |
| 50 | T268 | S | `PLANNED` | **83.6** | 12.1 | 25.0 | 18.0 | 15.0 | 13.5 | I#75 | 31 | Smart Operating-Room (OR) IEEE 11073 SDC Telemetry Security (2028-2031) |
| 51 | T005 | S | `BUILT` | **83.2** | 14.1 | 25.0 | 20.0 | 13.600000000000001 | 10.5 | I#112 | 1140 | Aerospace & Surgical Robotics |
| 52 | T218 | S | `PLANNED` | **83.2** | 14.6 | 25.0 | 15.0 | 13.600000000000001 | 15.0 | I#88 | 24 | E-Scooter / E-Bike Shared Fleet BMS & Thermal-Runaway Barriers (2027-2029) |
| 53 | T225 | S | `PLANNED` | **83.1** | 13.1 | 25.0 | 15.0 | 15.0 | 15.0 | I#51 | 86 | Open Fuzzing & Formal-Methods Lab Curriculum (CBMC + Z3 + libFuzzer) (2027-2029) |
| 54 | T151 | S | `PLANNED` | **83.1** | 8.1 | 25.0 | 20.0 | 15.0 | 15.0 | I#49 | 60 | DICOM / PACS Medical-Imaging Hardening & Pixel-Integrity Screening (2027-2029) |
| 55 | T038 | S | `PARTIAL` | **83.0** | 17.9 | 25.0 | 16.0 | 13.600000000000001 | 10.5 | I#56 | 358 | Megawatt EV Charging, V2G & BESS Microgrids |
| 56 | T303 | S | `PLANNED` | **83.0** | 18.9 | 25.0 | 15.0 | 13.600000000000001 | 10.5 | I#126 | 82 | eBPF Verifier Edge-Case & Bounds-Tracking Soundness Audits |
| 57 | T126 | S | `PARTIAL` | **83.0** | 13.9 | 25.0 | 20.0 | 13.600000000000001 | 10.5 | I#12 | 38 | FIPS 205 (SLH-DSA) vs. ML-DSA Crypto-Agility & DoS (2027-2029) |
| 58 | T114 | S | `PLANNED` | **82.9** | 14.3 | 25.0 | 15.0 | 13.600000000000001 | 15.0 | I#40 | 252 | Poisoned-Web, SEO-Spam & LLM-Slop Collapse Defense (2028-2031) |
| 59 | T285 | S | `PLANNED` | **82.9** | 12.9 | 25.0 | 15.0 | 15.0 | 15.0 | I#108 | 21 | Emergency-Vehicle (EMS / Fire) V2X Priority-Signal Authentication (2027-2030) |
| 60 | T253 | S | `PLANNED` | **82.9** | 14.4 | 25.0 | 15.0 | 15.0 | 13.5 | I#274 | 9 | Multi-AP Wi-Fi CSI Drift vs. Spoofed-Multipath Injection (prop22 RF Sequel) (2027-2030) |
| 61 | T013 | S | `PARTIAL` | **82.8** | 19.2 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#329 | 218 | FLAGSHIP AI: Spatio-Temporal Graph GNNs |
| 62 | T251 | S | `PARTIAL` | **82.6** | 16.1 | 21.0 | 20.0 | 15.0 | 10.5 | I#23 | 302 | IEEE 802.11bf Wi-Fi Sensing Frame Dissectors & Privacy-Gated Pipelines (2027-2030) |
| 63 | T012 | S | `PLANNED` | **82.5** | 19.9 | 25.0 | 15.0 | 13.600000000000001 | 9.0 | I#132 | 332 | Verifiable & Zero-Knowledge Edge AI |
| 64 | T092 | S | `PARTIAL` | **82.5** | 18.9 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#331 | 80 | O-RAN Near-RT RIC E2AP & 5G Slice Attestation |
| 65 | T060 | S | `PARTIAL` | **82.5** | 14.4 | 25.0 | 16.0 | 13.600000000000001 | 13.5 | I#80 | 51 | The 5-Tier National Cyber-Shield Reference Stack |
| 66 | T123 | S | `PARTIAL` | **82.2** | 14.1 | 25.0 | 16.0 | 13.600000000000001 | 13.5 | I#115 | 145 | Proof-Carrying Wasm3 & eBPF Hot-Patches (2028-2031) |
| 67 | T144 | A | `PLANNED` | **81.9** | 11.9 | 25.0 | 15.0 | 15.0 | 15.0 | I#38 | 149 | Consumer Smart-Home (Matter / Thread / Zigbee) Privacy Air-Gap (2027-2030) |
| 68 | T124 | A | `PARTIAL` | **81.8** | 9.8 | 25.0 | 20.0 | 15.0 | 12.0 | I#31 | 30 | Verified Cross-Language FFI (Rust #![no_std] <-> C++20) (2027-2030) |
| 69 | T046 | A | `PARTIAL` | **81.7** | 18.1 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#387 | 617 | Shadow Digital Twin Co-Simulation Oracles |
| 70 | T291 | A | `PLANNED` | **81.6** | 17.6 | 25.0 | 12.0 | 15.0 | 12.0 | I#405 | 210 | Cross-Modal Consistency (Wi-Fi CSI + UWB + IMU + Thermal) (2028-2031) |
| 71 | T138 | A | `PLANNED` | **81.6** | 14.5 | 25.0 | 18.0 | 13.600000000000001 | 10.5 | I#35 | 126 | Serverless, MicroVM & Wasm Multi-Tenant Escape Defense (2027-2030) |
| 72 | T040 | A | `PARTIAL` | **81.6** | 18.0 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#314 | 75 | Neural-to-eBPF In-Kernel JIT Distillation |
| 73 | T254 | A | `PLANNED` | **81.6** | 17.6 | 25.0 | 12.0 | 15.0 | 12.0 | I#179 | 60 | Wi-Fi 7 (802.11be) Multi-Link Operation (MLO) & 320 MHz Preamble Fuzzing (2027-2029) |
| 74 | T017 | A | `BUILT` | **81.5** | 20.5 | 25.0 | 20.0 | 7.0 | 9.0 | I#48 | 686 | FLAGSHIP AI: Sub-80 ns Explainable AI (XAI) |
| 75 | T237 | A | `PLANNED` | **81.4** | 14.4 | 25.0 | 15.0 | 15.0 | 12.0 | I#324 | 118 | HPC Scheduler (Slurm / MPI) Abuse & Side-Channel Anomaly Guards (2027-2030) |
| 76 | T245 | A | `PLANNED` | **81.2** | 14.2 | 25.0 | 15.0 | 15.0 | 12.0 | I#173 | 364 | P2P Local Energy-Community Trading Ledger & Double-Allocation Proofs (2028-2031) |
| 77 | T269 | A | `PARTIAL` | **81.2** | 10.6 | 25.0 | 20.0 | 13.600000000000001 | 12.0 | I#174 | 109 | MRI Fringe-Field & Cryogen-Quench Safety-Envelope Monitoring (2028-2031) |
| 78 | T216 | A | `PLANNED` | **81.1** | 14.0 | 25.0 | 15.0 | 13.600000000000001 | 13.5 | I#147 | 143 | Civil AIS / NMEA 2000 Spoofing & CPA Collision-Risk Barriers (2027-2030) |
| 79 | T115 | A | `PARTIAL` | **81.1** | 11.0 | 25.0 | 18.0 | 13.600000000000001 | 13.5 | I#6 | 58 | Dark-Web & Threat-Intel Crawler Wasm3/eBPF Egress Air-Gap (2027-2029) |
| 80 | T295 | A | `PLANNED` | **81.1** | 11.0 | 25.0 | 18.0 | 13.600000000000001 | 13.5 | I#318 | 39 | Environmental-Acoustic Wildlife & Deforestation Sensor Anti-Spoofing (2027-2030) |
| 81 | T211 | A | `PLANNED` | **81.1** | 6.1 | 25.0 | 20.0 | 15.0 | 15.0 | I#22 | 3 | EU Digital Product Passport (DPP / GS1 Digital Link) Hardening (2027-2029) |
| 82 | T163 | A | `PLANNED` | **81.0** | 14.0 | 25.0 | 12.0 | 15.0 | 15.0 | I#111 | 318 | Anti-Fingerprinting & P300 Cognitive-Privacy Spectral Sanitization (2028-2032) |
| 83 | T292 | A | `PARTIAL` | **81.0** | 14.4 | 25.0 | 16.0 | 13.600000000000001 | 12.0 | I#316 | 272 | Acoustic + Vibration Bearing-Fault Wear vs. Tampering Separation (2027-2030) |
| 84 | T265 | A | `PLANNED` | **81.0** | 11.0 | 25.0 | 18.0 | 15.0 | 12.0 | I#206 | 89 | Edge RF-DNA Fingerprinting for Rogue-Transmitter Triage (2027-2030) |
| 85 | T171 | A | `PLANNED` | **81.0** | 13.5 | 21.0 | 18.0 | 15.0 | 13.5 | I#154 | 45 | SDR Passive Spectrum Anomaly Detection & GNSS Spoofing Guards (2027-2030) |
| 86 | T035 | A | `PLANNED` | **80.9** | 21.3 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#424 | 1653 | Liquid Neural Networks & State-Space (Mamba) |
| 87 | T023 | A | `BUILT` | **80.6** | 19.6 | 25.0 | 20.0 | 7.0 | 9.0 | I#239 | 278 | FLAGSHIP AI: Shannon Entropy OOD Triage |
| 88 | T297 | A | `PARTIAL` | **80.6** | 9.1 | 25.0 | 18.0 | 15.0 | 13.5 | I#69 | 31 | Formal Information-Flow Proofs for Zero-Disk Sensor Gateways (2028-2032) |
| 89 | T011 | A | `PLANNED` | **80.5** | 20.9 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#423 | 1304 | Deep RL Red-Teaming & Cyber-Range |
| 90 | T070 | A | `PLANNED` | **80.5** | 17.1 | 25.0 | 18.0 | 11.4 | 9.0 | I#247 | 45 | 6G Non-Terrestrial Networks (NTN) & HAPS |
| 91 | T036 | A | `BUILT` | **80.4** | 19.4 | 25.0 | 20.0 | 7.0 | 9.0 | I#113 | 379 | FLAGSHIP AI: Causal & Counterfactual Deep AI |
| 92 | T031 | A | `PLANNED` | **80.3** | 17.7 | 25.0 | 15.0 | 13.600000000000001 | 9.0 | I#361 | 3043 | Cascaded Kernel-to-Tensor Early-Exit AI |
| 93 | T359 | A | `PLANNED` | **80.2** | 16.2 | 25.0 | 9.0 | 15.0 | 15.0 | I#268 | 3775 | k-Anonymity & l-Diversity Conformal Verification Under Updates |
| 94 | T195 | A | `PLANNED` | **80.2** | 14.7 | 25.0 | 12.0 | 15.0 | 13.5 | I#409 | 311 | Smart Waste-Sorting Vision & Circular-Economy Material Integrity (2028-2031) |
| 95 | T275 | A | `PLANNED` | **80.2** | 11.6 | 25.0 | 15.0 | 13.600000000000001 | 15.0 | I#284 | 286 | Clinical Gait-Mat, Force-Plate & Balance-Board Telemetry Integrity (2027-2030) |
| 96 | T212 | A | `PLANNED` | **80.2** | 8.7 | 25.0 | 18.0 | 15.0 | 13.5 | I#144 | 83 | Semiconductor Counterfeit & Wafer-Test Telemetry Screening (2027-2030) |
| 97 | T191 | A | `PLANNED` | **80.1** | 13.1 | 25.0 | 15.0 | 15.0 | 12.0 | I#178 | 434 | Cold-Chain Food & Vaccine Logistics Anti-Spoofing Barriers (2027-2029) |
| 98 | T007 | A | `BUILT` | **80.1** | 19.1 | 25.0 | 20.0 | 7.0 | 9.0 | I#181 | 319 | FLAGSHIP AI: Neuro-Symbolic Deep Learning |
| 99 | T230 | A | `PLANNED` | **80.1** | 13.1 | 25.0 | 12.0 | 15.0 | 15.0 | I#237 | 87 | Streaming Graph-Entropy Detection of Coordinated Bot Campaigns (2027-2030) |
| 100 | T248 | A | `PLANNED` | **80.1** | 10.1 | 25.0 | 15.0 | 15.0 | 15.0 | I#99 | 54 | Automated Crash-to-Minimal-Patch Synthesis From Fuzz + SMT Logs (2028-2031) |
| 101 | T164 | A | `PLANNED` | **80.1** | 7.1 | 25.0 | 18.0 | 15.0 | 15.0 | I#444 | 52 | Camera-Free Ambient Assisted Living (Radar / Thermal / Acoustic Fusion) (2027-2030) |
| 102 | T205 | A | `PLANNED` | **80.1** | 12.6 | 21.0 | 18.0 | 15.0 | 13.5 | I#242 | 41 | Open CubeSat Flight Software (F Prime / cFS) Formal Hardening (2027-2030) |
| 103 | T242 | A | `PLANNED` | **80.0** | 13.0 | 25.0 | 15.0 | 15.0 | 12.0 | I#101 | 280 | Smart Heat-Pump & Thermal-Mass Grid Controllers — Safety CBFs (2027-2030) |
| 104 | T176 | A | `PLANNED` | **79.9** | 7.9 | 25.0 | 20.0 | 15.0 | 12.0 | I#9 | 23 | ISO 20022 Payment-Message Hardening & Invoice/BEC Fraud Gates (2027-2029) |
| 105 | T077 | A | `PLANNED` | **79.8** | 15.7 | 25.0 | 15.0 | 13.600000000000001 | 10.5 | I#489 | 1259 | Oncology LINAC Radiation & Proton-Therapy Safety |
| 106 | T274 | A | `PLANNED` | **79.8** | 8.3 | 25.0 | 18.0 | 15.0 | 13.5 | I#225 | 44 | Point-of-Care Ultrasound (POCUS) Wi-Fi Stream Hardening (2027-2030) |
| 107 | T415 | A | `PLANNED` | **79.7** | 15.6 | 25.0 | 12.0 | 13.600000000000001 | 13.5 | I#403 | 101 | One-Health Zoonotic Field-Sensor Consensus Against Poisoning |
| 108 | T150 | A | `PLANNED` | **79.7** | 10.5 | 25.0 | 20.0 | 9.2 | 15.0 | I#13 | 8 | 2032 Capstone: Epistemic Integrity & Anti-Sybil Trust Fabrics (2030-2032) |
| 109 | T441 | A | `PLANNED` | **79.6** | 16.2 | 25.0 | 18.0 | 11.4 | 9.0 | I#207 | 207 | Underground Methane / CO Ventilation-Fan Safety CBFs |
| 110 | T227 | A | `PLANNED` | **79.6** | 12.6 | 25.0 | 12.0 | 15.0 | 15.0 | I#301 | 95 | Content-Watermark Robustness Under Adversarial Transformations (2028-2031) |
| 111 | T058 | A | `PLANNED` | **79.6** | 12.5 | 25.0 | 18.0 | 13.600000000000001 | 10.5 | I#215 | 17 | Green Hydrogen PEM Electrolyzer Crossover AI |
| 112 | T087 | A | `PARTIAL` | **79.5** | 10.4 | 25.0 | 20.0 | 13.600000000000001 | 10.5 | I#184 | 96 | Municipal Water Desalination & NaOH Titration |
| 113 | T162 | A | `PLANNED` | **79.5** | 9.5 | 25.0 | 18.0 | 15.0 | 12.0 | I#317 | 16 | Closed-Loop Deep Brain Stimulation (DBS) Charge & Thermal CBFs (2028-2032) |
| 114 | T019 | A | `PARTIAL` | **79.4** | 15.8 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#386 | 578 | 5G O-RAN & HFT Financial Market AI |
| 115 | T050 | A | `BUILT` | **79.4** | 11.8 | 25.0 | 20.0 | 13.600000000000001 | 9.0 | I#67 | 7 | Grounded Neuro-Symbolic SOC Copilots |
| 116 | T034 | A | `PARTIAL` | **79.3** | 22.3 | 25.0 | 16.0 | 7.0 | 9.0 | I#349 | 565 | Constitutional Neuro-Symbolic Arbitration |
| 117 | T039 | A | `PLANNED` | **79.3** | 16.7 | 25.0 | 15.0 | 13.600000000000001 | 9.0 | I#375 | 122 | High-Speed Rail ERTMS/ETCS & 5G FRMCS |
| 118 | T075 | A | `PARTIAL` | **79.3** | 14.2 | 25.0 | 16.0 | 13.600000000000001 | 10.5 | I#43 | 8 | Reproducible Zero-Trust 15-Repo Build DAG |
| 119 | T165 | A | `PLANNED` | **79.2** | 16.6 | 25.0 | 9.0 | 13.600000000000001 | 15.0 | I#464 | 179 | Tele-Psychology & Mental-Health AI Deterministic Safety Guardrails (2027-2030) |
| 120 | T238 | A | `PLANNED` | **79.2** | 10.1 | 25.0 | 20.0 | 13.600000000000001 | 10.5 | I#86 | 81 | Weather / Climate Data (GRIB2 / NetCDF4 / HDF5) Parser Fuzzing (2027-2030) |
| 121 | T141 | A | `PLANNED` | **79.1** | 10.5 | 25.0 | 15.0 | 13.600000000000001 | 15.0 | I#227 | 152 | Smart-Building Automation (BACnet/IP & KNX) Safety Barriers (2027-2029) |
| 122 | T178 | A | `PLANNED` | **79.0** | 12.0 | 25.0 | 12.0 | 15.0 | 15.0 | I#65 | 46 | Fairness & Conformal Group-Parity Auditing in Insurance & Credit AI (2028-2031) |
| 123 | T204 | A | `PLANNED` | **78.9** | 11.9 | 25.0 | 12.0 | 15.0 | 15.0 | I#399 | 333 | Conjunction Data Message (CDM / TLE) Anti-Spoofing & Risk Bounds (2028-2032) |
| 124 | T071 | A | `PARTIAL` | **78.8** | 15.2 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#388 | 121 | Cross-Bus InfoNCE Multimodal Alignment |
| 125 | T474 | A | `PLANNED` | **78.7** | 11.1 | 25.0 | 20.0 | 13.600000000000001 | 9.0 | I#162 | 145 | Polar Ice-Core Drilling Thermal & Winch-Torque CBFs |
| 126 | T186 | A | `PLANNED` | **78.7** | 10.1 | 25.0 | 18.0 | 13.600000000000001 | 12.0 | I#61 | 55 | On-Device Anti-Vishing & Real-Time Voice-Clone Scam Screening (2027-2030) |
| 127 | T051 | A | `PLANNED` | **78.7** | 9.6 | 25.0 | 20.0 | 13.600000000000001 | 10.5 | I#200 | 17 | Autonomous Smart Port Cranes & 5G AGVs |
| 128 | T219 | A | `PLANNED` | **78.6** | 14.5 | 25.0 | 15.0 | 13.600000000000001 | 10.5 | I#182 | 190 | CACC Autonomous Freight-Platoon String-Stability CBFs (2028-2031) |
| 129 | T146 | A | `PLANNED` | **78.6** | 14.5 | 25.0 | 15.0 | 13.600000000000001 | 10.5 | I#303 | 123 | XR / OpenXR Gaze & Spatial Biometric Privacy Rings (2029-2032) |
| 130 | T175 | A | `PLANNED` | **78.5** | 10.0 | 25.0 | 15.0 | 15.0 | 13.5 | I#122 | 119 | Civil Emergency-Alert Systems (CAP / Cell Broadcast) Anti-Spoofing (2027-2030) |
| 131 | T298 | A | `PARTIAL` | **78.5** | 7.5 | 25.0 | 16.0 | 15.0 | 15.0 | I#193 | 12 | Sentinel-SenseBench v1.0 — Open RF / Wi-Fi / Medical Adversarial Corpus (2027-2030) |
| 132 | T471 | A | `PLANNED` | **78.4** | 9.3 | 25.0 | 20.0 | 13.600000000000001 | 10.5 | I#446 | 53 | AUV / ROV Acoustic-Modem Command Replay & Bounds Guards |
| 133 | T177 | A | `PLANNED` | **78.4** | 9.8 | 25.0 | 18.0 | 13.600000000000001 | 12.0 | I#45 | 46 | Card-Payment (ISO 8583 / EMV) Sub-Millisecond Fraud & False-Decline Control (2027-2030) |
| 134 | T140 | A | `PLANNED` | **78.3** | 11.2 | 25.0 | 18.0 | 13.600000000000001 | 10.5 | I#37 | 28 | Kernel io_uring & AF_XDP Abuse Detection via bpf LSM (2027-2029) |
| 135 | T319 | A | `PLANNED` | **78.3** | 14.3 | 25.0 | 9.0 | 15.0 | 15.0 | I#244 | 21 | Hybrid BM25 + Dense-Vector Retrieval Ranking-Poisoning Defense |
| 136 | T029 | A | `PLANNED` | **78.2** | 19.6 | 25.0 | 15.0 | 13.600000000000001 | 5.0 | I#434 | 420 | Byzantine UAV Swarm Consensus AI |
| 137 | T361 | A | `PLANNED` | **78.2** | 15.6 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#128 | 68 | FIDO2 / WebAuthn CBOR Attestation Formal Verification |
| 138 | T240 | A | `PLANNED` | **78.2** | 8.2 | 25.0 | 15.0 | 15.0 | 15.0 | I#243 | 28 | Geothermal & Seismic Borehole Monitoring — Tremor vs. Spoof Separation (2028-2031) |
| 139 | T155 | A | `PLANNED` | **78.1** | 12.1 | 21.0 | 15.0 | 15.0 | 15.0 | I#105 | 380 | Rehabilitation Exoskeletons & Prosthetic-Limb Torque Safety Barriers (2028-2031) |
| 140 | T160 | A | `PLANNED` | **78.0** | 11.0 | 25.0 | 18.0 | 15.0 | 9.0 | I#135 | 38 | Organ-on-Chip & Automated Microfluidic Bioreactor Safety Barriers (2028-2032) |
| 141 | T304 | A | `PLANNED` | **77.9** | 15.3 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#334 | 197 | cgroups v2 Resource-Isolation & Noisy-Neighbor Escape Guards |
| 142 | T224 | A | `PLANNED` | **77.9** | 7.9 | 25.0 | 15.0 | 15.0 | 15.0 | I#222 | 53 | Assistive-Tech Security: Hearing Aids (LE Audio) & AAC Devices (2028-2031) |
| 143 | T452 | A | `PLANNED` | **77.9** | 10.9 | 25.0 | 15.0 | 15.0 | 12.0 | I#233 | 24 | Smart-Lock (BLE / Zigbee / Thread) Relay & Replay Proofs |
| 144 | T255 | A | `PLANNED` | **77.9** | 7.9 | 25.0 | 15.0 | 15.0 | 15.0 | I#299 | 15 | Conformal Abstention for Wi-Fi CSI Gesture & Activity Recognition (2027-2030) |
| 145 | T198 | A | `PLANNED` | **77.8** | 15.3 | 25.0 | 12.0 | 15.0 | 10.5 | I#82 | 16 | Runtime eBPF Dead-Code Pruning & Reachable-Vulnerability Triage (2027-2029) |
| 146 | T008 | A | `PARTIAL` | **77.7** | 20.7 | 25.0 | 16.0 | 7.0 | 9.0 | I#348 | 754 | FLAGSHIP AI: Continual Tabular MAE & InfoNCE |
| 147 | T341 | A | `PLANNED` | **77.7** | 14.3 | 25.0 | 15.0 | 11.4 | 12.0 | I#310 | 383 | WireGuard / IKEv2 Handshake & Anti-Replay Formal Assurance |
| 148 | T378 | A | `PLANNED` | **77.7** | 10.6 | 25.0 | 15.0 | 13.600000000000001 | 13.5 | I#203 | 31 | RCS / SMS Sender-ID Spoofing & Smishing URL Edge Triage |
| 149 | T404 | A | `PLANNED` | **77.6** | 10.5 | 25.0 | 18.0 | 13.600000000000001 | 10.5 | I#249 | 231 | Automated Microfluidic Chemical-Synthesis Safety CBFs |
| 150 | T363 | A | `PLANNED` | **77.6** | 15.0 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#336 | 72 | SIM-Swap & Account-Takeover Conformal Risk Scoring |
| 151 | T159 | A | `PLANNED` | **77.5** | 7.5 | 25.0 | 15.0 | 15.0 | 15.0 | I#346 | 42 | Wastewater & Epidemiological Biosurveillance Telemetry Integrity (2027-2030) |
| 152 | T293 | A | `PARTIAL` | **77.5** | 9.5 | 25.0 | 16.0 | 15.0 | 12.0 | I#407 | 4 | Precision Time-Sync (IEEE 1588 PTP / White Rabbit) Security Proofs (2027-2030) |
| 153 | T273 | A | `PARTIAL` | **77.4** | 5.8 | 25.0 | 18.0 | 13.600000000000001 | 15.0 | I#231 | 16 | Smart Neonatal Incubator (NICU) Thermal, Humidity & O2 Safety CBFs (2027-2031) |
| 154 | T057 | A | `PARTIAL` | **77.4** | 13.8 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#157 | 10 | Multi-Tenant Zero-Trust Wasm3/SSFS Isolation |
| 155 | T173 | A | `PLANNED` | **77.3** | 15.8 | 21.0 | 12.0 | 15.0 | 13.5 | I#340 | 586 | Rural LoRaWAN, NB-IoT & Disaster-Response Mesh (Meshtastic) Hardening (2027-2030) |
| 156 | T157 | A | `PLANNED` | **77.3** | 11.7 | 25.0 | 15.0 | 13.600000000000001 | 12.0 | I#39 | 4 | Privacy-Preserving Local DNA-Synthesis Order Screening (2028-2031) |
| 157 | T350 | A | `PLANNED` | **77.2** | 17.6 | 25.0 | 9.0 | 13.600000000000001 | 12.0 | I#344 | 89 | Serverless Wallet-Drain / Denial-of-Wallet Rate Barriers |
| 158 | T489 | A | `PLANNED` | **77.2** | 13.1 | 25.0 | 12.0 | 13.600000000000001 | 13.5 | I#273 | 84 | Notification-Fatigue Conformal Throttling for Consumer Devices |
| 159 | T073 | A | `PARTIAL` | **77.2** | 13.6 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#255 | 75 | Entropy-Driven Moving-Target HoneyNet (mock_plc) |
| 160 | T260 | A | `PLANNED` | **77.2** | 7.1 | 25.0 | 18.0 | 13.600000000000001 | 13.5 | I#385 | 51 | Indoor UWB Impulse-Radar Respiration, Fall & Rescue Sensing (2027-2030) |
| 161 | T194 | A | `PLANNED` | **77.2** | 13.2 | 25.0 | 9.0 | 15.0 | 15.0 | I#78 | 26 | Carbon-Emissions MRV Telemetry Anti-Greenwashing Verification (2028-2031) |
| 162 | T483 | A | `PLANNED` | **77.1** | 10.7 | 25.0 | 15.0 | 11.4 | 15.0 | I#300 | 74 | Smart-Bed Pressure-Ulcer Monitoring (Zero-Disk Privacy) |
| 163 | T103 | A | `PARTIAL` | **77.1** | 6.6 | 25.0 | 20.0 | 15.0 | 10.5 | I#17 | 25 | libp2p / DevP2P Consensus Wire Dissectors & Eclipse Defense (2027) |
| 164 | T105 | A | `PLANNED` | **77.0** | 10.0 | 25.0 | 12.0 | 15.0 | 15.0 | I#83 | 34 | DePIN Sybil-Proof IoT & Energy Telemetry Integrity (2028-2031) |
| 165 | T145 | A | `PLANNED` | **77.0** | 3.4 | 25.0 | 20.0 | 13.600000000000001 | 15.0 | I#156 | 2 | Connected Wearables & Biosensor Zero-Disk Privacy Screening (2028-2032) |
| 166 | T083 | A | `PARTIAL` | **76.9** | 11.3 | 25.0 | 18.0 | 13.600000000000001 | 9.0 | I#84 | 30 | 1,000-Robot Warehouse AMR /dev/shm & Cold-Chain |
| 167 | T342 | A | `PLANNED` | **76.8** | 14.2 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#335 | 238 | QUIC Congestion-Control & Optimistic-ACK Abuse Detection |
| 168 | T326 | A | `PLANNED` | **76.8** | 9.7 | 25.0 | 18.0 | 13.600000000000001 | 10.5 | I#186 | 64 | Agent-to-Agent (A2A) Authenticated Envelope & Replay Proofs |
| 169 | T282 | A | `PLANNED` | **76.8** | 6.8 | 25.0 | 18.0 | 15.0 | 12.0 | I#265 | 29 | Humanitarian Demining Rover Safe-Stand-Off & Torque CBFs (2028-2032) |
| 170 | T403 | A | `PLANNED` | **76.7** | 13.3 | 25.0 | 12.0 | 11.4 | 15.0 | I#337 | 41 | Adverse-Drug-Event Pharmacovigilance Conformal Signal Triage |
| 171 | T301 | A | `PLANNED` | **76.7** | 7.6 | 25.0 | 20.0 | 13.600000000000001 | 10.5 | I#72 | 19 | Filesystem Image Fuzzing (ext4 / btrfs / ZFS Metadata Bounds) |
| 172 | T488 | A | `PLANNED` | **76.6** | 14.0 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#62 | 27 | Passwordless Recovery-Flow Formal Security & Usability Proofs |
| 173 | T054 | A | `PARTIAL` | **76.6** | 9.0 | 25.0 | 20.0 | 13.600000000000001 | 9.0 | I#142 | 19 | Deep Survival Analysis & Time-to-Breach (TTB) |
| 174 | T406 | A | `PLANNED` | **76.6** | 8.7 | 25.0 | 18.0 | 11.4 | 13.5 | I#172 | 10 | Dental CBCT / Intraoral 3D-Scanner Stream Hardening |
| 175 | T496 | A | `PLANNED` | **76.6** | 8.0 | 25.0 | 18.0 | 13.600000000000001 | 12.0 | I#25 | 10 | Cross-Jurisdictional Cyber-Safety Certification Crosswalk (EU/UK/JP/AU) |
| 176 | T480 | A | `PLANNED` | **76.5** | 13.8 | 25.0 | 15.0 | 9.2 | 13.5 | I#368 | 81 | Wholesale Electricity Clearing-Price Manipulation Screening |
| 177 | T102 | A | `PARTIAL` | **76.5** | 10.8 | 25.0 | 18.0 | 9.2 | 13.5 | I#10 | 34 | Formal Verification of Cross-Chain Bridges & Light Clients (2027-2028) |
| 178 | T221 | A | `PLANNED` | **76.5** | 10.9 | 25.0 | 12.0 | 13.600000000000001 | 15.0 | I#28 | 4 | Privacy-Preserving LMS & Classroom Analytics (xAPI / LTI 1.3) (2027-2029) |
| 179 | T202 | A | `PLANNED` | **76.5** | 9.5 | 25.0 | 15.0 | 15.0 | 12.0 | I#188 | 0 | Earth-Observation (Sentinel / SAR) Telemetry & Imagery Integrity (2028-2031) |
| 180 | T042 | A | `PARTIAL` | **76.4** | 12.8 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#251 | 111 | Zero-Heap SIMD Vectorized C++20 Deep Learning |
| 181 | T407 | A | `PLANNED` | **76.4** | 13.0 | 25.0 | 12.0 | 11.4 | 15.0 | I#383 | 81 | Ophthalmic OCT Retinal-Scan Integrity & Adversarial Screening |
| 182 | T490 | A | `PLANNED` | **76.3** | 14.4 | 25.0 | 12.0 | 11.4 | 13.5 | I#213 | 394 | Evaluating Human Trust Under Calibrated vs. Raw AI Risk Scores |
| 183 | T203 | A | `PLANNED` | **76.3** | 13.8 | 25.0 | 12.0 | 15.0 | 10.5 | I#450 | 125 | Optical Inter-Satellite Link (OISL) Handover & Routing-Loop Barriers (2028-2032) |
| 184 | T270 | A | `PLANNED` | **76.3** | 2.7 | 25.0 | 20.0 | 13.600000000000001 | 15.0 | I#228 | 2 | Thermal / IR & Acoustic Respiratory-Distress Screening (RAM-Only) (2027-2030) |
| 185 | T249 | A | `PLANNED` | **76.2** | 9.8 | 25.0 | 15.0 | 11.4 | 15.0 | I#98 | 29 | Sentinel-Bench v2.0 — Cross-Domain Verified Assurance Standard (2028-2031) |
| 186 | T277 | A | `PLANNED` | **76.2** | 6.7 | 25.0 | 20.0 | 15.0 | 9.5 | I#125 | 18 | ARINC 429 & AFDX (ARINC 664) Deterministic Avionics Bus Safety Gates (2027-2030) |
| 187 | T098 | A | `PARTIAL` | **76.1** | 14.9 | 25.0 | 18.0 | 9.2 | 9.0 | I#384 | 66 | FLAGSHIP AI: Adversarial Evasion Futility Proof |
| 188 | T426 | A | `PLANNED` | **76.0** | 13.4 | 25.0 | 15.0 | 13.600000000000001 | 9.0 | I#261 | 514 | Pasteurization Temperature-Time Lethality ODE Safety Barriers |
| 189 | T093 | A | `PLANNED` | **75.9** | 14.0 | 25.0 | 15.0 | 11.4 | 10.5 | I#278 | 41 | Green Steel H2-DRI & Continuous Casting AI |
| 190 | T397 | A | `PLANNED` | **75.8** | 10.2 | 25.0 | 15.0 | 13.600000000000001 | 12.0 | I#129 | 16 | Coverage-Guided CBMC Unwind-Bound & Slice Optimization |
| 191 | T264 | A | `PLANNED` | **75.7** | 10.2 | 25.0 | 12.0 | 15.0 | 13.5 | I#396 | 196 | Ground-Penetrating Radar (GPR) Utility & Landslide Monitoring Integrity (2028-2031) |
| 192 | T241 | A | `PLANNED` | **75.7** | 10.2 | 25.0 | 15.0 | 15.0 | 10.5 | I#140 | 25 | Virtual Power Plants (IEEE 2030.5 / OpenADR 3.0) Load-Spike Barriers (2027-2030) |
| 193 | T081 | A | `PLANNED` | **75.7** | 8.1 | 25.0 | 20.0 | 13.600000000000001 | 9.0 | I#201 | 17 | Submarine Cable Landing Stations & IXPs |
| 194 | T009 | A | `PLANNED` | **75.6** | 19.0 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#433 | 439 | Zero-Copy DMA-to-Tensor AI Systems |
| 195 | T445 | A | `PLANNED` | **75.6** | 8.5 | 25.0 | 18.0 | 13.600000000000001 | 10.5 | I#190 | 113 | Underground Leaky-Feeder Radio Control-Frame Fuzzing |
| 196 | T069 | A | `PLANNED` | **75.6** | 7.7 | 25.0 | 18.0 | 11.4 | 13.5 | I#60 | 32 | Autonomous Forestry Harvesters & Greenhouses |
| 197 | T497 | A | `PARTIAL` | **75.6** | 9.0 | 25.0 | 16.0 | 13.600000000000001 | 12.0 | I#146 | 28 | Self-Auditing Living Research-Artifact Repositories |
| 198 | T393 | A | `PLANNED` | **75.5** | 8.5 | 25.0 | 15.0 | 15.0 | 12.0 | I#366 | 22 | SLO & Error-Budget Burn-Rate Conformal Forecasting |
| 199 | T076 | A | `PLANNED` | **75.4** | 10.0 | 25.0 | 20.0 | 11.4 | 9.0 | I#165 | 115 | Nordic/Baltic District Heating & CHP Grids |
| 200 | T311 | A | `PLANNED` | **75.3** | 17.2 | 25.0 | 9.0 | 13.600000000000001 | 10.5 | I#363 | 166 | ZK-SNARK / STARK Constraint-System Under-Constrained Bug Detection |
| 201 | T294 | A | `PLANNED` | **75.3** | 14.3 | 25.0 | 9.0 | 15.0 | 12.0 | I#457 | 75 | Battery-Free Ambient IoT / Backscatter / RFID Spoof Detection (2028-2032) |
| 202 | T094 | A | `PLANNED` | **75.3** | 9.7 | 25.0 | 18.0 | 13.600000000000001 | 9.0 | I#492 | 42 | On-Orbit Satellite Servicing & Space-Debris CBF |
| 203 | T266 | A | `PLANNED` | **75.3** | 9.7 | 25.0 | 12.0 | 13.600000000000001 | 15.0 | I#370 | 42 | Non-Contact Ballistocardiography (BCG) & Bed-Sensor Arrhythmia Triage (2027-2030) |
| 204 | T156 | A | `PLANNED` | **75.3** | 6.3 | 25.0 | 20.0 | 15.0 | 9.0 | I#27 | 14 | DNA/RNA Sequencing Formats (FASTQ / BAM / VCF) Parser Hardening (2027-2029) |
| 205 | T153 | A | `PLANNED` | **75.3** | 4.3 | 21.0 | 20.0 | 15.0 | 15.0 | I#281 | 10 | Implantable Cardiac Devices (Pacemaker / ICD) Anomaly & Replay Defense (2028-2031) |
| 206 | T252 | A | `PLANNED` | **75.2** | 14.2 | 25.0 | 9.0 | 15.0 | 12.0 | I#205 | 30 | Through-Wall Wi-Fi CSI Occupancy & Respiration Anti-Surveillance Masking (2027-2030) |
| 207 | T432 | A | `PLANNED` | **75.2** | 8.1 | 25.0 | 18.0 | 13.600000000000001 | 10.5 | I#141 | 26 | ACARS / CPDLC Aviation Datalink Bounded Parser Hardening |
| 208 | T148 | A | `PLANNED` | **75.1** | 12.5 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#350 | 135 | Civil eVTOL / Commercial Drone UTM & Remote ID Geofence CBFs (2029-2032) |
| 209 | T321 | A | `PLANNED` | **75.1** | 14.0 | 25.0 | 12.0 | 13.600000000000001 | 10.5 | I#163 | 26 | vLLM / llama.cpp GGUF Model-Loader Fuzzing & Bounds Auditing |
| 210 | T132 | A | `PLANNED` | **75.1** | 12.5 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#74 | 11 | Adversarial AI Supply-Chain & ONNX Graph Tampering Defense (2027-2030) |
| 211 | T215 | A | `PLANNED` | **75.1** | 8.1 | 25.0 | 12.0 | 15.0 | 15.0 | I#71 | 11 | Pharmaceutical Track-and-Trace (DSCSA / EPCIS 2.0) Anti-Cloning (2027-2030) |
| 212 | T317 | A | `PLANNED` | **75.1** | 11.0 | 25.0 | 12.0 | 13.600000000000001 | 13.5 | I#103 | 0 | EPUB / PDF / Office Crawler Extraction Sandboxing (Wasm3) |
| 213 | T161 | A | `PLANNED` | **75.0** | 11.0 | 25.0 | 12.0 | 15.0 | 12.0 | I#280 | 132 | Non-Invasive EEG / fNIRS BCI (LSL / BIDS) Hardening & Privacy Rings (2028-2031) |
| 214 | T172 | A | `PLANNED` | **75.0** | 13.4 | 21.0 | 15.0 | 13.600000000000001 | 12.0 | I#97 | 100 | BLE 6.0, UWB & NFC Relay / Distance-Bounding Protocol Verification (2027-2029) |
| 215 | T028 | A | `PLANNED` | **75.0** | 9.4 | 25.0 | 18.0 | 13.600000000000001 | 9.0 | I#427 | 54 | Baltic/Arctic Subsea Pipelines & BOP AI |
| 216 | T423 | A | `PARTIAL` | **75.0** | 10.0 | 25.0 | 16.0 | 15.0 | 9.0 | I#256 | 34 | Distillation-Column Thermal-Runaway Prevention via Physics VAEs |
| 217 | T259 | A | `PLANNED` | **75.0** | 9.5 | 25.0 | 15.0 | 15.0 | 10.5 | I#259 | 16 | Reconfigurable Intelligent Surface (RIS) Control-Bus Safety CBFs (2028-2032) |
| 218 | T431 | A | `PLANNED` | **74.9** | 11.5 | 25.0 | 12.0 | 11.4 | 15.0 | I#312 | 77 | ADS-B / Mode-S Multi-Station Kinematic Consistency Screening |
| 219 | T493 | A | `PLANNED` | **74.9** | 12.3 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#171 | 54 | ROS 2 / DDS QoS & SROS2 Access-Policy SMT Proofs |
| 220 | T469 | A | `PLANNED` | **74.9** | 7.8 | 25.0 | 18.0 | 13.600000000000001 | 10.5 | I#70 | 33 | Anonymous Whistleblower Drop-Box Zero-Metadata Proxies |
| 221 | T325 | A | `PLANNED` | **74.8** | 15.2 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#276 | 414 | Vision-LLM Typographic & Hidden-Contrast Attack Screening |
| 222 | T220 | A | `PLANNED` | **74.8** | 9.3 | 25.0 | 12.0 | 15.0 | 13.5 | I#106 | 51 | Automated Parcel-Sorting Shuttles & Warehouse Zone Interlocks (2027-2029) |
| 223 | T425 | A | `PLANNED` | **74.8** | 12.2 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#271 | 34 | Hazardous-Gas Pipeline Leak-Versus-Spoof Disentanglement |
| 224 | T084 | A | `PARTIAL` | **74.7** | 11.1 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#114 | 219 | Zero-Heap C++20 Memory-Safety & CFI Proof |
| 225 | T333 | A | `PLANNED` | **74.6** | 15.0 | 25.0 | 9.0 | 13.600000000000001 | 12.0 | I#473 | 243 | TLA+ / Quint Verification of Distributed Failover State Machines |
| 226 | T182 | A | `PLANNED` | **74.6** | 10.5 | 25.0 | 15.0 | 13.600000000000001 | 10.5 | I#47 | 66 | Email (SMTP / IMAP / MIME / PDF / Office) Zero-Alloc Attachment Sanitizers (2027-2029) |
| 227 | T244 | A | `PLANNED` | **74.6** | 9.1 | 25.0 | 15.0 | 15.0 | 10.5 | I#202 | 8 | Direct Air Capture (DAC) & Carbon-Utilization Control Safety Gates (2028-2032) |
| 228 | T449 | A | `PLANNED` | **74.5** | 11.9 | 25.0 | 15.0 | 13.600000000000001 | 9.0 | I#204 | 100 | PCB Optical-Inspection (AOI) Defect-Masking Spoof Screening |
| 229 | T296 | A | `PLANNED` | **74.5** | 9.0 | 25.0 | 12.0 | 15.0 | 13.5 | I#212 | 28 | Privacy-by-Physics: Non-Identifiable Sensor Architectures (2028-2032) |
| 230 | T080 | A | `PARTIAL` | **74.5** | 10.9 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#124 | 4 | Multi-Task Shared-Backbone 5-Cartridge AI |
| 231 | T197 | A | `PLANNED` | **74.4** | 10.4 | 25.0 | 12.0 | 15.0 | 12.0 | I#54 | 64 | Embedded Database (SQLite / DuckDB / RocksDB) Fuzzing & Crash Safety (2027-2029) |
| 232 | T053 | A | `PARTIAL` | **74.4** | 10.8 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#355 | 2 | Regime-Aware Test-Time Training (TTT) |
| 233 | T085 | A | `PLANNED` | **74.3** | 8.7 | 25.0 | 18.0 | 13.600000000000001 | 9.0 | I#304 | 86 | Offshore Wind Farms & HVDC Subsea Interconnectors |
| 234 | T181 | A | `PLANNED` | **74.3** | 11.7 | 25.0 | 15.0 | 13.600000000000001 | 9.0 | I#123 | 59 | Zero-Copy Live Memory Forensics & DFA Rootkit Detection (2027-2029) |
| 235 | T047 | A | `PLANNED` | **74.3** | 14.7 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#476 | 17 | Fourier Neural Operators (FNOs) for PDEs |
| 236 | T072 | A | `PLANNED` | **74.2** | 11.6 | 25.0 | 15.0 | 13.600000000000001 | 9.0 | I#282 | 125 | Aerospace 3D Metal Printing (LPBF) Provenance |
| 237 | T309 | A | `PLANNED` | **74.2** | 9.3 | 25.0 | 15.0 | 11.4 | 13.5 | I#34 | 9 | OAuth 2.1 / PKCE / OIDC State-Machine Formal Verification |
| 238 | T119 | A | `PLANNED` | **74.1** | 10.7 | 25.0 | 12.0 | 11.4 | 15.0 | I#57 | 14 | Token-Timing Side-Channel & Model-Extraction Defense (2028-2030) |
| 239 | T117 | A | `PLANNED` | **74.1** | 11.5 | 25.0 | 9.0 | 13.600000000000001 | 15.0 | I#267 | 1 | Conformal Risk Bounds for Multi-Agent Autonomous Workflows (2027-2030) |
| 240 | T343 | A | `PLANNED` | **74.0** | 17.4 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#408 | 120 | SRv6 / MPLS Segment-List Hijack & Loop-Prevention Dissectors |
| 241 | T290 | B | `PLANNED` | **73.9** | 9.9 | 25.0 | 12.0 | 15.0 | 12.0 | I#149 | 169 | Power-Line Communication (G3-PLC / PRIME) Dissector Fuzzing (2027-2030) |
| 242 | T261 | B | `PLANNED` | **73.9** | 11.4 | 25.0 | 9.0 | 15.0 | 13.5 | I#432 | 114 | Passive DVB-T / FM / Wi-Fi Illuminator Radar Telemetry Integrity (2028-2031) |
| 243 | T349 | B | `PLANNED` | **73.9** | 14.3 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#96 | 108 | Infrastructure-as-Code (Terraform / OpenTofu) Security-Invariant Proofs |
| 244 | T430 | B | `PLANNED` | **73.9** | 10.5 | 25.0 | 12.0 | 11.4 | 15.0 | I#155 | 100 | Allergen Cross-Contact & Packaging-Label Vision Verification |
| 245 | T208 | B | `PLANNED` | **73.9** | 9.9 | 25.0 | 12.0 | 15.0 | 12.0 | I#354 | 72 | Photonic & Analog-Optical Neural Accelerator Drift Calibration (2029-2032) |
| 246 | T310 | B | `PLANNED` | **73.9** | 11.3 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#95 | 47 | Automated CSP / COOP / COEP / CORS Policy-Conflict Verification |
| 247 | T210 | B | `PLANNED` | **73.9** | 9.9 | 25.0 | 15.0 | 15.0 | 9.0 | I#183 | 31 | Quantum-Error-Correction (QEC) Syndrome-Telemetry Integrity (2029-2032) |
| 248 | T492 | B | `PLANNED` | **73.8** | 9.7 | 25.0 | 15.0 | 13.600000000000001 | 10.5 | I#102 | 97 | FMI / FMU Co-Simulation Wrapper Fuzzing & Bounds Hardening |
| 249 | T409 | B | `PLANNED` | **73.8** | 9.7 | 25.0 | 15.0 | 13.600000000000001 | 10.5 | I#319 | 66 | Robotic Orthopedic-Drill Torque & Bone-Penetration CBFs |
| 250 | T223 | B | `PLANNED` | **73.8** | 11.3 | 25.0 | 9.0 | 15.0 | 13.5 | I#472 | 8 | Conformal Uncertainty & Human-Escalation in Adaptive Tutoring (2028-2031) |
| 251 | T307 | B | `PLANNED` | **73.7** | 9.6 | 25.0 | 15.0 | 13.600000000000001 | 10.5 | I#52 | 26 | WebRTC (ICE / DTLS / SRTP) Signaling & Media-Frame Hardening |
| 252 | T386 | B | `PLANNED` | **73.7** | 8.1 | 25.0 | 15.0 | 13.600000000000001 | 12.0 | I#150 | 26 | PROFINET / PROFISafe CRC, Sequence & Watchdog Formal Proofs |
| 253 | T234 | B | `PLANNED` | **73.6** | 11.1 | 25.0 | 12.0 | 15.0 | 10.5 | I#453 | 42 | Public-Transit Ticketing (GTFS-RT / NFC) Anti-Replay & Spoof Guards (2027-2029) |
| 254 | T476 | B | `PARTIAL` | **73.6** | 10.7 | 25.0 | 16.0 | 11.4 | 10.5 | I#194 | 14 | Solar Inverter (SunSpec / Modbus) Curtailment-Attack Gates |
| 255 | T100 | B | `PARTIAL` | **73.5** | 14.3 | 25.0 | 16.0 | 9.2 | 9.0 | I#214 | 576 | CAPSTONE: Centennial Neuro-Physical Synthesis |
| 256 | T056 | B | `PLANNED` | **73.5** | 10.1 | 25.0 | 18.0 | 11.4 | 9.0 | I#63 | 35 | Autonomous Underground Mining Haul-Truck AI |
| 257 | T110 | B | `PARTIAL` | **73.5** | 3.9 | 25.0 | 16.0 | 13.600000000000001 | 15.0 | I#7 | 3 | Client-Side Deepfake Stream Screening & C2PA Provenance (2028-2032) |
| 258 | T027 | B | `PLANNED` | **73.4** | 15.2 | 25.0 | 15.0 | 9.2 | 9.0 | I#264 | 181 | Semiconductor Fab Lithography & Cleanroom AI |
| 259 | T337 | B | `PLANNED` | **73.4** | 10.8 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#392 | 123 | HPKE (RFC 9180) Context-Schedule & Header-Bounds Hardening |
| 260 | T228 | B | `PLANNED` | **73.4** | 4.9 | 25.0 | 18.0 | 15.0 | 10.5 | I#42 | 2 | 3D Assets (glTF / USDZ), Fonts & Game-Mod Wasm3 Sandboxing (2027-2030) |
| 261 | T113 | B | `PLANNED` | **73.3** | 9.9 | 25.0 | 12.0 | 11.4 | 15.0 | I#3 | 251 | Ethical robots.txt / TDM-Compliant & Provenance-Signed Crawling (2027-2030) |
| 262 | T192 | B | `PLANNED` | **73.3** | 7.7 | 25.0 | 12.0 | 13.600000000000001 | 15.0 | I#382 | 72 | Wildfire, Earthquake & Tsunami Sensor-Network Anti-Poisoning Gates (2027-2030) |
| 263 | T122 | B | `PARTIAL` | **73.2** | 8.8 | 25.0 | 16.0 | 11.4 | 12.0 | I#226 | 134 | Exact-Real (QF_NRA) to IEEE-754 Floating-Point Soundness (2027-2029) |
| 264 | T494 | B | `PLANNED` | **73.2** | 7.6 | 25.0 | 15.0 | 13.600000000000001 | 12.0 | I#234 | 19 | Simulink / Modelica-to-C11 Codegen CBMC Equivalence Checks |
| 265 | T064 | B | `PLANNED` | **73.1** | 8.2 | 25.0 | 18.0 | 11.4 | 10.5 | I#380 | 41 | Arctic Autonomous Icebreakers & Polar Shipping |
| 266 | T482 | B | `PLANNED` | **73.1** | 11.2 | 25.0 | 12.0 | 11.4 | 13.5 | I#320 | 28 | Smart Medication-Dispenser Overdose & Schedule Interlocks |
| 267 | T125 | B | `PLANNED` | **73.0** | 11.9 | 25.0 | 9.0 | 13.600000000000001 | 13.5 | I#245 | 152 | Differential Fuzzing of Binary Serialization (Protobuf/CBOR/ASN.1) (2027-2029) |
| 268 | T402 | B | `PLANNED` | **73.0** | 14.1 | 25.0 | 9.0 | 11.4 | 13.5 | I#191 | 148 | Clinical-Trial EDC Telemetry Tamper-Evident Audit Vaults |
| 269 | T429 | B | `PLANNED` | **72.9** | 13.3 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#309 | 146 | Industrial Baking & Drying-Oven Thermal-Safety Envelopes |
| 270 | T418 | B | `PLANNED` | **72.9** | 8.8 | 25.0 | 15.0 | 13.600000000000001 | 10.5 | I#451 | 59 | High-Current Magnet Power-Supply Ramp-Rate Interlocks |
| 271 | T353 | B | `PLANNED` | **72.8** | 13.2 | 25.0 | 9.0 | 13.600000000000001 | 12.0 | I#417 | 88 | Change-Data-Capture (CDC / Debezium) Schema-Drift & Poisoning Gates |
| 272 | T371 | B | `PLANNED` | **72.8** | 13.2 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#400 | 25 | Android Binder / AIDL Parcel-Parser Fuzzing & Bounds Checks |
| 273 | T089 | B | `PARTIAL` | **72.7** | 6.1 | 25.0 | 16.0 | 13.600000000000001 | 12.0 | I#378 | 30 | High-Frequency Trading (HFT) NASDAQ ITCH 5.0 AI |
| 274 | T379 | B | `PARTIAL` | **72.7** | 7.6 | 25.0 | 16.0 | 13.600000000000001 | 10.5 | I#210 | 5 | 5G PFCP (N4) Session-Hijack & UPF Deletion-Attack Proofs |
| 275 | T302 | B | `PLANNED` | **72.6** | 10.0 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#292 | 33 | Formal Verification of seccomp-bpf Policy Composition |
| 276 | T320 | B | `PLANNED` | **72.6** | 9.2 | 25.0 | 12.0 | 11.4 | 15.0 | I#118 | 33 | WARC Web-Archive Cryptographic Provenance & Bit-Rot Verification |
| 277 | T267 | B | `PLANNED` | **72.5** | 12.1 | 25.0 | 9.0 | 11.4 | 15.0 | I#326 | 111 | PPG / SpO2 Motion-Artifact vs. Spoofed-Pulse Disentanglement (2027-2030) |
| 278 | T417 | B | `PLANNED` | **72.5** | 6.9 | 25.0 | 18.0 | 13.600000000000001 | 9.0 | I#422 | 30 | Superconducting Helium-Plant Cryogenic Valve Safety CBFs |
| 279 | T459 | B | `PLANNED` | **72.4** | 13.5 | 25.0 | 9.0 | 11.4 | 13.5 | I#313 | 8 | Algorithmic Collusion & Coordinated Pricing-Drift Auditing |
| 280 | T193 | B | `PLANNED` | **72.2** | 13.6 | 21.0 | 12.0 | 13.600000000000001 | 12.0 | I#219 | 112 | Precision Hydroponics, Soil-Chemistry & Irrigation Dosing CBFs (2027-2030) |
| 281 | T416 | B | `PLANNED` | **72.2** | 9.6 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#497 | 91 | Experimental Tokamak / Plasma Diagnostic-Feed Integrity |
| 282 | T088 | B | `PARTIAL` | **72.2** | 7.2 | 25.0 | 16.0 | 15.0 | 9.0 | I#330 | 37 | Remote Telesurgery TSN + Zero-Disk 4K Endoscopy |
| 283 | T189 | B | `PLANNED` | **72.2** | 9.6 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#161 | 7 | Usable Security Dashboards & Burnout-Reducing Local-SLM Alerts (2027-2030) |
| 284 | T372 | B | `PLANNED` | **72.1** | 12.5 | 25.0 | 9.0 | 13.600000000000001 | 12.0 | I#322 | 40 | Mobile Deep-Link & Intent-Hijack Formal Policy Verification |
| 285 | T063 | B | `PLANNED` | **72.0** | 11.0 | 25.0 | 12.0 | 15.0 | 9.0 | I#402 | 207 | Spectral & Wavelet Harmonic Deep Autoencoders |
| 286 | T134 | B | `PLANNED` | **72.0** | 14.6 | 25.0 | 9.0 | 11.4 | 12.0 | I#229 | 38 | Certified Federated Unlearning & Poisoning Remediation (2028-2031) |
| 287 | T044 | B | `PARTIAL` | **72.0** | 5.4 | 25.0 | 16.0 | 13.600000000000001 | 12.0 | I#298 | 3 | Differentially Private Cross-Border NIS2 AI |
| 288 | T258 | B | `PLANNED` | **71.9** | 9.4 | 25.0 | 12.0 | 15.0 | 10.5 | I#480 | 15 | Sub-THz (100-300 GHz) Industrial Defect Sensing & Spoof Screening (2029-2032) |
| 289 | T232 | B | `PLANNED` | **71.9** | 9.3 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#136 | 6 | Civic Open-Data Portal Anti-Poisoning & Provenance Receipts (2027-2030) |
| 290 | T477 | B | `PLANNED` | **71.8** | 10.7 | 25.0 | 12.0 | 13.600000000000001 | 10.5 | I#478 | 171 | Wind-Turbine Pitch, Yaw & Rotor-Overspeed Safety CBFs |
| 291 | T065 | B | `PLANNED` | **71.8** | 15.2 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#463 | 81 | Topological Data Analysis (Persistent Homology) |
| 292 | T127 | B | `PLANNED` | **71.8** | 15.9 | 25.0 | 9.0 | 11.4 | 10.5 | I#176 | 35 | SPIFFE/SPIRE Ephemeral PQC mTLS Workload Identity (2028-2030) |
| 293 | T082 | B | `PARTIAL` | **71.8** | 8.2 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#389 | 27 | 4-Season Environmental Drift vs. Poisoning AI |
| 294 | T414 | B | `PLANNED` | **71.7** | 13.5 | 25.0 | 12.0 | 9.2 | 12.0 | I#442 | 158 | Livestock Implant / Ear-Tag RFID Replay & Cloning Detection |
| 295 | T367 | B | `PLANNED` | **71.7** | 10.6 | 25.0 | 12.0 | 13.600000000000001 | 10.5 | I#131 | 47 | Webhook Replay, SSRF & Signature-Canonicalization Hardening |
| 296 | T078 | B | `PLANNED` | **71.7** | 6.1 | 25.0 | 18.0 | 13.600000000000001 | 9.0 | I#456 | 30 | CERN-Lineage Superconducting Accelerator Quench |
| 297 | T263 | B | `PLANNED` | **71.7** | 7.6 | 25.0 | 15.0 | 13.600000000000001 | 10.5 | I#189 | 19 | Civil Weather-Radar (NEXRAD / ODIM_H5) Zero-Copy Format Hardening (2027-2030) |
| 298 | T381 | B | `PLANNED` | **71.7** | 4.7 | 25.0 | 18.0 | 15.0 | 9.0 | I#148 | 3 | UEFI / ACPI / SMBIOS Table-Parser Fuzzing Under QEMU |
| 299 | T256 | B | `PLANNED` | **71.6** | 11.6 | 24.0 | 12.0 | 15.0 | 9.0 | I#460 | 37 | 6G ISAC Radar-Communication Waveform Framing & Beam Validators (2028-2032) |
| 300 | T365 | B | `PLANNED` | **71.6** | 12.0 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#293 | 29 | Federated SCIM 2.0 Provisioning-Loop & Privilege-Drift Proofs |
| 301 | T289 | B | `PLANNED` | **71.5** | 10.5 | 25.0 | 9.0 | 15.0 | 12.0 | I#357 | 154 | Radiation Single-Event-Upset (SEU) Bit-Flip Detection in Safety Kernels (2028-2031) |
| 302 | T226 | B | `PLANNED` | **71.5** | 9.0 | 25.0 | 12.0 | 15.0 | 10.5 | I#364 | 43 | Streaming Media (HLS / DASH / SRT) Playlist-Injection Defense (2027-2029) |
| 303 | T286 | B | `PARTIAL` | **71.5** | 2.0 | 25.0 | 16.0 | 15.0 | 13.5 | I#145 | 2 | Benign High-Voltage Switchgear EMI vs. Malicious RF Injection (2027-2030) |
| 304 | T262 | B | `PLANNED` | **71.4** | 10.4 | 25.0 | 12.0 | 15.0 | 9.0 | I#352 | 42 | 5G NR Positioning Reference Signal (PRS) & OTDOA Integrity (2027-2031) |
| 305 | T422 | B | `PLANNED` | **71.4** | 7.3 | 25.0 | 15.0 | 13.600000000000001 | 10.5 | I#367 | 16 | Flare-Stack Thermal, Flow & Back-Flash Control Barrier Functions |
| 306 | T446 | B | `PLANNED` | **71.4** | 8.8 | 25.0 | 15.0 | 13.600000000000001 | 9.0 | I#262 | 11 | CNC G-Code / STEP CAM-File Injection & Toolpath Safety Barriers |
| 307 | T217 | B | `PLANNED` | **71.4** | 10.3 | 25.0 | 12.0 | 13.600000000000001 | 10.5 | I#333 | 0 | Airport Ground-Support, Baggage PLCs & Turnaround Safety Gates (2027-2030) |
| 308 | T383 | B | `PLANNED` | **71.3** | 10.2 | 25.0 | 12.0 | 13.600000000000001 | 10.5 | I#414 | 128 | PCIe / DMA IOMMU-Mapping Policy Verification in Z3 |
| 309 | T377 | B | `PLANNED` | **71.3** | 8.7 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#315 | 84 | SS7 / Diameter Telecom-Signaling Firewall Verification |
| 310 | T288 | B | `PLANNED` | **71.3** | 7.2 | 25.0 | 15.0 | 13.600000000000001 | 10.5 | I#311 | 36 | ISA100.11a / WirelessHART / 6TiSCH TSCH Protocol Hardening (2027-2030) |
| 311 | T287 | B | `PLANNED` | **71.3** | 10.2 | 25.0 | 9.0 | 13.600000000000001 | 13.5 | I#296 | 24 | EM Side-Channel Leakage Auditing for Embedded Safety Gateways (2028-2031) |
| 312 | T438 | B | `PLANNED` | **71.3** | 10.2 | 25.0 | 9.0 | 13.600000000000001 | 13.5 | I#458 | 24 | Earth-Dam Piezometer Seepage-Anomaly Anti-Poisoning Screening |
| 313 | T351 | B | `PLANNED` | **71.2** | 14.6 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#339 | 129 | Parquet / Apache Arrow / ORC Zero-Copy Header Fuzzing |
| 314 | T487 | B | `PLANNED` | **71.2** | 12.3 | 25.0 | 9.0 | 11.4 | 13.5 | I#110 | 80 | Cookie-Consent Banner GDPR Compliance Verification |
| 315 | T387 | B | `PLANNED` | **71.2** | 11.6 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#232 | 23 | EtherNet/IP CIP Implicit/Explicit Packet Fuzzing & Write Guards |
| 316 | T097 | B | `PLANNED` | **71.2** | 5.6 | 25.0 | 15.0 | 13.600000000000001 | 12.0 | I#288 | 9 | Autonomous Tunnel-Boring Machines (TBMs) & EPB |
| 317 | T184 | B | `PLANNED` | **71.1** | 10.0 | 25.0 | 12.0 | 13.600000000000001 | 10.5 | I#104 | 52 | Court-Admissible Cryptographic Chain-of-Custody Evidence Vaults (2027-2030) |
| 318 | T484 | B | `PLANNED` | **71.1** | 8.6 | 25.0 | 12.0 | 15.0 | 10.5 | I#272 | 15 | Smart Kitchen Stove / Gas Shutoff Thermal-Safety Barriers |
| 319 | T374 | B | `PLANNED` | **71.1** | 7.1 | 25.0 | 15.0 | 15.0 | 9.0 | I#91 | 9 | Cross-Platform Bridge (JS <-> Native C++) FFI Bounds Auditing |
| 320 | T339 | B | `PLANNED` | **71.0** | 12.9 | 25.0 | 9.0 | 13.600000000000001 | 10.5 | I#341 | 584 | X.509 Certificate-Chain Differential Fuzzing Across Crypto Stacks |
| 321 | T170 | B | `PLANNED` | **71.0** | 12.5 | 21.0 | 12.0 | 15.0 | 10.5 | I#343 | 138 | Open RISC-V (PMP / IOPMP) Enclaves & Minimal Measured Boot (2028-2031) |
| 322 | T485 | B | `PLANNED` | **70.9** | 5.3 | 25.0 | 12.0 | 13.600000000000001 | 15.0 | I#397 | 12 | Indoor Air-Quality (VOC / CO2 / PM2.5) Spoof-Resistant HVAC |
| 323 | T199 | B | `PLANNED` | **70.8** | 6.8 | 25.0 | 15.0 | 15.0 | 9.0 | I#85 | 28 | Document & Media Viewer (PDF / SVG / PNG / Font) Zero-Copy Hardening (2027-2030) |
| 324 | T334 | B | `PLANNED` | **70.8** | 8.2 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#285 | 28 | Frama-C / ACSL vs. CBMC 6.6.0 Empirical Benchmark on OT Parsers |
| 325 | T118 | B | `PLANNED` | **70.8** | 14.2 | 25.0 | 6.0 | 13.600000000000001 | 12.0 | I#107 | 8 | Memory-Poisoning & Persistent RAG Injection Defense (2028-2030) |
| 326 | T491 | B | `PLANNED` | **70.7** | 8.2 | 25.0 | 12.0 | 15.0 | 10.5 | I#415 | 65 | SysML v2 Architecture-to-SMT Consistency Verification |
| 327 | T015 | B | `PLANNED` | **70.6** | 17.0 | 25.0 | 6.0 | 13.600000000000001 | 9.0 | I#494 | 738 | Collaborative Swarm Vaccine Mesh |
| 328 | T067 | B | `PARTIAL` | **70.5** | 6.9 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#90 | 47 | Automotive UN R155 Drive-by-Wire vSOC |
| 329 | T465 | B | `PLANNED` | **70.4** | 13.0 | 25.0 | 12.0 | 11.4 | 9.0 | I#287 | 975 | Cultural-Heritage 3D-Scan (OBJ / PLY) Loader Sandboxing |
| 330 | T384 | B | `PLANNED` | **70.4** | 13.8 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#447 | 83 | I2C / SPI / UART Framing-Anomaly & Injection Test Harnesses |
| 331 | T410 | B | `PLANNED` | **70.4** | 11.5 | 25.0 | 12.0 | 11.4 | 10.5 | I#175 | 77 | Hospital Sterilization / Autoclave Cycle-Integrity Telemetry |
| 332 | T143 | B | `PLANNED` | **70.4** | 7.9 | 25.0 | 9.0 | 15.0 | 13.5 | I#377 | 53 | Urban Traffic-Signal Controllers (V2X / SPaT / MAP) Safety (2028-2031) |
| 333 | T129 | B | `PLANNED` | **70.4** | 13.0 | 25.0 | 9.0 | 11.4 | 12.0 | I#250 | 52 | Quantum-Safe DNSSEC, BGP/RPKI & Internet Routing Resilience (2028-2032) |
| 334 | T448 | B | `PLANNED` | **70.3** | 9.2 | 25.0 | 12.0 | 13.600000000000001 | 10.5 | I#404 | 33 | Injection-Molding Pressure, Clamp & Thermal Safety Envelopes |
| 335 | T392 | B | `PLANNED` | **70.3** | 7.7 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#353 | 31 | Circuit-Breaker & Bulkhead State-Machine Formal Verification |
| 336 | T066 | B | `PLANNED` | **70.3** | 12.9 | 25.0 | 12.0 | 11.4 | 9.0 | I#305 | 14 | Hyperscale AI Data Center Liquid-Cooling Defense |
| 337 | T413 | B | `PLANNED` | **70.2** | 13.5 | 25.0 | 12.0 | 9.2 | 10.5 | I#277 | 357 | Aquaculture Dissolved-Oxygen, pH & Salinity Control Envelopes |
| 338 | T329 | B | `PLANNED` | **70.2** | 7.6 | 25.0 | 15.0 | 13.600000000000001 | 9.0 | I#81 | 5 | Autonomous Code-Interpreter Sandbox Escape Auditing |
| 339 | T344 | B | `PLANNED` | **70.1** | 12.0 | 25.0 | 9.0 | 13.600000000000001 | 10.5 | I#373 | 549 | NetFlow v9 / IPFIX / sFlow Collector Fuzzing & Template-DoS Defense |
| 340 | T405 | B | `PLANNED` | **70.1** | 5.2 | 25.0 | 15.0 | 11.4 | 13.5 | I#130 | 17 | Hospital Pharmacy Dispensing-Robot Command Validation |
| 341 | T278 | B | `PARTIAL` | **70.0** | 8.1 | 25.0 | 20.0 | 11.4 | 5.5 | I#138 | 17 | STANAG 4586 Interoperable Ground-Control Command Validation (2027-2030) |
| 342 | T478 | B | `PLANNED` | **69.9** | 12.5 | 25.0 | 9.0 | 11.4 | 12.0 | I#491 | 204 | Pumped-Hydro Spillway Scheduling & Dam-Level Invariant Proofs |
| 343 | T368 | B | `PLANNED` | **69.9** | 16.3 | 25.0 | 6.0 | 13.600000000000001 | 9.0 | I#358 | 67 | gRPC-to-REST Transcoding Confusion & Header-Smuggling Defense |
| 344 | T442 | B | `PLANNED` | **69.9** | 8.0 | 25.0 | 12.0 | 11.4 | 13.5 | I#438 | 16 | Seismic Rockburst vs. Sensor-Fault Disentanglement |
| 345 | T280 | B | `PLANNED` | **69.8** | 9.8 | 25.0 | 12.0 | 15.0 | 8.0 | I#413 | 19 | Passive Spectrum-Interference Detection & Resilience (Defensive Only) (2028-2031) |
| 346 | T318 | B | `PLANNED` | **69.8** | 10.2 | 25.0 | 9.0 | 13.600000000000001 | 12.0 | I#365 | 16 | Schema.org / Structured-Data Cloaking & Rich-Result Spoofing |
| 347 | T043 | B | `PLANNED` | **69.8** | 4.2 | 25.0 | 18.0 | 13.600000000000001 | 9.0 | I#279 | 2 | Metallurgy Breakout & Substation Arc-Flash AI |
| 348 | T229 | B | `PLANNED` | **69.8** | 1.2 | 25.0 | 18.0 | 13.600000000000001 | 12.0 | I#177 | 1 | Journalist & Human-Rights Metadata-Scrubbing Volatile Edge Proxy (2027-2029) |
| 349 | T419 | B | `PLANNED` | **69.7** | 8.6 | 25.0 | 12.0 | 13.600000000000001 | 10.5 | I#359 | 52 | EPICS Channel-Access / pvAccess Protocol Fuzzing & Hardening |
| 350 | T135 | B | `PLANNED` | **69.7** | 5.6 | 25.0 | 12.0 | 13.600000000000001 | 13.5 | I#307 | 2 | Differential Privacy vs. Conformal FQR Frontiers (2028-2031) |
| 351 | T324 | B | `PLANNED` | **69.6** | 10.0 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#254 | 176 | Grammar-Constrained Structured-Output Injection Resilience |
| 352 | T222 | B | `PLANNED` | **69.6** | 14.5 | 25.0 | 6.0 | 13.600000000000001 | 10.5 | I#325 | 6 | Secure Exam Prompt-Injection & Automated Grading-Gaming Defense (2027-2029) |
| 353 | T347 | B | `PLANNED` | **69.5** | 12.9 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#170 | 51 | Kubernetes RBAC Privilege-Escalation Graph Solving in Z3 |
| 354 | T336 | B | `PLANNED` | **69.5** | 9.9 | 25.0 | 9.0 | 13.600000000000001 | 12.0 | I#428 | 21 | TRNG / CSPRNG Health & Entropy-Starvation Formal Monitors |
| 355 | T460 | B | `PLANNED` | **69.5** | 9.1 | 25.0 | 12.0 | 11.4 | 12.0 | I#209 | 13 | Automated GDPR DSAR & Data-Retention Deletion Verification |
| 356 | T332 | B | `PLANNED` | **69.5** | 6.9 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#391 | 8 | Incremental Z3 Proof-Certificate Caching for Fast CI Pipelines |
| 357 | T391 | B | `PLANNED` | **69.3** | 9.7 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#410 | 42 | eBPF Fault-Injection Retry-Storm & Thundering-Herd Breakers |
| 358 | T130 | B | `PARTIAL` | **69.3** | 4.2 | 25.0 | 16.0 | 13.600000000000001 | 10.5 | I#36 | 2 | HNDL Triage & Automated Cryptographic Inventory (CBOM) (2027-2030) |
| 359 | T187 | B | `PLANNED` | **69.2** | 9.7 | 25.0 | 9.0 | 15.0 | 10.5 | I#100 | 64 | Home-Router Elderly & Child Online-Fraud Shielding (Zero-Cloud) (2027-2029) |
| 360 | T308 | B | `PLANNED` | **69.2** | 13.3 | 25.0 | 9.0 | 11.4 | 10.5 | I#94 | 42 | WebGPU / WGSL Shader Validation & GPU-Memory Isolation |
| 361 | T388 | B | `PLANNED` | **69.2** | 6.6 | 25.0 | 15.0 | 13.600000000000001 | 9.0 | I#197 | 26 | OPC-UA Binary Chunking, Session-Token & DoS Resilience |
| 362 | T358 | B | `PLANNED` | **69.1** | 14.7 | 25.0 | 6.0 | 11.4 | 12.0 | I#269 | 714 | Searchable-Encryption Access-Pattern Leakage Auditing |
| 363 | T020 | B | `PLANNED` | **69.1** | 19.5 | 25.0 | 9.0 | 13.600000000000001 | 2.0 | I#461 | 391 | Two-Tier Avionics & EW Swarm AI |
| 364 | T099 | B | `PLANNED` | **69.1** | 4.2 | 25.0 | 18.0 | 11.4 | 10.5 | I#379 | 1 | Gigawatt Hydroelectric Dam Water-Hammer Defense |
| 365 | T233 | B | `PLANNED` | **69.0** | 9.4 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#351 | 24 | Smart Streetlight, Parking & Utility (DLMS/COSEM) Fuzzing & Surge Caps (2027-2030) |
| 366 | T458 | B | `PLANNED` | **68.8** | 9.2 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#263 | 32 | Legal-Clause to Smart-Contract Rule Consistency in Z3 |
| 367 | T323 | B | `PLANNED` | **68.8** | 12.2 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#421 | 2 | LoRA / PEFT Adapter Backdoor & Weight-Delta Anomaly Screening |
| 368 | T473 | B | `PLANNED` | **68.7** | 12.8 | 25.0 | 9.0 | 11.4 | 10.5 | I#499 | 73 | River-Gauge Flash-Flood Early-Warning Integrity Gates |
| 369 | T048 | B | `PLANNED` | **68.6** | 17.2 | 16.0 | 15.0 | 11.4 | 9.0 | I#258 | 110 | SmartNIC / BlueField-3 DPU PCIe Offload |
| 370 | T440 | B | `PLANNED` | **68.6** | 11.2 | 25.0 | 12.0 | 11.4 | 9.0 | I#495 | 100 | High-Rise Scaffolding & Excavation Vibration Early Warnings |
| 371 | T128 | B | `PLANNED` | **68.5** | 14.1 | 25.0 | 6.0 | 11.4 | 12.0 | I#187 | 99 | Constant-Time & Timing Side-Channel Auditing of Dissectors (2027-2029) |
| 372 | T420 | B | `PLANNED` | **68.5** | 5.9 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#467 | 11 | Beamline Radiation-Interlock State-Machine Formal Proofs |
| 373 | T335 | B | `PLANNED` | **68.4** | 10.3 | 25.0 | 9.0 | 13.600000000000001 | 10.5 | I#371 | 209 | Compiler-Optimization UB Detection in Security-Critical C++20 |
| 374 | T348 | B | `PLANNED` | **68.4** | 10.3 | 25.0 | 9.0 | 13.600000000000001 | 10.5 | I#89 | 139 | Containerd / OCI Runtime Syscall & Mount-Propagation Auditing |
| 375 | T283 | B | `PLANNED` | **68.4** | 9.8 | 25.0 | 9.0 | 13.600000000000001 | 11.0 | I#362 | 19 | Civil CBRN First-Responder Sensor-Mesh Integrity (2028-2031) |
| 376 | T041 | B | `PLANNED` | **68.4** | 5.8 | 25.0 | 15.0 | 13.600000000000001 | 9.0 | I#119 | 4 | Pharmaceutical Bioreactor GMP & CAS Lineage |
| 377 | T364 | B | `PLANNED` | **68.3** | 13.2 | 25.0 | 6.0 | 13.600000000000001 | 10.5 | I#266 | 58 | Privacy-Preserving Anti-Bot Behavioral Dynamics (Zero Raw Keystrokes) |
| 378 | T486 | B | `PLANNED` | **68.3** | 12.4 | 25.0 | 9.0 | 11.4 | 10.5 | I#230 | 38 | Automated Dark-Pattern & Manipulative-UI DOM Auditing |
| 379 | T149 | B | `PLANNED` | **68.3** | 9.4 | 25.0 | 12.0 | 11.4 | 10.5 | I#64 | 37 | Automated Bio-Digital Lab (SiLA 2) Safe-Protocol Barriers (2029-2032) |
| 380 | T370 | B | `PLANNED` | **68.3** | 11.7 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#283 | 4 | Passive Shadow-API & Undocumented-Endpoint Discovery via eBPF |
| 381 | T137 | B | `PLANNED` | **68.2** | 8.6 | 25.0 | 9.0 | 13.600000000000001 | 12.0 | I#223 | 53 | Real-Time Vector-Database Security & Embedding Inversion Defense (2028-2031) |
| 382 | T461 | B | `PLANNED` | **68.0** | 8.4 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#418 | 70 | Museum Conservation HVAC, Humidity & UV-Exposure CBFs |
| 383 | T062 | B | `PLANNED` | **68.0** | 6.4 | 25.0 | 18.0 | 13.600000000000001 | 5.0 | I#487 | 35 | Small Modular Nuclear Reactors (SMRs) AI |
| 384 | T328 | B | `PLANNED` | **68.0** | 6.9 | 25.0 | 12.0 | 13.600000000000001 | 10.5 | I#356 | 5 | Human-Approval Quorum Gates for High-Risk Agent Actions |
| 385 | T338 | B | `PLANNED` | **67.9** | 12.8 | 25.0 | 6.0 | 13.600000000000001 | 10.5 | I#468 | 381 | AEAD Nonce-Reuse & Key-Lifetime Exhaustion Runtime Guards |
| 386 | T398 | B | `PLANNED` | **67.9** | 11.3 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#436 | 106 | Automated STRIDE / Dataflow-Diagram Security-Invariant Checking |
| 387 | T399 | B | `PLANNED` | **67.7** | 14.1 | 25.0 | 6.0 | 13.600000000000001 | 9.0 | I#236 | 65 | MITRE ATT&CK / ICS Mapping Consistency & Coverage Auditing |
| 388 | T052 | B | `PLANNED` | **67.6** | 10.5 | 25.0 | 12.0 | 13.600000000000001 | 6.5 | I#425 | 12 | Counter-UAS Radar & ADS-B Ghost-Track AI |
| 389 | T207 | B | `PLANNED` | **67.6** | 6.1 | 24.0 | 12.0 | 15.0 | 10.5 | I#44 | 8 | Quantum-Cloud (OpenQASM 3.0) Parser Hardening & Crosstalk Detection (2028-2031) |
| 390 | T436 | B | `PLANNED` | **67.5** | 10.1 | 25.0 | 9.0 | 11.4 | 12.0 | I#496 | 82 | Bridge Strain-Gauge Structural Drift vs. Telemetry Spoofing |
| 391 | T174 | B | `PLANNED` | **67.5** | 7.5 | 21.0 | 12.0 | 15.0 | 12.0 | I#270 | 66 | Ultrasonic & Acoustic Out-of-Band Sensor Injection Defense (2028-2030) |
| 392 | T443 | B | `PLANNED` | **67.5** | 7.9 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#466 | 23 | Autonomous Drilling-Rig Pressure & Stability Interlocks |
| 393 | T313 | B | `PLANNED` | **67.4** | 13.8 | 25.0 | 6.0 | 13.600000000000001 | 9.0 | I#420 | 81 | ERC-4337 Account-Abstraction Bundler & Paymaster Griefing Guards |
| 394 | T340 | B | `PLANNED` | **67.3** | 10.7 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#411 | 169 | PKCS#11 / SoftHSM API Marshaling & Privilege-Boundary Fuzzing |
| 395 | T316 | B | `PLANNED` | **67.3** | 7.7 | 25.0 | 9.0 | 13.600000000000001 | 12.0 | I#221 | 13 | Sitemap / RSS / Atom Feed-Parser Hardening & XXE Elimination |
| 396 | T396 | B | `PARTIAL` | **67.3** | 3.7 | 25.0 | 16.0 | 13.600000000000001 | 9.0 | I#121 | 0 | Undirected vs. Dictionary vs. LLM-Seeded Fuzzing Benchmarks |
| 397 | T427 | B | `PLANNED` | **67.2** | 9.8 | 25.0 | 12.0 | 11.4 | 9.0 | I#342 | 30 | Bottling & Filling-Line Conveyor / Vision Hygiene Interlocks |
| 398 | T455 | B | `PLANNED` | **67.2** | 5.3 | 25.0 | 15.0 | 11.4 | 10.5 | I#198 | 6 | Smart Elevator & Escalator Safety-Brake Bus Interlocks |
| 399 | T312 | B | `PLANNED` | **67.1** | 14.2 | 25.0 | 6.0 | 11.4 | 10.5 | I#482 | 357 | Layer-2 Rollup Sequencer Censorship & Equivocation Detection |
| 400 | T439 | B | `PLANNED` | **67.1** | 9.7 | 25.0 | 12.0 | 11.4 | 9.0 | I#477 | 100 | Smart Concrete-Curing Maturity-Sensor Integrity Vaults |
| 401 | T481 | B | `PLANNED` | **67.1** | 9.0 | 25.0 | 9.0 | 13.600000000000001 | 10.5 | I#455 | 99 | Powered-Wheelchair Tip-Over, Stair & Speed Control Barriers |
| 402 | T451 | B | `PLANNED` | **67.1** | 10.5 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#224 | 66 | POS / NFC Payment-Terminal Firmware Parser Hardening |
| 403 | T091 | B | `PARTIAL` | **67.1** | 10.1 | 25.0 | 16.0 | 7.0 | 9.0 | I#252 | 55 | Bio-Inspired Artificial Immune System & .spkg |
| 404 | T454 | B | `PLANNED` | **67.1** | 9.0 | 25.0 | 9.0 | 13.600000000000001 | 10.5 | I#498 | 28 | Self-Checkout Weight-Scale vs. Edge-Vision Consistency Checks |
| 405 | T495 | B | `PLANNED` | **67.1** | 4.6 | 25.0 | 12.0 | 15.0 | 10.5 | I#454 | 7 | HIL-Interface Ethernet Framing Bounds & Latency Assurance |
| 406 | T247 | B | `PLANNED` | **67.1** | 5.6 | 21.0 | 15.0 | 15.0 | 10.5 | I#127 | 2 | Legacy Industrial Lifespan Extension via Bump-in-the-Wire Shims (2027-2030) |
| 407 | T408 | B | `PLANNED` | **67.0** | 3.6 | 25.0 | 12.0 | 11.4 | 15.0 | I#419 | 4 | Multi-Drug Smart-Infusion Interaction Formal Safety Checker |
| 408 | T033 | B | `PLANNED` | **66.9** | 17.7 | 16.0 | 15.0 | 9.2 | 9.0 | I#133 | 1130 | Physical DRAM Rowhammer & Uncore PMU |
| 409 | T049 | B | `PLANNED` | **66.9** | 15.5 | 16.0 | 15.0 | 11.4 | 9.0 | I#302 | 140 | Bare-Metal Intel TDX / AMD SEV-SNP Silicon |
| 410 | T322 | B | `PLANNED` | **66.9** | 12.5 | 25.0 | 9.0 | 11.4 | 9.0 | I#401 | 60 | KV-Cache Multi-Tenant Leakage & Prefix-Sharing Isolation |
| 411 | T380 | B | `PLANNED` | **66.8** | 13.2 | 25.0 | 6.0 | 13.600000000000001 | 9.0 | I#469 | 38 | SD-WAN Overlay-Tunnel Failover & Control-Message Integrity |
| 412 | T079 | B | `PLANNED` | **66.7** | 11.5 | 25.0 | 12.0 | 9.2 | 9.0 | I#306 | 120 | Dutch Delta Works Storm-Surge Flood Barriers |
| 413 | T179 | B | `PLANNED` | **66.7** | 10.1 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#153 | 81 | Double-Entry ERP Ledger Tamper Detection & Hash-Chained Audit Vaults (2027-2030) |
| 414 | T411 | B | `PLANNED` | **66.7** | 8.5 | 25.0 | 12.0 | 9.2 | 12.0 | I#158 | 50 | Automated Dairy Milking-Robot Kinematics & Animal-Safety CBFs |
| 415 | T357 | B | `PLANNED` | **66.7** | 8.6 | 25.0 | 9.0 | 13.600000000000001 | 10.5 | I#73 | 2 | GraphQL Depth, Alias & Cost-Amplification Pre-Execution Gates |
| 416 | T369 | B | `PLANNED` | **66.6** | 7.0 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#164 | 14 | HTTP/2 Rapid-Reset & Continuation-Flood eBPF Barriers |
| 417 | T169 | B | `PLANNED` | **66.5** | 11.5 | 25.0 | 6.0 | 15.0 | 9.0 | I#448 | 78 | Bare-Metal Linux PREEMPT_RT, isolcpus & Cache-Coloring Determinism (2027-2029) |
| 418 | T068 | B | `PLANNED` | **66.5** | 9.9 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#471 | 48 | Cache-Resident Tensor-Train Compressed AI |
| 419 | T024 | B | `PLANNED` | **66.4** | 21.8 | 16.0 | 6.0 | 13.600000000000001 | 9.0 | I#445 | 2107 | Sim-to-Real Bare-Metal Transfer |
| 420 | T346 | B | `PLANNED` | **66.4** | 12.8 | 25.0 | 6.0 | 13.600000000000001 | 9.0 | I#323 | 13 | Envoy / Istio xDS Control-Plane Config Fuzzing & Validation |
| 421 | T315 | B | `PLANNED` | **66.3** | 13.4 | 25.0 | 6.0 | 11.4 | 10.5 | I#394 | 151 | DAO Governance Vote-Buying, Flash-Loan Voting & Quorum Proofs |
| 422 | T109 | B | `PLANNED` | **66.2** | 7.3 | 25.0 | 9.0 | 11.4 | 13.5 | I#92 | 4 | Browser-Extension Privilege Escalation & Capability Sandboxing (2028-2030) |
| 423 | T366 | B | `PLANNED` | **66.1** | 9.5 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#143 | 16 | OpenAPI / AsyncAPI Compiled Zero-Copy C++20 Validators |
| 424 | T401 | B | `PLANNED` | **66.1** | 5.0 | 25.0 | 12.0 | 13.600000000000001 | 10.5 | I#160 | 10 | Protein-Structure File (PDB / mmCIF) Zero-Copy Parser Hardening |
| 425 | T136 | B | `PLANNED` | **66.0** | 9.4 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#93 | 85 | Zero-Copy Guards for Kafka, MQTT 5.0, gRPC & Redis/RESP3 (2027-2029) |
| 426 | T498 | B | `PLANNED` | **66.0** | 6.4 | 25.0 | 9.0 | 13.600000000000001 | 12.0 | I#485 | 1 | Constraint-Aware PhD / M.Sc. Research-Track Recommender |
| 427 | T400 | B | `PLANNED` | **65.9** | 10.7 | 25.0 | 9.0 | 9.2 | 12.0 | I#257 | 51 | 400-Track Interim Synthesis: Unified Open-Assurance Engineering |
| 428 | T330 | B | `PLANNED` | **65.7** | 9.1 | 25.0 | 6.0 | 13.600000000000001 | 12.0 | I#449 | 47 | Formal Verification of Automated SOC SOAR Playbooks |
| 429 | T421 | B | `PLANNED` | **65.7** | 11.3 | 25.0 | 9.0 | 11.4 | 9.0 | I#372 | 47 | SIL-3 Safety-Instrumented System (SIS) Unauthorized-Write Guards |
| 430 | T096 | B | `PLANNED` | **65.7** | 7.1 | 25.0 | 15.0 | 13.600000000000001 | 5.0 | I#443 | 35 | BSL-4 Bio-Containment Lab Negative-Pressure CBF |
| 431 | T236 | B | `PLANNED` | **65.7** | 4.7 | 25.0 | 12.0 | 15.0 | 9.0 | I#291 | 13 | Radio-Telescope & Observatory Streams (VDIF / FITS) Zero-Copy Hardening (2028-2032) |
| 432 | T235 | B | `PLANNED` | **65.6** | 0.0 | 25.0 | 15.0 | 13.600000000000001 | 12.0 | I#185 | 0 | Off-Grid Disaster-Shelter Power & Water-Purification Safety Gates (2027-2030) |
| 433 | T166 | B | `PLANNED` | **65.5** | 11.5 | 21.0 | 9.0 | 15.0 | 9.0 | I#475 | 9 | Zephyr / FreeRTOS Microcontroller Safety Cartridges (Cortex-M / RISC-V) (2027-2029) |
| 434 | T188 | B | `PLANNED` | **65.4** | 11.3 | 25.0 | 6.0 | 13.600000000000001 | 9.5 | I#211 | 20 | Academic Integrity & Machine-Verifiable Research Provenance Bundles (2027-2029) |
| 435 | T355 | B | `PLANNED` | **65.2** | 10.1 | 25.0 | 6.0 | 13.600000000000001 | 10.5 | I#180 | 15 | Immutable-Backup Verification & Silent Ransomware Corruption Traps |
| 436 | T373 | B | `PLANNED` | **65.1** | 10.0 | 25.0 | 6.0 | 13.600000000000001 | 10.5 | I#216 | 14 | Mobile SDK Silent Telemetry-Exfiltration Firewall Audits |
| 437 | T095 | B | `PARTIAL` | **65.1** | 8.1 | 25.0 | 16.0 | 7.0 | 9.0 | I#253 | 7 | Zero-Copy Binary .slab (0x534C4142) Data Pipeline |
| 438 | T389 | C | `PLANNED` | **64.9** | 8.3 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#452 | 104 | CC-Link IE & Ethernet POWERLINK Cycle-Jitter Safety Barriers |
| 439 | T456 | C | `PLANNED` | **64.9** | 11.2 | 25.0 | 9.0 | 9.2 | 10.5 | I#338 | 68 | Court-Filing PDF/A Tamper-Evident Cryptographic Vaults |
| 440 | T394 | C | `PLANNED` | **64.9** | 8.3 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#426 | 44 | Memory-Leak & OOM-Killer Early-Warning Edge Predictors |
| 441 | T467 | C | `PLANNED` | **64.9** | 9.0 | 25.0 | 9.0 | 11.4 | 10.5 | I#192 | 12 | Open-Ballot Cryptographic Inclusion-Proof Checkers (Wasm3) |
| 442 | T382 | C | `PLANNED` | **64.9** | 8.3 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#429 | 3 | USB / HID Descriptor Length-Lie & BadUSB Fuzzing Guards |
| 443 | T345 | C | `PLANNED` | **64.8** | 4.7 | 25.0 | 15.0 | 13.600000000000001 | 6.5 | I#260 | 13 | NTP / NTS Clock-Skew & KoD-Spoofing Protection Guards |
| 444 | T470 | C | `PLANNED` | **64.8** | 5.9 | 25.0 | 9.0 | 11.4 | 13.5 | I#30 | 7 | Automated Verification of Official Public Press Releases |
| 445 | T331 | C | `PLANNED` | **64.8** | 2.2 | 25.0 | 12.0 | 13.600000000000001 | 12.0 | I#390 | 0 | Automated CBMC Harness Synthesis From C/C++ Header Signatures |
| 446 | T434 | C | `PLANNED` | **64.8** | 4.4 | 25.0 | 12.0 | 11.4 | 12.0 | I#294 | 0 | Airport Runway-Lighting & Stop-Bar PLC Safety Interlocks |
| 447 | T450 | C | `PLANNED` | **64.7** | 8.1 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#474 | 11 | Cleanroom Particle-Counter & Differential-Pressure Replay Guards |
| 448 | T479 | C | `PLANNED` | **64.6** | 8.2 | 25.0 | 12.0 | 11.4 | 8.0 | I#459 | 64 | Nuclear-Decommissioning Robot Dose-Rate & Motion Safety Gates |
| 449 | T352 | C | `PLANNED` | **64.6** | 10.2 | 25.0 | 9.0 | 11.4 | 9.0 | I#328 | 10 | Iceberg / Delta Lake Metadata-Commit Tamper-Evident Vaults |
| 450 | T435 | C | `PLANNED` | **64.6** | 5.7 | 25.0 | 9.0 | 11.4 | 13.5 | I#345 | 6 | Civil Aircraft Maintenance-Log Cryptographic Provenance |
| 451 | T059 | C | `PLANNED` | **64.5** | 10.0 | 25.0 | 12.0 | 7.0 | 10.5 | I#435 | 178 | 570-Sensor Chaos Engineering Certification |
| 452 | T246 | C | `PLANNED` | **64.5** | 10.5 | 21.0 | 6.0 | 15.0 | 12.0 | I#462 | 157 | Energy-Per-Packet (J/Mpkt) Carbon-Aware Security Engineering (2027-2030) |
| 453 | T314 | C | `PLANNED` | **64.5** | 5.9 | 25.0 | 12.0 | 13.600000000000001 | 8.0 | I#308 | 0 | DeFi Oracle Price-Feed Manipulation & TWAP Resilience Barriers |
| 454 | T395 | C | `PLANNED` | **64.4** | 9.3 | 25.0 | 6.0 | 13.600000000000001 | 10.5 | I#481 | 22 | Multi-Region Failover Split-Brain Prevention Proofs |
| 455 | T305 | C | `PLANNED` | **64.3** | 7.7 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#393 | 31 | Linux Kernel Character-Driver & ioctl Argument Bounds Hardening |
| 456 | T375 | C | `PLANNED` | **64.3** | 6.9 | 25.0 | 9.0 | 11.4 | 12.0 | I#297 | 8 | Offline-First Encrypted SQLite / Keystore Downgrade Verification |
| 457 | T447 | C | `PLANNED` | **64.3** | 3.2 | 25.0 | 12.0 | 13.600000000000001 | 10.5 | I#295 | 3 | Industrial Laser-Cutter & Robotic-Welder Interlock Proofs |
| 458 | T354 | C | `PLANNED` | **64.2** | 7.6 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#381 | 8 | Time-Series DB (ClickHouse / Timescale) Ingest-Flood Protection |
| 459 | T464 | C | `PLANNED` | **64.1** | 4.5 | 25.0 | 9.0 | 13.600000000000001 | 12.0 | I#238 | 7 | Library SIP2 / NCIP Patron-Privacy Protocol Hardening |
| 460 | T239 | C | `PLANNED` | **64.0** | 5.9 | 25.0 | 9.0 | 13.600000000000001 | 10.5 | I#241 | 17 | Scientific Instruments (SCPI / LXI / OPC-UA) Command-Safety Envelopes (2027-2030) |
| 461 | T472 | C | `PLANNED` | **63.9** | 8.7 | 25.0 | 9.0 | 9.2 | 12.0 | I#493 | 84 | Deep-Sea Observatory Hydrophone Telemetry Anti-Spoofing |
| 462 | T437 | C | `PLANNED` | **63.8** | 7.1 | 25.0 | 12.0 | 9.2 | 10.5 | I#465 | 22 | Tower-Crane Anti-Tipping Load-Moment & Wind CBFs |
| 463 | T055 | C | `PLANNED` | **63.5** | 15.1 | 16.0 | 12.0 | 11.4 | 9.0 | I#439 | 75 | Physical ETSI QKD Quantum Optical Fiber |
| 464 | T090 | C | `PLANNED` | **63.4** | 6.3 | 25.0 | 12.0 | 13.600000000000001 | 6.5 | I#488 | 22 | Subsea BOP & Floating LNG Terminal Defense |
| 465 | T276 | C | `PLANNED` | **63.3** | 5.7 | 25.0 | 15.0 | 13.600000000000001 | 4.0 | I#240 | 23 | MIL-STD-1553B Dual-Redundant Bus Defensive Parser & Bounds Proofs (2027-2031) |
| 466 | T327 | C | `PLANNED` | **63.1** | 6.5 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#327 | 4 | Cascading Tool-Loop & Budget-Drain Circuit Breakers |
| 467 | T139 | C | `PLANNED` | **62.8** | 3.2 | 25.0 | 12.0 | 13.600000000000001 | 9.0 | I#15 | 5 | CI/CD Pipeline Intrusion & Build-Action Anomaly Detection (2027-2029) |
| 468 | T466 | C | `PLANNED` | **62.7** | 9.8 | 25.0 | 6.0 | 11.4 | 10.5 | I#431 | 3 | Risk-Limiting Audit (RLA) Reproducible Statistical Verifiers |
| 469 | T462 | C | `PLANNED` | **62.5** | 8.1 | 25.0 | 9.0 | 11.4 | 9.0 | I#398 | 7 | Digital-Archive Metadata Integrity & Format-Migration Audits |
| 470 | T412 | C | `PLANNED` | **62.4** | 8.7 | 25.0 | 9.0 | 9.2 | 10.5 | I#290 | 85 | Smart Poultry & Barn Ventilation / Ammonia Safety Barriers |
| 471 | T018 | C | `PLANNED` | **62.1** | 19.7 | 16.0 | 6.0 | 11.4 | 9.0 | I#490 | 125 | Multi-Silicon Hardware Benchmarking |
| 472 | T444 | C | `PLANNED` | **62.0** | 7.6 | 25.0 | 9.0 | 11.4 | 9.0 | I#484 | 29 | Conveyor-Belt Friction & Thermal Fire-Risk Integrity Checks |
| 473 | T390 | C | `PLANNED` | **62.0** | 7.0 | 25.0 | 6.0 | 15.0 | 9.0 | I#437 | 14 | HART-IP & Foundation Fieldbus Process-Instrument Integrity |
| 474 | T468 | C | `PLANNED` | **61.9** | 7.5 | 25.0 | 9.0 | 11.4 | 9.0 | I#248 | 42 | Election-Night Reporting CSV / JSON Feed Integrity Vaults |
| 475 | T356 | C | `PLANNED` | **61.7** | 6.6 | 25.0 | 6.0 | 13.600000000000001 | 10.5 | I#168 | 17 | AST-Verified Zero-Regex SQL-Injection Barriers |
| 476 | T475 | C | `PLANNED` | **61.5** | 7.1 | 25.0 | 9.0 | 11.4 | 9.0 | I#500 | 53 | Coastal Tide-Station & Salinity Sensor Calibration-Drift Detection |
| 477 | T214 | C | `PLANNED` | **61.5** | 2.0 | 25.0 | 9.0 | 15.0 | 10.5 | I#220 | 1 | Maritime Container (EDIFACT / DCSA) Bill-of-Lading Integrity (2027-2030) |
| 478 | T457 | C | `PLANNED` | **61.3** | 9.9 | 25.0 | 6.0 | 11.4 | 9.0 | I#374 | 108 | Patent Prior-Art Citation Provenance & AI-Hallucination Auditing |
| 479 | T362 | C | `PLANNED` | **61.3** | 6.2 | 25.0 | 6.0 | 13.600000000000001 | 10.5 | I#169 | 20 | SAML 2.0 XML Signature-Wrapping Differential Fuzzing |
| 480 | T499 | C | `PLANNED` | **61.2** | 3.2 | 25.0 | 6.0 | 15.0 | 12.0 | I#470 | 3 | Sustainable Open-Source Security Governance & Contributor Onboarding |
| 481 | T463 | C | `PLANNED` | **60.9** | 9.5 | 25.0 | 6.0 | 11.4 | 9.0 | I#406 | 58 | Historical-Document Scan Provenance & Anti-Forgery Screening |
| 482 | T433 | C | `PLANNED` | **60.9** | 5.8 | 25.0 | 6.0 | 13.600000000000001 | 10.5 | I#441 | 10 | SWIM (System Wide Information Management) XML/JSON Feed Guards |
| 483 | T168 | C | `PLANNED` | **60.8** | 6.8 | 21.0 | 9.0 | 15.0 | 9.0 | I#199 | 28 | Unikernel (Unikraft / OSv / MirageOS) Single-Address-Space Appliances (2027-2030) |
| 484 | T279 | C | `PLANNED` | **60.7** | 3.2 | 21.0 | 15.0 | 15.0 | 6.5 | I#68 | 3 | TETRA / P25 / DMR Public-Safety Radio Control-Channel Resilience (2027-2030) |
| 485 | T196 | C | `PLANNED` | **60.7** | 1.2 | 25.0 | 9.0 | 15.0 | 10.5 | I#79 | 1 | Build-Script & Compiler Backdoor Detection (XZ-Class Supply Chain) (2027-2030) |
| 486 | T032 | C | `PLANNED` | **60.6** | 17.4 | 16.0 | 9.0 | 9.2 | 9.0 | I#479 | 624 | Neuromorphic Event-Camera Hardware |
| 487 | T424 | C | `PLANNED` | **60.6** | 4.7 | 25.0 | 9.0 | 11.4 | 10.5 | I#430 | 13 | Fuel Tank-Farm Overfill & Valve-Lineup Mutual-Exclusion Proofs |
| 488 | T167 | C | `PLANNED` | **59.3** | 3.7 | 21.0 | 9.0 | 13.600000000000001 | 12.0 | I#412 | 7 | FPGA / Verilog Wire Parsers & Formal C++20 Equivalence Proofs (2028-2031) |
| 489 | T250 | C | `PLANNED` | **59.3** | 5.1 | 21.0 | 9.0 | 9.2 | 15.0 | I#369 | 0 | Grand 250-Track 2027-2032 Capstone: Universal Verified Assurance Fabric (2030-2032) |
| 490 | T376 | C | `PLANNED` | **58.6** | 2.0 | 25.0 | 9.0 | 13.600000000000001 | 9.0 | I#289 | 2 | SIP / SDP / RTP Toll-Fraud & Zero-Copy Parser-RCE Defense |
| 491 | T360 | C | `PLANNED` | **58.0** | 5.1 | 25.0 | 6.0 | 11.4 | 10.5 | I#151 | 16 | Analytical-Query (OLAP) Timing & Cache-Size Side-Channel Guards |
| 492 | T428 | C | `PLANNED` | **57.1** | 7.9 | 25.0 | 6.0 | 9.2 | 9.0 | I#416 | 36 | Grain-Silo Moisture, CO2 & Dust-Explosion Sensor Integrity |
| 493 | T306 | C | `PLANNED` | **57.0** | 2.9 | 25.0 | 9.0 | 13.600000000000001 | 6.5 | I#117 | 4 | HTML5 / CSS Layout-Parser Grammar-Aware Fuzzing |
| 494 | T500 | C | `PLANNED` | **56.7** | 10.0 | 21.0 | 6.0 | 9.2 | 10.5 | I#486 | 2 | GRAND 500-TRACK CAPSTONE: The Verified Sovereign Ecosystem (2027-2032) |
| 495 | T200 | C | `PLANNED` | **56.3** | 5.1 | 21.0 | 6.0 | 9.2 | 15.0 | I#360 | 0 | Grand 200-Track Synthesis: Universal Verified Safety Kernels (2027-2032) (2030-2032) |
| 496 | T086 | C | `PLANNED` | **56.2** | 9.3 | 16.0 | 9.0 | 11.4 | 10.5 | I#483 | 80 | Cross-Silicon Physical NPU NAS |
| 497 | T074 | D | `PLANNED` | **55.5** | 7.8 | 16.0 | 12.0 | 9.2 | 10.5 | I#286 | 52 | Physical Solar/Battery Watt-Meter Profiling |
| 498 | T385 | D | `PLANNED` | **54.3** | 0.7 | 25.0 | 6.0 | 13.600000000000001 | 9.0 | I#440 | 0 | TPM 2.0 Command-Marshal Fuzzing Using Software TPM (swtpm) |
| 499 | T300 | D | `PLANNED` | **53.1** | 3.4 | 21.0 | 6.0 | 9.2 | 13.5 | I#395 | 1 | Grand 300-Track Master Vision (2027-2032): Verified Sensing & Active Safety (2030-2032) |
| 500 | T045 | D | `PLANNED` | **44.6** | 4.9 | 16.0 | 12.0 | 9.2 | 2.5 | I#321 | 1 | Physical Field-Module Chassis Anti-Capture |

## 5. Complete Industrial Priority Ranking (All 500 Tracks: I#1 to I#500)

| I# | ID | Tier | Status | Ind | Pain/25 | Ready/25 | Dep/20 | Reg/15 | Spd/15 | Acad# | Track Name |
| ---: | :---: | :---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 1 | T131 | S | `PARTIAL` | **94.8** | 21.8 | 23.0 | 20.0 | 15.0 | 15.0 | A#20 | EU CRA & AI Act Continuous Assurance-as-Code (2027-2029) |
| 2 | T104 | S | `PLANNED` | **91.0** | 25.0 | 23.0 | 18.0 | 10.0 | 15.0 | A#7 | Post-Quantum Wallets, DIDs & Verifiable Credentials (2028-2030) |
| 3 | T113 | S | `PLANNED` | **88.4** | 25.0 | 13.4 | 20.0 | 15.0 | 15.0 | A#261 | Ethical robots.txt / TDM-Compliant & Provenance-Signed Crawling (2027-2030) |
| 4 | T112 | S | `PLANNED` | **86.8** | 25.0 | 19.8 | 20.0 | 7.0 | 15.0 | A#8 | Zero-Cost eBPF/XDP Defensive Crawler Tarpits & Flood Control (2027-2028) |
| 5 | T120 | S | `PLANNED` | **86.8** | 21.8 | 23.0 | 20.0 | 7.0 | 15.0 | A#27 | LLM-Generated vs. Human-Hardened Security Parser Benchmark (2027-2029) |
| 6 | T115 | S | `PARTIAL` | **86.6** | 21.8 | 19.8 | 20.0 | 10.0 | 15.0 | A#79 | Dark-Web & Threat-Intel Crawler Wasm3/eBPF Egress Air-Gap (2027-2029) |
| 7 | T110 | S | `PARTIAL` | **86.0** | 18.6 | 19.0 | 20.0 | 15.0 | 13.4 | A#257 | Client-Side Deepfake Stream Screening & C2PA Provenance (2028-2032) |
| 8 | T101 | S | `PLANNED` | **85.4** | 25.0 | 23.0 | 20.0 | 4.0 | 13.4 | A#9 | Zero-Allocation Mempool & MEV Pre-Execution Gates (2027) |
| 9 | T176 | S | `PLANNED` | **84.8** | 21.8 | 23.0 | 18.0 | 7.0 | 15.0 | A#104 | ISO 20022 Payment-Message Hardening & Invoice/BEC Fraud Gates (2027-2029) |
| 10 | T102 | S | `PARTIAL` | **83.8** | 25.0 | 19.8 | 20.0 | 4.0 | 15.0 | A#177 | Formal Verification of Cross-Chain Bridges & Light Clients (2027-2028) |
| 11 | T116 | S | `PARTIAL` | **83.8** | 25.0 | 19.8 | 20.0 | 4.0 | 15.0 | A#15 | Model Context Protocol (MCP) Industrial Tool-Use Firewall (2027-2028) |
| 12 | T126 | S | `PARTIAL` | **83.6** | 18.6 | 25.0 | 18.0 | 7.0 | 15.0 | A#57 | FIPS 205 (SLH-DSA) vs. ML-DSA Crypto-Agility & DoS (2027-2029) |
| 13 | T150 | S | `PLANNED` | **83.6** | 18.6 | 23.0 | 20.0 | 7.0 | 15.0 | A#108 | 2032 Capstone: Epistemic Integrity & Anti-Sybil Trust Fabrics (2030-2032) |
| 14 | T209 | S | `PLANNED` | **83.6** | 18.6 | 23.0 | 20.0 | 7.0 | 15.0 | A#17 | Post-Quantum Threshold Signatures & DKG Protocol Verification (2028-2032) |
| 15 | T139 | S | `PLANNED` | **83.4** | 25.0 | 13.4 | 20.0 | 10.0 | 15.0 | A#467 | CI/CD Pipeline Intrusion & Build-Action Anomaly Detection (2027-2029) |
| 16 | T206 | S | `PLANNED` | **82.5** | 25.0 | 23.0 | 15.5 | 4.0 | 15.0 | A#21 | ETSI QKD 014 Key-Management API Fuzzing & Fallback State Proofs (2027-2030) |
| 17 | T103 | S | `PARTIAL` | **82.4** | 21.8 | 25.0 | 20.0 | 4.0 | 11.6 | A#163 | libp2p / DevP2P Consensus Wire Dissectors & Eclipse Defense (2027) |
| 18 | T185 | A | `PLANNED` | **81.6** | 25.0 | 16.6 | 18.0 | 7.0 | 15.0 | A#33 | Encrypted DNS (DoH / DoQ) & Zero-Leak Enterprise Egress Guards (2027-2029) |
| 19 | T213 | A | `PARTIAL` | **81.4** | 25.0 | 19.0 | 14.0 | 10.0 | 13.4 | A#12 | EU Battery Passport SOH Tampering Detection (prop22 Sequel) (2027-2030) |
| 20 | T108 | A | `PLANNED` | **80.6** | 21.8 | 19.8 | 20.0 | 4.0 | 15.0 | A#14 | Real-Time Phishing, Homograph & Malicious Wasm Tab Guard (2027-2029) |
| 21 | T111 | A | `PLANNED` | **80.4** | 25.0 | 13.4 | 20.0 | 7.0 | 15.0 | A#37 | Autonomous Web-Agent Indirect Prompt-Injection Firewall (2027-2029) |
| 22 | T211 | A | `PLANNED` | **79.8** | 15.4 | 23.0 | 18.0 | 10.0 | 13.4 | A#81 | EU Digital Product Passport (DPP / GS1 Digital Link) Hardening (2027-2029) |
| 23 | T251 | A | `PARTIAL` | **79.4** | 15.4 | 25.0 | 20.0 | 4.0 | 15.0 | A#62 | IEEE 802.11bf Wi-Fi Sensing Frame Dissectors & Privacy-Gated Pipelines (2027-2030) |
| 24 | T183 | A | `PLANNED` | **78.6** | 18.6 | 23.0 | 18.0 | 4.0 | 15.0 | A#30 | E2EE Messaging (MLS RFC 9420 / Double Ratchet) Formal Verification (2028-2031) |
| 25 | T496 | A | `PLANNED` | **78.4** | 12.2 | 19.8 | 20.0 | 13.0 | 13.4 | A#175 | Cross-Jurisdictional Cyber-Safety Certification Crosswalk (EU/UK/JP/AU) |
| 26 | T107 | A | `PLANNED` | **77.4** | 18.6 | 19.8 | 20.0 | 4.0 | 15.0 | A#31 | Sub-Microsecond HTTP/3 (QUIC) & TLS 1.3 ECH Sanitizer (2027-2029) |
| 27 | T156 | A | `PLANNED` | **77.4** | 15.4 | 23.0 | 20.0 | 4.0 | 15.0 | A#204 | DNA/RNA Sequencing Formats (FASTQ / BAM / VCF) Parser Hardening (2027-2029) |
| 28 | T221 | A | `PLANNED` | **77.0** | 18.6 | 13.4 | 20.0 | 10.0 | 15.0 | A#178 | Privacy-Preserving LMS & Classroom Analytics (xAPI / LTI 1.3) (2027-2029) |
| 29 | T106 | A | `PARTIAL` | **76.8** | 15.4 | 23.0 | 18.0 | 7.0 | 13.4 | A#5 | Zero-Disk Ephemeral Browser-Isolation Ring (2027-2028) |
| 30 | T470 | A | `PLANNED` | **76.4** | 21.8 | 10.2 | 18.0 | 13.0 | 13.4 | A#444 | Automated Verification of Official Public Press Releases |
| 31 | T124 | A | `PARTIAL` | **76.2** | 12.2 | 25.0 | 20.0 | 4.0 | 15.0 | A#68 | Verified Cross-Language FFI (Rust #![no_std] <-> C++20) (2027-2030) |
| 32 | T021 | A | `BUILT` | **75.8** | 12.2 | 25.0 | 20.0 | 7.0 | 11.6 | A#16 | W^X eBPF LSM & Wasm3/LuaJIT AI Sandboxing |
| 33 | T006 | A | `BUILT` | **75.6** | 12.2 | 25.0 | 18.0 | 7.0 | 13.4 | A#32 | Kernel eBPF LSM & Sovereign CAS |
| 34 | T309 | A | `PLANNED` | **75.4** | 21.8 | 16.6 | 18.0 | 4.0 | 15.0 | A#237 | OAuth 2.1 / PKCE / OIDC State-Machine Formal Verification |
| 35 | T138 | A | `PLANNED` | **75.2** | 21.8 | 19.8 | 18.0 | 4.0 | 11.6 | A#71 | Serverless, MicroVM & Wasm Multi-Tenant Escape Defense (2027-2030) |
| 36 | T130 | A | `PARTIAL` | **75.2** | 21.8 | 19.0 | 14.0 | 7.0 | 13.4 | A#358 | HNDL Triage & Automated Cryptographic Inventory (CBOM) (2027-2030) |
| 37 | T140 | A | `PLANNED` | **75.0** | 18.6 | 19.8 | 18.0 | 7.0 | 11.6 | A#134 | Kernel io_uring & AF_XDP Abuse Detection via bpf LSM (2027-2029) |
| 38 | T144 | A | `PLANNED` | **75.0** | 15.4 | 16.6 | 18.0 | 10.0 | 15.0 | A#67 | Consumer Smart-Home (Matter / Thread / Zigbee) Privacy Air-Gap (2027-2030) |
| 39 | T157 | A | `PLANNED` | **75.0** | 15.4 | 16.6 | 18.0 | 10.0 | 15.0 | A#156 | Privacy-Preserving Local DNA-Synthesis Order Screening (2028-2031) |
| 40 | T114 | A | `PLANNED` | **74.4** | 21.8 | 16.6 | 14.0 | 7.0 | 15.0 | A#58 | Poisoned-Web, SEO-Spam & LLM-Slop Collapse Defense (2028-2031) |
| 41 | T190 | A | `PLANNED` | **74.4** | 21.8 | 16.6 | 14.0 | 7.0 | 15.0 | A#34 | Multilingual & Low-Resource Language Phishing Detection at the Edge (2028-2031) |
| 42 | T228 | A | `PLANNED` | **74.2** | 15.4 | 19.8 | 20.0 | 4.0 | 15.0 | A#260 | 3D Assets (glTF / USDZ), Fonts & Game-Mod Wasm3 Sandboxing (2027-2030) |
| 43 | T075 | A | `PARTIAL` | **74.2** | 15.4 | 19.0 | 20.0 | 10.0 | 9.8 | A#118 | Reproducible Zero-Trust 15-Repo Build DAG |
| 44 | T207 | A | `PLANNED` | **74.0** | 18.6 | 13.4 | 20.0 | 7.0 | 15.0 | A#389 | Quantum-Cloud (OpenQASM 3.0) Parser Hardening & Crosstalk Detection (2028-2031) |
| 45 | T177 | B | `PLANNED` | **73.8** | 18.6 | 19.8 | 18.0 | 4.0 | 13.4 | A#133 | Card-Payment (ISO 8583 / EMV) Sub-Millisecond Fraud & False-Decline Control (2027-2030) |
| 46 | T142 | B | `PLANNED` | **73.5** | 18.6 | 25.0 | 15.5 | 4.0 | 10.4 | A#18 | Connected Medical Messaging (HL7/FHIR) & Infusion-Pump CBFs (2028-2031) |
| 47 | T182 | B | `PLANNED` | **73.1** | 25.0 | 16.6 | 15.5 | 4.0 | 12.0 | A#226 | Email (SMTP / IMAP / MIME / PDF / Office) Zero-Alloc Attachment Sanitizers (2027-2029) |
| 48 | T017 | B | `BUILT` | **72.8** | 15.4 | 25.0 | 12.0 | 7.0 | 13.4 | A#74 | FLAGSHIP AI: Sub-80 ns Explainable AI (XAI) |
| 49 | T151 | B | `PLANNED` | **72.8** | 12.2 | 25.0 | 20.0 | 4.0 | 11.6 | A#54 | DICOM / PACS Medical-Imaging Hardening & Pixel-Integrity Screening (2027-2029) |
| 50 | T158 | B | `PLANNED` | **72.6** | 15.4 | 19.8 | 14.0 | 10.0 | 13.4 | A#36 | Genomic Biobank & EHR (OMOP) Zero-Disk Privacy & Re-Identification Guards (2027-2030) |
| 51 | T225 | B | `PLANNED` | **72.2** | 18.6 | 16.6 | 18.0 | 4.0 | 15.0 | A#53 | Open Fuzzing & Formal-Methods Lab Curriculum (CBMC + Z3 + libFuzzer) (2027-2029) |
| 52 | T307 | B | `PLANNED` | **72.2** | 18.6 | 16.6 | 18.0 | 4.0 | 15.0 | A#251 | WebRTC (ICE / DTLS / SRTP) Signaling & Media-Frame Hardening |
| 53 | T152 | B | `PLANNED` | **72.2** | 12.2 | 23.0 | 18.0 | 4.0 | 15.0 | A#45 | Closed-Loop Artificial Pancreas (CGM / Insulin-Pump) Safety Barriers (2027-2030) |
| 54 | T197 | B | `PLANNED` | **72.0** | 18.6 | 13.4 | 18.0 | 7.0 | 15.0 | A#231 | Embedded Database (SQLite / DuckDB / RocksDB) Fuzzing & Crash Safety (2027-2029) |
| 55 | T231 | B | `PLANNED` | **71.7** | 12.2 | 25.0 | 15.5 | 7.0 | 12.0 | A#47 | eIDAS 2.0 / SD-JWT Verifiable-Credential Parser & Proof Hardening (2027-2030) |
| 56 | T038 | B | `PARTIAL` | **71.6** | 25.0 | 19.0 | 12.0 | 4.0 | 11.6 | A#55 | Megawatt EV Charging, V2G & BESS Microgrids |
| 57 | T119 | B | `PLANNED` | **71.4** | 25.0 | 13.4 | 14.0 | 4.0 | 15.0 | A#238 | Token-Timing Side-Channel & Model-Extraction Defense (2028-2030) |
| 58 | T284 | B | `PLANNED` | **71.4** | 18.6 | 19.8 | 14.0 | 4.0 | 15.0 | A#13 | Maritime Search-and-Rescue Drift-Buoy & Oil-Spill Telemetry Integrity (2027-2030) |
| 59 | T121 | B | `BUILT` | **71.4** | 15.4 | 25.0 | 12.0 | 4.0 | 15.0 | A#11 | Fuzzing-to-Formal CEGIS Hardening Loop (2027) |
| 60 | T069 | B | `PLANNED` | **71.2** | 21.8 | 19.8 | 14.0 | 4.0 | 11.6 | A#196 | Autonomous Forestry Harvesters & Greenhouses |
| 61 | T186 | B | `PLANNED` | **71.2** | 21.8 | 19.8 | 14.0 | 4.0 | 11.6 | A#126 | On-Device Anti-Vishing & Real-Time Voice-Clone Scam Screening (2027-2030) |
| 62 | T488 | B | `PLANNED` | **71.2** | 21.8 | 13.4 | 14.0 | 7.0 | 15.0 | A#172 | Passwordless Recovery-Flow Formal Security & Usability Proofs |
| 63 | T056 | B | `PLANNED` | **71.0** | 21.8 | 19.8 | 12.0 | 4.0 | 13.4 | A#256 | Autonomous Underground Mining Haul-Truck AI |
| 64 | T149 | B | `PLANNED` | **71.0** | 18.6 | 13.4 | 20.0 | 4.0 | 15.0 | A#379 | Automated Bio-Digital Lab (SiLA 2) Safe-Protocol Barriers (2029-2032) |
| 65 | T178 | B | `PLANNED` | **71.0** | 18.6 | 13.4 | 14.0 | 10.0 | 15.0 | A#122 | Fairness & Conformal Group-Parity Auditing in Insurance & Credit AI (2028-2031) |
| 66 | T004 | B | `BUILT` | **71.0** | 15.4 | 25.0 | 12.0 | 7.0 | 11.6 | A#2 | Post-Quantum & 5G Slicing |
| 67 | T050 | B | `BUILT` | **71.0** | 15.4 | 25.0 | 12.0 | 7.0 | 11.6 | A#115 | Grounded Neuro-Symbolic SOC Copilots |
| 68 | T279 | B | `PLANNED` | **71.0** | 15.4 | 16.6 | 20.0 | 7.0 | 12.0 | A#484 | TETRA / P25 / DMR Public-Safety Radio Control-Channel Resilience (2027-2030) |
| 69 | T297 | B | `PARTIAL` | **70.6** | 15.4 | 19.8 | 18.0 | 4.0 | 13.4 | A#88 | Formal Information-Flow Proofs for Zero-Disk Sensor Gateways (2028-2032) |
| 70 | T469 | B | `PLANNED` | **70.6** | 12.2 | 19.8 | 20.0 | 7.0 | 11.6 | A#220 | Anonymous Whistleblower Drop-Box Zero-Metadata Proxies |
| 71 | T215 | B | `PLANNED` | **70.4** | 18.6 | 13.4 | 12.0 | 13.0 | 13.4 | A#211 | Pharmaceutical Track-and-Trace (DSCSA / EPCIS 2.0) Anti-Cloning (2027-2030) |
| 72 | T301 | B | `PLANNED` | **70.4** | 9.0 | 23.0 | 18.0 | 7.0 | 13.4 | A#171 | Filesystem Image Fuzzing (ext4 / btrfs / ZFS Metadata Bounds) |
| 73 | T357 | B | `PLANNED` | **70.2** | 25.0 | 10.2 | 16.0 | 4.0 | 15.0 | A#415 | GraphQL Depth, Alias & Cost-Amplification Pre-Execution Gates |
| 74 | T132 | B | `PLANNED` | **70.2** | 21.8 | 13.4 | 14.0 | 13.0 | 8.0 | A#210 | Adversarial AI Supply-Chain & ONNX Graph Tampering Defense (2027-2030) |
| 75 | T268 | B | `PLANNED` | **70.2** | 15.4 | 19.8 | 16.0 | 4.0 | 15.0 | A#50 | Smart Operating-Room (OR) IEEE 11073 SDC Telemetry Security (2028-2031) |
| 76 | T180 | B | `PLANNED` | **70.2** | 12.2 | 23.0 | 16.0 | 4.0 | 15.0 | A#24 | Offline CBDC Token Double-Spend & CBMC/Z3 Protocol Proofs (2028-2032) |
| 77 | T002 | B | `BUILT` | **70.0** | 15.4 | 25.0 | 14.0 | 4.0 | 11.6 | A#39 | Industrial SCADA & Smart Grid |
| 78 | T194 | B | `PLANNED` | **70.0** | 15.4 | 10.2 | 18.0 | 13.0 | 13.4 | A#161 | Carbon-Emissions MRV Telemetry Anti-Greenwashing Verification (2028-2031) |
| 79 | T196 | B | `PLANNED` | **69.8** | 25.0 | 10.2 | 16.0 | 7.0 | 11.6 | A#485 | Build-Script & Compiler Backdoor Detection (XZ-Class Supply Chain) (2027-2030) |
| 80 | T060 | B | `PARTIAL` | **69.8** | 15.4 | 19.0 | 18.0 | 4.0 | 13.4 | A#65 | The 5-Tier National Cyber-Shield Reference Stack |
| 81 | T329 | B | `PLANNED` | **69.8** | 15.4 | 16.6 | 18.0 | 10.0 | 9.8 | A#338 | Autonomous Code-Interpreter Sandbox Escape Auditing |
| 82 | T198 | B | `PLANNED` | **69.6** | 18.6 | 13.4 | 16.0 | 10.0 | 11.6 | A#145 | Runtime eBPF Dead-Code Pruning & Reachable-Vulnerability Triage (2027-2029) |
| 83 | T105 | B | `PLANNED` | **69.4** | 25.0 | 13.4 | 12.0 | 4.0 | 15.0 | A#164 | DePIN Sybil-Proof IoT & Energy Telemetry Integrity (2028-2031) |
| 84 | T083 | B | `PARTIAL` | **69.4** | 18.6 | 19.8 | 12.0 | 4.0 | 15.0 | A#166 | 1,000-Robot Warehouse AMR /dev/shm & Cold-Chain |
| 85 | T199 | B | `PLANNED` | **69.4** | 15.4 | 16.6 | 20.0 | 4.0 | 13.4 | A#323 | Document & Media Viewer (PDF / SVG / PNG / Font) Zero-Copy Hardening (2027-2030) |
| 86 | T238 | B | `PLANNED` | **69.4** | 9.0 | 23.0 | 20.0 | 4.0 | 13.4 | A#120 | Weather / Climate Data (GRIB2 / NetCDF4 / HDF5) Parser Fuzzing (2027-2030) |
| 87 | T061 | B | `PLANNED` | **69.2** | 18.6 | 23.0 | 12.0 | 4.0 | 11.6 | A#26 | Deep Koopman Operator Linearization + CBFs |
| 88 | T218 | B | `PLANNED` | **69.2** | 18.6 | 16.6 | 12.0 | 7.0 | 15.0 | A#52 | E-Scooter / E-Bike Shared Fleet BMS & Thermal-Runaway Barriers (2027-2029) |
| 89 | T348 | B | `PLANNED` | **69.2** | 18.6 | 10.2 | 20.0 | 7.0 | 13.4 | A#374 | Containerd / OCI Runtime Syscall & Mount-Propagation Auditing |
| 90 | T067 | B | `PARTIAL` | **69.2** | 15.4 | 19.0 | 12.0 | 13.0 | 9.8 | A#328 | Automotive UN R155 Drive-by-Wire vSOC |
| 91 | T374 | B | `PLANNED` | **69.2** | 12.2 | 16.6 | 20.0 | 7.0 | 13.4 | A#319 | Cross-Platform Bridge (JS <-> Native C++) FFI Bounds Auditing |
| 92 | T109 | B | `PLANNED` | **69.0** | 21.8 | 10.2 | 18.0 | 4.0 | 15.0 | A#422 | Browser-Extension Privilege Escalation & Capability Sandboxing (2028-2030) |
| 93 | T136 | B | `PLANNED` | **69.0** | 21.8 | 10.2 | 18.0 | 4.0 | 15.0 | A#425 | Zero-Copy Guards for Kafka, MQTT 5.0, gRPC & Redis/RESP3 (2027-2029) |
| 94 | T308 | B | `PLANNED` | **69.0** | 21.8 | 10.2 | 18.0 | 4.0 | 15.0 | A#360 | WebGPU / WGSL Shader Validation & GPU-Memory Isolation |
| 95 | T310 | B | `PLANNED` | **69.0** | 18.6 | 13.4 | 18.0 | 4.0 | 15.0 | A#246 | Automated CSP / COOP / COEP / CORS Policy-Conflict Verification |
| 96 | T349 | B | `PLANNED` | **69.0** | 18.6 | 13.4 | 18.0 | 4.0 | 15.0 | A#243 | Infrastructure-as-Code (Terraform / OpenTofu) Security-Invariant Proofs |
| 97 | T172 | B | `PLANNED` | **69.0** | 15.4 | 16.6 | 18.0 | 4.0 | 15.0 | A#214 | BLE 6.0, UWB & NFC Relay / Distance-Bounding Protocol Verification (2027-2029) |
| 98 | T249 | B | `PLANNED` | **69.0** | 15.4 | 16.6 | 18.0 | 4.0 | 15.0 | A#185 | Sentinel-Bench v2.0 — Cross-Domain Verified Assurance Standard (2028-2031) |
| 99 | T248 | B | `PLANNED` | **68.8** | 12.2 | 16.6 | 18.0 | 7.0 | 15.0 | A#100 | Automated Crash-to-Minimal-Patch Synthesis From Fuzz + SMT Logs (2028-2031) |
| 100 | T187 | B | `PLANNED` | **68.6** | 25.0 | 10.2 | 16.0 | 4.0 | 13.4 | A#359 | Home-Router Elderly & Child Online-Fraud Shielding (Zero-Cloud) (2027-2029) |
| 101 | T242 | B | `PLANNED` | **68.6** | 18.6 | 16.6 | 16.0 | 4.0 | 13.4 | A#103 | Smart Heat-Pump & Thermal-Mass Grid Controllers — Safety CBFs (2027-2030) |
| 102 | T492 | B | `PLANNED` | **68.6** | 15.4 | 16.6 | 18.0 | 7.0 | 11.6 | A#248 | FMI / FMU Co-Simulation Wrapper Fuzzing & Bounds Hardening |
| 103 | T317 | B | `PLANNED` | **68.6** | 15.4 | 13.4 | 20.0 | 10.0 | 9.8 | A#212 | EPUB / PDF / Office Crawler Extraction Sandboxing (Wasm3) |
| 104 | T184 | B | `PLANNED` | **68.4** | 18.6 | 13.4 | 16.0 | 7.0 | 13.4 | A#317 | Court-Admissible Cryptographic Chain-of-Custody Evidence Vaults (2027-2030) |
| 105 | T155 | B | `PLANNED` | **68.4** | 15.4 | 16.6 | 16.0 | 7.0 | 13.4 | A#139 | Rehabilitation Exoskeletons & Prosthetic-Limb Torque Safety Barriers (2028-2031) |
| 106 | T220 | B | `PLANNED` | **68.2** | 21.8 | 13.4 | 14.0 | 4.0 | 15.0 | A#222 | Automated Parcel-Sorting Shuttles & Warehouse Zone Interlocks (2027-2029) |
| 107 | T118 | B | `PLANNED` | **68.2** | 21.8 | 7.0 | 16.0 | 10.0 | 13.4 | A#325 | Memory-Poisoning & Persistent RAG Injection Defense (2028-2030) |
| 108 | T285 | B | `PLANNED` | **68.2** | 18.6 | 16.6 | 14.0 | 4.0 | 15.0 | A#59 | Emergency-Vehicle (EMS / Fire) V2X Priority-Signal Authentication (2027-2030) |
| 109 | T022 | B | `PARTIAL` | **68.2** | 15.4 | 19.0 | 14.0 | 10.0 | 9.8 | A#38 | Actuarial Cyber-Risk & NIS2 AI Assurance |
| 110 | T487 | B | `PLANNED` | **68.2** | 15.4 | 10.2 | 18.0 | 13.0 | 11.6 | A#314 | Cookie-Consent Banner GDPR Compliance Verification |
| 111 | T163 | B | `PLANNED` | **68.0** | 18.6 | 13.4 | 14.0 | 7.0 | 15.0 | A#82 | Anti-Fingerprinting & P300 Cognitive-Privacy Spectral Sanitization (2028-2032) |
| 112 | T005 | B | `BUILT` | **68.0** | 15.4 | 25.0 | 12.0 | 4.0 | 11.6 | A#51 | Aerospace & Surgical Robotics |
| 113 | T036 | B | `BUILT` | **68.0** | 15.4 | 25.0 | 12.0 | 4.0 | 11.6 | A#91 | FLAGSHIP AI: Causal & Counterfactual Deep AI |
| 114 | T084 | B | `PARTIAL` | **68.0** | 12.2 | 19.0 | 20.0 | 7.0 | 9.8 | A#224 | Zero-Heap C++20 Memory-Safety & CFI Proof |
| 115 | T123 | B | `PARTIAL` | **68.0** | 12.2 | 19.0 | 20.0 | 7.0 | 9.8 | A#66 | Proof-Carrying Wasm3 & eBPF Hot-Patches (2028-2031) |
| 116 | T243 | B | `PLANNED` | **67.8** | 18.6 | 19.8 | 12.0 | 4.0 | 13.4 | A#46 | Second-Life EV Battery Aggregation & Multi-Chemistry BMS Defense (2028-2031) |
| 117 | T306 | B | `PLANNED` | **67.8** | 18.6 | 10.2 | 20.0 | 4.0 | 15.0 | A#493 | HTML5 / CSS Layout-Parser Grammar-Aware Fuzzing |
| 118 | T320 | B | `PLANNED` | **67.8** | 15.4 | 13.4 | 14.0 | 10.0 | 15.0 | A#276 | WARC Web-Archive Cryptographic Provenance & Bit-Rot Verification |
| 119 | T041 | B | `PLANNED` | **67.6** | 15.4 | 16.6 | 14.0 | 10.0 | 11.6 | A#376 | Pharmaceutical Bioreactor GMP & CAS Lineage |
| 120 | T016 | B | `PARTIAL` | **67.4** | 18.6 | 23.0 | 12.0 | 4.0 | 9.8 | A#3 | Physics-Informed Neural + ODE Co-Design |
| 121 | T396 | B | `PARTIAL` | **67.4** | 15.4 | 19.0 | 14.0 | 4.0 | 15.0 | A#396 | Undirected vs. Dictionary vs. LLM-Seeded Fuzzing Benchmarks |
| 122 | T175 | B | `PLANNED` | **67.4** | 15.4 | 16.6 | 18.0 | 4.0 | 13.4 | A#130 | Civil Emergency-Alert Systems (CAP / Cell Broadcast) Anti-Spoofing (2027-2030) |
| 123 | T181 | B | `PLANNED` | **67.4** | 15.4 | 16.6 | 18.0 | 4.0 | 13.4 | A#234 | Zero-Copy Live Memory Forensics & DFA Rootkit Detection (2027-2029) |
| 124 | T080 | B | `PARTIAL` | **67.2** | 18.6 | 19.0 | 14.0 | 4.0 | 11.6 | A#230 | Multi-Task Shared-Backbone 5-Cartridge AI |
| 125 | T277 | B | `PLANNED` | **67.2** | 12.2 | 23.0 | 16.0 | 4.0 | 12.0 | A#186 | ARINC 429 & AFDX (ARINC 664) Deterministic Avionics Bus Safety Gates (2027-2030) |
| 126 | T303 | B | `PLANNED` | **67.2** | 12.2 | 16.6 | 18.0 | 7.0 | 13.4 | A#56 | eBPF Verifier Edge-Case & Bounds-Tracking Soundness Audits |
| 127 | T247 | B | `PLANNED` | **67.0** | 18.6 | 16.6 | 18.0 | 4.0 | 9.8 | A#406 | Legacy Industrial Lifespan Extension via Bump-in-the-Wire Shims (2027-2030) |
| 128 | T361 | B | `PLANNED` | **67.0** | 18.6 | 13.4 | 16.0 | 4.0 | 15.0 | A#137 | FIDO2 / WebAuthn CBOR Attestation Formal Verification |
| 129 | T397 | B | `PLANNED` | **67.0** | 15.4 | 16.6 | 16.0 | 4.0 | 15.0 | A#190 | Coverage-Guided CBMC Unwind-Bound & Slice Optimization |
| 130 | T405 | B | `PLANNED` | **67.0** | 15.4 | 16.6 | 16.0 | 4.0 | 15.0 | A#340 | Hospital Pharmacy Dispensing-Robot Command Validation |
| 131 | T367 | B | `PLANNED` | **66.8** | 21.8 | 13.4 | 16.0 | 4.0 | 11.6 | A#295 | Webhook Replay, SSRF & Signature-Canonicalization Hardening |
| 132 | T012 | B | `PLANNED` | **66.8** | 15.4 | 16.6 | 18.0 | 7.0 | 9.8 | A#63 | Verifiable & Zero-Knowledge Edge AI |
| 133 | T033 | B | `PLANNED` | **66.8** | 15.4 | 16.6 | 18.0 | 7.0 | 9.8 | A#408 | Physical DRAM Rowhammer & Uncore PMU |
| 134 | T037 | B | `BUILT` | **66.8** | 12.2 | 25.0 | 14.0 | 4.0 | 11.6 | A#6 | Formal SMT Verification of Neural-CBF Guards |
| 135 | T160 | B | `PLANNED` | **66.4** | 18.6 | 19.8 | 9.0 | 4.0 | 15.0 | A#140 | Organ-on-Chip & Automated Microfluidic Bioreactor Safety Barriers (2028-2032) |
| 136 | T232 | B | `PLANNED` | **66.4** | 15.4 | 13.4 | 16.0 | 10.0 | 11.6 | A#289 | Civic Open-Data Portal Anti-Poisoning & Provenance Receipts (2027-2030) |
| 137 | T281 | B | `PLANNED` | **66.2** | 15.4 | 19.8 | 12.0 | 4.0 | 15.0 | A#29 | Through-Rubble UWB / Wi-Fi Survivor-Heartbeat Detection (2027-2031) |
| 138 | T278 | B | `PARTIAL` | **66.2** | 12.2 | 23.0 | 18.0 | 4.0 | 9.0 | A#341 | STANAG 4586 Interoperable Ground-Control Command Validation (2027-2030) |
| 139 | T299 | B | `PARTIAL` | **66.2** | 12.2 | 19.0 | 16.0 | 4.0 | 15.0 | A#41 | Cross-Domain Safety-Kernel Transferability (ICS, Medical, RF & Avionics) (2028-2031) |
| 140 | T241 | B | `PLANNED` | **66.2** | 12.2 | 16.6 | 20.0 | 4.0 | 13.4 | A#192 | Virtual Power Plants (IEEE 2030.5 / OpenADR 3.0) Load-Spike Barriers (2027-2030) |
| 141 | T432 | B | `PLANNED` | **66.2** | 9.0 | 19.8 | 20.0 | 4.0 | 13.4 | A#207 | ACARS / CPDLC Aviation Datalink Bounded Parser Hardening |
| 142 | T054 | B | `PARTIAL` | **66.0** | 15.4 | 23.0 | 12.0 | 4.0 | 11.6 | A#173 | Deep Survival Analysis & Time-to-Breach (TTB) |
| 143 | T366 | B | `PLANNED` | **66.0** | 15.4 | 10.2 | 20.0 | 7.0 | 13.4 | A#423 | OpenAPI / AsyncAPI Compiled Zero-Copy C++20 Validators |
| 144 | T212 | B | `PLANNED` | **65.8** | 12.2 | 19.8 | 14.0 | 10.0 | 9.8 | A#96 | Semiconductor Counterfeit & Wafer-Test Telemetry Screening (2027-2030) |
| 145 | T286 | B | `PARTIAL` | **65.8** | 12.2 | 19.0 | 16.0 | 7.0 | 11.6 | A#303 | Benign High-Voltage Switchgear EMI vs. Malicious RF Injection (2027-2030) |
| 146 | T497 | B | `PARTIAL` | **65.8** | 12.2 | 19.0 | 16.0 | 7.0 | 11.6 | A#197 | Self-Auditing Living Research-Artifact Repositories |
| 147 | T216 | B | `PLANNED` | **65.8** | 12.2 | 16.6 | 18.0 | 4.0 | 15.0 | A#78 | Civil AIS / NMEA 2000 Spoofing & CPA Collision-Risk Barriers (2027-2030) |
| 148 | T381 | B | `PLANNED` | **65.8** | 9.0 | 19.8 | 18.0 | 4.0 | 15.0 | A#298 | UEFI / ACPI / SMBIOS Table-Parser Fuzzing Under QEMU |
| 149 | T290 | B | `PLANNED` | **65.8** | 9.0 | 13.4 | 20.0 | 10.0 | 13.4 | A#241 | Power-Line Communication (G3-PLC / PRIME) Dissector Fuzzing (2027-2030) |
| 150 | T386 | B | `PLANNED` | **65.4** | 15.4 | 16.6 | 16.0 | 4.0 | 13.4 | A#252 | PROFINET / PROFISafe CRC, Sequence & Watchdog Formal Proofs |
| 151 | T360 | B | `PLANNED` | **65.2** | 21.8 | 7.0 | 16.0 | 7.0 | 13.4 | A#491 | Analytical-Query (OLAP) Timing & Cache-Size Side-Channel Guards |
| 152 | T133 | B | `PARTIAL` | **65.2** | 18.6 | 19.0 | 12.0 | 4.0 | 11.6 | A#1 | Adaptive Conformal Inference (ACI) Under Non-Stationary Shift (2027-2029) |
| 153 | T179 | B | `PLANNED` | **65.0** | 15.4 | 10.2 | 16.0 | 10.0 | 13.4 | A#413 | Double-Entry ERP Ledger Tamper Detection & Hash-Chained Audit Vaults (2027-2030) |
| 154 | T171 | B | `PLANNED` | **65.0** | 12.2 | 19.8 | 14.0 | 4.0 | 15.0 | A#85 | SDR Passive Spectrum Anomaly Detection & GNSS Spoofing Guards (2027-2030) |
| 155 | T430 | B | `PLANNED` | **65.0** | 12.2 | 13.4 | 16.0 | 10.0 | 13.4 | A#244 | Allergen Cross-Contact & Packaging-Label Vision Verification |
| 156 | T145 | C | `PLANNED` | **64.8** | 12.2 | 23.0 | 14.0 | 4.0 | 11.6 | A#165 | Connected Wearables & Biosensor Zero-Disk Privacy Screening (2028-2032) |
| 157 | T057 | C | `PARTIAL` | **64.8** | 9.0 | 19.0 | 20.0 | 7.0 | 9.8 | A#154 | Multi-Tenant Zero-Trust Wasm3/SSFS Isolation |
| 158 | T411 | C | `PLANNED` | **64.6** | 21.8 | 13.4 | 12.0 | 4.0 | 13.4 | A#414 | Automated Dairy Milking-Robot Kinematics & Animal-Safety CBFs |
| 159 | T030 | C | `PARTIAL` | **64.6** | 15.4 | 19.8 | 12.0 | 4.0 | 13.4 | A#23 | Biometric-Modulated Human-Robot CBFs |
| 160 | T401 | C | `PLANNED` | **64.6** | 12.2 | 13.4 | 20.0 | 4.0 | 15.0 | A#424 | Protein-Structure File (PDB / mmCIF) Zero-Copy Parser Hardening |
| 161 | T189 | C | `PLANNED` | **64.4** | 18.6 | 13.4 | 12.0 | 7.0 | 13.4 | A#283 | Usable Security Dashboards & Burnout-Reducing Local-SLM Alerts (2027-2030) |
| 162 | T474 | C | `PLANNED` | **64.4** | 15.4 | 23.0 | 7.0 | 4.0 | 15.0 | A#125 | Polar Ice-Core Drilling Thermal & Winch-Torque CBFs |
| 163 | T321 | C | `PLANNED` | **64.4** | 15.4 | 13.4 | 14.0 | 10.0 | 11.6 | A#209 | vLLM / llama.cpp GGUF Model-Loader Fuzzing & Bounds Auditing |
| 164 | T369 | C | `PLANNED` | **64.4** | 15.4 | 13.4 | 20.0 | 4.0 | 11.6 | A#416 | HTTP/2 Rapid-Reset & Continuation-Flood eBPF Barriers |
| 165 | T076 | C | `PLANNED` | **64.2** | 15.4 | 23.0 | 12.0 | 4.0 | 9.8 | A#199 | Nordic/Baltic District Heating & CHP Grids |
| 166 | T154 | C | `PARTIAL` | **64.0** | 15.4 | 19.0 | 14.0 | 4.0 | 11.6 | A#44 | ICU Bedside Alarm Fatigue & Conformal Multi-Vital Triage (prop22 Health Sequel) (2027-2029) |
| 167 | T001 | C | `BUILT` | **64.0** | 9.0 | 25.0 | 18.0 | 4.0 | 8.0 | A#10 | Core Systems & Benchmark |
| 168 | T356 | C | `PLANNED` | **63.8** | 21.8 | 7.0 | 16.0 | 4.0 | 15.0 | A#475 | AST-Verified Zero-Regex SQL-Injection Barriers |
| 169 | T362 | C | `PLANNED` | **63.8** | 21.8 | 7.0 | 16.0 | 4.0 | 15.0 | A#479 | SAML 2.0 XML Signature-Wrapping Differential Fuzzing |
| 170 | T347 | C | `PLANNED` | **63.8** | 18.6 | 10.2 | 16.0 | 4.0 | 15.0 | A#353 | Kubernetes RBAC Privilege-Escalation Graph Solving in Z3 |
| 171 | T493 | C | `PLANNED` | **63.8** | 15.4 | 13.4 | 16.0 | 4.0 | 15.0 | A#219 | ROS 2 / DDS QoS & SROS2 Access-Policy SMT Proofs |
| 172 | T406 | C | `PLANNED` | **63.8** | 12.2 | 19.8 | 18.0 | 4.0 | 9.8 | A#174 | Dental CBCT / Intraoral 3D-Scanner Stream Hardening |
| 173 | T245 | C | `PLANNED` | **63.8** | 12.2 | 16.6 | 16.0 | 4.0 | 15.0 | A#76 | P2P Local Energy-Community Trading Ledger & Double-Allocation Proofs (2028-2031) |
| 174 | T269 | C | `PARTIAL` | **63.7** | 12.2 | 23.0 | 9.5 | 4.0 | 15.0 | A#77 | MRI Fringe-Field & Cryogen-Quench Safety-Envelope Monitoring (2028-2031) |
| 175 | T410 | C | `PLANNED` | **63.6** | 15.4 | 13.4 | 18.0 | 7.0 | 9.8 | A#331 | Hospital Sterilization / Autoclave Cycle-Integrity Telemetry |
| 176 | T127 | C | `PLANNED` | **63.6** | 15.4 | 10.2 | 16.0 | 7.0 | 15.0 | A#292 | SPIFFE/SPIRE Ephemeral PQC mTLS Workload Identity (2028-2030) |
| 177 | T229 | C | `PLANNED` | **63.6** | 12.2 | 19.8 | 16.0 | 4.0 | 11.6 | A#348 | Journalist & Human-Rights Metadata-Scrubbing Volatile Edge Proxy (2027-2029) |
| 178 | T191 | C | `PLANNED` | **63.6** | 12.2 | 16.6 | 18.0 | 7.0 | 9.8 | A#97 | Cold-Chain Food & Vaccine Logistics Anti-Spoofing Barriers (2027-2029) |
| 179 | T254 | C | `PLANNED` | **63.6** | 12.2 | 13.4 | 16.0 | 7.0 | 15.0 | A#73 | Wi-Fi 7 (802.11be) Multi-Link Operation (MLO) & 320 MHz Preamble Fuzzing (2027-2029) |
| 180 | T355 | C | `PLANNED` | **63.2** | 21.8 | 7.0 | 14.0 | 7.0 | 13.4 | A#435 | Immutable-Backup Verification & Silent Ransomware Corruption Traps |
| 181 | T007 | C | `BUILT` | **63.2** | 12.2 | 25.0 | 14.0 | 4.0 | 8.0 | A#98 | FLAGSHIP AI: Neuro-Symbolic Deep Learning |
| 182 | T219 | C | `PLANNED` | **63.2** | 12.2 | 16.6 | 14.0 | 7.0 | 13.4 | A#128 | CACC Autonomous Freight-Platoon String-Stability CBFs (2028-2031) |
| 183 | T210 | C | `PLANNED` | **63.0** | 18.6 | 16.6 | 14.0 | 4.0 | 9.8 | A#247 | Quantum-Error-Correction (QEC) Syndrome-Telemetry Integrity (2029-2032) |
| 184 | T087 | C | `PARTIAL` | **63.0** | 12.2 | 23.0 | 14.0 | 4.0 | 9.8 | A#112 | Municipal Water Desalination & NaOH Titration |
| 185 | T235 | C | `PLANNED` | **62.8** | 18.6 | 16.6 | 12.0 | 4.0 | 11.6 | A#432 | Off-Grid Disaster-Shelter Power & Water-Purification Safety Gates (2027-2030) |
| 186 | T326 | C | `PLANNED` | **62.8** | 15.4 | 19.8 | 12.0 | 4.0 | 11.6 | A#168 | Agent-to-Agent (A2A) Authenticated Envelope & Replay Proofs |
| 187 | T128 | C | `PLANNED` | **62.8** | 15.4 | 7.0 | 20.0 | 7.0 | 13.4 | A#371 | Constant-Time & Timing Side-Channel Auditing of Dissectors (2027-2029) |
| 188 | T202 | C | `PLANNED` | **62.8** | 12.2 | 16.6 | 16.0 | 10.0 | 8.0 | A#179 | Earth-Observation (Sentinel / SAR) Telemetry & Imagery Integrity (2028-2031) |
| 189 | T263 | C | `PLANNED` | **62.6** | 9.0 | 16.6 | 18.0 | 4.0 | 15.0 | A#297 | Civil Weather-Radar (NEXRAD / ODIM_H5) Zero-Copy Format Hardening (2027-2030) |
| 190 | T445 | C | `PLANNED` | **62.4** | 9.0 | 19.8 | 18.0 | 4.0 | 11.6 | A#195 | Underground Leaky-Feeder Radio Control-Frame Fuzzing |
| 191 | T402 | C | `PLANNED` | **62.2** | 15.4 | 10.2 | 18.0 | 7.0 | 11.6 | A#268 | Clinical-Trial EDC Telemetry Tamper-Evident Audit Vaults |
| 192 | T467 | C | `PLANNED` | **62.2** | 15.4 | 10.2 | 18.0 | 7.0 | 11.6 | A#441 | Open-Ballot Cryptographic Inclusion-Proof Checkers (Wasm3) |
| 193 | T298 | C | `PARTIAL` | **62.0** | 15.4 | 19.0 | 12.0 | 4.0 | 11.6 | A#131 | Sentinel-SenseBench v1.0 — Open RF / Wi-Fi / Medical Adversarial Corpus (2027-2030) |
| 194 | T476 | C | `PARTIAL` | **62.0** | 15.4 | 19.0 | 12.0 | 4.0 | 11.6 | A#254 | Solar Inverter (SunSpec / Modbus) Curtailment-Attack Gates |
| 195 | T271 | C | `PLANNED` | **62.0** | 12.2 | 23.0 | 16.0 | 4.0 | 6.800000000000001 | A#49 | Wearable Microwave / Bio-Impedance Hydration Telemetry Integrity (2028-2032) |
| 196 | T201 | C | `PLANNED` | **61.9** | 9.0 | 23.0 | 15.5 | 4.0 | 10.4 | A#28 | Bundle Protocol v7 (BPv7 / RFC 9171) Dissectors & Replay Proofs (2027-2030) |
| 197 | T388 | C | `PLANNED` | **61.8** | 15.4 | 16.6 | 16.0 | 4.0 | 9.8 | A#361 | OPC-UA Binary Chunking, Session-Token & DoS Resilience |
| 198 | T455 | C | `PLANNED` | **61.8** | 12.2 | 16.6 | 14.0 | 4.0 | 15.0 | A#398 | Smart Elevator & Escalator Safety-Brake Bus Interlocks |
| 199 | T168 | C | `PLANNED` | **61.7** | 18.6 | 10.2 | 15.5 | 4.0 | 13.4 | A#483 | Unikernel (Unikraft / OSv / MirageOS) Single-Address-Space Appliances (2027-2030) |
| 200 | T051 | C | `PLANNED` | **61.7** | 15.4 | 23.0 | 9.5 | 7.0 | 6.800000000000001 | A#127 | Autonomous Smart Port Cranes & 5G AGVs |
| 201 | T081 | C | `PLANNED` | **61.7** | 12.2 | 23.0 | 11.5 | 7.0 | 8.0 | A#193 | Submarine Cable Landing Stations & IXPs |
| 202 | T244 | C | `PLANNED` | **61.6** | 15.4 | 16.6 | 14.0 | 4.0 | 11.6 | A#227 | Direct Air Capture (DAC) & Carbon-Utilization Control Safety Gates (2028-2032) |
| 203 | T378 | C | `PLANNED` | **61.6** | 15.4 | 16.6 | 14.0 | 4.0 | 11.6 | A#148 | RCS / SMS Sender-ID Spoofing & Smishing URL Edge Triage |
| 204 | T449 | C | `PLANNED` | **61.6** | 15.4 | 16.6 | 14.0 | 4.0 | 11.6 | A#228 | PCB Optical-Inspection (AOI) Defect-Masking Spoof Screening |
| 205 | T252 | C | `PLANNED` | **61.6** | 15.4 | 10.2 | 14.0 | 7.0 | 15.0 | A#206 | Through-Wall Wi-Fi CSI Occupancy & Respiration Anti-Surveillance Masking (2027-2030) |
| 206 | T265 | C | `PLANNED` | **61.6** | 12.2 | 19.8 | 14.0 | 4.0 | 11.6 | A#84 | Edge RF-DNA Fingerprinting for Rogue-Transmitter Triage (2027-2030) |
| 207 | T441 | C | `PLANNED` | **61.6** | 12.2 | 19.8 | 14.0 | 4.0 | 11.6 | A#109 | Underground Methane / CO Ventilation-Fan Safety CBFs |
| 208 | T272 | C | `PLANNED` | **61.5** | 12.2 | 19.8 | 13.5 | 7.0 | 9.0 | A#35 | Cochlear, Vestibular & Balance-Aid Telemetry Under RF Interference (2028-2032) |
| 209 | T460 | C | `PLANNED` | **61.4** | 12.2 | 13.4 | 16.0 | 10.0 | 9.8 | A#355 | Automated GDPR DSAR & Data-Retention Deletion Verification |
| 210 | T379 | C | `PARTIAL` | **61.4** | 9.0 | 19.0 | 16.0 | 4.0 | 13.4 | A#274 | 5G PFCP (N4) Session-Hijack & UPF Deletion-Attack Proofs |
| 211 | T188 | C | `PLANNED` | **61.2** | 18.6 | 7.0 | 14.0 | 10.0 | 11.6 | A#434 | Academic Integrity & Machine-Verifiable Research Provenance Bundles (2027-2029) |
| 212 | T296 | C | `PLANNED` | **61.2** | 15.4 | 13.4 | 12.0 | 7.0 | 13.4 | A#229 | Privacy-by-Physics: Non-Identifiable Sensor Architectures (2028-2032) |
| 213 | T490 | C | `PLANNED` | **61.2** | 15.4 | 13.4 | 12.0 | 7.0 | 13.4 | A#182 | Evaluating Human Trust Under Calibrated vs. Raw AI Risk Scores |
| 214 | T100 | C | `PARTIAL` | **61.2** | 12.2 | 19.0 | 18.0 | 4.0 | 8.0 | A#255 | CAPSTONE: Centennial Neuro-Physical Synthesis |
| 215 | T058 | C | `PLANNED` | **61.0** | 15.4 | 19.8 | 12.0 | 4.0 | 9.8 | A#111 | Green Hydrogen PEM Electrolyzer Crossover AI |
| 216 | T373 | C | `PLANNED` | **61.0** | 15.4 | 7.0 | 20.0 | 7.0 | 11.6 | A#436 | Mobile SDK Silent Telemetry-Exfiltration Firewall Audits |
| 217 | T025 | C | `PARTIAL` | **61.0** | 12.2 | 23.0 | 12.0 | 4.0 | 9.8 | A#22 | CBF-Shielded Safe Deep Reinforcement Learning |
| 218 | T014 | C | `PARTIAL` | **61.0** | 12.2 | 19.0 | 16.0 | 4.0 | 9.8 | A#42 | FLAGSHIP AI: Byte-Level Sequence Transformers |
| 219 | T193 | C | `PLANNED` | **61.0** | 12.2 | 13.4 | 18.0 | 4.0 | 13.4 | A#280 | Precision Hydroponics, Soil-Chemistry & Irrigation Dosing CBFs (2027-2030) |
| 220 | T214 | C | `PLANNED` | **61.0** | 12.2 | 10.2 | 20.0 | 7.0 | 11.6 | A#477 | Maritime Container (EDIFACT / DCSA) Bill-of-Lading Integrity (2027-2030) |
| 221 | T316 | C | `PLANNED` | **61.0** | 12.2 | 10.2 | 20.0 | 7.0 | 11.6 | A#395 | Sitemap / RSS / Atom Feed-Parser Hardening & XXE Elimination |
| 222 | T224 | C | `PLANNED` | **60.8** | 15.4 | 16.6 | 12.0 | 7.0 | 9.8 | A#142 | Assistive-Tech Security: Hearing Aids (LE Audio) & AAC Devices (2028-2031) |
| 223 | T137 | C | `PLANNED` | **60.7** | 25.0 | 10.2 | 9.5 | 4.0 | 12.0 | A#381 | Real-Time Vector-Database Security & Embedding Inversion Defense (2028-2031) |
| 224 | T451 | C | `PLANNED` | **60.6** | 15.4 | 10.2 | 16.0 | 4.0 | 15.0 | A#402 | POS / NFC Payment-Terminal Firmware Parser Hardening |
| 225 | T274 | C | `PLANNED` | **60.6** | 12.2 | 19.8 | 16.0 | 4.0 | 8.6 | A#106 | Point-of-Care Ultrasound (POCUS) Wi-Fi Stream Hardening (2027-2030) |
| 226 | T122 | C | `PARTIAL` | **60.6** | 9.0 | 19.0 | 14.0 | 7.0 | 11.6 | A#263 | Exact-Real (QF_NRA) to IEEE-754 Floating-Point Soundness (2027-2029) |
| 227 | T141 | C | `PLANNED` | **60.6** | 9.0 | 16.6 | 16.0 | 4.0 | 15.0 | A#121 | Smart-Building Automation (BACnet/IP & KNX) Safety Barriers (2027-2029) |
| 228 | T270 | C | `PLANNED` | **60.5** | 15.4 | 23.0 | 9.5 | 4.0 | 8.6 | A#184 | Thermal / IR & Acoustic Respiratory-Distress Screening (RAM-Only) (2027-2030) |
| 229 | T134 | C | `PLANNED` | **60.4** | 15.4 | 10.2 | 12.0 | 13.0 | 9.8 | A#286 | Certified Federated Unlearning & Poisoning Remediation (2028-2031) |
| 230 | T486 | C | `PLANNED` | **60.4** | 15.4 | 10.2 | 18.0 | 7.0 | 9.8 | A#378 | Automated Dark-Pattern & Manipulative-UI DOM Auditing |
| 231 | T273 | C | `PARTIAL` | **60.4** | 12.2 | 19.8 | 14.0 | 4.0 | 10.4 | A#153 | Smart Neonatal Incubator (NICU) Thermal, Humidity & O2 Safety CBFs (2027-2031) |
| 232 | T387 | C | `PLANNED` | **60.2** | 15.4 | 13.4 | 14.0 | 4.0 | 13.4 | A#315 | EtherNet/IP CIP Implicit/Explicit Packet Fuzzing & Write Guards |
| 233 | T452 | C | `PLANNED` | **60.2** | 12.2 | 16.6 | 14.0 | 4.0 | 13.4 | A#143 | Smart-Lock (BLE / Zigbee / Thread) Relay & Replay Proofs |
| 234 | T494 | C | `PLANNED` | **60.2** | 12.2 | 16.6 | 14.0 | 4.0 | 13.4 | A#264 | Simulink / Modelica-to-C11 Codegen CBMC Equivalence Checks |
| 235 | T453 | C | `PLANNED` | **60.2** | 9.0 | 19.8 | 14.0 | 4.0 | 13.4 | A#43 | Automated Parcel-Locker Access-Code Replay & DoS Guards |
| 236 | T399 | C | `PLANNED` | **60.0** | 18.6 | 7.0 | 14.0 | 7.0 | 13.4 | A#387 | MITRE ATT&CK / ICS Mapping Consistency & Coverage Auditing |
| 237 | T230 | C | `PLANNED` | **60.0** | 12.2 | 13.4 | 14.0 | 7.0 | 13.4 | A#99 | Streaming Graph-Entropy Detection of Coordinated Bot Campaigns (2027-2030) |
| 238 | T464 | C | `PLANNED` | **60.0** | 12.2 | 10.2 | 16.0 | 10.0 | 11.6 | A#459 | Library SIP2 / NCIP Patron-Privacy Protocol Hardening |
| 239 | T023 | C | `BUILT` | **60.0** | 9.0 | 25.0 | 14.0 | 4.0 | 8.0 | A#87 | FLAGSHIP AI: Shannon Entropy OOD Triage |
| 240 | T276 | C | `PLANNED` | **59.8** | 12.2 | 16.6 | 18.0 | 4.0 | 9.0 | A#465 | MIL-STD-1553B Dual-Redundant Bus Defensive Parser & Bounds Proofs (2027-2031) |
| 241 | T239 | C | `PLANNED` | **59.7** | 15.4 | 10.2 | 15.5 | 10.0 | 8.6 | A#460 | Scientific Instruments (SCPI / LXI / OPC-UA) Command-Safety Envelopes (2027-2030) |
| 242 | T205 | C | `PLANNED` | **59.7** | 9.0 | 19.8 | 13.5 | 4.0 | 13.4 | A#102 | Open CubeSat Flight Software (F Prime / cFS) Formal Hardening (2027-2030) |
| 243 | T240 | C | `PLANNED` | **59.6** | 15.4 | 16.6 | 12.0 | 4.0 | 11.6 | A#138 | Geothermal & Seismic Borehole Monitoring — Tremor vs. Spoof Separation (2028-2031) |
| 244 | T319 | C | `PLANNED` | **59.4** | 18.6 | 10.2 | 12.0 | 7.0 | 11.6 | A#135 | Hybrid BM25 + Dense-Vector Retrieval Ranking-Poisoning Defense |
| 245 | T125 | C | `PLANNED` | **59.3** | 18.6 | 10.2 | 11.5 | 7.0 | 12.0 | A#267 | Differential Fuzzing of Binary Serialization (Protobuf/CBOR/ASN.1) (2027-2029) |
| 246 | T257 | C | `PLANNED` | **59.3** | 12.2 | 16.6 | 11.5 | 4.0 | 15.0 | A#25 | mmWave (28/60 GHz) Vital-Sign & Hand-Tremor Radar Privacy Rings (2027-2031) |
| 247 | T070 | C | `PLANNED` | **59.2** | 15.4 | 19.8 | 12.0 | 4.0 | 8.0 | A#90 | 6G Non-Terrestrial Networks (NTN) & HAPS |
| 248 | T468 | C | `PLANNED` | **59.2** | 12.2 | 10.2 | 20.0 | 7.0 | 9.8 | A#474 | Election-Night Reporting CSV / JSON Feed Integrity Vaults |
| 249 | T404 | C | `PLANNED` | **59.1** | 12.2 | 19.8 | 11.5 | 4.0 | 11.6 | A#149 | Automated Microfluidic Chemical-Synthesis Safety CBFs |
| 250 | T129 | C | `PLANNED` | **59.0** | 15.4 | 10.2 | 16.0 | 4.0 | 13.4 | A#333 | Quantum-Safe DNSSEC, BGP/RPKI & Internet Routing Resilience (2028-2032) |
| 251 | T042 | C | `PARTIAL` | **59.0** | 12.2 | 19.0 | 14.0 | 4.0 | 9.8 | A#180 | Zero-Heap SIMD Vectorized C++20 Deep Learning |
| 252 | T091 | C | `PARTIAL` | **59.0** | 12.2 | 19.0 | 14.0 | 4.0 | 9.8 | A#403 | Bio-Inspired Artificial Immune System & .spkg |
| 253 | T095 | C | `PARTIAL` | **59.0** | 12.2 | 19.0 | 14.0 | 4.0 | 9.8 | A#437 | Zero-Copy Binary .slab (0x534C4142) Data Pipeline |
| 254 | T324 | C | `PLANNED` | **59.0** | 12.2 | 13.4 | 16.0 | 4.0 | 13.4 | A#351 | Grammar-Constrained Structured-Output Injection Resilience |
| 255 | T073 | C | `PARTIAL` | **58.8** | 12.2 | 19.0 | 12.0 | 4.0 | 11.6 | A#159 | Entropy-Driven Moving-Target HoneyNet (mock_plc) |
| 256 | T423 | C | `PARTIAL` | **58.8** | 12.2 | 19.0 | 12.0 | 4.0 | 11.6 | A#216 | Distillation-Column Thermal-Runaway Prevention via Physics VAEs |
| 257 | T400 | C | `PLANNED` | **58.6** | 15.4 | 10.2 | 14.0 | 4.0 | 15.0 | A#427 | 400-Track Interim Synthesis: Unified Open-Assurance Engineering |
| 258 | T048 | C | `PLANNED` | **58.6** | 12.2 | 16.6 | 16.0 | 4.0 | 9.8 | A#369 | SmartNIC / BlueField-3 DPU PCIe Offload |
| 259 | T259 | C | `PLANNED` | **58.5** | 9.0 | 16.6 | 15.5 | 4.0 | 13.4 | A#217 | Reconfigurable Intelligent Surface (RIS) Control-Bus Safety CBFs (2028-2032) |
| 260 | T345 | C | `PLANNED` | **58.4** | 12.2 | 16.6 | 14.0 | 4.0 | 11.6 | A#443 | NTP / NTS Clock-Skew & KoD-Spoofing Protection Guards |
| 261 | T426 | C | `PLANNED` | **58.4** | 12.2 | 16.6 | 14.0 | 4.0 | 11.6 | A#188 | Pasteurization Temperature-Time Lethality ODE Safety Barriers |
| 262 | T446 | C | `PLANNED` | **58.4** | 12.2 | 16.6 | 14.0 | 4.0 | 11.6 | A#306 | CNC G-Code / STEP CAM-File Injection & Toolpath Safety Barriers |
| 263 | T458 | C | `PLANNED` | **58.4** | 12.2 | 13.4 | 16.0 | 7.0 | 9.8 | A#366 | Legal-Clause to Smart-Contract Rule Consistency in Z3 |
| 264 | T027 | C | `PLANNED` | **58.3** | 18.6 | 16.6 | 7.5 | 4.0 | 11.6 | A#258 | Semiconductor Fab Lithography & Cleanroom AI |
| 265 | T282 | C | `PLANNED` | **58.3** | 15.4 | 19.8 | 7.5 | 4.0 | 11.6 | A#169 | Humanitarian Demining Rover Safe-Stand-Off & Torque CBFs (2028-2032) |
| 266 | T364 | C | `PLANNED` | **58.2** | 21.8 | 7.0 | 12.0 | 4.0 | 13.4 | A#377 | Privacy-Preserving Anti-Bot Behavioral Dynamics (Zero Raw Keystrokes) |
| 267 | T117 | C | `PLANNED` | **58.2** | 18.6 | 10.2 | 12.0 | 4.0 | 13.4 | A#239 | Conformal Risk Bounds for Multi-Agent Autonomous Workflows (2027-2030) |
| 268 | T359 | C | `PLANNED` | **58.2** | 18.6 | 10.2 | 12.0 | 4.0 | 13.4 | A#93 | k-Anonymity & l-Diversity Conformal Verification Under Updates |
| 269 | T358 | C | `PLANNED` | **58.2** | 18.6 | 7.0 | 14.0 | 7.0 | 11.6 | A#362 | Searchable-Encryption Access-Pattern Leakage Auditing |
| 270 | T174 | C | `PLANNED` | **58.2** | 15.4 | 13.4 | 12.0 | 4.0 | 13.4 | A#391 | Ultrasonic & Acoustic Out-of-Band Sensor Injection Defense (2028-2030) |
| 271 | T425 | C | `PLANNED` | **58.2** | 15.4 | 13.4 | 12.0 | 4.0 | 13.4 | A#223 | Hazardous-Gas Pipeline Leak-Versus-Spoof Disentanglement |
| 272 | T484 | C | `PLANNED` | **58.2** | 15.4 | 13.4 | 12.0 | 4.0 | 13.4 | A#318 | Smart Kitchen Stove / Gas Shutoff Thermal-Safety Barriers |
| 273 | T489 | C | `PLANNED` | **58.2** | 15.4 | 13.4 | 12.0 | 4.0 | 13.4 | A#158 | Notification-Fatigue Conformal Throttling for Consumer Devices |
| 274 | T253 | C | `PLANNED` | **58.2** | 12.2 | 16.6 | 12.0 | 4.0 | 13.4 | A#60 | Multi-AP Wi-Fi CSI Drift vs. Spoofed-Multipath Injection (prop22 RF Sequel) (2027-2030) |
| 275 | T010 | C | `BUILT` | **58.0** | 9.0 | 25.0 | 12.0 | 4.0 | 8.0 | A#4 | Multimodal Zero-Disk Deep Vision |
| 276 | T325 | C | `PLANNED` | **57.8** | 18.6 | 13.4 | 12.0 | 4.0 | 9.8 | A#221 | Vision-LLM Typographic & Hidden-Contrast Attack Screening |
| 277 | T413 | C | `PLANNED` | **57.8** | 18.6 | 13.4 | 12.0 | 4.0 | 9.8 | A#337 | Aquaculture Dissolved-Oxygen, pH & Salinity Control Envelopes |
| 278 | T093 | C | `PLANNED` | **57.8** | 15.4 | 16.6 | 12.0 | 4.0 | 9.8 | A#189 | Green Steel H2-DRI & Continuous Casting AI |
| 279 | T043 | C | `PLANNED` | **57.8** | 12.2 | 19.8 | 12.0 | 4.0 | 9.8 | A#347 | Metallurgy Breakout & Substation Arc-Flash AI |
| 280 | T161 | C | `PLANNED` | **57.8** | 9.0 | 13.4 | 18.0 | 4.0 | 13.4 | A#213 | Non-Invasive EEG / fNIRS BCI (LSL / BIDS) Hardening & Privacy Rings (2028-2031) |
| 281 | T153 | C | `PLANNED` | **57.6** | 12.2 | 25.0 | 9.0 | 4.0 | 7.4 | A#205 | Implantable Cardiac Devices (Pacemaker / ICD) Anomaly & Replay Defense (2028-2031) |
| 282 | T072 | C | `PLANNED` | **57.6** | 12.2 | 16.6 | 12.0 | 7.0 | 9.8 | A#236 | Aerospace 3D Metal Printing (LPBF) Provenance |
| 283 | T370 | C | `PLANNED` | **57.4** | 15.4 | 10.2 | 18.0 | 4.0 | 9.8 | A#380 | Passive Shadow-API & Undocumented-Endpoint Discovery via eBPF |
| 284 | T275 | C | `PLANNED` | **57.4** | 12.2 | 16.6 | 16.0 | 4.0 | 8.6 | A#95 | Clinical Gait-Mat, Force-Plate & Balance-Board Telemetry Integrity (2027-2030) |
| 285 | T334 | C | `PLANNED` | **57.4** | 9.0 | 13.4 | 16.0 | 4.0 | 15.0 | A#324 | Frama-C / ACSL vs. CBMC 6.6.0 Empirical Benchmark on OT Parsers |
| 286 | T074 | C | `PLANNED` | **57.2** | 12.2 | 13.4 | 16.0 | 4.0 | 11.6 | A#497 | Physical Solar/Battery Watt-Meter Profiling |
| 287 | T465 | C | `PLANNED` | **57.2** | 12.2 | 13.4 | 16.0 | 4.0 | 11.6 | A#329 | Cultural-Heritage 3D-Scan (OBJ / PLY) Loader Sandboxing |
| 288 | T097 | C | `PLANNED` | **57.0** | 21.8 | 16.6 | 3.0 | 4.0 | 11.6 | A#316 | Autonomous Tunnel-Boring Machines (TBMs) & EPB |
| 289 | T376 | C | `PLANNED` | **57.0** | 15.4 | 10.2 | 14.0 | 4.0 | 13.4 | A#490 | SIP / SDP / RTP Toll-Fraud & Zero-Copy Parser-RCE Defense |
| 290 | T412 | C | `PLANNED` | **57.0** | 15.4 | 10.2 | 14.0 | 4.0 | 13.4 | A#470 | Smart Poultry & Barn Ventilation / Ammonia Safety Barriers |
| 291 | T236 | C | `PLANNED` | **57.0** | 12.2 | 13.4 | 14.0 | 4.0 | 13.4 | A#431 | Radio-Telescope & Observatory Streams (VDIF / FITS) Zero-Copy Hardening (2028-2032) |
| 292 | T302 | C | `PLANNED` | **57.0** | 12.2 | 13.4 | 14.0 | 4.0 | 13.4 | A#275 | Formal Verification of seccomp-bpf Policy Composition |
| 293 | T365 | C | `PLANNED` | **57.0** | 12.2 | 13.4 | 14.0 | 4.0 | 13.4 | A#300 | Federated SCIM 2.0 Provisioning-Loop & Privilege-Drift Proofs |
| 294 | T434 | C | `PLANNED` | **57.0** | 12.2 | 13.4 | 14.0 | 4.0 | 13.4 | A#446 | Airport Runway-Lighting & Stop-Bar PLC Safety Interlocks |
| 295 | T447 | C | `PLANNED` | **57.0** | 12.2 | 13.4 | 14.0 | 4.0 | 13.4 | A#457 | Industrial Laser-Cutter & Robotic-Welder Interlock Proofs |
| 296 | T287 | C | `PLANNED` | **57.0** | 12.2 | 10.2 | 16.0 | 7.0 | 11.6 | A#311 | EM Side-Channel Leakage Auditing for Embedded Safety Gateways (2028-2031) |
| 297 | T375 | C | `PLANNED` | **57.0** | 12.2 | 10.2 | 16.0 | 7.0 | 11.6 | A#456 | Offline-First Encrypted SQLite / Keystore Downgrade Verification |
| 298 | T044 | C | `PARTIAL` | **57.0** | 9.0 | 19.0 | 14.0 | 7.0 | 8.0 | A#287 | Differentially Private Cross-Border NIS2 AI |
| 299 | T255 | C | `PLANNED` | **57.0** | 9.0 | 16.6 | 14.0 | 4.0 | 13.4 | A#144 | Conformal Abstention for Wi-Fi CSI Gesture & Activity Recognition (2027-2030) |
| 300 | T483 | C | `PLANNED` | **57.0** | 9.0 | 16.6 | 14.0 | 4.0 | 13.4 | A#162 | Smart-Bed Pressure-Ulcer Monitoring (Zero-Disk Privacy) |
| 301 | T227 | C | `PLANNED` | **56.9** | 12.2 | 13.4 | 11.5 | 13.0 | 6.800000000000001 | A#110 | Content-Watermark Robustness Under Adversarial Transformations (2028-2031) |
| 302 | T049 | C | `PLANNED` | **56.8** | 12.2 | 16.6 | 16.0 | 4.0 | 8.0 | A#409 | Bare-Metal Intel TDX / AMD SEV-SNP Silicon |
| 303 | T146 | C | `PLANNED` | **56.6** | 12.2 | 16.6 | 14.0 | 4.0 | 9.8 | A#129 | XR / OpenXR Gaze & Spatial Biometric Privacy Rings (2029-2032) |
| 304 | T085 | C | `PLANNED` | **56.5** | 15.4 | 19.8 | 7.5 | 4.0 | 9.8 | A#233 | Offshore Wind Farms & HVDC Subsea Interconnectors |
| 305 | T066 | C | `PLANNED` | **56.4** | 15.4 | 13.4 | 12.0 | 4.0 | 11.6 | A#336 | Hyperscale AI Data Center Liquid-Cooling Defense |
| 306 | T079 | C | `PLANNED` | **56.4** | 15.4 | 13.4 | 12.0 | 4.0 | 11.6 | A#412 | Dutch Delta Works Storm-Surge Flood Barriers |
| 307 | T135 | C | `PLANNED` | **56.4** | 15.4 | 13.4 | 12.0 | 4.0 | 11.6 | A#350 | Differential Privacy vs. Conformal FQR Frontiers (2028-2031) |
| 308 | T314 | C | `PLANNED` | **56.4** | 15.4 | 13.4 | 12.0 | 4.0 | 11.6 | A#453 | DeFi Oracle Price-Feed Manipulation & TWAP Resilience Barriers |
| 309 | T429 | C | `PLANNED` | **56.4** | 15.4 | 13.4 | 12.0 | 4.0 | 11.6 | A#269 | Industrial Baking & Drying-Oven Thermal-Safety Envelopes |
| 310 | T341 | C | `PLANNED` | **56.4** | 12.2 | 16.6 | 12.0 | 4.0 | 11.6 | A#147 | WireGuard / IKEv2 Handshake & Anti-Replay Formal Assurance |
| 311 | T288 | C | `PLANNED` | **56.4** | 9.0 | 16.6 | 14.0 | 7.0 | 9.8 | A#310 | ISA100.11a / WirelessHART / 6TiSCH TSCH Protocol Hardening (2027-2030) |
| 312 | T431 | C | `PLANNED` | **56.2** | 12.2 | 13.4 | 12.0 | 7.0 | 11.6 | A#218 | ADS-B / Mode-S Multi-Station Kinematic Consistency Screening |
| 313 | T459 | C | `PLANNED` | **56.2** | 12.2 | 10.2 | 14.0 | 10.0 | 9.8 | A#279 | Algorithmic Collusion & Coordinated Pricing-Drift Auditing |
| 314 | T040 | C | `PARTIAL` | **56.0** | 9.0 | 19.0 | 16.0 | 4.0 | 8.0 | A#72 | Neural-to-eBPF In-Kernel JIT Distillation |
| 315 | T377 | C | `PLANNED` | **56.0** | 9.0 | 13.4 | 18.0 | 4.0 | 11.6 | A#309 | SS7 / Diameter Telecom-Signaling Firewall Verification |
| 316 | T292 | D | `PARTIAL` | **55.9** | 18.6 | 19.0 | 7.5 | 4.0 | 6.800000000000001 | A#83 | Acoustic + Vibration Bearing-Fault Wear vs. Tampering Separation (2027-2030) |
| 317 | T162 | D | `PLANNED` | **55.9** | 12.2 | 19.8 | 9.5 | 4.0 | 10.4 | A#113 | Closed-Loop Deep Brain Stimulation (DBS) Charge & Thermal CBFs (2028-2032) |
| 318 | T295 | D | `PLANNED` | **55.9** | 12.2 | 19.8 | 9.5 | 4.0 | 10.4 | A#80 | Environmental-Acoustic Wildlife & Deforestation Sensor Anti-Spoofing (2027-2030) |
| 319 | T409 | D | `PLANNED` | **55.9** | 12.2 | 16.6 | 11.5 | 4.0 | 11.6 | A#249 | Robotic Orthopedic-Drill Torque & Bone-Penetration CBFs |
| 320 | T482 | D | `PLANNED` | **55.8** | 9.0 | 13.4 | 16.0 | 4.0 | 13.4 | A#266 | Smart Medication-Dispenser Overdose & Schedule Interlocks |
| 321 | T045 | D | `PLANNED` | **55.6** | 18.6 | 13.4 | 14.0 | 4.0 | 5.6 | A#500 | Physical Field-Module Chassis Anti-Capture |
| 322 | T372 | D | `PLANNED` | **55.6** | 9.0 | 10.2 | 16.0 | 7.0 | 13.4 | A#284 | Mobile Deep-Link & Intent-Hijack Formal Policy Verification |
| 323 | T346 | D | `PLANNED` | **55.4** | 15.4 | 7.0 | 14.0 | 4.0 | 15.0 | A#420 | Envoy / Istio xDS Control-Plane Config Fuzzing & Validation |
| 324 | T237 | D | `PLANNED` | **55.4** | 9.0 | 16.6 | 16.0 | 4.0 | 9.8 | A#75 | HPC Scheduler (Slurm / MPI) Abuse & Side-Channel Anomaly Guards (2027-2030) |
| 325 | T222 | D | `PLANNED` | **55.2** | 18.6 | 7.0 | 14.0 | 4.0 | 11.6 | A#352 | Secure Exam Prompt-Injection & Automated Grading-Gaming Defense (2027-2029) |
| 326 | T267 | D | `PLANNED` | **55.2** | 15.4 | 10.2 | 14.0 | 4.0 | 11.6 | A#277 | PPG / SpO2 Motion-Artifact vs. Spoofed-Pulse Disentanglement (2027-2030) |
| 327 | T327 | D | `PLANNED` | **55.2** | 15.4 | 10.2 | 14.0 | 4.0 | 11.6 | A#466 | Cascading Tool-Loop & Budget-Drain Circuit Breakers |
| 328 | T352 | D | `PLANNED` | **55.2** | 15.4 | 10.2 | 14.0 | 4.0 | 11.6 | A#449 | Iceberg / Delta Lake Metadata-Commit Tamper-Evident Vaults |
| 329 | T013 | D | `PARTIAL` | **55.2** | 12.2 | 19.0 | 12.0 | 4.0 | 8.0 | A#61 | FLAGSHIP AI: Spatio-Temporal Graph GNNs |
| 330 | T088 | D | `PARTIAL` | **55.2** | 12.2 | 19.0 | 12.0 | 4.0 | 8.0 | A#282 | Remote Telesurgery TSN + Zero-Disk 4K Endoscopy |
| 331 | T092 | D | `PARTIAL` | **55.2** | 12.2 | 19.0 | 12.0 | 4.0 | 8.0 | A#64 | O-RAN Near-RT RIC E2AP & 5G Slice Attestation |
| 332 | T147 | D | `PLANNED` | **55.2** | 12.2 | 13.4 | 14.0 | 4.0 | 11.6 | A#40 | Urban Digital-Twin Climate & Utility Telemetry Integrity (2029-2032) |
| 333 | T217 | D | `PLANNED` | **55.2** | 12.2 | 13.4 | 14.0 | 4.0 | 11.6 | A#307 | Airport Ground-Support, Baggage PLCs & Turnaround Safety Gates (2027-2030) |
| 334 | T304 | D | `PLANNED` | **55.2** | 12.2 | 13.4 | 14.0 | 4.0 | 11.6 | A#141 | cgroups v2 Resource-Isolation & Noisy-Neighbor Escape Guards |
| 335 | T342 | D | `PLANNED` | **55.2** | 12.2 | 13.4 | 14.0 | 4.0 | 11.6 | A#167 | QUIC Congestion-Control & Optimistic-ACK Abuse Detection |
| 336 | T363 | D | `PLANNED` | **55.2** | 12.2 | 13.4 | 14.0 | 4.0 | 11.6 | A#150 | SIM-Swap & Account-Takeover Conformal Risk Scoring |
| 337 | T403 | D | `PLANNED` | **55.2** | 12.2 | 13.4 | 14.0 | 4.0 | 11.6 | A#170 | Adverse-Drug-Event Pharmacovigilance Conformal Signal Triage |
| 338 | T456 | D | `PLANNED` | **55.2** | 12.2 | 10.2 | 16.0 | 7.0 | 9.8 | A#439 | Court-Filing PDF/A Tamper-Evident Cryptographic Vaults |
| 339 | T351 | D | `PLANNED` | **55.0** | 15.4 | 10.2 | 12.0 | 4.0 | 13.4 | A#313 | Parquet / Apache Arrow / ORC Zero-Copy Header Fuzzing |
| 340 | T173 | D | `PLANNED` | **55.0** | 12.2 | 13.4 | 12.0 | 4.0 | 13.4 | A#155 | Rural LoRaWAN, NB-IoT & Disaster-Response Mesh (Meshtastic) Hardening (2027-2030) |
| 341 | T339 | D | `PLANNED` | **55.0** | 12.2 | 10.2 | 14.0 | 7.0 | 11.6 | A#320 | X.509 Certificate-Chain Differential Fuzzing Across Crypto Stacks |
| 342 | T427 | D | `PLANNED` | **54.6** | 15.4 | 13.4 | 12.0 | 4.0 | 9.8 | A#397 | Bottling & Filling-Line Conveyor / Vision Hygiene Interlocks |
| 343 | T170 | D | `PLANNED` | **54.5** | 12.2 | 13.4 | 11.5 | 4.0 | 13.4 | A#321 | Open RISC-V (PMP / IOPMP) Enclaves & Minimal Measured Boot (2028-2031) |
| 344 | T350 | D | `PLANNED` | **54.3** | 18.6 | 10.2 | 9.5 | 4.0 | 12.0 | A#157 | Serverless Wallet-Drain / Denial-of-Wallet Rate Barriers |
| 345 | T435 | D | `PLANNED` | **54.2** | 12.2 | 10.2 | 12.0 | 10.0 | 9.8 | A#450 | Civil Aircraft Maintenance-Log Cryptographic Provenance |
| 346 | T159 | D | `PLANNED` | **54.1** | 15.4 | 16.6 | 9.5 | 4.0 | 8.6 | A#151 | Wastewater & Epidemiological Biosurveillance Telemetry Integrity (2027-2030) |
| 347 | T003 | D | `PARTIAL` | **54.0** | 9.0 | 19.0 | 14.0 | 4.0 | 8.0 | A#48 | Continual Edge AI & Vaccines |
| 348 | T008 | D | `PARTIAL` | **54.0** | 9.0 | 19.0 | 14.0 | 4.0 | 8.0 | A#146 | FLAGSHIP AI: Continual Tabular MAE & InfoNCE |
| 349 | T034 | D | `PARTIAL` | **54.0** | 9.0 | 19.0 | 14.0 | 4.0 | 8.0 | A#116 | Constitutional Neuro-Symbolic Arbitration |
| 350 | T148 | D | `PLANNED` | **54.0** | 9.0 | 13.4 | 16.0 | 7.0 | 8.6 | A#208 | Civil eVTOL / Commercial Drone UTM & Remote ID Geofence CBFs (2029-2032) |
| 351 | T233 | D | `PLANNED` | **54.0** | 9.0 | 13.4 | 16.0 | 4.0 | 11.6 | A#365 | Smart Streetlight, Parking & Utility (DLMS/COSEM) Fuzzing & Surge Caps (2027-2030) |
| 352 | T262 | D | `PLANNED` | **54.0** | 9.0 | 13.4 | 16.0 | 4.0 | 11.6 | A#304 | 5G NR Positioning Reference Signal (PRS) & OTDOA Integrity (2027-2031) |
| 353 | T392 | D | `PLANNED` | **54.0** | 9.0 | 13.4 | 16.0 | 4.0 | 11.6 | A#335 | Circuit-Breaker & Bulkhead State-Machine Formal Verification |
| 354 | T208 | D | `PLANNED` | **53.9** | 15.4 | 13.4 | 9.5 | 4.0 | 11.6 | A#245 | Photonic & Analog-Optical Neural Accelerator Drift Calibration (2029-2032) |
| 355 | T053 | D | `PARTIAL` | **53.8** | 9.0 | 19.0 | 12.0 | 4.0 | 9.8 | A#232 | Regime-Aware Test-Time Training (TTT) |
| 356 | T328 | D | `PLANNED` | **53.8** | 9.0 | 13.4 | 14.0 | 4.0 | 13.4 | A#384 | Human-Approval Quorum Gates for High-Risk Agent Actions |
| 357 | T289 | D | `PLANNED` | **53.8** | 9.0 | 10.2 | 16.0 | 7.0 | 11.6 | A#301 | Radiation Single-Event-Upset (SEU) Bit-Flip Detection in Safety Kernels (2028-2031) |
| 358 | T368 | D | `PLANNED` | **53.7** | 18.6 | 7.0 | 15.5 | 4.0 | 8.6 | A#343 | gRPC-to-REST Transcoding Confusion & Header-Smuggling Defense |
| 359 | T419 | D | `PLANNED` | **53.6** | 12.2 | 13.4 | 9.0 | 7.0 | 12.0 | A#349 | EPICS Channel-Access / pvAccess Protocol Fuzzing & Hardening |
| 360 | T200 | D | `PLANNED` | **53.6** | 12.2 | 7.0 | 14.0 | 7.0 | 13.4 | A#495 | Grand 200-Track Synthesis: Universal Verified Safety Kernels (2027-2032) (2030-2032) |
| 361 | T031 | D | `PLANNED` | **53.6** | 9.0 | 16.6 | 16.0 | 4.0 | 8.0 | A#92 | Cascaded Kernel-to-Tensor Early-Exit AI |
| 362 | T283 | D | `PLANNED` | **53.4** | 18.6 | 10.2 | 12.0 | 4.0 | 8.6 | A#375 | Civil CBRN First-Responder Sensor-Mesh Integrity (2028-2031) |
| 363 | T311 | D | `PLANNED` | **53.4** | 15.4 | 10.2 | 14.0 | 4.0 | 9.8 | A#200 | ZK-SNARK / STARK Constraint-System Under-Constrained Bug Detection |
| 364 | T226 | D | `PLANNED` | **53.4** | 12.2 | 13.4 | 14.0 | 4.0 | 9.8 | A#302 | Streaming Media (HLS / DASH / SRT) Playlist-Injection Defense (2027-2029) |
| 365 | T318 | D | `PLANNED` | **53.4** | 12.2 | 10.2 | 16.0 | 7.0 | 8.0 | A#346 | Schema.org / Structured-Data Cloaking & Rich-Result Spoofing |
| 366 | T393 | D | `PLANNED` | **53.4** | 9.0 | 16.6 | 14.0 | 4.0 | 9.8 | A#198 | SLO & Error-Budget Burn-Rate Conformal Forecasting |
| 367 | T422 | D | `PLANNED` | **53.4** | 9.0 | 16.6 | 14.0 | 4.0 | 9.8 | A#305 | Flare-Stack Thermal, Flow & Back-Flash Control Barrier Functions |
| 368 | T480 | D | `PLANNED` | **53.4** | 9.0 | 16.6 | 14.0 | 4.0 | 9.8 | A#176 | Wholesale Electricity Clearing-Price Manipulation Screening |
| 369 | T250 | D | `PLANNED` | **53.2** | 15.4 | 10.2 | 12.0 | 4.0 | 11.6 | A#489 | Grand 250-Track 2027-2032 Capstone: Universal Verified Assurance Fabric (2030-2032) |
| 370 | T266 | D | `PLANNED` | **53.2** | 12.2 | 13.4 | 12.0 | 4.0 | 11.6 | A#203 | Non-Contact Ballistocardiography (BCG) & Bed-Sensor Arrhythmia Triage (2027-2030) |
| 371 | T335 | D | `PLANNED` | **53.2** | 12.2 | 10.2 | 14.0 | 7.0 | 9.8 | A#373 | Compiler-Optimization UB Detection in Security-Critical C++20 |
| 372 | T421 | D | `PLANNED` | **53.2** | 12.2 | 10.2 | 14.0 | 7.0 | 9.8 | A#429 | SIL-3 Safety-Instrumented System (SIS) Unauthorized-Write Guards |
| 373 | T344 | D | `PLANNED` | **53.0** | 12.2 | 10.2 | 12.0 | 7.0 | 11.6 | A#339 | NetFlow v9 / IPFIX / sFlow Collector Fuzzing & Template-DoS Defense |
| 374 | T457 | D | `PLANNED` | **53.0** | 12.2 | 7.0 | 14.0 | 10.0 | 9.8 | A#478 | Patent Prior-Art Citation Provenance & AI-Hallucination Auditing |
| 375 | T039 | D | `PLANNED` | **52.8** | 12.2 | 16.6 | 12.0 | 4.0 | 8.0 | A#117 | High-Speed Rail ERTMS/ETCS & 5G FRMCS |
| 376 | T026 | D | `PARTIAL` | **52.7** | 15.4 | 19.0 | 7.5 | 4.0 | 6.800000000000001 | A#19 | Physics-Constrained Generative Diffusion |
| 377 | T143 | D | `PLANNED` | **52.6** | 9.0 | 10.2 | 16.0 | 4.0 | 13.4 | A#332 | Urban Traffic-Signal Controllers (V2X / SPaT / MAP) Safety (2028-2031) |
| 378 | T089 | D | `PARTIAL` | **52.5** | 12.2 | 19.0 | 7.5 | 7.0 | 6.800000000000001 | A#273 | High-Frequency Trading (HFT) NASDAQ ITCH 5.0 AI |
| 379 | T099 | D | `PLANNED` | **52.3** | 15.4 | 19.8 | 7.5 | 4.0 | 5.6 | A#364 | Gigawatt Hydroelectric Dam Water-Hammer Defense |
| 380 | T064 | D | `PLANNED` | **52.2** | 18.6 | 19.8 | 3.0 | 4.0 | 6.800000000000001 | A#265 | Arctic Autonomous Icebreakers & Polar Shipping |
| 381 | T354 | D | `PLANNED` | **52.2** | 12.2 | 10.2 | 16.0 | 4.0 | 9.8 | A#458 | Time-Series DB (ClickHouse / Timescale) Ingest-Flood Protection |
| 382 | T192 | D | `PLANNED` | **52.2** | 9.0 | 13.4 | 16.0 | 4.0 | 9.8 | A#262 | Wildfire, Earthquake & Tsunami Sensor-Network Anti-Poisoning Gates (2027-2030) |
| 383 | T407 | D | `PLANNED` | **52.2** | 9.0 | 13.4 | 16.0 | 4.0 | 9.8 | A#181 | Ophthalmic OCT Retinal-Scan Integrity & Adversarial Screening |
| 384 | T098 | D | `PARTIAL` | **52.1** | 12.2 | 19.8 | 7.5 | 4.0 | 8.6 | A#187 | FLAGSHIP AI: Adversarial Evasion Futility Proof |
| 385 | T260 | D | `PLANNED` | **52.1** | 9.0 | 19.8 | 9.5 | 4.0 | 9.8 | A#160 | Indoor UWB Impulse-Radar Respiration, Fall & Rescue Sensing (2027-2030) |
| 386 | T019 | D | `PARTIAL` | **52.0** | 9.0 | 19.0 | 12.0 | 4.0 | 8.0 | A#114 | 5G O-RAN & HFT Financial Market AI |
| 387 | T046 | D | `PARTIAL` | **52.0** | 9.0 | 19.0 | 12.0 | 4.0 | 8.0 | A#69 | Shadow Digital Twin Co-Simulation Oracles |
| 388 | T071 | D | `PARTIAL` | **52.0** | 9.0 | 19.0 | 12.0 | 4.0 | 8.0 | A#124 | Cross-Bus InfoNCE Multimodal Alignment |
| 389 | T082 | D | `PARTIAL` | **52.0** | 9.0 | 19.0 | 12.0 | 4.0 | 8.0 | A#293 | 4-Season Environmental Drift vs. Poisoning AI |
| 390 | T331 | D | `PLANNED` | **52.0** | 9.0 | 13.4 | 14.0 | 4.0 | 11.6 | A#445 | Automated CBMC Harness Synthesis From C/C++ Header Signatures |
| 391 | T332 | D | `PLANNED` | **52.0** | 9.0 | 13.4 | 14.0 | 4.0 | 11.6 | A#356 | Incremental Z3 Proof-Certificate Caching for Fast CI Pipelines |
| 392 | T337 | D | `PLANNED` | **52.0** | 9.0 | 13.4 | 14.0 | 4.0 | 11.6 | A#259 | HPKE (RFC 9180) Context-Schedule & Header-Bounds Hardening |
| 393 | T305 | D | `PLANNED` | **52.0** | 9.0 | 10.2 | 16.0 | 7.0 | 9.8 | A#455 | Linux Kernel Character-Driver & ioctl Argument Bounds Hardening |
| 394 | T315 | D | `PLANNED` | **51.8** | 15.4 | 7.0 | 12.0 | 4.0 | 13.4 | A#421 | DAO Governance Vote-Buying, Flash-Loan Voting & Quorum Proofs |
| 395 | T300 | D | `PLANNED` | **51.8** | 12.2 | 7.0 | 14.0 | 7.0 | 11.6 | A#499 | Grand 300-Track Master Vision (2027-2032): Verified Sensing & Active Safety (2030-2032) |
| 396 | T264 | D | `PLANNED` | **51.8** | 9.0 | 13.4 | 12.0 | 4.0 | 13.4 | A#191 | Ground-Penetrating Radar (GPR) Utility & Landslide Monitoring Integrity (2028-2031) |
| 397 | T485 | D | `PLANNED` | **51.8** | 9.0 | 13.4 | 12.0 | 4.0 | 13.4 | A#322 | Indoor Air-Quality (VOC / CO2 / PM2.5) Spoof-Resistant HVAC |
| 398 | T462 | D | `PLANNED` | **51.8** | 9.0 | 10.2 | 14.0 | 7.0 | 11.6 | A#469 | Digital-Archive Metadata Integrity & Format-Migration Audits |
| 399 | T204 | D | `PLANNED` | **51.5** | 12.2 | 13.4 | 11.5 | 4.0 | 10.4 | A#123 | Conjunction Data Message (CDM / TLE) Anti-Spoofing & Risk Bounds (2028-2032) |
| 400 | T371 | D | `PLANNED` | **51.5** | 12.2 | 13.4 | 11.5 | 4.0 | 10.4 | A#272 | Android Binder / AIDL Parcel-Parser Fuzzing & Bounds Checks |
| 401 | T322 | D | `PLANNED` | **51.4** | 15.4 | 10.2 | 12.0 | 4.0 | 9.8 | A#410 | KV-Cache Multi-Tenant Leakage & Prefix-Sharing Isolation |
| 402 | T063 | D | `PLANNED` | **51.4** | 12.2 | 13.4 | 12.0 | 4.0 | 9.8 | A#285 | Spectral & Wavelet Harmonic Deep Autoencoders |
| 403 | T415 | D | `PLANNED` | **51.4** | 12.2 | 13.4 | 12.0 | 4.0 | 9.8 | A#107 | One-Health Zoonotic Field-Sensor Consensus Against Poisoning |
| 404 | T448 | D | `PLANNED` | **51.4** | 12.2 | 13.4 | 12.0 | 4.0 | 9.8 | A#334 | Injection-Molding Pressure, Clamp & Thermal Safety Envelopes |
| 405 | T291 | D | `PLANNED` | **51.1** | 12.2 | 13.4 | 9.5 | 4.0 | 12.0 | A#70 | Cross-Modal Consistency (Wi-Fi CSI + UWB + IMU + Thermal) (2028-2031) |
| 406 | T463 | D | `PLANNED` | **51.0** | 12.2 | 7.0 | 12.0 | 10.0 | 9.8 | A#481 | Historical-Document Scan Provenance & Anti-Forgery Screening |
| 407 | T293 | D | `PARTIAL` | **50.8** | 15.4 | 19.0 | 5.0 | 4.0 | 7.4 | A#152 | Precision Time-Sync (IEEE 1588 PTP / White Rabbit) Security Proofs (2027-2030) |
| 408 | T343 | D | `PLANNED` | **50.8** | 9.0 | 10.2 | 16.0 | 4.0 | 11.6 | A#240 | SRv6 / MPLS Segment-List Hijack & Loop-Prevention Dissectors |
| 409 | T195 | D | `PLANNED` | **50.4** | 9.0 | 13.4 | 16.0 | 4.0 | 8.0 | A#94 | Smart Waste-Sorting Vision & Circular-Economy Material Integrity (2028-2031) |
| 410 | T391 | D | `PLANNED` | **50.4** | 9.0 | 13.4 | 16.0 | 4.0 | 8.0 | A#357 | eBPF Fault-Injection Retry-Storm & Thundering-Herd Breakers |
| 411 | T340 | D | `PLANNED` | **50.3** | 12.2 | 10.2 | 13.5 | 4.0 | 10.4 | A#394 | PKCS#11 / SoftHSM API Marshaling & Privilege-Boundary Fuzzing |
| 412 | T167 | D | `PLANNED` | **50.2** | 15.4 | 10.2 | 9.0 | 4.0 | 11.6 | A#488 | FPGA / Verilog Wire Parsers & Formal C++20 Equivalence Proofs (2028-2031) |
| 413 | T280 | D | `PLANNED` | **50.2** | 12.2 | 13.4 | 12.0 | 4.0 | 8.6 | A#345 | Passive Spectrum-Interference Detection & Resilience (Defensive Only) (2028-2031) |
| 414 | T383 | D | `PLANNED` | **50.2** | 9.0 | 13.4 | 14.0 | 4.0 | 9.8 | A#308 | PCIe / DMA IOMMU-Mapping Policy Verification in Z3 |
| 415 | T491 | D | `PLANNED` | **50.2** | 9.0 | 13.4 | 14.0 | 4.0 | 9.8 | A#326 | SysML v2 Architecture-to-SMT Consistency Verification |
| 416 | T428 | D | `PLANNED` | **50.0** | 15.4 | 7.0 | 12.0 | 4.0 | 11.6 | A#492 | Grain-Silo Moisture, CO2 & Dust-Explosion Sensor Integrity |
| 417 | T353 | D | `PLANNED` | **50.0** | 12.2 | 10.2 | 12.0 | 4.0 | 11.6 | A#271 | Change-Data-Capture (CDC / Debezium) Schema-Drift & Poisoning Gates |
| 418 | T461 | D | `PLANNED` | **50.0** | 9.0 | 13.4 | 12.0 | 4.0 | 11.6 | A#382 | Museum Conservation HVAC, Humidity & UV-Exposure CBFs |
| 419 | T408 | D | `PLANNED` | **49.7** | 12.2 | 13.4 | 11.5 | 4.0 | 8.6 | A#407 | Multi-Drug Smart-Infusion Interaction Formal Safety Checker |
| 420 | T313 | D | `PLANNED` | **49.6** | 18.6 | 7.0 | 12.0 | 4.0 | 8.0 | A#393 | ERC-4337 Account-Abstraction Bundler & Paymaster Griefing Guards |
| 421 | T323 | D | `PLANNED` | **49.6** | 15.4 | 10.2 | 12.0 | 4.0 | 8.0 | A#367 | LoRA / PEFT Adapter Backdoor & Weight-Delta Anomaly Screening |
| 422 | T417 | D | `PLANNED` | **49.6** | 12.2 | 19.8 | 5.0 | 4.0 | 8.6 | A#278 | Superconducting Helium-Plant Cryogenic Valve Safety CBFs |
| 423 | T011 | D | `PLANNED` | **49.6** | 12.2 | 13.4 | 12.0 | 4.0 | 8.0 | A#89 | Deep RL Red-Teaming & Cyber-Range |
| 424 | T035 | D | `PLANNED` | **49.4** | 9.0 | 13.4 | 12.0 | 7.0 | 8.0 | A#86 | Liquid Neural Networks & State-Space (Mamba) |
| 425 | T052 | D | `PLANNED` | **49.4** | 9.0 | 13.4 | 12.0 | 7.0 | 8.0 | A#388 | Counter-UAS Radar & ADS-B Ghost-Track AI |
| 426 | T394 | D | `PLANNED` | **49.2** | 9.0 | 10.2 | 18.0 | 4.0 | 8.0 | A#440 | Memory-Leak & OOM-Killer Early-Warning Edge Predictors |
| 427 | T028 | D | `PLANNED` | **48.8** | 12.2 | 19.8 | 3.0 | 4.0 | 9.8 | A#215 | Baltic/Arctic Subsea Pipelines & BOP AI |
| 428 | T336 | D | `PLANNED` | **48.8** | 9.0 | 10.2 | 14.0 | 4.0 | 11.6 | A#354 | TRNG / CSPRNG Health & Entropy-Starvation Formal Monitors |
| 429 | T382 | D | `PLANNED` | **48.8** | 9.0 | 10.2 | 14.0 | 4.0 | 11.6 | A#442 | USB / HID Descriptor Length-Lie & BadUSB Fuzzing Guards |
| 430 | T424 | D | `PLANNED` | **48.8** | 9.0 | 10.2 | 14.0 | 4.0 | 11.6 | A#487 | Fuel Tank-Farm Overfill & Valve-Lineup Mutual-Exclusion Proofs |
| 431 | T466 | D | `PLANNED` | **48.8** | 9.0 | 7.0 | 16.0 | 7.0 | 9.8 | A#468 | Risk-Limiting Audit (RLA) Reproducible Statistical Verifiers |
| 432 | T261 | D | `PLANNED` | **48.6** | 9.0 | 10.2 | 12.0 | 4.0 | 13.4 | A#242 | Passive DVB-T / FM / Wi-Fi Illuminator Radar Telemetry Integrity (2028-2031) |
| 433 | T009 | D | `PLANNED` | **48.4** | 12.2 | 10.2 | 14.0 | 4.0 | 8.0 | A#194 | Zero-Copy DMA-to-Tensor AI Systems |
| 434 | T029 | D | `PLANNED` | **48.4** | 9.0 | 16.6 | 12.0 | 4.0 | 6.800000000000001 | A#136 | Byzantine UAV Swarm Consensus AI |
| 435 | T059 | D | `PLANNED` | **48.4** | 9.0 | 13.4 | 14.0 | 4.0 | 8.0 | A#451 | 570-Sensor Chaos Engineering Certification |
| 436 | T398 | D | `PLANNED` | **48.2** | 12.2 | 10.2 | 12.0 | 4.0 | 9.8 | A#386 | Automated STRIDE / Dataflow-Diagram Security-Invariant Checking |
| 437 | T390 | D | `PLANNED` | **48.2** | 12.2 | 7.0 | 14.0 | 7.0 | 8.0 | A#473 | HART-IP & Foundation Fieldbus Process-Instrument Integrity |
| 438 | T442 | D | `PLANNED` | **48.2** | 9.0 | 13.4 | 12.0 | 4.0 | 9.8 | A#344 | Seismic Rockburst vs. Sensor-Fault Disentanglement |
| 439 | T055 | D | `PLANNED` | **48.1** | 12.2 | 13.4 | 7.5 | 7.0 | 8.0 | A#463 | Physical ETSI QKD Quantum Optical Fiber |
| 440 | T385 | D | `PLANNED` | **47.8** | 9.0 | 7.0 | 18.0 | 4.0 | 9.8 | A#498 | TPM 2.0 Command-Marshal Fuzzing Using Software TPM (swtpm) |
| 441 | T433 | D | `PLANNED` | **47.8** | 9.0 | 7.0 | 18.0 | 4.0 | 9.8 | A#482 | SWIM (System Wide Information Management) XML/JSON Feed Guards |
| 442 | T414 | D | `PLANNED` | **47.1** | 15.4 | 13.4 | 7.5 | 4.0 | 6.800000000000001 | A#294 | Livestock Implant / Ear-Tag RFID Replay & Cloning Detection |
| 443 | T096 | D | `PLANNED` | **47.1** | 12.2 | 16.6 | 7.5 | 4.0 | 6.800000000000001 | A#430 | BSL-4 Bio-Containment Lab Negative-Pressure CBF |
| 444 | T164 | D | `PLANNED` | **47.1** | 9.0 | 19.8 | 7.5 | 4.0 | 6.800000000000001 | A#101 | Camera-Free Ambient Assisted Living (Radar / Thermal / Acoustic Fusion) (2027-2030) |
| 445 | T024 | D | `PLANNED` | **47.0** | 12.2 | 7.0 | 14.0 | 4.0 | 9.8 | A#419 | Sim-to-Real Bare-Metal Transfer |
| 446 | T471 | D | `PLANNED` | **47.0** | 9.0 | 23.0 | 3.0 | 4.0 | 8.0 | A#132 | AUV / ROV Acoustic-Modem Command Replay & Bounds Guards |
| 447 | T384 | D | `PLANNED` | **47.0** | 9.0 | 10.2 | 14.0 | 4.0 | 9.8 | A#330 | I2C / SPI / UART Framing-Anomaly & Injection Test Harnesses |
| 448 | T169 | D | `PLANNED` | **46.7** | 12.2 | 7.0 | 15.5 | 4.0 | 8.0 | A#417 | Bare-Metal Linux PREEMPT_RT, isolcpus & Cache-Coloring Determinism (2027-2029) |
| 449 | T330 | D | `PLANNED` | **46.6** | 9.0 | 7.0 | 12.0 | 7.0 | 11.6 | A#428 | Formal Verification of Automated SOC SOAR Playbooks |
| 450 | T203 | D | `PLANNED` | **46.5** | 9.0 | 13.4 | 11.5 | 4.0 | 8.6 | A#183 | Optical Inter-Satellite Link (OISL) Handover & Routing-Loop Barriers (2028-2032) |
| 451 | T418 | D | `PLANNED` | **46.4** | 12.2 | 16.6 | 5.0 | 4.0 | 8.6 | A#270 | High-Current Magnet Power-Supply Ramp-Rate Interlocks |
| 452 | T389 | D | `PLANNED` | **46.4** | 12.2 | 10.2 | 12.0 | 4.0 | 8.0 | A#438 | CC-Link IE & Ethernet POWERLINK Cycle-Jitter Safety Barriers |
| 453 | T234 | D | `PLANNED` | **46.4** | 9.0 | 13.4 | 12.0 | 4.0 | 8.0 | A#253 | Public-Transit Ticketing (GTFS-RT / NFC) Anti-Replay & Spoof Guards (2027-2029) |
| 454 | T495 | D | `PLANNED` | **46.4** | 9.0 | 13.4 | 12.0 | 4.0 | 8.0 | A#405 | HIL-Interface Ethernet Framing Bounds & Latency Assurance |
| 455 | T481 | D | `PLANNED` | **46.2** | 9.0 | 10.2 | 12.0 | 7.0 | 8.0 | A#401 | Powered-Wheelchair Tip-Over, Stair & Speed Control Barriers |
| 456 | T078 | D | `PLANNED` | **45.8** | 12.2 | 19.8 | 3.0 | 4.0 | 6.800000000000001 | A#296 | CERN-Lineage Superconducting Accelerator Quench |
| 457 | T294 | D | `PLANNED` | **45.7** | 15.4 | 10.2 | 7.5 | 4.0 | 8.6 | A#201 | Battery-Free Ambient IoT / Backscatter / RFID Spoof Detection (2028-2032) |
| 458 | T438 | D | `PLANNED` | **45.7** | 15.4 | 10.2 | 7.5 | 4.0 | 8.6 | A#312 | Earth-Dam Piezometer Seepage-Anomaly Anti-Poisoning Screening |
| 459 | T479 | D | `PLANNED` | **45.7** | 12.2 | 13.4 | 7.5 | 4.0 | 8.6 | A#448 | Nuclear-Decommissioning Robot Dose-Rate & Motion Safety Gates |
| 460 | T256 | D | `PLANNED` | **45.7** | 9.0 | 13.4 | 9.5 | 4.0 | 9.8 | A#299 | 6G ISAC Radar-Communication Waveform Framing & Beam Validators (2028-2032) |
| 461 | T020 | D | `PLANNED` | **45.2** | 12.2 | 10.2 | 12.0 | 4.0 | 6.800000000000001 | A#363 | Two-Tier Avionics & EW Swarm AI |
| 462 | T246 | D | `PLANNED` | **45.2** | 12.2 | 7.0 | 14.0 | 4.0 | 8.0 | A#452 | Energy-Per-Packet (J/Mpkt) Carbon-Aware Security Engineering (2027-2030) |
| 463 | T065 | D | `PLANNED` | **45.2** | 9.0 | 10.2 | 14.0 | 4.0 | 8.0 | A#291 | Topological Data Analysis (Persistent Homology) |
| 464 | T165 | D | `PLANNED` | **45.2** | 9.0 | 10.2 | 14.0 | 4.0 | 8.0 | A#119 | Tele-Psychology & Mental-Health AI Deterministic Safety Guardrails (2027-2030) |
| 465 | T437 | D | `PLANNED` | **45.1** | 12.2 | 13.4 | 7.5 | 7.0 | 5.0 | A#462 | Tower-Crane Anti-Tipping Load-Moment & Wind CBFs |
| 466 | T443 | D | `PLANNED` | **45.1** | 12.2 | 13.4 | 7.5 | 4.0 | 8.0 | A#392 | Autonomous Drilling-Rig Pressure & Stability Interlocks |
| 467 | T420 | D | `PLANNED` | **45.0** | 12.2 | 13.4 | 5.0 | 4.0 | 10.4 | A#372 | Beamline Radiation-Interlock State-Machine Formal Proofs |
| 468 | T338 | D | `PLANNED` | **45.0** | 12.2 | 7.0 | 12.0 | 4.0 | 9.8 | A#385 | AEAD Nonce-Reuse & Key-Lifetime Exhaustion Runtime Guards |
| 469 | T380 | D | `PLANNED` | **45.0** | 12.2 | 7.0 | 12.0 | 4.0 | 9.8 | A#411 | SD-WAN Overlay-Tunnel Failover & Control-Message Integrity |
| 470 | T499 | D | `PLANNED` | **45.0** | 12.2 | 7.0 | 12.0 | 4.0 | 9.8 | A#480 | Sustainable Open-Source Security Governance & Contributor Onboarding |
| 471 | T068 | D | `PLANNED` | **45.0** | 9.0 | 10.2 | 12.0 | 4.0 | 9.8 | A#418 | Cache-Resident Tensor-Train Compressed AI |
| 472 | T223 | D | `PLANNED` | **45.0** | 9.0 | 10.2 | 12.0 | 4.0 | 9.8 | A#250 | Conformal Uncertainty & Human-Escalation in Adaptive Tutoring (2028-2031) |
| 473 | T333 | D | `PLANNED` | **45.0** | 9.0 | 10.2 | 12.0 | 4.0 | 9.8 | A#225 | TLA+ / Quint Verification of Distributed Failover State Machines |
| 474 | T450 | D | `PLANNED` | **45.0** | 9.0 | 10.2 | 12.0 | 4.0 | 9.8 | A#447 | Cleanroom Particle-Counter & Differential-Pressure Replay Guards |
| 475 | T166 | D | `PLANNED` | **44.5** | 9.0 | 10.2 | 11.5 | 4.0 | 9.8 | A#433 | Zephyr / FreeRTOS Microcontroller Safety Cartridges (Cortex-M / RISC-V) (2027-2029) |
| 476 | T047 | D | `PLANNED` | **44.4** | 12.2 | 13.4 | 5.0 | 4.0 | 9.8 | A#235 | Fourier Neural Operators (FNOs) for PDEs |
| 477 | T439 | D | `PLANNED` | **44.1** | 12.2 | 13.4 | 9.5 | 4.0 | 5.0 | A#400 | Smart Concrete-Curing Maturity-Sensor Integrity Vaults |
| 478 | T477 | D | `PLANNED` | **43.9** | 12.2 | 13.4 | 7.5 | 4.0 | 6.800000000000001 | A#290 | Wind-Turbine Pitch, Yaw & Rotor-Overspeed Safety CBFs |
| 479 | T032 | D | `PLANNED` | **43.9** | 12.2 | 10.2 | 9.5 | 4.0 | 8.0 | A#486 | Neuromorphic Event-Camera Hardware |
| 480 | T258 | D | `PLANNED` | **43.9** | 9.0 | 13.4 | 9.5 | 4.0 | 8.0 | A#288 | Sub-THz (100-300 GHz) Industrial Defect Sensing & Spoof Screening (2029-2032) |
| 481 | T395 | D | `PLANNED` | **43.8** | 9.0 | 7.0 | 14.0 | 4.0 | 9.8 | A#454 | Multi-Region Failover Split-Brain Prevention Proofs |
| 482 | T312 | D | `PLANNED` | **43.2** | 12.2 | 7.0 | 12.0 | 4.0 | 8.0 | A#399 | Layer-2 Rollup Sequencer Censorship & Equivocation Detection |
| 483 | T086 | D | `PLANNED` | **43.2** | 9.0 | 10.2 | 12.0 | 4.0 | 8.0 | A#496 | Cross-Silicon Physical NPU NAS |
| 484 | T444 | D | `PLANNED` | **43.2** | 9.0 | 10.2 | 12.0 | 4.0 | 8.0 | A#472 | Conveyor-Belt Friction & Thermal Fire-Risk Integrity Checks |
| 485 | T498 | D | `PLANNED` | **43.2** | 9.0 | 10.2 | 12.0 | 4.0 | 8.0 | A#426 | Constraint-Aware PhD / M.Sc. Research-Track Recommender |
| 486 | T500 | D | `PLANNED` | **43.0** | 9.0 | 7.0 | 12.0 | 7.0 | 8.0 | A#494 | GRAND 500-TRACK CAPSTONE: The Verified Sovereign Ecosystem (2027-2032) |
| 487 | T062 | D | `PLANNED` | **42.8** | 12.2 | 19.8 | 3.0 | 4.0 | 3.8000000000000007 | A#383 | Small Modular Nuclear Reactors (SMRs) AI |
| 488 | T090 | D | `PLANNED` | **42.4** | 12.2 | 13.4 | 3.0 | 4.0 | 9.8 | A#464 | Subsea BOP & Floating LNG Terminal Defense |
| 489 | T077 | D | `PLANNED` | **42.1** | 9.0 | 16.6 | 7.5 | 4.0 | 5.0 | A#105 | Oncology LINAC Radiation & Proton-Therapy Safety |
| 490 | T018 | D | `PLANNED` | **41.8** | 9.0 | 7.0 | 12.0 | 4.0 | 9.8 | A#471 | Multi-Silicon Hardware Benchmarking |
| 491 | T478 | D | `PLANNED` | **41.3** | 9.0 | 10.2 | 9.5 | 4.0 | 8.6 | A#342 | Pumped-Hydro Spillway Scheduling & Dam-Level Invariant Proofs |
| 492 | T094 | D | `PLANNED` | **41.0** | 12.2 | 19.8 | 3.0 | 4.0 | 2.0 | A#202 | On-Orbit Satellite Servicing & Space-Debris CBF |
| 493 | T472 | D | `PLANNED` | **41.0** | 12.2 | 10.2 | 3.0 | 4.0 | 11.6 | A#461 | Deep-Sea Observatory Hydrophone Telemetry Anti-Spoofing |
| 494 | T015 | D | `PLANNED` | **40.0** | 9.0 | 7.0 | 12.0 | 4.0 | 8.0 | A#327 | Collaborative Swarm Vaccine Mesh |
| 495 | T440 | D | `PLANNED` | **39.6** | 12.2 | 13.4 | 5.0 | 4.0 | 5.0 | A#370 | High-Rise Scaffolding & Excavation Vibration Early Warnings |
| 496 | T436 | D | `PLANNED` | **38.9** | 12.2 | 10.2 | 7.5 | 4.0 | 5.0 | A#390 | Bridge Strain-Gauge Structural Drift vs. Telemetry Spoofing |
| 497 | T416 | D | `PLANNED` | **38.2** | 12.2 | 13.4 | 3.0 | 4.0 | 5.6 | A#281 | Experimental Tokamak / Plasma Diagnostic-Feed Integrity |
| 498 | T454 | D | `PLANNED` | **37.5** | 9.0 | 10.2 | 7.5 | 4.0 | 6.800000000000001 | A#404 | Self-Checkout Weight-Scale vs. Edge-Vision Consistency Checks |
| 499 | T473 | D | `PLANNED` | **34.2** | 9.0 | 10.2 | 3.0 | 4.0 | 8.0 | A#368 | River-Gauge Flash-Flood Early-Warning Integrity Gates |
| 500 | T475 | D | `PLANNED` | **34.2** | 9.0 | 10.2 | 3.0 | 4.0 | 8.0 | A#476 | Coastal Tide-Station & Salinity Sensor Calibration-Drift Detection |
