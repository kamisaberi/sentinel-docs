# Reusable Toolkit 02: PhD, RSE, Scholarship & Recommendation Letter Templates (EN + DE)

**Owner:** Kamran Saberifard | **Note:** Strictly date-free, reusable academic templates. Replace every `[BRACKET]` honestly before sending. Never invent citations, acceptances, or institutional endorsements.

---

## 1. Academic CV Template (Publication- & Artifact-First)

**KAMRAN SABERIFARD**  
Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
`kamran.saberifard@stu.mehrastan.ac.ir` | `kamran.saberifard@aryorithm.com` | `https://www.aryorithm.com`  
Languages: Persian (Native) | German: **B2** (`[Certificate]`) | English: **Near-C1** (`[Certificate / Score]`)

* **Research Interests:** Memory-safe protocol parsing & differential fuzzing; eBPF/Wasm3 runtime isolation & verifiable live patching; calibrated trustworthy edge AI; reproducible security benchmarking.
* **Education:**
  * **M.Sc. in Computer Engineering**, Mehr Astan University, Iran (`[Expected Completion]`) — Thesis focus: `[Insert exact title]`
  * **B.Sc. in `[Major]`**, `[University, City, Country]` (`[Year]`) — GPA: `[Score / Scale]`
* **Preprints & Open Datasets:**
  * CERN / Zenodo Preprint: `10.5281/zenodo.23598779`
  * Elsevier SSRN Base Paper: `10.2139/ssrn.7753821`
  * Open Dataset: `Sentinel-50-CPS v1.0.0` (50 `.slab`/`.pcap`/`.csv` captures, 47.31 MB, CC-BY-4.0)
* **Manuscript Portfolio (Clearly Distinguish Preprints / Prepared Suites vs. Peer-Reviewed Acceptances):**
  * **Paper C Expanded v2:** Sanitized Clang 21 libFuzzer (134,599,343 runs) + 5M `-O3` `.so` differential benchmarks vs. TShark/Zeek/Suricata.
  * **Track 1:** 37/37 CO-RE eBPF + panic-elided `#![no_std]` Rust Wasm3 `.spkg` hot-patching payloads (2.5M `libm3.a` runs).
  * **Paper B Expanded v2:** 100 opset-17 ONNX models across 11 public datasets, Wald sign-consistency guard, 3.37× ECE reduction (31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY).
  * Earlier 7 multi-venue suites, 7 Elsevier submission triads, and 6 M.Sc. thesis monographs (576 pp. + 14-slide defense deck).
* **Systems & Verification Skills:** C++20 (`-Werror`, CMake/CTest), Rust (`#![no_std]`, Wasm3), Linux 7.0+ BPF-LSM/eBPF/XDP, Clang 21 (libFuzzer/ASan/UBSan), ONNX Runtime, OpenVINO, OpenSSL 3.5 (ML-KEM/ML-DSA), Suricata, Zeek, TShark, Cilium Tetragon, Falco, Docker, LaTeX.
* **Referees:** `[Name, Title, Institution, Email]` (available upon request).

---

## 2. Reusable PhD / RSE Supervisor Cold Emails (EN & DE)

### English Version
*Subject:* Prospective `[PhD Candidate / Research Software Engineer]` — `[Specific Paper/Topic Match]`

Dear Prof. `[Lastname]` / Dr. `[Lastname]`,

I read your recent paper **`"[Exact Paper Title]"`** (`[Venue / Year]`), particularly your approach to `[one genuine technical detail]`. I am completing my M.Sc. in Computer Engineering at Mehr Astan University, Iran (**German B2, English near-C1**), and my research overlaps closely in **defensive systems security, parser verification, sandboxed runtime patching, and calibrated edge AI**.

Briefly, my reproducible open-benchmark results include:
* **Differential Fuzzing & Memory Safety:** 134.6M Clang 21 libFuzzer+ASan+UBSan runs (0 crashes/UB) and 5.0M `-O3` `.so` calls at 3.3–6.1 ns/pkt vs. TShark/Zeek/Suricata.
* **Sandboxed Hot-Patching:** 37/37 CO-RE eBPF + `#![no_std]` Rust Wasm3 `.spkg` payloads (2.5M `libm3.a` runs).
* **Calibrated Edge AI:** 100 opset-17 ONNX models on 11 public datasets (3.37× ECE reduction, Theorem 1 Wald guard; 31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY).
* **Open Preprints:** Zenodo `10.5281/zenodo.23598779`, SSRN `10.2139/ssrn.7753821`, `Sentinel-50-CPS v1.0.0` (CC-BY-4.0).

Do you anticipate funded **`[PhD / TV-L E13 / §18d / RSE / Talent–Chercheur]`** openings aligned with this direction? I have attached my Academic CV and a 2-page technical dossier, and I would be glad to share a short research proposal or meet online.

Sincerely,  
**Kamran Saberifard** (`kamran.saberifard@stu.mehrastan.ac.ir` | `https://www.aryorithm.com`)

### German B2 Version
*Betreff:* Initiativbewerbung `[Promotionsstelle / Research Software Engineer]` — `[Themenfeld]` (Deutsch B2)

Sehr geehrte(r) Prof. Dr. `[Nachname]`,

mit großem Interesse habe ich Ihre Publikation **`„[Titel]“`** (`[Venue]`) gelesen, insbesondere `[konkretes technisches Detail]`. Als M.Sc.-Kandidat (Computer Engineering, Mehr Astan University, Deutsch **B2**, Englisch **nahe C1**) forsche ich zu **defensiver Systemsicherheit**: 134,6 Mio. libFuzzer+ASan+UBSan-Läufe (0 Abstürze, 3,3–6,1 ns/Paket), 37/37 CO-RE-eBPF- und Rust-Wasm3-Module sowie 100 reale Opset-17-ONNX-Modelle (ECE 3,37× reduziert; 31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY).

Besteht in Ihrer Gruppe eine Perspektive für eine geförderte **`[Promotionsstelle (TV-L E13 / §18d) / RSE-Stelle]`**? Akademischer Lebenslauf und ein 2-seitiges Forschungsdossier liegen bei.

Mit freundlichen Grüßen  
**Kamran Saberifard** (`kamran.saberifard@stu.mehrastan.ac.ir` | `https://www.aryorithm.com`)

---

## 3. Reusable 2-Page Research Proposal / *Exposé* Template (Select 1 Track!)

**Title:** `[Track A: Automated Differential Verification of Zero-Copy Runtime Parsers | Track B: Formal Safety Bounds for Sandboxed eBPF/Wasm3 Live Patching | Track C: Distribution-Shift-Resistant Calibration for Lightweight Edge Anomaly Detection]`  
**Applicant:** Kamran Saberifard | **Target Group / Program:** `[Institution / Lab / Scholarship]`

1. **Problem Statement & Motivation:** Modern civil infrastructure and cloud-native observability systems face a tension between strict sub-microsecond latency budgets and memory/reliability assurance. Conventional packet/protocol analyzers achieve rich semantics at high CPU and memory cost, while custom hand-tuned parsers introduce memory-safety faults and uncalibrated edge-AI detectors suffer silent polarity inversions under rare anomalies.
2. **State of the Art & Identified Gap:** Existing fuzzing harnesses (`libFuzzer`, `AFL++`), kernel sandboxes (`eBPF` verifier, `Wasm3`), and post-hoc calibration techniques (Platt/temperature scaling) are rarely combined inside a single deterministic, reproducibly benchmarked pipeline with honest empirical-vs.-proxy separation.
3. **Research Questions (Choose 2–3):**
   * *RQ1:* How can dictionary- and grammar-guided fuzzing systematically eliminate length-lie and out-of-bounds defects across low-latency C/C++/Rust parsers without exceeding nanosecond budgets?
   * *RQ2:* What minimal cryptographic and `#![no_std]` runtime contract guarantees safe, reversible policy hot-patching across heterogeneous eBPF and WebAssembly execution engines?
   * *RQ3:* Under extreme class imbalance and sensor drift, when do lightweight statistical sign-consistency guards preserve calibrated detection without masking genuine domain inversions?
4. **Methodology & Work Packages:**
   * *WP1 (Literature & Formal Model):* Systematize threat model, parser/sandbox/calibration invariants, and benchmark protocol (building on `Sentinel-50-CPS v1.0.0`).
   * *WP2 (Implementation & Verification):* Extend existing prototypes (`C++20`, `Rust #![no_std]`, `Clang libFuzzer/ASan/UBSan`, `ONNX Runtime/OpenVINO`) with `[target lab's hardware: ARM64 / TPM 2.0 / SmartNIC]` or `[formal solver: Z3 / Lean 4]`.
   * *WP3 (Empirical Evaluation & Open Artifacts):* Measure p50/p99 latency, RSS, edge coverage, ECE/AUROC, ablation baselines, and release fully reproducible CTest/containerized artifacts.
5. **Expected Deliverables:** Peer-reviewed venue submissions (`[target IEEE/ACM/USENIX/Elsevier venues]`), open-source verification harnesses, and dissertation chapters.
6. **Prior Preparation:** Directly grounded in `10.5281/zenodo.23598779`, `10.2139/ssrn.7753821`, Paper C v2 (134.6M fuzz runs), Track 1 (37/37 payloads), and Paper B v2 (100 opset-17 ONNX models).

---

## 4. Universal Scholarship Motivation Letter & Study Plan Template

### A. Motivation Letter (EMJM / Stipendium Hungaricum / DAAD / MEXT / General)
Dear Selection Committee,

I am applying for **`[Program Name]`** at **`[University / Consortium]`**. With a B.Sc. in `[Major]` (`[University]`) and an M.Sc. in Computer Engineering (`Mehr Astan University, Iran`), **German B2**, and **near-C1 English**, I seek rigorous international graduate training in **defensive systems security, formal software assurance, and trustworthy edge AI**.

Through independent, open-benchmark research, I have produced reproducible empirical results including 134.6M zero-crash Clang 21 libFuzzer+ASan+UBSan executions (`3.3–6.1 ns/pkt`), 37/37 CO-RE eBPF and panic-elided `#![no_std]` Rust Wasm3 payloads, and 100 real-dataset opset-17 ONNX models reducing calibration error by 3.37× (honestly separating 31 L3-EMPIRICAL and 69 L3-DOMAIN-PROXY evaluations). My preprints are archived openly on CERN/Zenodo (`10.5281/zenodo.23598779`) and Elsevier SSRN (`10.2139/ssrn.7753821`).

I selected **`[Program Name]`** specifically because `[Course / Track / Lab 1]` and `[Course / Track / Lab 2]` directly address the exact theoretical and hardware-level gaps in my current work—particularly `[formal verification / hardware roots of trust / European compliance engineering]`. Upon completing the program, I aim to contribute to resilient civil digital infrastructure through applied systems engineering and open reproducible research.

Sincerely, **Kamran Saberifard**

### B. Concise Study Plan Structure (4 Blocks)
1. **Academic Background:** Summary of B.Sc./M.Sc. foundations, C++/Rust/Linux kernel mastery, and verified preprints.
2. **Proposed Specialization & Courses:** Name 3–4 exact courses/tracks from the target catalog and explain why each fills a concrete technical gap.
3. **Capstone / Thesis Direction:** Connect `Track A/B/C` from Section 3 directly to a faculty member's published focus.
4. **Long-Term Impact:** Defensive, reliable, open-standard software engineering benefiting civil infrastructure and international research collaboration.

---

## 5. Two Editable Recommendation Letter Draft Templates *(For Referees to Review & Customize)*

> **Important Integrity Rule:** Provide these solely as **optional starting drafts** when a referee asks for bullet points. The referee must personally verify every claim, edit into their own voice, place on official letterhead, and sign/submit independently.

### Draft A — Academic Supervisor Letter
To Whom It May Concern,  
I am pleased to recommend **Kamran Saberifard** for `[Program / PhD / Fellowship]`. I have known Kamran in my capacity as `[Professor / Thesis Advisor]` in the Department of Computer Engineering at Mehr Astan University during `[Period]`, where I observed his `[coursework / M.Sc. research]` closely.  
Kamran distinguishes himself through rare end-to-end systems discipline: rather than stopping at conceptual models, he designs, implements, benchmarks, and documents complete reproducible software stacks. His work spans C++20/Linux eBPF runtime safety, sanitizer-verified differential fuzzing, and calibrated edge AI, supported by openly archived preprints and rigorous honest reporting of methodological limitations. He communicates fluently in English (and German B2), accepts critical feedback constructively, and works with strong intellectual integrity.  
I recommend Kamran `[enthusiastically / without reservation]` for `[Target Role / Program]`.  
Sincerely, `[Referee Name, Title, Department, University, Email, Signature]`

### Draft B — Technical / Research Collaborator Letter
To Whom It May Concern,  
I am writing to support **Kamran Saberifard's** application for `[Role / Program / Visa]`. Having collaborated with / reviewed Kamran's technical work on `[Project / System / Benchmark]` during `[Period]`, I can attest directly to his strong engineering execution.  
He combines deep low-level proficiency (C++20, Linux kernel observability, Rust/Wasm3, automated fuzzing) with measurable empirical rigor—consistently pairing performance claims with reproducible tests, automated CTest verification, memory-safety checks, and transparent reporting of constraints. He is reliable, self-directed, and well prepared for senior engineering or international research teams.  
Sincerely, `[Referee Name, Title, Organization, Email, Signature]`

---

## 6. Factual Defensive Research-Security / ATAS / Knowledge-Security Statement
*Use when a university or embassy requests a short description of your technical scope:*  
"My research is strictly **defensive, academic, and civilian** in scope. It focuses on (1) preventing memory-corruption crashes in software protocol parsers using standard open-source sanitizers (Clang libFuzzer/ASan/UBSan), (2) improving fault isolation and safe software updates in Linux observability runtimes, and (3) measuring statistical calibration error of small anomaly-detection models on open public datasets (e.g., ESA OPSSAT-AD, NASA MSL). It involves no offensive exploitation tools, no weapons/defense systems, and no proprietary classified material; all metrics are transparently documented with open preprints."
