# Aryorithm / Blackbox Sentinel — Wave-6 Expansion Catalog: Systems, AI, Web, Crypto & Infra (Tracks 301-400)

**Author & Chief Architect:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran — Pre-Incorporation Clean Edition, January 1, 2027)  
**Catalog Continuity:** Expands the clean zero-overlap roadmap from `300` to **`400` total unique tracks** (`09_100` + `11_horizon` + `12_frontier` + `13_beyond_horizon` + `14_sensing` + this volume `301-400`).  
**Scope:** OS kernels, web engines, DeFi/L2 rollups, crawling/search, LLM serving, multi-agent protocols, formal methods, applied crypto, core networking, cloud-native/K8s, streaming ETL, SQL/GraphQL, identity/passkeys, API gateways, mobile OS, telecom core, firmware/bootloaders, extended industrial protocols, SRE resilience, and fuzzing science.  
**Honest Scope Note:** Every track defines a concrete VM/emulation/open-dataset starting path (no unavailable physical boards/TPM/SDRs assumed locally). All research is strictly defensive.  
**Anchor DOI Lineage:** CERN / Zenodo `10.5281/zenodo.23598779` | Elsevier SSRN `10.2139/ssrn.7753821` | `10.2139/ssrn.7761780` | `10.2139/ssrn.5446575`

---

## Domain D31: Operating-System Kernels, Schedulers, Filesystems & Syscall Safety

### Track 301: Filesystem Image Fuzzing (ext4 / btrfs / ZFS Metadata Bounds)
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer + QEMU` | **Target Zero-APC Venues:** JSA / JISA (USD 0)
* **Thesis / Paper Title:** *Hardening Linux Filesystem Metadata Parsers Against Crafted USB/Disk Image Exploits*
* **Ecosystem Primitives & Methodology:** libFuzzer+ASan+UBSan on superblock/inode/extent decoders + CBMC offset-overflow checks.

### Track 302: Formal Verification of seccomp-bpf Policy Composition
* **Execution Environment (Honest Scope):** `VM + Z3 4.13.3 + Linux 7.0+` | **Target Zero-APC Venues:** JISA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Eliminating Syscall-Escape Gaps via SMT Verification of Layered seccomp-bpf Filters*
* **Ecosystem Primitives & Methodology:** Translate BPF bytecode to Z3 QF_BV; prove unreachable dangerous syscall+arg tuples.

### Track 303: eBPF Verifier Edge-Case & Bounds-Tracking Soundness Audits
* **Execution Environment (Honest Scope):** `VM + Linux 7.0+ + CBMC/Z3` | **Target Zero-APC Venues:** JSA / Formal Aspects (USD 0)
* **Thesis / Paper Title:** *Differential Range-Analysis Auditing of eBPF Verifier Arithmetic Bounds on Modern Kernels*
* **Ecosystem Primitives & Methodology:** Compare abstract interval semantics vs. Z3 QF_BV across generated ALU/jump programs.

### Track 304: cgroups v2 Resource-Isolation & Noisy-Neighbor Escape Guards
* **Execution Environment (Honest Scope):** `VM + Linux 7.0+ + eBPF` | **Target Zero-APC Venues:** JSA / MICPRO (USD 0)
* **Thesis / Paper Title:** *Preventing Memory, I/O, and CPU Starvation Attacks Across Multi-Tenant cgroups v2 Hierarchies*
* **Ecosystem Primitives & Methodology:** Monitor PSI pressure metrics via eBPF + conformal kill/throttle threshold control.

### Track 305: Linux Kernel Character-Driver & ioctl Argument Bounds Hardening
* **Execution Environment (Honest Scope):** `VM + QEMU/KASAN + CBMC` | **Target Zero-APC Venues:** JISA / JSA (USD 0)
* **Thesis / Paper Title:** *Automated Boundary Audits of Legacy Character-Device ioctl Handlers Without Physical Peripherals*
* **Ecosystem Primitives & Methodology:** CBMC symbolic ioctl structs + copy_from_user length proofs + synthetic fault injection.

---

## Domain D32: Web Platform, HTTP/3, Browser Engines & Web-API Security

### Track 306: HTML5 / CSS Layout-Parser Grammar-Aware Fuzzing
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer` | **Target Zero-APC Venues:** JISA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Preventing Infinite Loops and Memory Exhaustion in Embedded Web-View HTML/CSS Tokenizers*
* **Ecosystem Primitives & Methodology:** Dict-guided libFuzzer + bounded recursion depth + differential parser consistency checks.

### Track 307: WebRTC (ICE / DTLS / SRTP) Signaling & Media-Frame Hardening
* **Execution Environment (Honest Scope):** `VM + libFuzzer + OpenSSL 3.5.5` | **Target Zero-APC Venues:** JISA / MICPRO (USD 0)
* **Thesis / Paper Title:** *Zero-Copy Validation of WebRTC SDP Offers, SRTP Replay Windows, and DTLS Handshakes*
* **Ecosystem Primitives & Methodology:** Adapt ccsds-guard replay window + bounded SDP/RTP parser + RAM-only media frames.

### Track 308: WebGPU / WGSL Shader Validation & GPU-Memory Isolation
* **Execution Environment (Honest Scope):** `VM + Software Rasterizer/Lavapipe` | **Target Zero-APC Venues:** JSA / Computers & Graphics (USD 0)
* **Thesis / Paper Title:** *Blocking Out-of-Bounds Reads and Infinite Loops in Untrusted Browser WebGPU Compute Shaders*
* **Ecosystem Primitives & Methodology:** Static AST bounds rewriting + CBMC-style index guards + timeout watchdog policies.

### Track 309: OAuth 2.1 / PKCE / OIDC State-Machine Formal Verification
* **Execution Environment (Honest Scope):** `VM + CBMC 6.6.0 + Z3 4.13.3` | **Target Zero-APC Venues:** JISA / IJIS (USD 0)
* **Thesis / Paper Title:** *Eliminating Token-Substitution, Mix-Up, and CSRF Bugs in OAuth 2.1/OIDC Implementations*
* **Ecosystem Primitives & Methodology:** Model redirect URI, state, nonce, and PKCE verifier flows in Z3; prove replay UNSAT.

### Track 310: Automated CSP / COOP / COEP / CORS Policy-Conflict Verification
* **Execution Environment (Honest Scope):** `VM + Z3 4.13.3 + HTTP Traces` | **Target Zero-APC Venues:** Cybersecurity / JISA (USD 0)
* **Thesis / Paper Title:** *Proving Cross-Origin Isolation Guarantees by Solving Browser Security-Header Compositions in SMT*
* **Ecosystem Primitives & Methodology:** Encode header directives as Z3 predicates; flag bypassable script/frame trust chains.

---

## Domain D33: Decentralized Finance (DeFi), Layer-2 Rollups & Consensus

### Track 311: ZK-SNARK / STARK Constraint-System Under-Constrained Bug Detection
* **Execution Environment (Honest Scope):** `VM + Z3 4.13.3 + R1CS/AIR Fixtures` | **Target Zero-APC Venues:** JISA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Finding Missing Range-Checks and Aliasing Bugs in Zero-Knowledge Circuits via SMT Solving*
* **Ecosystem Primitives & Methodology:** Compile R1CS/AIR constraints to Z3 QF_NIA/QF_BV; search for duplicate witness pairs.

### Track 312: Layer-2 Rollup Sequencer Censorship & Equivocation Detection
* **Execution Environment (Honest Scope):** `VM + Simulated L1/L2 Feeds` | **Target Zero-APC Venues:** JISA / Financial Innovation (USD 0)
* **Thesis / Paper Title:** *Real-Time Detection of L2 Transaction Censorship, Soft-Finality Reorgs, and Forced-Exit Delays*
* **Ecosystem Primitives & Methodology:** Statistical arrival-time anomaly detection + signed inclusion-receipt verification.

### Track 313: ERC-4337 Account-Abstraction Bundler & Paymaster Griefing Guards
* **Execution Environment (Honest Scope):** `VM + Local EVM Sim + libFuzzer` | **Target Zero-APC Venues:** JISA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Zero-Copy Validation and Simulation-Cost Bounds for Account-Abstraction UserOperation Bundlers*
* **Ecosystem Primitives & Methodology:** Bounded ABI/RLP decoding + deterministic gas-envelope gating prior to mempool entry.

### Track 314: DeFi Oracle Price-Feed Manipulation & TWAP Resilience Barriers
* **Execution Environment (Honest Scope):** `VM + Historical Public Price Traces` | **Target Zero-APC Venues:** Financial Innovation / JISA (USD 0)
* **Thesis / Paper Title:** *Physics-Style Volatility Control Barriers for Detecting Flash-Loan Oracle Skew Before Liquidation*
* **Ecosystem Primitives & Methodology:** Adapt prop22 conformal anomaly bounds + median/trimmed-mean cross-exchange invariants.

### Track 315: DAO Governance Vote-Buying, Flash-Loan Voting & Quorum Proofs
* **Execution Environment (Honest Scope):** `VM + CBMC 6.6.0 + Z3 4.13.3` | **Target Zero-APC Venues:** JISA / Financial Innovation (USD 0)
* **Thesis / Paper Title:** *Formally Verifying Snapshot Timing, Timelock, and Quorum-Conservation Rules in On-Chain Governance*
* **Ecosystem Primitives & Methodology:** Prove snapshot-to-execution invariants and flash-loan vote-amplification impossibility.

---

## Domain D34: Crawling, Search Engines, Indexing & Knowledge-Graph Security

### Track 316: Sitemap / RSS / Atom Feed-Parser Hardening & XXE Elimination
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer + CBMC` | **Target Zero-APC Venues:** Cybersecurity / JISA (USD 0)
* **Thesis / Paper Title:** *Zero-Allocation XML/Feed Dissectors Blocking Entity-Expansion Bombs and SSRF Redirects*
* **Ecosystem Primitives & Methodology:** Strict non-expanding streaming parser + libFuzzer dictionaries + depth/size caps.

### Track 317: EPUB / PDF / Office Crawler Extraction Sandboxing (Wasm3)
* **Execution Environment (Honest Scope):** `VM + Wasm3 + eBPF LSM` | **Target Zero-APC Venues:** JSA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Isolating Untrusted Document Text-Extraction Workers in Search Crawlers via Wasm3 Sandboxes*
* **Ecosystem Primitives & Methodology:** Track-1 Wasm3 sandbox + bpf LSM egress/disk blocks + differential crash auditing.

### Track 318: Schema.org / Structured-Data Cloaking & Rich-Result Spoofing
* **Execution Environment (Honest Scope):** `VM + Public Web-Crawl Samples` | **Target Zero-APC Venues:** IJIMAI / JISA (USD 0)
* **Thesis / Paper Title:** *Detecting Adversarial JSON-LD/Microdata Cloaking That Misleads Search Engines and AI Summaries*
* **Ecosystem Primitives & Methodology:** Cross-check rendered-text embeddings vs. JSON-LD claims via calibrated ONNX scoring.

### Track 319: Hybrid BM25 + Dense-Vector Retrieval Ranking-Poisoning Defense
* **Execution Environment (Honest Scope):** `VM + Open BEIR/MS-MARCO Corpora` | **Target Zero-APC Venues:** TMLR / IJIMAI (USD 0)
* **Thesis / Paper Title:** *Preventing Corpus-Poisoning Attacks That Hijack Top-k Search and RAG Context Slots*
* **Ecosystem Primitives & Methodology:** Outlier/perplexity gating + conformal rank-stability checks under adversarial doc edits.

### Track 320: WARC Web-Archive Cryptographic Provenance & Bit-Rot Verification
* **Execution Environment (Honest Scope):** `VM + OpenSSL 3.5.5 + WARC Files` | **Target Zero-APC Venues:** JISA / Digital Investigation (USD 0)
* **Thesis / Paper Title:** *Tamper-Evident Web Archiving Using Hash-Chained WARC Envelopes and Post-Quantum Receipts*
* **Ecosystem Primitives & Methodology:** Stream-verify WARC record lengths (CBMC) + append ML-DSA Merkle inclusion proofs.

---

## Domain D35: Foundation-Model Serving, Quantization & Multimodal Safety

### Track 321: vLLM / llama.cpp GGUF Model-Loader Fuzzing & Bounds Auditing
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer + ASan` | **Target Zero-APC Venues:** JISA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Hardening Local LLM Weight-Format Loaders Against Integer Overflows and Crafted Tensor Headers*
* **Ecosystem Primitives & Methodology:** Apply Paper C v2 fuzzing pipeline to synthetic malformed GGUF/safetensors headers.

### Track 322: KV-Cache Multi-Tenant Leakage & Prefix-Sharing Isolation
* **Execution Environment (Honest Scope):** `VM + Local SLM + Timing Tests` | **Target Zero-APC Venues:** JISA / IJIS (USD 0)
* **Thesis / Paper Title:** *Detecting Prompt-Prefix Reconstruction via Cache-Timing Side Channels in Shared LLM Servers*
* **Ecosystem Primitives & Methodology:** Measure rdtscp latency deltas across shared vs. isolated prefixes; enforce salted buckets.

### Track 323: LoRA / PEFT Adapter Backdoor & Weight-Delta Anomaly Screening
* **Execution Environment (Honest Scope):** `VM + Open Small Models + ONNX` | **Target Zero-APC Venues:** TMLR / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Spectral and Singular-Value Screening of Third-Party LoRA Adapters Before Production Merge*
* **Ecosystem Primitives & Methodology:** Compare weight-delta spectra + calibrated activation-entropy tests on clean probes.

### Track 324: Grammar-Constrained Structured-Output Injection Resilience
* **Execution Environment (Honest Scope):** `VM + Local SLM + JSON Schema` | **Target Zero-APC Venues:** TMLR / JISA (USD 0)
* **Thesis / Paper Title:** *Preventing Semantic Policy Bypasses Inside Constrained JSON/Tool-Call LLM Decoders*
* **Ecosystem Primitives & Methodology:** Pair CFG decoders with deterministic Z3/C++20 post-parse range and privilege barriers.

### Track 325: Vision-LLM Typographic & Hidden-Contrast Attack Screening
* **Execution Environment (Honest Scope):** `VM + Open Image Corpora + ONNX` | **Target Zero-APC Venues:** IJIMAI / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Detecting Imperceptible and Typographic Text Prompts Embedded in Images Fed to Edge VLMs*
* **Ecosystem Primitives & Methodology:** Apply lightweight spatial/frequency filters + RAM-only image scrubbing prior to VLM.

---

## Domain D36: Multi-Agent Protocols, Swarms & Autonomous Enterprise Ops

### Track 326: Agent-to-Agent (A2A) Authenticated Envelope & Replay Proofs
* **Execution Environment (Honest Scope):** `VM + OpenSSL 3.5.5 + CBMC/Z3` | **Target Zero-APC Venues:** JISA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Post-Quantum Signed Message Framing and Anti-Replay Guarantees for Inter-Agent Discovery*
* **Ecosystem Primitives & Methodology:** Combine net-guard bounds + ccsds-guard replay window + ML-DSA agent cards.

### Track 327: Cascading Tool-Loop & Budget-Drain Circuit Breakers
* **Execution Environment (Honest Scope):** `VM + Simulated Multi-Agent Traces` | **Target Zero-APC Venues:** TMLR / JSA (USD 0)
* **Thesis / Paper Title:** *Deterministic Token, Latency, and API-Call Control Barriers Stopping Infinite Agent Loops*
* **Ecosystem Primitives & Methodology:** State-machine CBFs bounding recursion depth, cumulative cost, and write-action rates.

### Track 328: Human-Approval Quorum Gates for High-Risk Agent Actions
* **Execution Environment (Honest Scope):** `VM + Z3 4.13.3 + Policy Engine` | **Target Zero-APC Venues:** JISA / IJCIP (USD 0)
* **Thesis / Paper Title:** *Formally Verifying Dual-Control and Escalation Invariants Before Autonomous Agents Mutate State*
* **Ecosystem Primitives & Methodology:** Model separation-of-duties & quorum timeouts in Z3; prove unapproved writes UNSAT.

### Track 329: Autonomous Code-Interpreter Sandbox Escape Auditing
* **Execution Environment (Honest Scope):** `VM + Wasm3 / nsjail / eBPF LSM` | **Target Zero-APC Venues:** Cybersecurity / JSA (USD 0)
* **Thesis / Paper Title:** *Comparative Containment Study of Wasm3, Seccomp, and bpf LSM for Untrusted Agent Python/Shell*
* **Ecosystem Primitives & Methodology:** Test filesystem, socket, fork-bomb, and /proc escape vectors; measure startup latency.

### Track 330: Formal Verification of Automated SOC SOAR Playbooks
* **Execution Environment (Honest Scope):** `VM + Z3 4.13.3 + Playbook Graphs` | **Target Zero-APC Venues:** IJCIP / JISA (USD 0)
* **Thesis / Paper Title:** *Detecting Conflicting Quarantine Rules, Deadlocks, and Self-DoS Loops in Incident-Response Playbooks*
* **Ecosystem Primitives & Methodology:** Compile YAML playbooks to SMT; prove critical-asset availability and loop freedom.

---

## Domain D37: Formal Methods, SMT, Model Checking & Verified Compilers

### Track 331: Automated CBMC Harness Synthesis From C/C++ Header Signatures
* **Execution Environment (Honest Scope):** `VM + Clang AST + CBMC 6.6.0` | **Target Zero-APC Venues:** Empirical SE / JSA (USD 0)
* **Thesis / Paper Title:** *Reducing Formal-Verification Engineering Effort via Automated Symbolic Harness Generation*
* **Ecosystem Primitives & Methodology:** Generate bounded pointer/length/overflow harnesses automatically; measure bug recall.

### Track 332: Incremental Z3 Proof-Certificate Caching for Fast CI Pipelines
* **Execution Environment (Honest Scope):** `VM + Z3 4.13.3 + CTest` | **Target Zero-APC Venues:** Empirical SE / JSA (USD 0)
* **Thesis / Paper Title:** *Cutting Continuous-Verification SMT Latency via Unsat-Core Caching and Structural Query Hashing*
* **Ecosystem Primitives & Methodology:** Hash normalized SMT-LIB2 ASTs; benchmark cold vs. cached CI test times across 5 guards.

### Track 333: TLA+ / Quint Verification of Distributed Failover State Machines
* **Execution Environment (Honest Scope):** `VM + Apalache / TLC + C++20` | **Target Zero-APC Venues:** JSA / Formal Aspects (USD 0)
* **Thesis / Paper Title:** *Bridging High-Level TLA+ Safety Invariants to Runtime C++20 Air-Gap and Quorum Implementations*
* **Ecosystem Primitives & Methodology:** Specify air-gap/leader-election protocols; verify no split-brain across message loss.

### Track 334: Frama-C / ACSL vs. CBMC 6.6.0 Empirical Benchmark on OT Parsers
* **Execution Environment (Honest Scope):** `VM + Open C11 Validators` | **Target Zero-APC Venues:** Empirical SE / JISA (USD 0)
* **Thesis / Paper Title:** *Comparing Deductive Verification Versus Bounded Model Checking on Real Industrial Wire Parsers*
* **Ecosystem Primitives & Methodology:** Measure annotation overhead, solver time, false alarms, and defect-catch parity.

### Track 335: Compiler-Optimization UB Detection in Security-Critical C++20
* **Execution Environment (Honest Scope):** `VM + GCC 15 + Clang 21 + UBSan` | **Target Zero-APC Venues:** Empirical SE / JSA (USD 0)
* **Thesis / Paper Title:** *Catching Silent Security-Check Deletion Caused by Strict-Aliasing and Signed-Overflow Optimizations*
* **Ecosystem Primitives & Methodology:** Differential -O0 vs. -O3 testing + assembly check-retention audits on safety gates.

---

## Domain D38: Applied Cryptography, Key Management & Randomness Assurance

### Track 336: TRNG / CSPRNG Health & Entropy-Starvation Formal Monitors
* **Execution Environment (Honest Scope):** `VM + NIST SP 800-90B Sim + CBMC` | **Target Zero-APC Venues:** JISA / MICPRO (USD 0)
* **Thesis / Paper Title:** *Zero-Allocation Continuous Entropy-Source Health Testing for Virtualized and Edge Appliances*
* **Ecosystem Primitives & Methodology:** Implement repetition-count/adaptive-proportion tests verified by CBMC bounds.

### Track 337: HPKE (RFC 9180) Context-Schedule & Header-Bounds Hardening
* **Execution Environment (Honest Scope):** `VM + OpenSSL 3.5.5 + CBMC/Z3` | **Target Zero-APC Venues:** JISA / IJIS (USD 0)
* **Thesis / Paper Title:** *Formal Verification of Nonce-Progression and Mode-Separation Invariants in Hybrid Public-Key Encryption*
* **Ecosystem Primitives & Methodology:** Verify base/PSK/auth mode binding + libFuzzer malformed-encap resilience.

### Track 338: AEAD Nonce-Reuse & Key-Lifetime Exhaustion Runtime Guards
* **Execution Environment (Honest Scope):** `VM + C++20 + Z3 4.13.3` | **Target Zero-APC Venues:** JISA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Deterministic Pre-Encryption Counter Guards Eliminating Catastrophic GCM/ChaCha20 Nonce Collisions*
* **Ecosystem Primitives & Methodology:** Formal monotonic 64/96-bit counter proofs + fail-closed rekey enforcement.

### Track 339: X.509 Certificate-Chain Differential Fuzzing Across Crypto Stacks
* **Execution Environment (Honest Scope):** `VM + OpenSSL 3.5.5 + Rustls/x509` | **Target Zero-APC Venues:** Cybersecurity / JISA (USD 0)
* **Thesis / Paper Title:** *Exposing Path-Length, Name-Constraint, and Key-Usage Divergences Across TLS Libraries*
* **Ecosystem Primitives & Methodology:** Differential libFuzzer corpus comparing accept/reject verdicts on crafted ASN.1 chains.

### Track 340: PKCS#11 / SoftHSM API Marshaling & Privilege-Boundary Fuzzing
* **Execution Environment (Honest Scope):** `VM + SoftHSMv2 + libFuzzer` | **Target Zero-APC Venues:** JISA / MICPRO (USD 0)
* **Thesis / Paper Title:** *Hardening Cryptographic-Token API Wrappers Against Buffer Overflows and Handle-Confusion Faults*
* **Ecosystem Primitives & Methodology:** Zero-copy attribute validation + CBMC bounds checks on software-emulated HSM.

---

## Domain D39: Networking Core, Routing, VPNs & Optical Transport

### Track 341: WireGuard / IKEv2 Handshake & Anti-Replay Formal Assurance
* **Execution Environment (Honest Scope):** `VM + CBMC 6.6.0 + Z3 4.13.3` | **Target Zero-APC Venues:** JISA / IJIS (USD 0)
* **Thesis / Paper Title:** *Universal Bit-Vector Verification of Cookie-Rate, Timestamp, and Replay-Window Rules in Modern VPNs*
* **Ecosystem Primitives & Methodology:** Extend ccsds-guard 128-bit window template to RFC-compliant VPN replay windows.

### Track 342: QUIC Congestion-Control & Optimistic-ACK Abuse Detection
* **Execution Environment (Honest Scope):** `VM + veth + Simulated Loss Traces` | **Target Zero-APC Venues:** JISA / Computer Networks (USD 0 Hybrid)
* **Thesis / Paper Title:** *Detecting Throughput-Stealing Optimistic-ACK and Spin-Bit Attacks in QUIC Edge Terminators*
* **Ecosystem Primitives & Methodology:** Stateless eBPF packet-pacing checks + conformal RTT-variance outlier alerts.

### Track 343: SRv6 / MPLS Segment-List Hijack & Loop-Prevention Dissectors
* **Execution Environment (Honest Scope):** `VM + libFuzzer + CBMC` | **Target Zero-APC Venues:** JISA / IJCIP (USD 0)
* **Thesis / Paper Title:** *Bounded Zero-Copy Validation of Segment-Routing Headers Against Amplification Loops*
* **Ecosystem Primitives & Methodology:** Strict segments-left checks + hop-limit invariants proven in Z3 QF_BV.

### Track 344: NetFlow v9 / IPFIX / sFlow Collector Fuzzing & Template-DoS Defense
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer + ASan` | **Target Zero-APC Venues:** Cybersecurity / JISA (USD 0)
* **Thesis / Paper Title:** *Hardening High-Speed Telemetry Collectors Against Template-Exhaustion and Length-Lie Crashes*
* **Ecosystem Primitives & Methodology:** Paper C v2 fuzzing harness + bounded per-exporter template-cache allocation.

### Track 345: NTP / NTS Clock-Skew & KoD-Spoofing Protection Guards
* **Execution Environment (Honest Scope):** `VM + Synthetic NTP/NTS Streams` | **Target Zero-APC Venues:** IJCIP / JISA (USD 0)
* **Thesis / Paper Title:** *Bounding Time-Step Manipulation in Distributed Security Loggers Using NTS Verification and Slew Caps*
* **Ecosystem Primitives & Methodology:** Combine OpenSSL 3.5.5 NTS checks + monotonic step-rate CBFs in Z3.

---

## Domain D40: Cloud-Native, Kubernetes, Service Mesh & DevSecOps

### Track 346: Envoy / Istio xDS Control-Plane Config Fuzzing & Validation
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer + Schema` | **Target Zero-APC Venues:** JSA / JISA (USD 0)
* **Thesis / Paper Title:** *Preventing Mesh-Wide Outages From Malformed xDS Routes via Pre-Apply Zero-Copy Validators*
* **Ecosystem Primitives & Methodology:** Bounded Protobuf checks + semantic shadow-route and loop detection.

### Track 347: Kubernetes RBAC Privilege-Escalation Graph Solving in Z3
* **Execution Environment (Honest Scope):** `VM + Z3 4.13.3 + Synthetic Manifests` | **Target Zero-APC Venues:** Cybersecurity / JISA (USD 0)
* **Thesis / Paper Title:** *Proving Least-Privilege Cluster Isolation by Encoding RBAC Verbs, Roles, and Bindings as SMT*
* **Ecosystem Primitives & Methodology:** Detect transitive impersonate/bind/create-pod paths automatically in <1 s.

### Track 348: Containerd / OCI Runtime Syscall & Mount-Propagation Auditing
* **Execution Environment (Honest Scope):** `VM + eBPF/Tetragon + Linux 7.0+` | **Target Zero-APC Venues:** Cybersecurity / JSA (USD 0)
* **Thesis / Paper Title:** *Detecting Host-Mount, procfs, and Capability-Drop Failures During Container Startup*
* **Ecosystem Primitives & Methodology:** Real-time bpf LSM enforcement + minimal reproducible escape-test suite.

### Track 349: Infrastructure-as-Code (Terraform / OpenTofu) Security-Invariant Proofs
* **Execution Environment (Honest Scope):** `VM + Z3 4.13.3 + HCL/JSON Plans` | **Target Zero-APC Venues:** Empirical SE / JISA (USD 0)
* **Thesis / Paper Title:** *Catching Accidental Public Buckets, Open Security Groups, and Egress Leaks Before Deployment*
* **Ecosystem Primitives & Methodology:** Translate planned JSON graphs to Z3 reachability invariants; gate CI fail-closed.

### Track 350: Serverless Wallet-Drain / Denial-of-Wallet Rate Barriers
* **Execution Environment (Honest Scope):** `VM + Simulated API/Lambda Traces` | **Target Zero-APC Venues:** JSA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Adaptive Conformal Anomaly Gating Against Low-and-Slow Cloud-Billing Exhaustion Attacks*
* **Ecosystem Primitives & Methodology:** Track invocation cost-rate entropy + conformal burst-dampening without blocking users.

---

## Domain D41: Data Engineering, Streaming ETL, Lakehouses & Storage

### Track 351: Parquet / Apache Arrow / ORC Zero-Copy Header Fuzzing
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer + CBMC` | **Target Zero-APC Venues:** JSA / JISA (USD 0)
* **Thesis / Paper Title:** *Hardening High-Throughput Analytics File Decoders Against Decompression Bombs and Offset Lies*
* **Ecosystem Primitives & Methodology:** Dict-guided fuzzing + bounded Thrift/FlatBuffers footer checks before allocation.

### Track 352: Iceberg / Delta Lake Metadata-Commit Tamper-Evident Vaults
* **Execution Environment (Honest Scope):** `VM + OpenSSL 3.5.5 + Local Lake` | **Target Zero-APC Venues:** JISA / Data & Knowledge Eng. (USD 0)
* **Thesis / Paper Title:** *Detecting Silent Snapshot Rollbacks and Manifest Poisoning in Open Data Lakehouses*
* **Ecosystem Primitives & Methodology:** Append-only hash-chained ML-DSA table-version receipts + drift assertions.

### Track 353: Change-Data-Capture (CDC / Debezium) Schema-Drift & Poisoning Gates
* **Execution Environment (Honest Scope):** `VM + Synthetic CDC Streams` | **Target Zero-APC Venues:** JSA / JISA (USD 0)
* **Thesis / Paper Title:** *Protecting Downstream ML Pipelines From Malicious Row Injections and Silent Type Coercion*
* **Ecosystem Primitives & Methodology:** Deterministic row-schema validator + conformal distributional shift alerting.

### Track 354: Time-Series DB (ClickHouse / Timescale) Ingest-Flood Protection
* **Execution Environment (Honest Scope):** `VM + Docker + Benchmark Streams` | **Target Zero-APC Venues:** JSA / MICPRO (USD 0)
* **Thesis / Paper Title:** *Sub-Microsecond Pre-Ingest Bounds and Cardinality-Explosion Guards for High-Volume Telemetry Stores*
* **Ecosystem Primitives & Methodology:** Hash-bounded label cardinality filter + eBPF ingress pacing under flood stress.

### Track 355: Immutable-Backup Verification & Silent Ransomware Corruption Traps
* **Execution Environment (Honest Scope):** `VM + Synthetic File/Block Streams` | **Target Zero-APC Venues:** Cybersecurity / JISA (USD 0)
* **Thesis / Paper Title:** *Detecting Slow-Burn Bit-Flip and Encryption-Header Ransomware Inside Backup Retention Windows*
* **Ecosystem Primitives & Methodology:** Sliding Shannon-entropy delta + Merkle integrity audits before snapshot rotation.

---

## Domain D42: Database Security, Query Engines & Privacy-Preserving Analytics

### Track 356: AST-Verified Zero-Regex SQL-Injection Barriers
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer + C++20` | **Target Zero-APC Venues:** Cybersecurity / JISA (USD 0)
* **Thesis / Paper Title:** *Eliminating Regex-Bypass SQL Injection Using Deterministic Lexical-State and AST Shape Guards*
* **Ecosystem Primitives & Methodology:** Compare zero-copy token-stream parser vs. WAF regex rules on mutated bypass corpora.

### Track 357: GraphQL Depth, Alias & Cost-Amplification Pre-Execution Gates
* **Execution Environment (Honest Scope):** `VM + C++20 + libFuzzer` | **Target Zero-APC Venues:** JSA / JISA (USD 0)
* **Thesis / Paper Title:** *Preventing Exponential Resolver DoS in Public GraphQL APIs via Bounded Single-Pass AST Pricing*
* **Ecosystem Primitives & Methodology:** CBMC-checked recursion bounds + strict O(n) query-cost rejection prior to execution.

### Track 358: Searchable-Encryption Access-Pattern Leakage Auditing
* **Execution Environment (Honest Scope):** `VM + Simulated Query Traces` | **Target Zero-APC Venues:** JISA / IJIS (USD 0)
* **Thesis / Paper Title:** *Quantifying Keyword-Recovery Risk From Encrypted-Index Access Frequencies Under Realistic Workloads*
* **Ecosystem Primitives & Methodology:** Information-theoretic mutual-information audit + padding utility-overhead curves.

### Track 359: k-Anonymity & l-Diversity Conformal Verification Under Updates
* **Execution Environment (Honest Scope):** `VM + Public Tabular Datasets` | **Target Zero-APC Venues:** JISA / IJIMAI (USD 0)
* **Thesis / Paper Title:** *Maintaining Privacy-Guarantee Invariants Continuously Across Streaming Database Inserts and Deletions*
* **Ecosystem Primitives & Methodology:** Incremental quasi-identifier bucket checks + conformal re-identification bounds.

### Track 360: Analytical-Query (OLAP) Timing & Cache-Size Side-Channel Guards
* **Execution Environment (Honest Scope):** `VM + Local DuckDB/SQLite + rdtscp` | **Target Zero-APC Venues:** JISA / IJIS (USD 0)
* **Thesis / Paper Title:** *Detecting Existence-Inference Timing Attacks on Aggregate Analytics Dashboards*
* **Ecosystem Primitives & Methodology:** Bucketed query-latency shaping + differential noise auditing.

---

## Domain D43: Identity, Authentication, Passkeys & Account-Takeover Defense

### Track 361: FIDO2 / WebAuthn CBOR Attestation Formal Verification
* **Execution Environment (Honest Scope):** `VM + CBMC 6.6.0 + Z3 + libFuzzer` | **Target Zero-APC Venues:** JISA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Hardening Passkey Registration and Assertion Verifiers Against Replay and Counter-Rollback Faults*
* **Ecosystem Primitives & Methodology:** Bounded CBOR parser + Z3 sign-count monotonicity & origin-binding proofs.

### Track 362: SAML 2.0 XML Signature-Wrapping Differential Fuzzing
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer + XML` | **Target Zero-APC Venues:** Cybersecurity / JISA (USD 0)
* **Thesis / Paper Title:** *Eliminating Enterprise SSO Impersonation by Comparing DOM vs. Canonical-XML Verification Views*
* **Ecosystem Primitives & Methodology:** Strict single-root schema enforcement + differential fuzzing against legacy parsers.

### Track 363: SIM-Swap & Account-Takeover Conformal Risk Scoring
* **Execution Environment (Honest Scope):** `VM + Synthetic/Public Session Data` | **Target Zero-APC Venues:** JISA / IJIMAI (USD 0)
* **Thesis / Paper Title:** *Cutting Legitimate-User Lockouts While Catching Credential-Stuffing via Split-Conformal Risk Bands*
* **Ecosystem Primitives & Methodology:** Calibrated ONNX session-anomaly scorer with human-step-up abstention zone.

### Track 364: Privacy-Preserving Anti-Bot Behavioral Dynamics (Zero Raw Keystrokes)
* **Execution Environment (Honest Scope):** `VM + Open Keystroke Timing Sets` | **Target Zero-APC Venues:** Cybersecurity / IJIMAI (USD 0)
* **Thesis / Paper Title:** *Detecting Automated Form Fillers From Quantized Inter-Key Statistics With Volatile RAM Processing*
* **Ecosystem Primitives & Methodology:** Zero-disk timing-bucket summaries + entropy checks; never store raw character sequences.

### Track 365: Federated SCIM 2.0 Provisioning-Loop & Privilege-Drift Proofs
* **Execution Environment (Honest Scope):** `VM + Z3 4.13.3 + JSON Fixtures` | **Target Zero-APC Venues:** JISA / JSA (USD 0)
* **Thesis / Paper Title:** *Detecting Orphaned Accounts and Circular Group-Sync Escalations Across SaaS Identity Connectors*
* **Ecosystem Primitives & Methodology:** Model directory sync graphs in Z3; flag stale deprovisioning and privilege cycles.

---

## Domain D44: API Security, Microservices & Third-Party Integration Gateways

### Track 366: OpenAPI / AsyncAPI Compiled Zero-Copy C++20 Validators
* **Execution Environment (Honest Scope):** `VM + Python Codegen + GCC 15` | **Target Zero-APC Venues:** JSA / MICPRO (USD 0)
* **Thesis / Paper Title:** *Generating Sub-10 ns Strict Schema-Compliance Guards Directly From OpenAPI 3.1 Specifications*
* **Ecosystem Primitives & Methodology:** Compile JSON-Schema constraints into zero-heap C++20 checks + CBMC sanity tests.

### Track 367: Webhook Replay, SSRF & Signature-Canonicalization Hardening
* **Execution Environment (Honest Scope):** `VM + libFuzzer + OpenSSL 3.5.5` | **Target Zero-APC Venues:** Cybersecurity / JISA (USD 0)
* **Thesis / Paper Title:** *Securing Outbound/Inbound Webhook Integrations Against Timing-Leak HMAC Checks and SSRF Pivots*
* **Ecosystem Primitives & Methodology:** Constant-time HMAC/ML-DSA verification + RFC1918/metadata egress blocklists.

### Track 368: gRPC-to-REST Transcoding Confusion & Header-Smuggling Defense
* **Execution Environment (Honest Scope):** `VM + Synthetic HTTP/2 + Protobuf` | **Target Zero-APC Venues:** JSA / JISA (USD 0)
* **Thesis / Paper Title:** *Detecting Semantic Mismatches Between Reverse-Proxy JSON Frontends and Internal gRPC Backends*
* **Ecosystem Primitives & Methodology:** Differential parser harness checking field duplication, truncation, and auth headers.

### Track 369: HTTP/2 Rapid-Reset & Continuation-Flood eBPF Barriers
* **Execution Environment (Honest Scope):** `VM + Linux 7.0+ + Synthetic Traffic` | **Target Zero-APC Venues:** JISA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Sub-Microsecond Stream-State Accounting Against Asymmetric HTTP/2 Control-Frame Exhaustion*
* **Ecosystem Primitives & Methodology:** Stateless/bounded per-connection stream budgets verified via CBMC.

### Track 370: Passive Shadow-API & Undocumented-Endpoint Discovery via eBPF
* **Execution Environment (Honest Scope):** `VM + Linux 7.0+ eBPF uprobes` | **Target Zero-APC Venues:** Cybersecurity / JSA (USD 0)
* **Thesis / Paper Title:** *Real-Time Inventory of Drift Between Deployed Microservice Endpoints and Approved API Specs*
* **Ecosystem Primitives & Methodology:** Zero-instrumentation TLS/HTTP metadata tracing + automated schema-gap alerts.

---

## Domain D45: Mobile OS, App Sandboxing & Cross-Platform Edge Devices

### Track 371: Android Binder / AIDL Parcel-Parser Fuzzing & Bounds Checks
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer (Host Shim)` | **Target Zero-APC Venues:** JISA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Hardening IPC Serialization Boundaries Against Integer-Wrap and Type-Confusion Exploits*
* **Ecosystem Primitives & Methodology:** Build standalone parcel decoder shims; run Paper C v2 dict-guided fuzzing.

### Track 372: Mobile Deep-Link & Intent-Hijack Formal Policy Verification
* **Execution Environment (Honest Scope):** `VM + Z3 4.13.3 + Manifest XML` | **Target Zero-APC Venues:** JISA / Empirical SE (USD 0)
* **Thesis / Paper Title:** *Static SMT Auditing of Exported Activities, URI Schemes, and Implicit-Intent Escalations*
* **Ecosystem Primitives & Methodology:** Parse app manifests into Z3 graphs; prove sensitive endpoints non-callable externally.

### Track 373: Mobile SDK Silent Telemetry-Exfiltration Firewall Audits
* **Execution Environment (Honest Scope):** `VM + OpenWrt/eBPF Testbed` | **Target Zero-APC Venues:** Cybersecurity / IJIMAI (USD 0)
* **Thesis / Paper Title:** *Characterizing and Blocking Third-Party Tracker Beacons Inside Local-First Mobile Gateways*
* **Ecosystem Primitives & Methodology:** Passive DNS/SNI/size-entropy classification + privacy-first egress policy rules.

### Track 374: Cross-Platform Bridge (JS <-> Native C++) FFI Bounds Auditing
* **Execution Environment (Honest Scope):** `VM + libFuzzer + ASan/UBSan` | **Target Zero-APC Venues:** JSA / Empirical SE (USD 0)
* **Thesis / Paper Title:** *Eliminating Memory-Corruption Vulnerabilities at Hybrid Mobile-App Serialization Bridges*
* **Ecosystem Primitives & Methodology:** Fuzz UTF-8/JSON/base64 conversion shims under ASan/UBSan + CBMC length proofs.

### Track 375: Offline-First Encrypted SQLite / Keystore Downgrade Verification
* **Execution Environment (Honest Scope):** `VM + SQLite + OpenSSL 3.5.5` | **Target Zero-APC Venues:** JISA / Digital Investigation (USD 0)
* **Thesis / Paper Title:** *Verifying Page-Auth, Salt-Uniqueness, and Crash-Recovery Integrity in Local Mobile Vaults*
* **Ecosystem Primitives & Methodology:** Test truncated writes, replay copies, and schema migrations with automated checks.

---

## Domain D46: Telecom Core, VoIP, Messaging & Network Functions

### Track 376: SIP / SDP / RTP Toll-Fraud & Zero-Copy Parser-RCE Defense
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer + CBMC` | **Target Zero-APC Venues:** JISA / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Hardening VoIP Session-Border Controllers Against Malformed Headers and Call-Flood Amplification*
* **Ecosystem Primitives & Methodology:** Zero-alloc SIP header parser + dict-guided fuzzing + rate-limiting CBFs.

### Track 377: SS7 / Diameter Telecom-Signaling Firewall Verification
* **Execution Environment (Honest Scope):** `VM + Synthetic MAP/Diameter Frames` | **Target Zero-APC Venues:** IJCIP / JISA (USD 0)
* **Thesis / Paper Title:** *Formalizing Location-Tracking and SMS-Intercept Blocking Rules Across Legacy Telecom Gateways*
* **Ecosystem Primitives & Methodology:** Model cross-network filtering tables in Z3; prove unauthenticated subscriber queries UNSAT.

### Track 378: RCS / SMS Sender-ID Spoofing & Smishing URL Edge Triage
* **Execution Environment (Honest Scope):** `VM + Public Smishing Text Sets` | **Target Zero-APC Venues:** IJIMAI / Cybersecurity (USD 0)
* **Thesis / Paper Title:** *Privacy-Preserving On-Device Detection of Spoofed Telecom Alerts Using Compact Byte Models*
* **Ecosystem Primitives & Methodology:** Quantized ONNX text/URL triage + conformal abstention; zero cloud forwarding.

### Track 379: 5G PFCP (N4) Session-Hijack & UPF Deletion-Attack Proofs
* **Execution Environment (Honest Scope):** `VM + CBMC 6.6.0 + Z3 4.13.3` | **Target Zero-APC Venues:** IJCIP / JISA (USD 0)
* **Thesis / Paper Title:** *Extending net-guard GTP-U Protections to the 5G PFCP Control Plane via Formal SEID Isolation*
* **Ecosystem Primitives & Methodology:** Bounded PFCP TLV parser + Z3 QF_BV proof preventing cross-tenant rule deletion.

### Track 380: SD-WAN Overlay-Tunnel Failover & Control-Message Integrity
* **Execution Environment (Honest Scope):** `VM + Docker Multi-Hop Overlay` | **Target Zero-APC Venues:** JISA / Computer Networks (USD 0 Hybrid)
* **Thesis / Paper Title:** *Detecting Spoofed Path-Quality Probes That Force Sensitive Traffic Onto Compromised WAN Links*
* **Ecosystem Primitives & Methodology:** Signed probe frames + physics-bounded RTT/jitter plausibility checks.

---

## Domain D47: Firmware, Bootloaders & Peripheral-Bus Emulation

### Track 381: UEFI / ACPI / SMBIOS Table-Parser Fuzzing Under QEMU
* **Execution Environment (Honest Scope):** `VM + QEMU + libFuzzer` | **Target Zero-APC Venues:** JSA / MICPRO (USD 0)
* **Thesis / Paper Title:** *Exposing Pre-Boot Buffer Overflows in Open-Source Firmware Table Decoders Without Hardware*
* **Ecosystem Primitives & Methodology:** Extract EDK2-style table parsers to host shims; run ASan/UBSan + CBMC bounds.

### Track 382: USB / HID Descriptor Length-Lie & BadUSB Fuzzing Guards
* **Execution Environment (Honest Scope):** `VM + Synthetic Descriptors + CBMC` | **Target Zero-APC Venues:** JISA / MICPRO (USD 0)
* **Thesis / Paper Title:** *Zero-Copy USB Configuration-Descriptor Validation Blocking Host-Driver Memory Corruption*
* **Ecosystem Primitives & Methodology:** Strict descriptor-chain walker verified with CBMC --unwind assertions (like GTP-U!).

### Track 383: PCIe / DMA IOMMU-Mapping Policy Verification in Z3
* **Execution Environment (Honest Scope):** `VM + Synthetic ACPI DMAR Tables` | **Target Zero-APC Venues:** JSA / JISA (USD 0)
* **Thesis / Paper Title:** *Proving Zero Unauthorized Physical-Memory DMA Reachability From Untrusted Peripheral Devices*
* **Ecosystem Primitives & Methodology:** Encode DMAR/RMRR address intervals in Z3 QF_BV; prove disjointness from kernel pages.

### Track 384: I2C / SPI / UART Framing-Anomaly & Injection Test Harnesses
* **Execution Environment (Honest Scope):** `VM + Synthetic Bitstream Captures` | **Target Zero-APC Venues:** MICPRO / JSA (USD 0)
* **Thesis / Paper Title:** *Low-Overhead Framing Validators and Checksum-Tamper Detection for Board-Level Serial Buses*
* **Ecosystem Primitives & Methodology:** Lightweight C11/no-heap state machines verified with CBMC + emulated noise injection.

### Track 385: TPM 2.0 Command-Marshal Fuzzing Using Software TPM (swtpm)
* **Execution Environment (Honest Scope):** `VM + swtpm + Clang 21 libFuzzer` | **Target Zero-APC Venues:** JISA / JSA (USD 0)
* **Thesis / Paper Title:** *Hardening User-Space TPM 2.0 Attestation Clients Against Malformed PCR/Quote Responses*
* **Ecosystem Primitives & Methodology:** Fuzz TSS2 marshal/unmarshal shims against swtpm; no physical TPM chip required.

---

## Domain D48: Extended Industrial Protocols (Beyond Modbus / S7 / IEC-104)

### Track 386: PROFINET / PROFISafe CRC, Sequence & Watchdog Formal Proofs
* **Execution Environment (Honest Scope):** `VM + CBMC 6.6.0 + Z3 4.13.3` | **Target Zero-APC Venues:** IJCIP / Control Eng. Practice (USD 0)
* **Thesis / Paper Title:** *Formal Verification of Black-Channel Safety-Layer Sequence Numbers and Timeout Fail-Safe Transitions*
* **Ecosystem Primitives & Methodology:** Model PROFISafe monitoring numbers & CRC guards in CBMC + Z3 QF_BV.

### Track 387: EtherNet/IP CIP Implicit/Explicit Packet Fuzzing & Write Guards
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer + C++20` | **Target Zero-APC Venues:** IJCIP / MICPRO (USD 0)
* **Thesis / Paper Title:** *Sub-10 ns Encapsulation Validation and Tag-Write Allowlisting for Industrial EtherNet/IP Fabrics*
* **Ecosystem Primitives & Methodology:** Build bounded CIP parser inside ics-guard style + Paper C v2 fuzzing ablation.

### Track 388: OPC-UA Binary Chunking, Session-Token & DoS Resilience
* **Execution Environment (Honest Scope):** `VM + Synthetic OPC-UA Captures` | **Target Zero-APC Venues:** IJCIP / JISA (USD 0)
* **Thesis / Paper Title:** *Eliminating Reassembly-Memory Exhaustion and Auth-Bypass Risks in OPC-UA Industrial Gateways*
* **Ecosystem Primitives & Methodology:** Bounded chunk-size/sequence state machine + libFuzzer+ASan+UBSan.

### Track 389: CC-Link IE & Ethernet POWERLINK Cycle-Jitter Safety Barriers
* **Execution Environment (Honest Scope):** `VM + Synthetic Isochronous Traces` | **Target Zero-APC Venues:** IJCIP / MICPRO (USD 0)
* **Thesis / Paper Title:** *Deterministic PTP/Cycle-Time Policing for Real-Time Factory Automation Ethernet Rings*
* **Ecosystem Primitives & Methodology:** Extend motion-guard surgical_tsn.cpp monotonicity/jitter proofs to factory rings.

### Track 390: HART-IP & Foundation Fieldbus Process-Instrument Integrity
* **Execution Environment (Honest Scope):** `VM + Synthetic Fieldbus Frames` | **Target Zero-APC Venues:** IJCIP / AEI (USD 0)
* **Thesis / Paper Title:** *Hardening Hybrid Analog-Digital Process-Control Gateways Against Calibration-Parameter Overrides*
* **Ecosystem Primitives & Methodology:** Semantic write limits + SHA-256 calibration-baseline provenance.

---

## Domain D49: Software Reliability, Chaos Engineering & SRE Resilience

### Track 391: eBPF Fault-Injection Retry-Storm & Thundering-Herd Breakers
* **Execution Environment (Honest Scope):** `VM + Linux 7.0+ + Docker Mesh` | **Target Zero-APC Venues:** JSA / Empirical SE (USD 0)
* **Thesis / Paper Title:** *Stopping Cascading Microservice Outages via Kernel-Level Adaptive Backoff Control Barriers*
* **Ecosystem Primitives & Methodology:** Inject synthetic packet drops/delays; enforce retry-budget CBFs in eBPF.

### Track 392: Circuit-Breaker & Bulkhead State-Machine Formal Verification
* **Execution Environment (Honest Scope):** `VM + CBMC 6.6.0 + Z3 4.13.3` | **Target Zero-APC Venues:** JSA / Formal Aspects (USD 0)
* **Thesis / Paper Title:** *Proving Zero Stuck-Open Deadlocks and Bounded Recovery Times in Distributed Resilience Libraries*
* **Ecosystem Primitives & Methodology:** Encode closed/open/half-open transitions + timers in Z3; verify liveness properties.

### Track 393: SLO & Error-Budget Burn-Rate Conformal Forecasting
* **Execution Environment (Honest Scope):** `VM + Open Service Latency Traces` | **Target Zero-APC Venues:** Empirical SE / IJIMAI (USD 0)
* **Thesis / Paper Title:** *Cutting False PagerDuty Alerts via Distribution-Free Conformal Tail-Latency Thresholds*
* **Ecosystem Primitives & Methodology:** Apply prop22/Paper B v2 conformal calibration to p99 latency burn-rate detection.

### Track 394: Memory-Leak & OOM-Killer Early-Warning Edge Predictors
* **Execution Environment (Honest Scope):** `VM + Cgroups v2 / Proc Traces` | **Target Zero-APC Venues:** JSA / AEI (USD 0)
* **Thesis / Paper Title:** *Predicting Container/Gateway Memory Exhaustion Minutes Ahead via Lightweight Monotonic Trend VAEs*
* **Ecosystem Primitives & Methodology:** Disentangle benign traffic-load growth from genuine heap leaks using linear/TCN models.

### Track 395: Multi-Region Failover Split-Brain Prevention Proofs
* **Execution Environment (Honest Scope):** `VM + Z3 4.13.3 + Network Sim` | **Target Zero-APC Venues:** JSA / IJCIP (USD 0)
* **Thesis / Paper Title:** *Formalizing Fencing-Token and Lease-Expiry Invariants Across Active-Passive Data-Center Failovers*
* **Ecosystem Primitives & Methodology:** Prove mutual exclusion of write leaders under arbitrary asymmetric partitions.

---

## Domain D50: Fuzzing Science, Automated Security Testing & 400-Track Milestone

### Track 396: Undirected vs. Dictionary vs. LLM-Seeded Fuzzing Benchmarks
* **Execution Environment (Honest Scope):** `VM + Clang 21 libFuzzer (5+ Parsers)` | **Target Zero-APC Venues:** Empirical SE / JISA (USD 0)
* **Thesis / Paper Title:** *Controlled Same-Machine Ablation of Seed-Corpus Strategies Across Binary Industrial and Web Parsers*
* **Ecosystem Primitives & Methodology:** Extend Paper C v2 Stage-1 vs. Stage-6 methodology to LLM-generated initial seeds.

### Track 397: Coverage-Guided CBMC Unwind-Bound & Slice Optimization
* **Execution Environment (Honest Scope):** `VM + CBMC 6.6.0 + libFuzzer` | **Target Zero-APC Venues:** Empirical SE / Formal Aspects (USD 0)
* **Thesis / Paper Title:** *Accelerating Bounded Model Checking by Guiding Function Slicing With Dynamic Edge-Coverage Profiles*
* **Ecosystem Primitives & Methodology:** Use libFuzzer hot-paths to prioritize formal verification harnesses quantitatively.

### Track 398: Automated STRIDE / Dataflow-Diagram Security-Invariant Checking
* **Execution Environment (Honest Scope):** `VM + Z3 4.13.3 + Graph Specs` | **Target Zero-APC Venues:** Cybersecurity / Empirical SE (USD 0)
* **Thesis / Paper Title:** *Machine-Checking Threat-Model Completeness by Compiling Architecture Diagrams Into SMT Queries*
* **Ecosystem Primitives & Methodology:** Verify every trust-boundary crossing carries an explicit auth/bounds/crypto control.

### Track 399: MITRE ATT&CK / ICS Mapping Consistency & Coverage Auditing
* **Execution Environment (Honest Scope):** `VM + JSON Rule Ledgers + Python` | **Target Zero-APC Venues:** Cybersecurity / JISA (USD 0)
* **Thesis / Paper Title:** *Detecting Dead Rules, Blind Spots, and Over-Claimed Detections Across Multi-Tier Security Matrices*
* **Ecosystem Primitives & Methodology:** Cross-map CTest regression suites directly to ATT&CK techniques; measure real coverage.

### Track 400: 400-Track Interim Synthesis: Unified Open-Assurance Engineering
* **Execution Environment (Honest Scope):** `VM + Full Ecosystem Archive` | **Target Zero-APC Venues:** Survey / Roadmap Monograph (USD 0)
* **Thesis / Paper Title:** *Four Hundred Paths to Verifiable Systems: Cross-Domain Patterns Uniting Parsers, Formal Proofs, Conformal AI, and Cloud/Edge Resilience*
* **Ecosystem Primitives & Methodology:** Mid-point synthesis linking Volumes 09 (01-100), 11 (101-150), 12 (151-200), 13 (201-250), 14 (251-300), and 15 (301-400).

---
