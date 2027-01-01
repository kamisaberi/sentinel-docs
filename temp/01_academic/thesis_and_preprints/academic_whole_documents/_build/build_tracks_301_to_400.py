#!/usr/bin/env python3
"""
Generates Wave-6 Master Expansion Catalog (Tracks 301-400, 100 zero-overlap tracks):
  15_tracks_301_to_400_systems_ai_web_crypto_infra.{md,pdf}
Reuses compile_pdf() from build_100_and_20_pdfs.py. Zero external dependencies.
Pre-Incorporation compliant (Mehr Astan University; zero B.V. entity).
"""
from pathlib import Path
import sys

AWD = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/academic_whole_documents")
BUILD = AWD / "_build"
sys.path.insert(0, str(BUILD))

from build_100_and_20_pdfs import compile_pdf

DOMAINS = [
    ("Domain D31: Operating-System Kernels, Schedulers, Filesystems & Syscall Safety", [
        ("301", "Filesystem Image Fuzzing (ext4 / btrfs / ZFS Metadata Bounds)", "VM + Clang 21 libFuzzer + QEMU", "Hardening Linux Filesystem Metadata Parsers Against Crafted USB/Disk Image Exploits", "libFuzzer+ASan+UBSan on superblock/inode/extent decoders + CBMC offset-overflow checks.", "JSA / JISA (USD 0)"),
        ("302", "Formal Verification of seccomp-bpf Policy Composition", "VM + Z3 4.13.3 + Linux 7.0+", "Eliminating Syscall-Escape Gaps via SMT Verification of Layered seccomp-bpf Filters", "Translate BPF bytecode to Z3 QF_BV; prove unreachable dangerous syscall+arg tuples.", "JISA / Cybersecurity (USD 0)"),
        ("303", "eBPF Verifier Edge-Case & Bounds-Tracking Soundness Audits", "VM + Linux 7.0+ + CBMC/Z3", "Differential Range-Analysis Auditing of eBPF Verifier Arithmetic Bounds on Modern Kernels", "Compare abstract interval semantics vs. Z3 QF_BV across generated ALU/jump programs.", "JSA / Formal Aspects (USD 0)"),
        ("304", "cgroups v2 Resource-Isolation & Noisy-Neighbor Escape Guards", "VM + Linux 7.0+ + eBPF", "Preventing Memory, I/O, and CPU Starvation Attacks Across Multi-Tenant cgroups v2 Hierarchies", "Monitor PSI pressure metrics via eBPF + conformal kill/throttle threshold control.", "JSA / MICPRO (USD 0)"),
        ("305", "Linux Kernel Character-Driver & ioctl Argument Bounds Hardening", "VM + QEMU/KASAN + CBMC", "Automated Boundary Audits of Legacy Character-Device ioctl Handlers Without Physical Peripherals", "CBMC symbolic ioctl structs + copy_from_user length proofs + synthetic fault injection.", "JISA / JSA (USD 0)"),
    ]),
    ("Domain D32: Web Platform, HTTP/3, Browser Engines & Web-API Security", [
        ("306", "HTML5 / CSS Layout-Parser Grammar-Aware Fuzzing", "VM + Clang 21 libFuzzer", "Preventing Infinite Loops and Memory Exhaustion in Embedded Web-View HTML/CSS Tokenizers", "Dict-guided libFuzzer + bounded recursion depth + differential parser consistency checks.", "JISA / Cybersecurity (USD 0)"),
        ("307", "WebRTC (ICE / DTLS / SRTP) Signaling & Media-Frame Hardening", "VM + libFuzzer + OpenSSL 3.5.5", "Zero-Copy Validation of WebRTC SDP Offers, SRTP Replay Windows, and DTLS Handshakes", "Adapt ccsds-guard replay window + bounded SDP/RTP parser + RAM-only media frames.", "JISA / MICPRO (USD 0)"),
        ("308", "WebGPU / WGSL Shader Validation & GPU-Memory Isolation", "VM + Software Rasterizer/Lavapipe", "Blocking Out-of-Bounds Reads and Infinite Loops in Untrusted Browser WebGPU Compute Shaders", "Static AST bounds rewriting + CBMC-style index guards + timeout watchdog policies.", "JSA / Computers & Graphics (USD 0)"),
        ("309", "OAuth 2.1 / PKCE / OIDC State-Machine Formal Verification", "VM + CBMC 6.6.0 + Z3 4.13.3", "Eliminating Token-Substitution, Mix-Up, and CSRF Bugs in OAuth 2.1/OIDC Implementations", "Model redirect URI, state, nonce, and PKCE verifier flows in Z3; prove replay UNSAT.", "JISA / IJIS (USD 0)"),
        ("310", "Automated CSP / COOP / COEP / CORS Policy-Conflict Verification", "VM + Z3 4.13.3 + HTTP Traces", "Proving Cross-Origin Isolation Guarantees by Solving Browser Security-Header Compositions in SMT", "Encode header directives as Z3 predicates; flag bypassable script/frame trust chains.", "Cybersecurity / JISA (USD 0)"),
    ]),
    ("Domain D33: Decentralized Finance (DeFi), Layer-2 Rollups & Consensus", [
        ("311", "ZK-SNARK / STARK Constraint-System Under-Constrained Bug Detection", "VM + Z3 4.13.3 + R1CS/AIR Fixtures", "Finding Missing Range-Checks and Aliasing Bugs in Zero-Knowledge Circuits via SMT Solving", "Compile R1CS/AIR constraints to Z3 QF_NIA/QF_BV; search for duplicate witness pairs.", "JISA / Cybersecurity (USD 0)"),
        ("312", "Layer-2 Rollup Sequencer Censorship & Equivocation Detection", "VM + Simulated L1/L2 Feeds", "Real-Time Detection of L2 Transaction Censorship, Soft-Finality Reorgs, and Forced-Exit Delays", "Statistical arrival-time anomaly detection + signed inclusion-receipt verification.", "JISA / Financial Innovation (USD 0)"),
        ("313", "ERC-4337 Account-Abstraction Bundler & Paymaster Griefing Guards", "VM + Local EVM Sim + libFuzzer", "Zero-Copy Validation and Simulation-Cost Bounds for Account-Abstraction UserOperation Bundlers", "Bounded ABI/RLP decoding + deterministic gas-envelope gating prior to mempool entry.", "JISA / Cybersecurity (USD 0)"),
        ("314", "DeFi Oracle Price-Feed Manipulation & TWAP Resilience Barriers", "VM + Historical Public Price Traces", "Physics-Style Volatility Control Barriers for Detecting Flash-Loan Oracle Skew Before Liquidation", "Adapt prop22 conformal anomaly bounds + median/trimmed-mean cross-exchange invariants.", "Financial Innovation / JISA (USD 0)"),
        ("315", "DAO Governance Vote-Buying, Flash-Loan Voting & Quorum Proofs", "VM + CBMC 6.6.0 + Z3 4.13.3", "Formally Verifying Snapshot Timing, Timelock, and Quorum-Conservation Rules in On-Chain Governance", "Prove snapshot-to-execution invariants and flash-loan vote-amplification impossibility.", "JISA / Financial Innovation (USD 0)"),
    ]),
    ("Domain D34: Crawling, Search Engines, Indexing & Knowledge-Graph Security", [
        ("316", "Sitemap / RSS / Atom Feed-Parser Hardening & XXE Elimination", "VM + Clang 21 libFuzzer + CBMC", "Zero-Allocation XML/Feed Dissectors Blocking Entity-Expansion Bombs and SSRF Redirects", "Strict non-expanding streaming parser + libFuzzer dictionaries + depth/size caps.", "Cybersecurity / JISA (USD 0)"),
        ("317", "EPUB / PDF / Office Crawler Extraction Sandboxing (Wasm3)", "VM + Wasm3 + eBPF LSM", "Isolating Untrusted Document Text-Extraction Workers in Search Crawlers via Wasm3 Sandboxes", "Track-1 Wasm3 sandbox + bpf LSM egress/disk blocks + differential crash auditing.", "JSA / Cybersecurity (USD 0)"),
        ("318", "Schema.org / Structured-Data Cloaking & Rich-Result Spoofing", "VM + Public Web-Crawl Samples", "Detecting Adversarial JSON-LD/Microdata Cloaking That Misleads Search Engines and AI Summaries", "Cross-check rendered-text embeddings vs. JSON-LD claims via calibrated ONNX scoring.", "IJIMAI / JISA (USD 0)"),
        ("319", "Hybrid BM25 + Dense-Vector Retrieval Ranking-Poisoning Defense", "VM + Open BEIR/MS-MARCO Corpora", "Preventing Corpus-Poisoning Attacks That Hijack Top-k Search and RAG Context Slots", "Outlier/perplexity gating + conformal rank-stability checks under adversarial doc edits.", "TMLR / IJIMAI (USD 0)"),
        ("320", "WARC Web-Archive Cryptographic Provenance & Bit-Rot Verification", "VM + OpenSSL 3.5.5 + WARC Files", "Tamper-Evident Web Archiving Using Hash-Chained WARC Envelopes and Post-Quantum Receipts", "Stream-verify WARC record lengths (CBMC) + append ML-DSA Merkle inclusion proofs.", "JISA / Digital Investigation (USD 0)"),
    ]),
    ("Domain D35: Foundation-Model Serving, Quantization & Multimodal Safety", [
        ("321", "vLLM / llama.cpp GGUF Model-Loader Fuzzing & Bounds Auditing", "VM + Clang 21 libFuzzer + ASan", "Hardening Local LLM Weight-Format Loaders Against Integer Overflows and Crafted Tensor Headers", "Apply Paper C v2 fuzzing pipeline to synthetic malformed GGUF/safetensors headers.", "JISA / Cybersecurity (USD 0)"),
        ("322", "KV-Cache Multi-Tenant Leakage & Prefix-Sharing Isolation", "VM + Local SLM + Timing Tests", "Detecting Prompt-Prefix Reconstruction via Cache-Timing Side Channels in Shared LLM Servers", "Measure rdtscp latency deltas across shared vs. isolated prefixes; enforce salted buckets.", "JISA / IJIS (USD 0)"),
        ("323", "LoRA / PEFT Adapter Backdoor & Weight-Delta Anomaly Screening", "VM + Open Small Models + ONNX", "Spectral and Singular-Value Screening of Third-Party LoRA Adapters Before Production Merge", "Compare weight-delta spectra + calibrated activation-entropy tests on clean probes.", "TMLR / Cybersecurity (USD 0)"),
        ("324", "Grammar-Constrained Structured-Output Injection Resilience", "VM + Local SLM + JSON Schema", "Preventing Semantic Policy Bypasses Inside Constrained JSON/Tool-Call LLM Decoders", "Pair CFG decoders with deterministic Z3/C++20 post-parse range and privilege barriers.", "TMLR / JISA (USD 0)"),
        ("325", "Vision-LLM Typographic & Hidden-Contrast Attack Screening", "VM + Open Image Corpora + ONNX", "Detecting Imperceptible and Typographic Text Prompts Embedded in Images Fed to Edge VLMs", "Apply lightweight spatial/frequency filters + RAM-only image scrubbing prior to VLM.", "IJIMAI / Cybersecurity (USD 0)"),
    ]),
    ("Domain D36: Multi-Agent Protocols, Swarms & Autonomous Enterprise Ops", [
        ("326", "Agent-to-Agent (A2A) Authenticated Envelope & Replay Proofs", "VM + OpenSSL 3.5.5 + CBMC/Z3", "Post-Quantum Signed Message Framing and Anti-Replay Guarantees for Inter-Agent Discovery", "Combine net-guard bounds + ccsds-guard replay window + ML-DSA agent cards.", "JISA / Cybersecurity (USD 0)"),
        ("327", "Cascading Tool-Loop & Budget-Drain Circuit Breakers", "VM + Simulated Multi-Agent Traces", "Deterministic Token, Latency, and API-Call Control Barriers Stopping Infinite Agent Loops", "State-machine CBFs bounding recursion depth, cumulative cost, and write-action rates.", "TMLR / JSA (USD 0)"),
        ("328", "Human-Approval Quorum Gates for High-Risk Agent Actions", "VM + Z3 4.13.3 + Policy Engine", "Formally Verifying Dual-Control and Escalation Invariants Before Autonomous Agents Mutate State", "Model separation-of-duties & quorum timeouts in Z3; prove unapproved writes UNSAT.", "JISA / IJCIP (USD 0)"),
        ("329", "Autonomous Code-Interpreter Sandbox Escape Auditing", "VM + Wasm3 / nsjail / eBPF LSM", "Comparative Containment Study of Wasm3, Seccomp, and bpf LSM for Untrusted Agent Python/Shell", "Test filesystem, socket, fork-bomb, and /proc escape vectors; measure startup latency.", "Cybersecurity / JSA (USD 0)"),
        ("330", "Formal Verification of Automated SOC SOAR Playbooks", "VM + Z3 4.13.3 + Playbook Graphs", "Detecting Conflicting Quarantine Rules, Deadlocks, and Self-DoS Loops in Incident-Response Playbooks", "Compile YAML playbooks to SMT; prove critical-asset availability and loop freedom.", "IJCIP / JISA (USD 0)"),
    ]),
    ("Domain D37: Formal Methods, SMT, Model Checking & Verified Compilers", [
        ("331", "Automated CBMC Harness Synthesis From C/C++ Header Signatures", "VM + Clang AST + CBMC 6.6.0", "Reducing Formal-Verification Engineering Effort via Automated Symbolic Harness Generation", "Generate bounded pointer/length/overflow harnesses automatically; measure bug recall.", "Empirical SE / JSA (USD 0)"),
        ("332", "Incremental Z3 Proof-Certificate Caching for Fast CI Pipelines", "VM + Z3 4.13.3 + CTest", "Cutting Continuous-Verification SMT Latency via Unsat-Core Caching and Structural Query Hashing", "Hash normalized SMT-LIB2 ASTs; benchmark cold vs. cached CI test times across 5 guards.", "Empirical SE / JSA (USD 0)"),
        ("333", "TLA+ / Quint Verification of Distributed Failover State Machines", "VM + Apalache / TLC + C++20", "Bridging High-Level TLA+ Safety Invariants to Runtime C++20 Air-Gap and Quorum Implementations", "Specify air-gap/leader-election protocols; verify no split-brain across message loss.", "JSA / Formal Aspects (USD 0)"),
        ("334", "Frama-C / ACSL vs. CBMC 6.6.0 Empirical Benchmark on OT Parsers", "VM + Open C11 Validators", "Comparing Deductive Verification Versus Bounded Model Checking on Real Industrial Wire Parsers", "Measure annotation overhead, solver time, false alarms, and defect-catch parity.", "Empirical SE / JISA (USD 0)"),
        ("335", "Compiler-Optimization UB Detection in Security-Critical C++20", "VM + GCC 15 + Clang 21 + UBSan", "Catching Silent Security-Check Deletion Caused by Strict-Aliasing and Signed-Overflow Optimizations", "Differential -O0 vs. -O3 testing + assembly check-retention audits on safety gates.", "Empirical SE / JSA (USD 0)"),
    ]),
    ("Domain D38: Applied Cryptography, Key Management & Randomness Assurance", [
        ("336", "TRNG / CSPRNG Health & Entropy-Starvation Formal Monitors", "VM + NIST SP 800-90B Sim + CBMC", "Zero-Allocation Continuous Entropy-Source Health Testing for Virtualized and Edge Appliances", "Implement repetition-count/adaptive-proportion tests verified by CBMC bounds.", "JISA / MICPRO (USD 0)"),
        ("337", "HPKE (RFC 9180) Context-Schedule & Header-Bounds Hardening", "VM + OpenSSL 3.5.5 + CBMC/Z3", "Formal Verification of Nonce-Progression and Mode-Separation Invariants in Hybrid Public-Key Encryption", "Verify base/PSK/auth mode binding + libFuzzer malformed-encap resilience.", "JISA / IJIS (USD 0)"),
        ("338", "AEAD Nonce-Reuse & Key-Lifetime Exhaustion Runtime Guards", "VM + C++20 + Z3 4.13.3", "Deterministic Pre-Encryption Counter Guards Eliminating Catastrophic GCM/ChaCha20 Nonce Collisions", "Formal monotonic 64/96-bit counter proofs + fail-closed rekey enforcement.", "JISA / Cybersecurity (USD 0)"),
        ("339", "X.509 Certificate-Chain Differential Fuzzing Across Crypto Stacks", "VM + OpenSSL 3.5.5 + Rustls/x509", "Exposing Path-Length, Name-Constraint, and Key-Usage Divergences Across TLS Libraries", "Differential libFuzzer corpus comparing accept/reject verdicts on crafted ASN.1 chains.", "Cybersecurity / JISA (USD 0)"),
        ("340", "PKCS#11 / SoftHSM API Marshaling & Privilege-Boundary Fuzzing", "VM + SoftHSMv2 + libFuzzer", "Hardening Cryptographic-Token API Wrappers Against Buffer Overflows and Handle-Confusion Faults", "Zero-copy attribute validation + CBMC bounds checks on software-emulated HSM.", "JISA / MICPRO (USD 0)"),
    ]),
    ("Domain D39: Networking Core, Routing, VPNs & Optical Transport", [
        ("341", "WireGuard / IKEv2 Handshake & Anti-Replay Formal Assurance", "VM + CBMC 6.6.0 + Z3 4.13.3", "Universal Bit-Vector Verification of Cookie-Rate, Timestamp, and Replay-Window Rules in Modern VPNs", "Extend ccsds-guard 128-bit window template to RFC-compliant VPN replay windows.", "JISA / IJIS (USD 0)"),
        ("342", "QUIC Congestion-Control & Optimistic-ACK Abuse Detection", "VM + veth + Simulated Loss Traces", "Detecting Throughput-Stealing Optimistic-ACK and Spin-Bit Attacks in QUIC Edge Terminators", "Stateless eBPF packet-pacing checks + conformal RTT-variance outlier alerts.", "JISA / Computer Networks (USD 0 Hybrid)"),
        ("343", "SRv6 / MPLS Segment-List Hijack & Loop-Prevention Dissectors", "VM + libFuzzer + CBMC", "Bounded Zero-Copy Validation of Segment-Routing Headers Against Amplification Loops", "Strict segments-left checks + hop-limit invariants proven in Z3 QF_BV.", "JISA / IJCIP (USD 0)"),
        ("344", "NetFlow v9 / IPFIX / sFlow Collector Fuzzing & Template-DoS Defense", "VM + Clang 21 libFuzzer + ASan", "Hardening High-Speed Telemetry Collectors Against Template-Exhaustion and Length-Lie Crashes", "Paper C v2 fuzzing harness + bounded per-exporter template-cache allocation.", "Cybersecurity / JISA (USD 0)"),
        ("345", "NTP / NTS Clock-Skew & KoD-Spoofing Protection Guards", "VM + Synthetic NTP/NTS Streams", "Bounding Time-Step Manipulation in Distributed Security Loggers Using NTS Verification and Slew Caps", "Combine OpenSSL 3.5.5 NTS checks + monotonic step-rate CBFs in Z3.", "IJCIP / JISA (USD 0)"),
    ]),
    ("Domain D40: Cloud-Native, Kubernetes, Service Mesh & DevSecOps", [
        ("346", "Envoy / Istio xDS Control-Plane Config Fuzzing & Validation", "VM + Clang 21 libFuzzer + Schema", "Preventing Mesh-Wide Outages From Malformed xDS Routes via Pre-Apply Zero-Copy Validators", "Bounded Protobuf checks + semantic shadow-route and loop detection.", "JSA / JISA (USD 0)"),
        ("347", "Kubernetes RBAC Privilege-Escalation Graph Solving in Z3", "VM + Z3 4.13.3 + Synthetic Manifests", "Proving Least-Privilege Cluster Isolation by Encoding RBAC Verbs, Roles, and Bindings as SMT", "Detect transitive impersonate/bind/create-pod paths automatically in <1 s.", "Cybersecurity / JISA (USD 0)"),
        ("348", "Containerd / OCI Runtime Syscall & Mount-Propagation Auditing", "VM + eBPF/Tetragon + Linux 7.0+", "Detecting Host-Mount, procfs, and Capability-Drop Failures During Container Startup", "Real-time bpf LSM enforcement + minimal reproducible escape-test suite.", "Cybersecurity / JSA (USD 0)"),
        ("349", "Infrastructure-as-Code (Terraform / OpenTofu) Security-Invariant Proofs", "VM + Z3 4.13.3 + HCL/JSON Plans", "Catching Accidental Public Buckets, Open Security Groups, and Egress Leaks Before Deployment", "Translate planned JSON graphs to Z3 reachability invariants; gate CI fail-closed.", "Empirical SE / JISA (USD 0)"),
        ("350", "Serverless Wallet-Drain / Denial-of-Wallet Rate Barriers", "VM + Simulated API/Lambda Traces", "Adaptive Conformal Anomaly Gating Against Low-and-Slow Cloud-Billing Exhaustion Attacks", "Track invocation cost-rate entropy + conformal burst-dampening without blocking users.", "JSA / Cybersecurity (USD 0)"),
    ]),
    ("Domain D41: Data Engineering, Streaming ETL, Lakehouses & Storage", [
        ("351", "Parquet / Apache Arrow / ORC Zero-Copy Header Fuzzing", "VM + Clang 21 libFuzzer + CBMC", "Hardening High-Throughput Analytics File Decoders Against Decompression Bombs and Offset Lies", "Dict-guided fuzzing + bounded Thrift/FlatBuffers footer checks before allocation.", "JSA / JISA (USD 0)"),
        ("352", "Iceberg / Delta Lake Metadata-Commit Tamper-Evident Vaults", "VM + OpenSSL 3.5.5 + Local Lake", "Detecting Silent Snapshot Rollbacks and Manifest Poisoning in Open Data Lakehouses", "Append-only hash-chained ML-DSA table-version receipts + drift assertions.", "JISA / Data & Knowledge Eng. (USD 0)"),
        ("353", "Change-Data-Capture (CDC / Debezium) Schema-Drift & Poisoning Gates", "VM + Synthetic CDC Streams", "Protecting Downstream ML Pipelines From Malicious Row Injections and Silent Type Coercion", "Deterministic row-schema validator + conformal distributional shift alerting.", "JSA / JISA (USD 0)"),
        ("354", "Time-Series DB (ClickHouse / Timescale) Ingest-Flood Protection", "VM + Docker + Benchmark Streams", "Sub-Microsecond Pre-Ingest Bounds and Cardinality-Explosion Guards for High-Volume Telemetry Stores", "Hash-bounded label cardinality filter + eBPF ingress pacing under flood stress.", "JSA / MICPRO (USD 0)"),
        ("355", "Immutable-Backup Verification & Silent Ransomware Corruption Traps", "VM + Synthetic File/Block Streams", "Detecting Slow-Burn Bit-Flip and Encryption-Header Ransomware Inside Backup Retention Windows", "Sliding Shannon-entropy delta + Merkle integrity audits before snapshot rotation.", "Cybersecurity / JISA (USD 0)"),
    ]),
    ("Domain D42: Database Security, Query Engines & Privacy-Preserving Analytics", [
        ("356", "AST-Verified Zero-Regex SQL-Injection Barriers", "VM + Clang 21 libFuzzer + C++20", "Eliminating Regex-Bypass SQL Injection Using Deterministic Lexical-State and AST Shape Guards", "Compare zero-copy token-stream parser vs. WAF regex rules on mutated bypass corpora.", "Cybersecurity / JISA (USD 0)"),
        ("357", "GraphQL Depth, Alias & Cost-Amplification Pre-Execution Gates", "VM + C++20 + libFuzzer", "Preventing Exponential Resolver DoS in Public GraphQL APIs via Bounded Single-Pass AST Pricing", "CBMC-checked recursion bounds + strict O(n) query-cost rejection prior to execution.", "JSA / JISA (USD 0)"),
        ("358", "Searchable-Encryption Access-Pattern Leakage Auditing", "VM + Simulated Query Traces", "Quantifying Keyword-Recovery Risk From Encrypted-Index Access Frequencies Under Realistic Workloads", "Information-theoretic mutual-information audit + padding utility-overhead curves.", "JISA / IJIS (USD 0)"),
        ("359", "k-Anonymity & l-Diversity Conformal Verification Under Updates", "VM + Public Tabular Datasets", "Maintaining Privacy-Guarantee Invariants Continuously Across Streaming Database Inserts and Deletions", "Incremental quasi-identifier bucket checks + conformal re-identification bounds.", "JISA / IJIMAI (USD 0)"),
        ("360", "Analytical-Query (OLAP) Timing & Cache-Size Side-Channel Guards", "VM + Local DuckDB/SQLite + rdtscp", "Detecting Existence-Inference Timing Attacks on Aggregate Analytics Dashboards", "Bucketed query-latency shaping + differential noise auditing.", "JISA / IJIS (USD 0)"),
    ]),
    ("Domain D43: Identity, Authentication, Passkeys & Account-Takeover Defense", [
        ("361", "FIDO2 / WebAuthn CBOR Attestation Formal Verification", "VM + CBMC 6.6.0 + Z3 + libFuzzer", "Hardening Passkey Registration and Assertion Verifiers Against Replay and Counter-Rollback Faults", "Bounded CBOR parser + Z3 sign-count monotonicity & origin-binding proofs.", "JISA / Cybersecurity (USD 0)"),
        ("362", "SAML 2.0 XML Signature-Wrapping Differential Fuzzing", "VM + Clang 21 libFuzzer + XML", "Eliminating Enterprise SSO Impersonation by Comparing DOM vs. Canonical-XML Verification Views", "Strict single-root schema enforcement + differential fuzzing against legacy parsers.", "Cybersecurity / JISA (USD 0)"),
        ("363", "SIM-Swap & Account-Takeover Conformal Risk Scoring", "VM + Synthetic/Public Session Data", "Cutting Legitimate-User Lockouts While Catching Credential-Stuffing via Split-Conformal Risk Bands", "Calibrated ONNX session-anomaly scorer with human-step-up abstention zone.", "JISA / IJIMAI (USD 0)"),
        ("364", "Privacy-Preserving Anti-Bot Behavioral Dynamics (Zero Raw Keystrokes)", "VM + Open Keystroke Timing Sets", "Detecting Automated Form Fillers From Quantized Inter-Key Statistics With Volatile RAM Processing", "Zero-disk timing-bucket summaries + entropy checks; never store raw character sequences.", "Cybersecurity / IJIMAI (USD 0)"),
        ("365", "Federated SCIM 2.0 Provisioning-Loop & Privilege-Drift Proofs", "VM + Z3 4.13.3 + JSON Fixtures", "Detecting Orphaned Accounts and Circular Group-Sync Escalations Across SaaS Identity Connectors", "Model directory sync graphs in Z3; flag stale deprovisioning and privilege cycles.", "JISA / JSA (USD 0)"),
    ]),
    ("Domain D44: API Security, Microservices & Third-Party Integration Gateways", [
        ("366", "OpenAPI / AsyncAPI Compiled Zero-Copy C++20 Validators", "VM + Python Codegen + GCC 15", "Generating Sub-10 ns Strict Schema-Compliance Guards Directly From OpenAPI 3.1 Specifications", "Compile JSON-Schema constraints into zero-heap C++20 checks + CBMC sanity tests.", "JSA / MICPRO (USD 0)"),
        ("367", "Webhook Replay, SSRF & Signature-Canonicalization Hardening", "VM + libFuzzer + OpenSSL 3.5.5", "Securing Outbound/Inbound Webhook Integrations Against Timing-Leak HMAC Checks and SSRF Pivots", "Constant-time HMAC/ML-DSA verification + RFC1918/metadata egress blocklists.", "Cybersecurity / JISA (USD 0)"),
        ("368", "gRPC-to-REST Transcoding Confusion & Header-Smuggling Defense", "VM + Synthetic HTTP/2 + Protobuf", "Detecting Semantic Mismatches Between Reverse-Proxy JSON Frontends and Internal gRPC Backends", "Differential parser harness checking field duplication, truncation, and auth headers.", "JSA / JISA (USD 0)"),
        ("369", "HTTP/2 Rapid-Reset & Continuation-Flood eBPF Barriers", "VM + Linux 7.0+ + Synthetic Traffic", "Sub-Microsecond Stream-State Accounting Against Asymmetric HTTP/2 Control-Frame Exhaustion", "Stateless/bounded per-connection stream budgets verified via CBMC.", "JISA / Cybersecurity (USD 0)"),
        ("370", "Passive Shadow-API & Undocumented-Endpoint Discovery via eBPF", "VM + Linux 7.0+ eBPF uprobes", "Real-Time Inventory of Drift Between Deployed Microservice Endpoints and Approved API Specs", "Zero-instrumentation TLS/HTTP metadata tracing + automated schema-gap alerts.", "Cybersecurity / JSA (USD 0)"),
    ]),
    ("Domain D45: Mobile OS, App Sandboxing & Cross-Platform Edge Devices", [
        ("371", "Android Binder / AIDL Parcel-Parser Fuzzing & Bounds Checks", "VM + Clang 21 libFuzzer (Host Shim)", "Hardening IPC Serialization Boundaries Against Integer-Wrap and Type-Confusion Exploits", "Build standalone parcel decoder shims; run Paper C v2 dict-guided fuzzing.", "JISA / Cybersecurity (USD 0)"),
        ("372", "Mobile Deep-Link & Intent-Hijack Formal Policy Verification", "VM + Z3 4.13.3 + Manifest XML", "Static SMT Auditing of Exported Activities, URI Schemes, and Implicit-Intent Escalations", "Parse app manifests into Z3 graphs; prove sensitive endpoints non-callable externally.", "JISA / Empirical SE (USD 0)"),
        ("373", "Mobile SDK Silent Telemetry-Exfiltration Firewall Audits", "VM + OpenWrt/eBPF Testbed", "Characterizing and Blocking Third-Party Tracker Beacons Inside Local-First Mobile Gateways", "Passive DNS/SNI/size-entropy classification + privacy-first egress policy rules.", "Cybersecurity / IJIMAI (USD 0)"),
        ("374", "Cross-Platform Bridge (JS <-> Native C++) FFI Bounds Auditing", "VM + libFuzzer + ASan/UBSan", "Eliminating Memory-Corruption Vulnerabilities at Hybrid Mobile-App Serialization Bridges", "Fuzz UTF-8/JSON/base64 conversion shims under ASan/UBSan + CBMC length proofs.", "JSA / Empirical SE (USD 0)"),
        ("375", "Offline-First Encrypted SQLite / Keystore Downgrade Verification", "VM + SQLite + OpenSSL 3.5.5", "Verifying Page-Auth, Salt-Uniqueness, and Crash-Recovery Integrity in Local Mobile Vaults", "Test truncated writes, replay copies, and schema migrations with automated checks.", "JISA / Digital Investigation (USD 0)"),
    ]),
    ("Domain D46: Telecom Core, VoIP, Messaging & Network Functions", [
        ("376", "SIP / SDP / RTP Toll-Fraud & Zero-Copy Parser-RCE Defense", "VM + Clang 21 libFuzzer + CBMC", "Hardening VoIP Session-Border Controllers Against Malformed Headers and Call-Flood Amplification", "Zero-alloc SIP header parser + dict-guided fuzzing + rate-limiting CBFs.", "JISA / Cybersecurity (USD 0)"),
        ("377", "SS7 / Diameter Telecom-Signaling Firewall Verification", "VM + Synthetic MAP/Diameter Frames", "Formalizing Location-Tracking and SMS-Intercept Blocking Rules Across Legacy Telecom Gateways", "Model cross-network filtering tables in Z3; prove unauthenticated subscriber queries UNSAT.", "IJCIP / JISA (USD 0)"),
        ("378", "RCS / SMS Sender-ID Spoofing & Smishing URL Edge Triage", "VM + Public Smishing Text Sets", "Privacy-Preserving On-Device Detection of Spoofed Telecom Alerts Using Compact Byte Models", "Quantized ONNX text/URL triage + conformal abstention; zero cloud forwarding.", "IJIMAI / Cybersecurity (USD 0)"),
        ("379", "5G PFCP (N4) Session-Hijack & UPF Deletion-Attack Proofs", "VM + CBMC 6.6.0 + Z3 4.13.3", "Extending net-guard GTP-U Protections to the 5G PFCP Control Plane via Formal SEID Isolation", "Bounded PFCP TLV parser + Z3 QF_BV proof preventing cross-tenant rule deletion.", "IJCIP / JISA (USD 0)"),
        ("380", "SD-WAN Overlay-Tunnel Failover & Control-Message Integrity", "VM + Docker Multi-Hop Overlay", "Detecting Spoofed Path-Quality Probes That Force Sensitive Traffic Onto Compromised WAN Links", "Signed probe frames + physics-bounded RTT/jitter plausibility checks.", "JISA / Computer Networks (USD 0 Hybrid)"),
    ]),
    ("Domain D47: Firmware, Bootloaders & Peripheral-Bus Emulation", [
        ("381", "UEFI / ACPI / SMBIOS Table-Parser Fuzzing Under QEMU", "VM + QEMU + libFuzzer", "Exposing Pre-Boot Buffer Overflows in Open-Source Firmware Table Decoders Without Hardware", "Extract EDK2-style table parsers to host shims; run ASan/UBSan + CBMC bounds.", "JSA / MICPRO (USD 0)"),
        ("382", "USB / HID Descriptor Length-Lie & BadUSB Fuzzing Guards", "VM + Synthetic Descriptors + CBMC", "Zero-Copy USB Configuration-Descriptor Validation Blocking Host-Driver Memory Corruption", "Strict descriptor-chain walker verified with CBMC --unwind assertions (like GTP-U!).", "JISA / MICPRO (USD 0)"),
        ("383", "PCIe / DMA IOMMU-Mapping Policy Verification in Z3", "VM + Synthetic ACPI DMAR Tables", "Proving Zero Unauthorized Physical-Memory DMA Reachability From Untrusted Peripheral Devices", "Encode DMAR/RMRR address intervals in Z3 QF_BV; prove disjointness from kernel pages.", "JSA / JISA (USD 0)"),
        ("384", "I2C / SPI / UART Framing-Anomaly & Injection Test Harnesses", "VM + Synthetic Bitstream Captures", "Low-Overhead Framing Validators and Checksum-Tamper Detection for Board-Level Serial Buses", "Lightweight C11/no-heap state machines verified with CBMC + emulated noise injection.", "MICPRO / JSA (USD 0)"),
        ("385", "TPM 2.0 Command-Marshal Fuzzing Using Software TPM (swtpm)", "VM + swtpm + Clang 21 libFuzzer", "Hardening User-Space TPM 2.0 Attestation Clients Against Malformed PCR/Quote Responses", "Fuzz TSS2 marshal/unmarshal shims against swtpm; no physical TPM chip required.", "JISA / JSA (USD 0)"),
    ]),
    ("Domain D48: Extended Industrial Protocols (Beyond Modbus / S7 / IEC-104)", [
        ("386", "PROFINET / PROFISafe CRC, Sequence & Watchdog Formal Proofs", "VM + CBMC 6.6.0 + Z3 4.13.3", "Formal Verification of Black-Channel Safety-Layer Sequence Numbers and Timeout Fail-Safe Transitions", "Model PROFISafe monitoring numbers & CRC guards in CBMC + Z3 QF_BV.", "IJCIP / Control Eng. Practice (USD 0)"),
        ("387", "EtherNet/IP CIP Implicit/Explicit Packet Fuzzing & Write Guards", "VM + Clang 21 libFuzzer + C++20", "Sub-10 ns Encapsulation Validation and Tag-Write Allowlisting for Industrial EtherNet/IP Fabrics", "Build bounded CIP parser inside ics-guard style + Paper C v2 fuzzing ablation.", "IJCIP / MICPRO (USD 0)"),
        ("388", "OPC-UA Binary Chunking, Session-Token & DoS Resilience", "VM + Synthetic OPC-UA Captures", "Eliminating Reassembly-Memory Exhaustion and Auth-Bypass Risks in OPC-UA Industrial Gateways", "Bounded chunk-size/sequence state machine + libFuzzer+ASan+UBSan.", "IJCIP / JISA (USD 0)"),
        ("389", "CC-Link IE & Ethernet POWERLINK Cycle-Jitter Safety Barriers", "VM + Synthetic Isochronous Traces", "Deterministic PTP/Cycle-Time Policing for Real-Time Factory Automation Ethernet Rings", "Extend motion-guard surgical_tsn.cpp monotonicity/jitter proofs to factory rings.", "IJCIP / MICPRO (USD 0)"),
        ("390", "HART-IP & Foundation Fieldbus Process-Instrument Integrity", "VM + Synthetic Fieldbus Frames", "Hardening Hybrid Analog-Digital Process-Control Gateways Against Calibration-Parameter Overrides", "Semantic write limits + SHA-256 calibration-baseline provenance.", "IJCIP / AEI (USD 0)"),
    ]),
    ("Domain D49: Software Reliability, Chaos Engineering & SRE Resilience", [
        ("391", "eBPF Fault-Injection Retry-Storm & Thundering-Herd Breakers", "VM + Linux 7.0+ + Docker Mesh", "Stopping Cascading Microservice Outages via Kernel-Level Adaptive Backoff Control Barriers", "Inject synthetic packet drops/delays; enforce retry-budget CBFs in eBPF.", "JSA / Empirical SE (USD 0)"),
        ("392", "Circuit-Breaker & Bulkhead State-Machine Formal Verification", "VM + CBMC 6.6.0 + Z3 4.13.3", "Proving Zero Stuck-Open Deadlocks and Bounded Recovery Times in Distributed Resilience Libraries", "Encode closed/open/half-open transitions + timers in Z3; verify liveness properties.", "JSA / Formal Aspects (USD 0)"),
        ("393", "SLO & Error-Budget Burn-Rate Conformal Forecasting", "VM + Open Service Latency Traces", "Cutting False PagerDuty Alerts via Distribution-Free Conformal Tail-Latency Thresholds", "Apply prop22/Paper B v2 conformal calibration to p99 latency burn-rate detection.", "Empirical SE / IJIMAI (USD 0)"),
        ("394", "Memory-Leak & OOM-Killer Early-Warning Edge Predictors", "VM + Cgroups v2 / Proc Traces", "Predicting Container/Gateway Memory Exhaustion Minutes Ahead via Lightweight Monotonic Trend VAEs", "Disentangle benign traffic-load growth from genuine heap leaks using linear/TCN models.", "JSA / AEI (USD 0)"),
        ("395", "Multi-Region Failover Split-Brain Prevention Proofs", "VM + Z3 4.13.3 + Network Sim", "Formalizing Fencing-Token and Lease-Expiry Invariants Across Active-Passive Data-Center Failovers", "Prove mutual exclusion of write leaders under arbitrary asymmetric partitions.", "JSA / IJCIP (USD 0)"),
    ]),
    ("Domain D50: Fuzzing Science, Automated Security Testing & 400-Track Milestone", [
        ("396", "Undirected vs. Dictionary vs. LLM-Seeded Fuzzing Benchmarks", "VM + Clang 21 libFuzzer (5+ Parsers)", "Controlled Same-Machine Ablation of Seed-Corpus Strategies Across Binary Industrial and Web Parsers", "Extend Paper C v2 Stage-1 vs. Stage-6 methodology to LLM-generated initial seeds.", "Empirical SE / JISA (USD 0)"),
        ("397", "Coverage-Guided CBMC Unwind-Bound & Slice Optimization", "VM + CBMC 6.6.0 + libFuzzer", "Accelerating Bounded Model Checking by Guiding Function Slicing With Dynamic Edge-Coverage Profiles", "Use libFuzzer hot-paths to prioritize formal verification harnesses quantitatively.", "Empirical SE / Formal Aspects (USD 0)"),
        ("398", "Automated STRIDE / Dataflow-Diagram Security-Invariant Checking", "VM + Z3 4.13.3 + Graph Specs", "Machine-Checking Threat-Model Completeness by Compiling Architecture Diagrams Into SMT Queries", "Verify every trust-boundary crossing carries an explicit auth/bounds/crypto control.", "Cybersecurity / Empirical SE (USD 0)"),
        ("399", "MITRE ATT&CK / ICS Mapping Consistency & Coverage Auditing", "VM + JSON Rule Ledgers + Python", "Detecting Dead Rules, Blind Spots, and Over-Claimed Detections Across Multi-Tier Security Matrices", "Cross-map CTest regression suites directly to ATT&CK techniques; measure real coverage.", "Cybersecurity / JISA (USD 0)"),
        ("400", "400-Track Interim Synthesis: Unified Open-Assurance Engineering", "VM + Full Ecosystem Archive", "Four Hundred Paths to Verifiable Systems: Cross-Domain Patterns Uniting Parsers, Formal Proofs, Conformal AI, and Cloud/Edge Resilience", "Mid-point synthesis linking Volumes 09 (01-100), 11 (101-150), 12 (151-200), 13 (201-250), 14 (251-300), and 15 (301-400).", "Survey / Roadmap Monograph (USD 0)"),
    ]),
]


def main():
    lines = [
        "# Aryorithm / Blackbox Sentinel — Wave-6 Expansion Catalog: Systems, AI, Web, Crypto & Infra (Tracks 301-400)",
        "",
        "**Author & Chief Architect:** Kamran Saberifard (ORCID: `0009-0002-7822-6168`, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran — Pre-Incorporation Clean Edition, January 1, 2027)  ",
        "**Catalog Continuity:** Expands the clean zero-overlap roadmap from `300` to **`400` total unique tracks** (`09_100` + `11_horizon` + `12_frontier` + `13_beyond_horizon` + `14_sensing` + this volume `301-400`).  ",
        "**Scope:** OS kernels, web engines, DeFi/L2 rollups, crawling/search, LLM serving, multi-agent protocols, formal methods, applied crypto, core networking, cloud-native/K8s, streaming ETL, SQL/GraphQL, identity/passkeys, API gateways, mobile OS, telecom core, firmware/bootloaders, extended industrial protocols, SRE resilience, and fuzzing science.  ",
        "**Honest Scope Note:** Every track defines a concrete VM/emulation/open-dataset starting path (no unavailable physical boards/TPM/SDRs assumed locally). All research is strictly defensive.  ",
        "**Anchor DOI Lineage:** CERN / Zenodo `10.5281/zenodo.23598779` | Elsevier SSRN `10.2139/ssrn.7753821` | `10.2139/ssrn.7761780` | `10.2139/ssrn.5446575`",
        "",
        "---",
        "",
    ]

    for dom_title, tracks in DOMAINS:
        lines.append("## " + dom_title)
        lines.append("")
        for tid, short_name, hw, title_t, meth, venues in tracks:
            lines.append("### Track " + tid + ": " + short_name)
            lines.append("* **Execution Environment (Honest Scope):** `" + hw + "` | **Target Zero-APC Venues:** " + venues)
            lines.append("* **Thesis / Paper Title:** *" + title_t + "*")
            lines.append("* **Ecosystem Primitives & Methodology:** " + meth)
            lines.append("")
        lines.append("---")
        lines.append("")

    out_md = AWD / "15_tracks_301_to_400_systems_ai_web_crypto_infra.md"
    out_pdf = AWD / "15_tracks_301_to_400_systems_ai_web_crypto_infra.pdf"
    body_md = "\n".join(lines)
    out_md.write_text(body_md, encoding="utf-8")
    print("[WROTE] " + str(out_md) + " (" + str(out_md.stat().st_size) + " bytes)")

    compile_pdf(
        stem="tracks_301_to_400_systems_ai_web_crypto",
        title="Wave-6 Catalog: Systems, AI, Web, Crypto & Infra (Tracks 301-400)",
        subtitle="Advancing to 400 Unique Tracks: Kernels, Web, DeFi, Crawling, LLM Serving, Formal Methods, Cloud, APIs, Mobile, Telecom & SRE",
        body_md=body_md,
        out_pdf=out_pdf,
    )


if __name__ == "__main__":
    main()