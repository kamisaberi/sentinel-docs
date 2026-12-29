# Kamran Saberifard — Technisches Dossier: Defensive Systemsicherheit & Kalibrierte Edge-KI

**Zugehörigkeit:** M.Sc.-Kandidat, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Voraussichtlicher Abschluss:** `[Monat 2027]` | **B.Sc.:** `[Fachrichtung, Universität, Jahr]`  
**Sprachen:** Persisch (Muttersprache) | **Deutsch: B2** `[Nachweis prüfen]` | **Englisch: nahe C1** `[Nachweis prüfen]`  
**Kontakt:** kamran.saberifard@aryorithm.com | kamran.saberifard@stu.mehrastan.ac.ir | https://www.aryorithm.com  
**Aufenthaltsstatus:** Ledig; berechtigt für **Chancenkarte (§20a)**, **EU Blue Card (Absolventen-/IT-Schwelle EUR 48.108,60 ab 2027)**, **RWR-Karte Mangelberuf (AT)**, **Schweden Job-Seeker (9 Mo.)** sowie geförderte EU-Promotionen/Stipendien.

## Fachlicher Schwerpunkt (Rein Defensiv & Reproduzierbar)
Deterministische Linux-Laufzeitabsicherung (eBPF / BPF-LSM / XDP), isoliertes Sandboxing (`#![no_std]` Rust / Wasm3), sanitizer-gestützte Protokollanalyse (Clang libFuzzer + ASan + UBSan), kalibrierte vertrauenswürdige Edge-KI (ONNX Runtime / OpenVINO) sowie reproduzierbare Open-Benchmarks.

## Technischer Stack
* **Sprachen & Build:** C++20 (`-Werror`, CMake/CTest), Rust (`#![no_std]`, `wasm32-unknown-unknown`), Python (NumPy, SciPy, scikit-learn, PyTorch, ONNX Runtime, OpenVINO), Bash, Docker, LaTeX
* **Kernel & Sicherheit:** Linux 7.0+ BPF-LSM / eBPF / XDP (`bpftool v7.7`), Wasm3 (`libm3.a`), Clang 21.1.8 (libFuzzer, ASan, UBSan), OpenSSL 3.5.5 (NIST FIPS 203 ML-KEM & FIPS 204 ML-DSA), TShark 4.6.4, Suricata 8.0.3, Zeek 9.0.2, Cilium Tetragon v1.8.0, CNCF Falco

## Verifizierte Empirische Ergebnisse (Stand Dezember 2026)
1. **Speichersichere Protokollanalyse & Differential Fuzzing (`ProtoProof` / Paper C v2)**
   * **134.599.343** reale Clang-21-libFuzzer+ASan+UBSan-Durchläufe (50,70 Mio. ungerichtet + 83,90 Mio. dictionary-gestützt; **0 Abstürze, 0 UB, 0 Hangs**; +91,0 % Kantenabdeckung bei `ics-guard`: 189 -> 361).
   * **5.000.000** `-O3`-`.so`-Aufrufe: **3,3--6,1 ns/Paket amortisiert** (163,01--303,73 Mpps, 13,0 MB RSS; 25,4 ns/Paket 5-Guard-Kette) gegenüber TShark 4.6.4 (137,28 ms, 182,0 MB), Zeek 9.0.2 (487,97 ms) und Suricata 8.0.3 (12.000,99 ms, 627,3 MB).
   * Erkannte 8/33 naive OOB-/Längenfehler vs. 0 Abstürze; reale AppArmor-Dotfile- und `RTLD_NODELETE`-Fehler behoben.
2. **Isoliertes Bytecode-Live-Patching (Track 1 --- `.spkg` / eBPF / Wasm3)**
   * **37/37** CO-RE-eBPF- und panikfreier `#![no_std]`-Rust-Wasm3-`.spkg`-Payloads (Ed25519 + 4-fach-SHA-256-Merkle).
   * **2.500.000** `libm3.a`-Aufrufe + **6 x 100.000** native Tier-A-Benchmarks + 1-Byte-Manipulationstest.
3. **Kalibrierte Edge-KI (`BoundAI` / Paper B v2)**
   * **100/100** Opset-17-`[1,32]->[1,32]`-ONNX-Modelle (je 9,4 KB; gesamt 962.600 B) auf 11 realen Datensätzen (inkl. ESA OPSSAT-AD: 0,9444 mittl. AUROC).
   * Max. `|ORT - OpenVINO| <= 1,07e-6`; ECE um **3,37x** gesenkt (0,23909 -> 0,07102); Wald-Sign-Consistency-Prüfung rettete 6/6 seltene `hai_86ch`-Säulen (+0,2305 bis +0,5384).
   * Batch-1-ORT-Latenz **3,4--3,8 us** (19--21x schneller als PCA-RE, 21--24x vs. OC-SVM, 861--997x vs. LOF, 932--1.012x vs. IsolationForest).
   * **Ehrliche Einordnung:** 31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY explizit ausgewiesen.
4. **Systemverifikation & Qualifikation**
   * **92/92** aktive CTests bestanden (84/84 Kern + 2/2 Track 1 + 6/6 Paper C); **90/90** Docker-Szenarien sauber; `sentinel-cps-qual-v3` **50/50 `[PASS]`** (24/24 SHA-256-versiegelte Artefakte).

## Publikationen, Offene Datensätze & Akademisches Portfolio
* **CERN / Zenodo Preprint:** `10.5281/zenodo.23598779` | **Elsevier SSRN:** `10.2139/ssrn.7753821`
* **Offener Datensatz:** `Sentinel-50-CPS v1.0.0` (50 `.slab`/`.pcap`/`.csv`-Dateien, 47,31 MB, CC-BY-4.0)
* **Publikationssuite:** 21 neue Multi-Venue-PDFs (27.--28. Dez. 2026: Track 1, Paper B v2, Paper C v2; 0,0 pt Overfull), 10 Seven-Venue-Suites (70 PDFs), 7 Elsevier-Triaden und 6 M.Sc.-Monografien (576 S. + 14 Folien).

## Ehrliche Infrastruktur-Offenlegung
Verifiziert auf Ubuntu 26.04 LTS (Linux 7.0+, 16 vCPU i9-14900K, 60 GiB RAM, GCC 15.2.0, Clang 21.1.8, Rust 1.99.0). Physisches TPM 2.0, ARM64-Boards, BlueField-3/IPU, TDX/SEV-SNP, Z3/dReal/Lean 4 sowie eigenständige zk-STARK-Prover sind lokal nicht vorhanden und werden transparent als ausstehende Hardware-/L4-Erweiterungen ausgewiesen.
