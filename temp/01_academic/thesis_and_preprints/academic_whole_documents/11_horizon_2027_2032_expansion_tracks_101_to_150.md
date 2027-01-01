# Aryorithm / Blackbox Sentinel — 2027-2032 Horizon Expansion Catalog (Tracks 101-150)

**Author & Chief Architect:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran — Pre-Incorporation Clean Edition, January 1, 2027)  
**Horizon:** 5-Year Strategic Research & Innovation Roadmap (`2027-2032`)  
**Deduplication Status:** Verified strictly zero-overlap against all `100` existing tracks in `09_100_thesis_and_paper_tracks_catalog_CLEAN.md`.  
**Hardware Filter Summary:** **50 / 50 Tracks are 100% Zero-Hardware / Pure-VM Executable** on Ubuntu 26.04 LTS (`GCC 15.2.0`, `Clang 21.1.8`, `CBMC 6.6.0`, `Z3 4.13.3`, `OpenSSL 3.5.5`, `Wasm3`, `Rust 1.99.0`, `eBPF`, `ONNX Runtime`, Docker digital twins).  
**Anchor DOI Lineage:** CERN / Zenodo `10.5281/zenodo.23598779` | Elsevier SSRN `10.2139/ssrn.7753821` | `10.2139/ssrn.7761780` | `10.2139/ssrn.5446575`

**Strategic Note on Focus:** Execute sequentially by highest career and publication leverage (recommended first wave: **Track 121** `CEGIS` fuzzing+formal already proven live, **Track 116** `MCP` tool-use firewall, **Track 133** `ACI` drift sequel to `prop22`, **Track 131** EU `CRA`/`AI Act` assurance, **Track 101** mempool pre-execution gate, and **Track 111** web-agent prompt-injection firewall). Prioritize **USD 0** Diamond OA and traditional subscription-track hybrid venues.

---

## Domain A: Blockchain, DeFi, Bridges & Decentralized Identity Security (2027-2030)

### Track 101: Zero-Allocation Mempool & MEV Pre-Execution Gates (2027)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (VM + Local EVM Node)`
* **Target Horizon / Zero-APC Venues:** IEEE/Elsevier Hybrid USD 0 (JISA, Computers & Security) / EU, UK, SG
* **Master's / PhD Thesis Title:** *Sub-50 us Pre-Execution Security Gates for Public Blockchain Mempools: Detecting Flash-Loan Exploits and Sandwich Attacks Before Block Inclusion*
* **Companion Journal / Preprint Title:** *Zero-Copy RPC and Mempool Transaction Screening via Bounded C++20 Dissectors and Calibrated ONNX Anomaly Models*
* **Ecosystem Primitives & Methodology:** std::span JSON-RPC/RLP parser + Tier-2 ONNX + split-conformal false-alarm gate; benchmark on historical attack replays.

### Track 102: Formal Verification of Cross-Chain Bridges & Light Clients (2027-2028)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (CBMC 6.6.0 + Z3 4.13.3)`
* **Target Horizon / Zero-APC Venues:** CBMC/SMT Workshops, JISA / EU, UK, CH
* **Master's / PhD Thesis Title:** *Counterexample-Guided Formal Verification of Cross-Chain Bridge Message Validators Using Bounded Model Checking and SMT Solvers*
* **Companion Journal / Preprint Title:** *Eliminating Proof-Replay and Mint-Inflation Bugs in Bridge Parsers via CBMC and Z3 Bit-Vector Theorems*
* **Ecosystem Primitives & Methodology:** CBMC 6.6.0 + Z3 4.13.3 QF_BV models of Merkle inclusion, nonce replay windows, and signature-count thresholds.

### Track 103: libp2p / DevP2P Consensus Wire Dissectors & Eclipse Defense (2027)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (libFuzzer + Docker P2P Ring)`
* **Target Horizon / Zero-APC Venues:** SSRN, JISA, Cybersecurity (SpringerOpen) / EU, UK, AU
* **Master's / PhD Thesis Title:** *Sanitizer-Verified Zero-Copy Wire Dissectors and eBPF Eclipse-Attack Mitigation for Blockchain Peer-to-Peer Networks*
* **Companion Journal / Preprint Title:** *Fuzzing libp2p and DevP2P at 500k+ exec/s: Dictionary-Guided Hardening and Kernel-Level Peer-Diversity Barriers*
* **Ecosystem Primitives & Methodology:** Clang 21 libFuzzer+ASan+UBSan + eBPF/XDP connection-rate slicing across multi-container simulated P2P nodes.

### Track 104: Post-Quantum Wallets, DIDs & Verifiable Credentials (2028-2030)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (OpenSSL 3.5.5 FIPS 203/204/205)`
* **Target Horizon / Zero-APC Venues:** IJCIP, JISA, IJIS / EU (eIDAS 2.0), UK, JP, KR
* **Master's / PhD Thesis Title:** *Migrating Decentralized Identity (DID) and Blockchain Transaction Signing to NIST FIPS 204/205 Post-Quantum Cryptography*
* **Companion Journal / Preprint Title:** *Signature-Size, Latency, and Downgrade Resilience of Hybrid ML-DSA/SLH-DSA Wallets Under Constrained Edge Budgets*
* **Ecosystem Primitives & Methodology:** OpenSSL 3.5.5 PQC benchmark harness + Z3 downgrade non-bypassability proof + Wasm3 browser-wallet verifier.

### Track 105: DePIN Sybil-Proof IoT & Energy Telemetry Integrity (2028-2031)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Docker Digital Twins)`
* **Target Horizon / Zero-APC Venues:** IJCIP, Applied Energy/Hybrid USD 0, SSRN / EU, AU, SG
* **Master's / PhD Thesis Title:** *Preventing Sensor Spoofing and Reward Gaming in Decentralized Physical Infrastructure Networks (DePIN) via Physics-Informed Barriers*
* **Companion Journal / Preprint Title:** *Conformal Wear-Versus-Spoof Verification for Blockchain-Incentivized Energy, Weather, and Mobility Sensor Networks*
* **Ecosystem Primitives & Methodology:** Extend prop22 physics-disentangled VAE + signed attestation envelopes over simulated DePIN oracle feeds.

---

## Domain B: Web Browsing ('Surfing'), Privacy Isolation & Browser Security (2027-2031)

### Track 106: Zero-Disk Ephemeral Browser-Isolation Ring (2027-2028)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (VM + eBPF LSM)`
* **Target Horizon / Zero-APC Venues:** Cybersecurity (SpringerOpen), JISA / EU GDPR, UK
* **Master's / PhD Thesis Title:** *Zero-Disk-Egress Ephemeral Browser Isolation: Kernel eBPF LSM Enforcement Against Drive-By Persistence and Local Trace Leakage*
* **Companion Journal / Preprint Title:** *Adapting Volatile RAM-Only Privacy Rings from Edge Vision to High-Risk Everyday Web Browsing*
* **Ecosystem Primitives & Methodology:** Repurpose vision-guard RAM-only zeroization + bpf LSM write/exec blocks for isolated headless/desktop sessions.

### Track 107: Sub-Microsecond HTTP/3 (QUIC) & TLS 1.3 ECH Sanitizer (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Clang 21 + veth)`
* **Target Horizon / Zero-APC Venues:** JISA, MICPRO, SSRN / EU, UK, JP
* **Master's / PhD Thesis Title:** *Bounded Zero-Copy Dissection of HTTP/3 (QUIC) and Encrypted ClientHello (ECH) Metadata for Privacy-Preserving Edge Proxies*
* **Companion Journal / Preprint Title:** *Line-Rate QUIC Frame Validation and Anti-Downgrade Checking Without Payload Decryption or Heap Allocation*
* **Ecosystem Primitives & Methodology:** Extend net-guard std::span + libFuzzer + CBMC bounds verification onto QUIC variable-length integers and ECH frames.

### Track 108: Real-Time Phishing, Homograph & Malicious Wasm Tab Guard (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Wasm3 + ONNX CPU)`
* **Target Horizon / Zero-APC Venues:** JISA, IJIMAI, Cybersecurity / EU, UK, AU
* **Master's / PhD Thesis Title:** *Client-Side Zero-Telemetry Detection of IDN Homograph Phishing, Cryptojacking, and Malicious WebAssembly Modules in Sub-Millisecond Budgets*
* **Companion Journal / Preprint Title:** *Privacy-First Browser Defense: Lightweight ONNX Classifiers and Wasm3 Bytecode Invariant Checks Without Cloud Lookups*
* **Ecosystem Primitives & Methodology:** Reuse Track-1 Wasm3 sandbox + single-threaded ONNX opset-17 scoring + split-conformal false-block control.

### Track 109: Browser-Extension Privilege Escalation & Capability Sandboxing (2028-2030)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Wasm3 + Policy Engine)`
* **Target Horizon / Zero-APC Venues:** JISA, IJIS, TMLR / EU, UK, KR
* **Master's / PhD Thesis Title:** *Least-Privilege Capability Attenuation for Browser Extensions: Blocking Silent DOM Exfiltration and Supply-Chain Hijacks*
* **Companion Journal / Preprint Title:** *Formalizing Extension Permission Boundaries with SMT Policy Proofs and Runtime Syscall/API Interlocks*
* **Ecosystem Primitives & Methodology:** Z3 policy solver checking cross-origin permission composition + runtime capability-token verifier.

### Track 110: Client-Side Deepfake Stream Screening & C2PA Provenance (2028-2032)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (CPU ONNX + RAM-Only Ring)`
* **Target Horizon / Zero-APC Venues:** IJIMAI, Cybersecurity, SSRN / EU (AI Act Art. 50), UK
* **Master's / PhD Thesis Title:** *Privacy-Preserving Client-Side Screening of Synthetic Audio/Video Streams via C2PA Provenance Verification and Volatile ONNX Inference*
* **Companion Journal / Preprint Title:** *Zero-Disk Media Integrity for Everyday Web Browsing: Real-Time Manifest Verification and Uncertainty-Aware Deepfake Alerts*
* **Ecosystem Primitives & Methodology:** Extend vision-guard RAM-only scrubber + C2PA JUMBF/COSE bounded parser + calibrated ONNX detectors.

---

## Domain C: Web Crawling, Autonomous Browser Agents & Anti-Bot Defense (2027-2032)

### Track 111: Autonomous Web-Agent Indirect Prompt-Injection Firewall (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Headless Browser + Local SLM)`
* **Target Horizon / Zero-APC Venues:** TMLR, Cybersecurity, JISA / EU, UK, JP, KR
* **Master's / PhD Thesis Title:** *Defending Autonomous Web-Browsing AI Agents Against Indirect DOM/ARIA Prompt Injection via Deterministic Action Barriers*
* **Companion Journal / Preprint Title:** *From Hidden HTML Text to Unauthorized Form Submission: Conformal Tool-Call Gating for Agentic Web Surfing*
* **Ecosystem Primitives & Methodology:** Wrap headless browser actions (click/type/submit/POST) with Z3-checked capability policies + local SLM classifier.

### Track 112: Zero-Cost eBPF/XDP Defensive Crawler Tarpits & Flood Control (2027-2028)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Linux 7.0+ eBPF/XDP)`
* **Target Horizon / Zero-APC Venues:** JISA, MICPRO, SSRN / EU, UK, AU
* **Master's / PhD Thesis Title:** *Protecting Open Web Services from Aggressive AI Scrapers via Sub-Microsecond eBPF/XDP Behavioral Tarpits and Proof-of-Work Gates*
* **Companion Journal / Preprint Title:** *Line-Rate Bot-vs.-Human Traffic Separation Using Stateless QUIC/TCP Fingerprints Without CAPTCHA Privacy Erosion*
* **Ecosystem Primitives & Methodology:** blackbox-essential XDP packet slicing + stateless entropy/inter-arrival ONNX features + split-conformal challenge rate.

### Track 113: Ethical robots.txt / TDM-Compliant & Provenance-Signed Crawling (2027-2030)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (C++20 + OpenSSL 3.5.5)`
* **Target Horizon / Zero-APC Venues:** EU AI Act / Copyright Tech, IJIMAI, SSRN / EU, UK
* **Master's / PhD Thesis Title:** *Cryptographically Verifiable Web Crawlers: Enforcing robots.txt, EU TDM Opt-Outs, and Signed RAG Provenance Ledgers at Line Rate*
* **Companion Journal / Preprint Title:** *Auditable Content-Ingestion Pipelines for Sovereign AI: Preventing Unauthorized Scraping and Unattributed Corpus Drift*
* **Ecosystem Primitives & Methodology:** Deterministic parser verified by CBMC + SHA-256/ML-DSA content receipts for every fetched URL and RAG chunk.

### Track 114: Poisoned-Web, SEO-Spam & LLM-Slop Collapse Defense (2028-2031)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (CPU ONNX + Crawled Corpora)`
* **Target Horizon / Zero-APC Venues:** TMLR, IJIMAI, JISA / EU, UK, AU, JP
* **Master's / PhD Thesis Title:** *Detecting Adversarial Web Poisoning, Automated SEO Spam, and Synthetic Text Collapse Inside Live RAG Crawling Pipelines*
* **Companion Journal / Preprint Title:** *Calibrated Distribution-Shift Filtering to Prevent Model Collapse During Continuous Open-Web Ingestion*
* **Ecosystem Primitives & Methodology:** Shannon-entropy / perplexity OOD triage (Paper B v2 calibration) + adaptive conformal thresholds on live crawl batches.

### Track 115: Dark-Web & Threat-Intel Crawler Wasm3/eBPF Egress Air-Gap (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Docker + Wasm3 + eBPF LSM)`
* **Target Horizon / Zero-APC Venues:** Cybersecurity, JISA, IJCIP / EU, UK, AU
* **Master's / PhD Thesis Title:** *Zero-Host-Escape Threat-Intelligence Crawlers: Combining Wasm3 HTML/Script Sandboxing with Kernel eBPF Egress Air-Gaps*
* **Companion Journal / Preprint Title:** *Safe Automated Ingestion of Untrusted Tor/I2P Feeds Using Sanitizer-Fuzzed Parsers and Deterministic Containment*
* **Ecosystem Primitives & Methodology:** Isolate parser inside Wasm3 + bpf LSM blocking unauthorized outbound ports/disk writes + libFuzzer corpus auditing.

---

## Domain D: Agentic AI, MCP Servers & Multi-Agent Security (2027-2031)

### Track 116: Model Context Protocol (MCP) Industrial Tool-Use Firewall (2027-2028)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Docker + Z3 + Local SLM)`
* **Target Horizon / Zero-APC Venues:** TMLR, JISA, Cybersecurity / EU, UK, JP, KR
* **Master's / PhD Thesis Title:** *Securing Industrial Model Context Protocol (MCP) Tool Servers Against Prompt-to-Actuator Injection via Capability Attenuation*
* **Companion Journal / Preprint Title:** *A Zero-Allocation Policy Proxy Between Autonomous LLM Agents and SCADA/Enterprise APIs*
* **Ecosystem Primitives & Methodology:** JSON-RPC bounded std::span validator + Z3 least-privilege tool-graph proofs + hard CBF veto before write calls.

### Track 117: Conformal Risk Bounds for Multi-Agent Autonomous Workflows (2027-2030)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Python + ONNX + Docker)`
* **Target Horizon / Zero-APC Venues:** TMLR, Applied Soft Computing (USD 0) / EU, UK, AU
* **Master's / PhD Thesis Title:** *Finite-Sample Conformal Safety Bounds for Cascading Multi-Agent AI Decisions Under Adversarial Message Perturbation*
* **Companion Journal / Preprint Title:** *Preventing Error Amplification Across Delegating Agent Swarms via Per-Hop Uncertainty Gating*
* **Ecosystem Primitives & Methodology:** Apply split/adaptive conformal calibration per agent handoff; halt/escalate to human when uncertainty exceeds alpha.

### Track 118: Memory-Poisoning & Persistent RAG Injection Defense (2028-2030)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Vector DB + Cryptographic Vault)`
* **Target Horizon / Zero-APC Venues:** Cybersecurity, JISA, SSRN / EU, UK, SG
* **Master's / PhD Thesis Title:** *Detecting Delayed Memory-Poisoning Attacks in Long-Horizon AI Agents via Provenance-Signed Episodic Stores*
* **Companion Journal / Preprint Title:** *Stopping Sleeper Instructions in Persistent Agent Memory Using Hash-Chained Audit Vaults and Semantic Drift Guards*
* **Ecosystem Primitives & Methodology:** Pair sentinel binary audit vault with OOD drift scoring on newly written agent memories before recall.

### Track 119: Token-Timing Side-Channel & Model-Extraction Defense (2028-2030)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (ONNX + Local SLM)`
* **Target Horizon / Zero-APC Venues:** JISA, IJIS, TMLR / EU, UK, JP
* **Master's / PhD Thesis Title:** *Mitigating API Model-Extraction and Prompt-Length Timing Side Channels via Conformal Rate Shaping and Constant-Cadence Streaming*
* **Companion Journal / Preprint Title:** *Protecting Sovereign Edge AI Models from Black-Box Cloning Using Query-Entropy Monitoring*
* **Ecosystem Primitives & Methodology:** Track inter-query embedding coverage entropy + adaptive rate limiting with calibrated false-positive guarantees.

### Track 120: LLM-Generated vs. Human-Hardened Security Parser Benchmark (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (GCC 15 + Clang 21 + CBMC)`
* **Target Horizon / Zero-APC Venues:** Empirical Software Eng. (USD 0 Hybrid), JISA, SSRN / Global
* **Master's / PhD Thesis Title:** *Empirical Memory-Safety and Logic-Defect Comparison of LLM-Synthesized Versus Manually Hardened Industrial Wire Parsers*
* **Companion Journal / Preprint Title:** *How Many Bugs Survive Compilation? Auditing AI-Generated OT/Web Parsers with libFuzzer, ASan/UBSan, and CBMC 6.6.0*
* **Ecosystem Primitives & Methodology:** Evaluate 5-10 protocols across multiple LLMs using identical libFuzzer+CBMC+Z3 harnesses; publish CWE taxonomy.

---

## Domain E: Automated Formal Assurance, CEGIS & Proof-Carrying Code (2027-2032)

### Track 121: Fuzzing-to-Formal CEGIS Hardening Loop (2027)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (libFuzzer + CBMC + Z3 Live)`
* **Target Horizon / Zero-APC Venues:** JISA, IJCIP, Formal Aspects (USD 0 Hybrid) / EU, UK, AU
* **Master's / PhD Thesis Title:** *Closing the Gap Between Fuzzing and Formal Proof: Counterexample-Guided Hardening (CEGIS) of Real C/C++20 Cyber-Physical Safety Gates*
* **Companion Journal / Preprint Title:** *From sat Counterexamples to UNSAT Proofs: Empirical Case Studies in OT Valves, Robotics Velocity Bounds, and Privacy Rings*
* **Ecosystem Primitives & Methodology:** Directly packages our verified u3 cooling-valve & v=0 Clarke-symmetry discoveries across 103/103 CTests!

### Track 122: Exact-Real (QF_NRA) to IEEE-754 Floating-Point Soundness (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Z3 QF_FP + Interval Arith)`
* **Target Horizon / Zero-APC Venues:** Formal Methods / Control Eng. Practice (USD 0) / EU, UK, JP
* **Master's / PhD Thesis Title:** *Closing the Reality Gap in Control Barrier Proofs: Sound IEEE-754 Rounding Bounds for Exact-Real Nagumo and ISO/TS 15066 Constraints*
* **Companion Journal / Preprint Title:** *Quantifying and Eliminating ULP Boundary Violations in Deployed C++20 Safety Filters via Interval-Inflated Margins*
* **Ecosystem Primitives & Methodology:** Compare Z3 QF_NRA exact proofs against Z3 QF_FP bit-precise floats & MPFR interval bounds; derive exact epsilon margin.

### Track 123: Proof-Carrying Wasm3 & eBPF Hot-Patches (2028-2031)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Wasm3 + eBPF + Z3)`
* **Target Horizon / Zero-APC Venues:** JSA, MICPRO, Cybersecurity / EU, UK, CH
* **Master's / PhD Thesis Title:** *Proof-Carrying Bytecode Hot-Patching: Bundling Machine-Checkable SMT Safety Certificates Inside Zero-Downtime Edge Security Plugins*
* **Companion Journal / Preprint Title:** *Sub-Millisecond Verification of Signed, Terminating, Memory-Safe Firewall Updates Without Rebooting Critical Controllers*
* **Ecosystem Primitives & Methodology:** Attach lightweight proof witnesses to .spkg/Wasm3 artifacts checked by an auditable verifier prior to activation.

### Track 124: Verified Cross-Language FFI (Rust #![no_std] <-> C++20) (2027-2030)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (rustc 1.99 + GCC 15 + Clang 21)`
* **Target Horizon / Zero-APC Venues:** JSA, JISA, SSRN / EU, UK, DE
* **Master's / PhD Thesis Title:** *Formal Interface Contracts and Differential Fuzzing Across Polyglot Rust no_std, Wasm3, and Legacy C++20 Security Pipelines*
* **Companion Journal / Preprint Title:** *Preventing ABI Drift, Alignment UB, and Slice-Length Lies at Memory-Safe Rewrite Boundaries*
* **Ecosystem Primitives & Methodology:** Cross-compile Rust/C++20 shims; run paired libFuzzer+ASan+UBSan and CBMC boundary checks across all FFI structs.

### Track 125: Differential Fuzzing of Binary Serialization (Protobuf/CBOR/ASN.1) (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Clang 21 + CBMC)`
* **Target Horizon / Zero-APC Venues:** JISA, Cybersecurity, SSRN / EU, UK, AU
* **Master's / PhD Thesis Title:** *Differential Fuzzing and Formal Length-Bound Auditing of High-Speed Protobuf, CBOR, ASN.1 DER, and Borsh Parsers in Security Agents*
* **Companion Journal / Preprint Title:** *Exposing Cross-Parser Semantic Confusion Across gRPC, Blockchain, and IoT Serialization Layers*
* **Ecosystem Primitives & Methodology:** Feed identical mutated corpora to minimal C++20/Rust decoders vs. reference implementations; isolate mismatches.

---

## Domain F: Post-Quantum Era (2027-2032), Crypto-Agility & Internet Backbone (2027-2032)

### Track 126: FIPS 205 (SLH-DSA) vs. ML-DSA Crypto-Agility & DoS (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (OpenSSL 3.5.5)`
* **Target Horizon / Zero-APC Venues:** IJCIP, JISA, IJIS / EU, UK, JP, KR
* **Master's / PhD Thesis Title:** *Stateless Hash-Based (SLH-DSA) Versus Lattice (ML-DSA) Signatures on Constrained OT Gateways: Latency, MTU Fragmentation, and DoS Budgets*
* **Companion Journal / Preprint Title:** *Benchmarking Full FIPS 203/204/205 Crypto-Agility and Hybrid Rollback Resistance on Virtualized Industrial Links*
* **Ecosystem Primitives & Methodology:** Extend net-guard PqcKemEngine to OpenSSL 3.5.5 SLH-DSA/ML-DSA + CBMC fragmentation bounds + Z3 downgrade checks.

### Track 127: SPIFFE/SPIRE Ephemeral PQC mTLS Workload Identity (2028-2030)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Docker + OpenSSL 3.5.5)`
* **Target Horizon / Zero-APC Venues:** IJCIP, JISA / EU, UK, CA
* **Master's / PhD Thesis Title:** *Zero-Static-Secret Industrial Twins: Short-Lived Post-Quantum SPIFFE/SPIRE Workload Identities for Containerized Multi-Bus OT Meshes*
* **Companion Journal / Preprint Title:** *Measuring Rotation Jitter and Fail-Closed Safety Impact of Ephemeral ML-DSA mTLS Certificates in 50-Twin Architectures*
* **Ecosystem Primitives & Methodology:** Automate short-TTL PQC SVID rotation across isolated Docker networks; quantify reconnect latency under churn.

### Track 128: Constant-Time & Timing Side-Channel Auditing of Dissectors (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (rdtscp + Clang 21)`
* **Target Horizon / Zero-APC Venues:** JISA, IJIS, MICPRO / EU, UK, CH
* **Master's / PhD Thesis Title:** *Auditing Branch and Cache-Timing Variance in Sub-10 ns Wire Dissectors and Post-Quantum Wrapper Libraries via Cycle-Accurate Profiling*
* **Companion Journal / Preprint Title:** *Zero-Overhead Secret-Independence Verification for High-Throughput Security Gateways Using dudect-Style rdtscp Tests*
* **Ecosystem Primitives & Methodology:** Apply Welch t-test timing leakage harnesses across PQC decapsulation and key-dependent parser branches on CPU.

### Track 129: Quantum-Safe DNSSEC, BGP/RPKI & Internet Routing Resilience (2028-2032)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Containerized FRR/BIND)`
* **Target Horizon / Zero-APC Venues:** IJCIP, JISA, Internet Tech / EU, UK, NL, JP
* **Master's / PhD Thesis Title:** *Mitigating Signature Bloat and Verification-CPU Exhaustion in Post-Quantum DNSSEC and RPKI/BGP Route-Origin Validation*
* **Companion Journal / Preprint Title:** *Sub-Microsecond Pre-Filtering and Bounded ASN.1 Parsing for Resilient Core-Internet Routing Under Transition Attacks*
* **Ecosystem Primitives & Methodology:** Dockerized routing testbed + zero-copy BGP/RPKI dissector + OpenSSL 3.5.5 PQC verification budget measurements.

### Track 130: HNDL Triage & Automated Cryptographic Inventory (CBOM) (2027-2030)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Static/Dynamic PCAP + eBPF)`
* **Target Horizon / Zero-APC Venues:** Cybersecurity, JISA, IJCIP / EU, UK, JP
* **Master's / PhD Thesis Title:** *Continuous Cryptographic Bill of Materials (CBOM) Discovery for Harvest-Now-Decrypt-Later (HNDL) Risk Triage in Mixed IT/OT Networks*
* **Companion Journal / Preprint Title:** *Passive eBPF and Wire-Level Detection of Legacy RSA/ECC Handshakes Requiring Priority Post-Quantum Migration*
* **Ecosystem Primitives & Methodology:** Extend PqcTlsValidator to classify TLS/SSH/IKEv2 cipher posture passively and emit structured CycloneDX CBOM reports.

---

## Domain G: Regulation-as-Code, AI Supply Chain & Privacy Engineering (2027-2031)

### Track 131: EU CRA & AI Act Continuous Assurance-as-Code (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Python + CTest + GSN)`
* **Target Horizon / Zero-APC Venues:** IJCIP, Cybersecurity, EU Policy Tech / EU, UK
* **Master's / PhD Thesis Title:** *Machine-Verifiable Compliance for the EU Cyber Resilience Act (CRA) and AI Act: Automated SBOM/VEX Reachability and Living GSN Safety Cases*
* **Companion Journal / Preprint Title:** *Turning Continuous Fuzzing, CBMC/Z3 Proofs, and ONNX Calibration Logs into Auditable Regulatory Evidence Bundles*
* **Ecosystem Primitives & Methodology:** Build an automated GSN + JSON provenance compiler linking CTest/CBMC/libFuzzer outputs to CRA/NIS2/AI Act clauses.

### Track 132: Adversarial AI Supply-Chain & ONNX Graph Tampering Defense (2027-2030)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (ONNX Runtime + OpenSSL)`
* **Target Horizon / Zero-APC Venues:** JISA, Cybersecurity, TMLR / EU, UK, AU
* **Master's / PhD Thesis Title:** *Detecting Backdoored ONNX Graphs, Poisoned Quantization Calibration Sets, and Malicious Model Weights in Edge Security Appliances*
* **Companion Journal / Preprint Title:** *Cryptographic Provenance and Structural Graph Verification for Zero-Trust ML Deployment Pipelines*
* **Ecosystem Primitives & Methodology:** Hash-chained ONNX operator allowlists + activation-entropy sanity tests + signed SLSA-style model manifests.

### Track 133: Adaptive Conformal Inference (ACI) Under Non-Stationary Shift (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (CPU ONNX + Hardware Datasets)`
* **Target Horizon / Zero-APC Venues:** TMLR, Applied Soft Computing (USD 0), IJCIP / EU, UK, JP
* **Master's / PhD Thesis Title:** *Online Adaptive Conformal Inference for Wear-Versus-Attack Separation Under Non-Stationary EMI, Seasonal Drift, and Concept Shift*
* **Companion Journal / Preprint Title:** *When Static Thresholds Break: Distribution-Free Coverage Recovery Across NASA 18650, SKAB, and Shifted Industrial Regimes*
* **Ecosystem Primitives & Methodology:** Direct sequel to prop22! Compare ACI vs. static tau=0.08 vs. fixed split-conformal across abrupt & gradual shifts.

### Track 134: Certified Federated Unlearning & Poisoning Remediation (2028-2031)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Multi-Node Docker ONNX)`
* **Target Horizon / Zero-APC Venues:** TMLR, JISA, Privacy Eng. / EU, UK, AU
* **Master's / PhD Thesis Title:** *Removing Compromised or Withdrawn Site Telemetry from Shared Edge Anomaly Detectors Without Full Retraining*
* **Companion Journal / Preprint Title:** *Verifiable Influence Removal and GDPR Article 17 Compliance for Distributed Industrial Security Models*
* **Ecosystem Primitives & Methodology:** Evaluate exact shard-retraining vs. influence-function unlearning against poisoning recovery & FQR bounds.

### Track 135: Differential Privacy vs. Conformal FQR Frontiers (2028-2031)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (CPU ONNX + Theory)`
* **Target Horizon / Zero-APC Venues:** TMLR, JISA, SSRN / EU, UK, CH
* **Master's / PhD Thesis Title:** *Bounding False-Quarantine Inflation Under Differential Privacy Noise in Sub-50 us Industrial Anomaly Detectors*
* **Companion Journal / Preprint Title:** *Empirical and Analytical Trade-Offs Between epsilon-DP Privacy Budgets, Split-Conformal Coverage, and Attack Recall*
* **Ecosystem Primitives & Methodology:** Sweep epsilon across DP-SGD and telemetry perturbation; measure exact quantile shift and FQR/F1 Pareto curve.

---

## Domain H: Next-Gen Cloud-Native, Databases, MicroVMs & OS Infrastructure (2027-2031)

### Track 136: Zero-Copy Guards for Kafka, MQTT 5.0, gRPC & Redis/RESP3 (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Docker + libFuzzer + CBMC)`
* **Target Horizon / Zero-APC Venues:** JSA, MICPRO, JISA / EU, UK, AU, SG
* **Master's / PhD Thesis Title:** *Extending Tier-1 Zero-Allocation Wire Dissectors to Cloud-Native Event Brokers: Kafka, MQTT 5.0, HTTP/2 gRPC, and RESP3*
* **Companion Journal / Preprint Title:** *Sub-10 ns Broker-Ingress Fuzz-Hardening and Semantic Payload-Policy Enforcement Without Middleware Bloat*
* **Ecosystem Primitives & Methodology:** Add bounded C++20/CBMC protocol cartridges for broker framing; compare in-memory overhead vs. native broker parsers.

### Track 137: Real-Time Vector-Database Security & Embedding Inversion Defense (2028-2031)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (FAISS/Qdrant/pgvector Docker)`
* **Target Horizon / Zero-APC Venues:** Cybersecurity, JISA, TMLR / EU, UK, JP
* **Master's / PhD Thesis Title:** *Defending Retrieval-Augmented Vector Databases Against Index Poisoning, Hubness Attacks, and Adversarial Embedding Inversion*
* **Companion Journal / Preprint Title:** *Tenant-Isolated Similarity Queries and Conformal Anomaly Gating for Production RAG Infrastructure*
* **Ecosystem Primitives & Methodology:** Inject poisoned embeddings into containerized vector DBs; measure cosine-density outlier detection and latency.

### Track 138: Serverless, MicroVM & Wasm Multi-Tenant Escape Defense (2027-2030)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Wasm3 + eBPF LSM + cgroups)`
* **Target Horizon / Zero-APC Venues:** JSA, MICPRO, Cybersecurity / EU, UK, DE
* **Master's / PhD Thesis Title:** *Sub-Millisecond Tenant Isolation and Cold-Start Attack Mitigation for Serverless Wasm and MicroVM Edge Runtimes*
* **Companion Journal / Preprint Title:** *Combining Static Bytecode Verification with Kernel eBPF Seccomp/LSM Envelopes to Prevent Cross-Tenant Side Channels*
* **Ecosystem Primitives & Methodology:** Benchmark cold-start latency vs. escape-vector blocking across Wasm3, namespaces, and bpf LSM policies.

### Track 139: CI/CD Pipeline Intrusion & Build-Action Anomaly Detection (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Tetragon/Falco + eBPF)`
* **Target Horizon / Zero-APC Venues:** Cybersecurity, JISA, Empirical SE / EU, UK, AU
* **Master's / PhD Thesis Title:** *Runtime eBPF Telemetry Monitoring for Automated Build Pipelines: Catching Poisoned Dependencies and Exfiltrating Build Scripts*
* **Companion Journal / Preprint Title:** *Zero-Friction SLSA Provenance Enforcement via Kernel Syscall Envelopes During Compilation and Packaging*
* **Ecosystem Primitives & Methodology:** Deploy Cilium Tetragon/Falco syscall traces inside containerized builds; train lightweight ONNX anomaly gates.

### Track 140: Kernel io_uring & AF_XDP Abuse Detection via bpf LSM (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Linux 7.0+ Kernel)`
* **Target Horizon / Zero-APC Venues:** Cybersecurity, JSA, JISA / EU, UK, DE
* **Master's / PhD Thesis Title:** *Behavioral Anomaly Detection and Policy Enforcement Against Syscall-Less io_uring Exploitation on Modern Linux Kernels*
* **Companion Journal / Preprint Title:** *Closing Blind Spots of Legacy Syscall-Only EDR Tools Using eBPF Tracepoints and Sub-Microsecond State Machines*
* **Ecosystem Primitives & Methodology:** Instrument Linux 7.0+ io_uring submission/completion rings; validate zero-crash enforcement under benign stress.

---

## Domain I: Everyday Civilian Smart Life, Healthcare & Municipal Tech (2027-2032)

### Track 141: Smart-Building Automation (BACnet/IP & KNX) Safety Barriers (2027-2029)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Simulated BACnet/KNX)`
* **Target Horizon / Zero-APC Venues:** IJCIP, MICPRO, Energy/Buildings (USD 0) / EU, UK
* **Master's / PhD Thesis Title:** *Grammar-Aware Fuzzing and HVAC Energy-Spike Control Barrier Functions for Civilian BACnet/IP and KNX Building Automation*
* **Companion Journal / Preprint Title:** *Zero-Allocation Protocol Hardening Against Occupancy-Privacy Leaks and Thermal Denial-of-Service in Smart Offices*
* **Ecosystem Primitives & Methodology:** Build BACnet/KNX bounded C++20 validator + CBMC checks + thermal ODE CBF envelope in Docker digital twin.

### Track 142: Connected Medical Messaging (HL7/FHIR) & Infusion-Pump CBFs (2028-2031)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Synthetic HL7/FHIR + ODE)`
* **Target Horizon / Zero-APC Venues:** IJCIP, J. Biomed. Inform. (USD 0 Hybrid) / EU, UK, AU
* **Master's / PhD Thesis Title:** *Deterministic Dose-Rate Control Barrier Functions and RAM-Only Privacy Gates for HL7/FHIR Connected Infusion-Pump Telemetry*
* **Companion Journal / Preprint Title:** *Preventing Malicious Dosage Commands Without Persisting Sensitive Patient Data on Edge Gateways*
* **Ecosystem Primitives & Methodology:** Pharmacokinetic ODE safety envelope + CBMC/Z3 dose-rate proof + HL7/FHIR bounded parser + RAM-only zeroization.

### Track 143: Urban Traffic-Signal Controllers (V2X / SPaT / MAP) Safety (2028-2031)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (SUMO + Simulated J2735)`
* **Target Horizon / Zero-APC Venues:** IJCIP, Transp. Res. C (USD 0 Hybrid) / EU, UK, JP
* **Master's / PhD Thesis Title:** *Preventing Conflicting Green-Phase Injections in Smart-City Traffic Signals via Deterministic Intersection-Safety Barrier Functions*
* **Companion Journal / Preprint Title:** *Hardening Roadside V2X SPaT/MAP Parsers with Sanitizer Fuzzing and Z3 Mutual-Exclusion Proofs*
* **Ecosystem Primitives & Methodology:** Z3 QF_BV proof of conflict-free signal phases + bounded ASN.1/UPER J2735 parser + SUMO traffic simulation.

### Track 144: Consumer Smart-Home (Matter / Thread / Zigbee) Privacy Air-Gap (2027-2030)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Simulated Matter/UDP)`
* **Target Horizon / Zero-APC Venues:** Cybersecurity, MICPRO, JISA / EU GDPR, UK
* **Master's / PhD Thesis Title:** *Enforcing Local-First Privacy in Matter, Thread, and Zigbee Smart Homes via Zero-Disk Edge Gateways and Cloud-Exfiltration Blocking*
* **Companion Journal / Preprint Title:** *Bounded Discovery-Frame Validation and User-Auditable Egress Policies for Consumer IoT Hubs*
* **Ecosystem Primitives & Methodology:** Apply vision-guard RAM-only privacy air-gap + eBPF outbound policy + calibrated telemetry-anomaly alerts.

### Track 145: Connected Wearables & Biosensor Zero-Disk Privacy Screening (2028-2032)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Public PhysioNet/Open Data)`
* **Target Horizon / Zero-APC Venues:** IJIMAI, MICPRO, Biomed. Signal Proc. (USD 0) / EU, UK, JP
* **Master's / PhD Thesis Title:** *Sub-Millisecond On-Device Anomaly Screening and Volatile Privacy Containment for Consumer Cardiac and BCI-Adjacent Biosensors*
* **Companion Journal / Preprint Title:** *Preventing Spoofed Alerts and Raw Biometric Retention Through Conformal INT8 ONNX and RAM-Only Buffers*
* **Ecosystem Primitives & Methodology:** Evaluate on public open physiological datasets using Paper B v2 calibration + volatile buffer zeroization proofs.

---

## Domain J: Far-Horizon 2029-2032 Frontiers & Capstone Synthesis (2029-2032)

### Track 146: XR / OpenXR Gaze & Spatial Biometric Privacy Rings (2029-2032)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Synthetic OpenXR Traces)`
* **Target Horizon / Zero-APC Venues:** Cybersecurity, JISA, Virtual Reality (USD 0) / EU, UK, KR
* **Master's / PhD Thesis Title:** *Protecting Gaze, Pupillometry, and Spatial-Mapping Streams in Mixed-Reality Headsets via RAM-Only Privacy Rings and Spoofing Barriers*
* **Companion Journal / Preprint Title:** *Enforcing Biometric Data Minimization and Perceptual-Safety Bounds Inside Real-Time OpenXR Runtimes*
* **Ecosystem Primitives & Methodology:** Extend vision-guard DMS/gaze validator + volatile RAM scrubber + bounded OpenXR frame parsing & CBMC checks.

### Track 147: Urban Digital-Twin Climate & Utility Telemetry Integrity (2029-2032)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Multi-Domain Docker Twins)`
* **Target Horizon / Zero-APC Venues:** IJCIP, Sustainable Cities (USD 0 Hybrid) / EU, NL, UK
* **Master's / PhD Thesis Title:** *Detecting Corrupted Physics and Cascading Data Injection Across Municipal Climate, Flood, and Power Digital Twins*
* **Companion Journal / Preprint Title:** *Cross-Sector Consistency Verification via Multi-Modal Conformal Physics Residuals in Smart-City Decision Loops*
* **Ecosystem Primitives & Methodology:** Fuse SKAB/energy/thermal ODE invariants across coupled city twins with calibrated anomaly attribution.

### Track 148: Civil eVTOL / Commercial Drone UTM & Remote ID Geofence CBFs (2029-2032)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Simulated MAVLink/RemoteID)`
* **Target Horizon / Zero-APC Venues:** IJCIP, Aerospace Sci. Tech. (USD 0 Hybrid) / EU (U-Space), JP
* **Master's / PhD Thesis Title:** *Deterministic Geofence and Corridor-Separation Control Barrier Functions for Civil Air-Taxi (eVTOL) and Drone UTM Corridors*
* **Companion Journal / Preprint Title:** *Hardening Unauthenticated Remote ID Broadcasts Against Ghost-Aircraft Spoofing via Sub-Microsecond Kinematic Filters*
* **Ecosystem Primitives & Methodology:** Strictly civil aviation framing: bounded Remote ID parser + Z3 QF_NRA kinematic separation proof in simulation.

### Track 149: Automated Bio-Digital Lab (SiLA 2) Safe-Protocol Barriers (2029-2032)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Simulated SiLA 2 gRPC)`
* **Target Horizon / Zero-APC Venues:** IJCIP, JISA, Lab Automation / EU, UK, CH
* **Master's / PhD Thesis Title:** *Defensive Protocol Validation and Safe Operating Envelopes for Cloud-Connected Automated Life-Science Laboratories (SiLA 2)*
* **Companion Journal / Preprint Title:** *Preventing Malformed Robotic Liquid-Handling Commands via Bounded gRPC Dissectors and Formal State Constraints*
* **Ecosystem Primitives & Methodology:** Zero-copy gRPC/Protobuf parser + CBMC/Z3 state-transition guardrails + simulated benign laboratory workflows.

### Track 150: 2032 Capstone: Epistemic Integrity & Anti-Sybil Trust Fabrics (2030-2032)
* **Hardware Execution Classification:** `100% ZERO-HARDWARE (Integrated Ecosystem)`
* **Target Horizon / Zero-APC Venues:** Flagship SoK / IEEE/ACM/Elsevier Survey (USD 0 Track) / Global
* **Master's / PhD Thesis Title:** *Sovereign Epistemic Integrity for the 2032 Internet: Uniting Post-Quantum Provenance, Conformal AI Verification, and Formal Edge Safety Gates*
* **Companion Journal / Preprint Title:** *From Packets to Truthful Autonomous Decisions: A Five-Year Architecture Synthesis Across Web, Blockchain, AI Agents, and Physical Systems*
* **Ecosystem Primitives & Methodology:** Capstone synthesis uniting Tracks 01-149: verified C++20/Wasm3/eBPF runtime, CBMC/Z3 proofs, PQC receipts, and ACI AI.

---
