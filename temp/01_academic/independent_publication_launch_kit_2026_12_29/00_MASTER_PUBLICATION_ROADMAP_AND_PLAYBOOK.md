# Independent Publication Launch Kit & Schematic Roadmap (All 18 Non-`prop17` Papers)

**Generated:** 2026-12-29 18:19 | **Author:** Kamran Saberifard (Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran)  
**Strict Exclusion:** `prop17` (`journal_prop17` & `thesis_prop17`) is **quarantined** for thesis/supervisor sign-off and excluded from all 18 packets below.  
**Reusable Guides:** [01 Zenodo Ssrn Preprint Upload Checklist](templates/01_zenodo_ssrn_preprint_upload_checklist.md) | [02 Ethical Coauthor Rules And Followups](templates/02_ethical_coauthor_rules_and_followups.md) | [03 Researchgate Orcid Scholar Mirror Guide](templates/03_researchgate_orcid_scholar_mirror_guide.md) | [04 Zero Apc Journal Submission Checklist](templates/04_zero_apc_journal_submission_checklist.md) | [05 Non Thesis Independence Confirmation](templates/05_non_thesis_independence_confirmation.md)

## 1. Schematic End-to-End Publication Roadmap (Mermaid)

```mermaid
flowchart TD
    START["All 19 Distinct Papers\n(Verified Dec 29, 2026)"] --> SPLIT{"Thesis-Bound?"}

    SPLIT -- "YES: prop17 ONLY" --> QUAR["QUARANTINE LANE\n(EXCLUDED From This Kit)\n10-Second Supervisor Sign-Off\nProtects M.Sc. Defense"]
    SPLIT -- "NO: 18 Independent Papers" --> S1["STAGE 1: Independence & Ethics Audit\nConfirm zero supervisor input\n(templates/05_non_thesis_independence_confirmation.md)"]

    S1 --> S2["STAGE 2: Overlap & Honesty Check\nPick EXACTLY 1 PDF per paper!\nGuard pairs: #04<->prop17, #06<->#16,\n#07<->#15, #08<->#11, #10<->prop17"]

    S2 --> S3["STAGE 3: Open Preprint DOI First\nUpload 1 canonical PDF to\nCERN / Zenodo (CC-BY-4.0) or SSRN\n(Check double-blind rules first!)"]

    S3 --> S4["STAGE 4: Mirror Visibility\nORCID + Google Scholar +\nResearchGate (passive link hub,\nNO spam DMs!)"]

    S3 --> S5["STAGE 5: Ethical Co-Author Outreach\nSend 10-15 targeted emails/paper\nto EU / UK / AU / JP / KR postdocs\n& Asst. Profs (Avoid U.S. OFAC freezes)\nAttach DOI + 1-page Collab Brief PDF"]

    S5 --> DEC{"Substantive Partner\nJoins Extension?"}
    DEC -- "YES (Real Contribution)" --> EXT["Execute Joint Extension\n(Z3/Lean4, ARM64/TPM2, HIL,\nclinical CSI, multi-hr fuzz)\n+ Signed CRediT Role Memo"]
    DEC -- "NO (Solo Track)" --> SOLO["Proceed Sole Author\n(Kamran Saberifard)"]

    EXT --> S6["STAGE 6: Zero-APC Submission\nElsevier / Springer / IEEE Subscription\nTrack (USD 0 APC — NEVER Gold OA\n& NEVER Elsevier + MDPI together!)"]
    SOLO --> S6

    S6 --> S7["STAGE 7: Receipt & Mobility Leverage\nArchive 'Under Review' Receipt + DOI\n-> EU PhDs, CYBERSURE/SH/MEXT,\nUK Global Talent & AU Subclass 858!"]

    classDef warn fill:#fff,stroke:#000,stroke-width:2px,stroke-dasharray: 5 5;
    class QUAR warn;
```

## 2. Recommended Execution Order (Wave 1 -> Wave 4)
* **Start First (Highest Impact + Zero Dual-Use Risk):** `#09 WiFi CSI Health` (zero dual-use!), `#02 Paper C v2` (libFuzzer/memory safety), `#01 Track 1` (`.spkg` eBPF/Wasm3), `#05 Paper B v2` (calibrated edge AI).
* **Check Overlap With `prop17` Before Posting:** `#04 Project #0` and `#10 Project #5`.
* **Check Internal Companion Pairs Before Dual Submitting:** `#06 <-> #16`, `#07 <-> #15`, `#08 <-> #11`.
* **Critical Geographic Rule (Aug 24, 2026 OFAC Update):** Target **Europe (DE/AT/NL/FR/SE/FI/IT/ES), UK, Australia, Japan & South Korea** researchers—NOT U.S. universities affected by GL G / `§ 560.544` / `§ 560.554` suspensions.

## 3. All 18 Independent Papers — Complete Action Queue

| # | Wave | Tier | Paper | Action Packet | 1-Page Brief | Canonical PDF | Primary Zero-APC Target |
| :---: | :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| **01** | Wave 1 | Tier S | Track 1 (Paper A): .spkg Bytecode Hot-Patching (eBPF + Rust Wasm3) | [Packet](papers/01_track1_spkg_ebpf_wasm3.md) | [1p Brief](briefs/01_track1_spkg_ebpf_wasm3_collab_brief.pdf) | [PDF (10p)](../thesis_and_preprints/same_machine_spkg_bytecode_hotpatch_papers/elsevier/main.pdf) | Elsevier Computers & Security (Subscription / USD 0 APC) |
| **02** | Wave 1 | Tier S | Paper C v2: Sanitized libFuzzer + 10K -O3 Protocol Dissectors | [Packet](papers/02_paper_c_v2_libfuzzer_dissectors.md) | [1p Brief](briefs/02_paper_c_v2_libfuzzer_dissectors_collab_brief.pdf) | [PDF (11p)](../thesis_and_preprints/same_machine_libfuzzer_dissectors_papers/elsevier/main.pdf) | IEEE TDSC / Elsevier Computers & Security (USD 0 Subscription Track) |
| **03** | Wave 1 | Tier S | Project #1: Kernel eBPF/XDP & Synchronous W^X Enforcement | [Packet](papers/03_project1_kernel_ebpf_xdp.md) | [1p Brief](briefs/03_project1_kernel_ebpf_xdp_collab_brief.pdf) | [PDF (11p)](../thesis_and_preprints/same_machine_kernel_ebpf_benchmark_papers/elsevier/main.pdf) | Elsevier Computers & Security / IEEE TDSC (USD 0 Subscription) |
| **04** | Wave 1 | Tier S | Project #0: Unified OT Wire, Flow/ASDU & HIL CPS Benchmark | [Packet](papers/04_project0_ot_cps_wire.md) | [1p Brief](briefs/04_project0_ot_cps_wire_collab_brief.pdf) | [PDF (15p)](../thesis_and_preprints/same_machine_ot_cps_benchmark_papers/elsevier/main.pdf) | IEEE TIFS / Elsevier Computers & Security (USD 0 Subscription) |
| **05** | Wave 2 | Tier A+ / Borderline S | Paper B v2: Real L3 ONNX 100-Pillar Calibrated Edge AI | [Packet](papers/05_paper_b_v2_real_l3_onnx.md) | [1p Brief](briefs/05_paper_b_v2_real_l3_onnx_collab_brief.pdf) | [PDF (10p)](../thesis_and_preprints/same_machine_real_l3_onnx_100pillar_papers/elsevier/main.pdf) | Elsevier EAAI / Computers & Security / JISA (USD 0 Subscription) |
| **06** | Wave 2 | Tier A | SOC / SIEM Same-Machine Benchmark Suite | [Packet](papers/06_soc_siem_benchmark.md) | [1p Brief](briefs/06_soc_siem_benchmark_collab_brief.pdf) | [PDF (12p)](../thesis_and_preprints/same_machine_soc_siem_benchmark_papers/elsevier/main.pdf) | Elsevier Computers & Security / JISA (USD 0 Subscription) |
| **07** | Wave 2 | Tier A | GenAI Copilot Same-Machine Benchmark Suite | [Packet](papers/07_genai_copilot_benchmark.md) | [1p Brief](briefs/07_genai_copilot_benchmark_collab_brief.pdf) | [PDF (12p)](../thesis_and_preprints/same_machine_genai_copilot_benchmark_papers/elsevier/main.pdf) | Elsevier EAAI / Computers & Security (USD 0 Subscription) |
| **08** | Wave 2 | Tier A | Real-Time Explainable AI (XAI) Same-Machine Benchmark | [Packet](papers/08_realtime_xai_benchmark.md) | [1p Brief](briefs/08_realtime_xai_benchmark_collab_brief.pdf) | [PDF (10p)](../thesis_and_preprints/same_machine_realtime_xai_benchmark_papers/elsevier/main.pdf) | Elsevier EAAI / Expert Systems with Applications (USD 0 Subscription) |
| **09** | Wave 2 | Tier A (Fast Civil Win) | WiFi CSI Health Sensing Benchmark Suite | [Packet](papers/09_wifi_csi_health.md) | [1p Brief](briefs/09_wifi_csi_health_collab_brief.pdf) | [PDF (9p)](../thesis_and_preprints/same_machine_wifi_csi_health_papers/elsevier/main.pdf) | Elsevier Pervasive & Mobile Computing / Biomedical Signal Processing (USD 0) |
| **10** | Wave 2 | Tier A | Project #5: Aerospace & Robotics Safety Benchmark Suite | [Packet](papers/10_project5_aerospace_robotics.md) | [1p Brief](briefs/10_project5_aerospace_robotics_collab_brief.pdf) | [PDF (13p)](../thesis_and_preprints/project5_aerospace_robotics_benchmark_papers/elsevier/main.pdf) | Elsevier Aerospace Science & Tech / Robotics & Autonomous Systems (USD 0) |
| **11** | Wave 3 | Tier A | Journal Prop #04: Explainable AI for Water Infrastructure | [Packet](papers/11_journal_prop04_xai_water.md) | [1p Brief](briefs/11_journal_prop04_xai_water_collab_brief.pdf) | [PDF (9p)](../thesis_and_preprints/journal_prop04/elsevier/main.pdf) | Elsevier (USD 0 Subscription — pick Elsevier OR MDPI, NEVER both!) |
| **12** | Wave 3 | Tier A | Journal Prop #05: OOD Detection & Honeynet Telemetry | [Packet](papers/12_journal_prop05_ood_honeynet.md) | [1p Brief](briefs/12_journal_prop05_ood_honeynet_collab_brief.pdf) | [PDF (10p)](../thesis_and_preprints/journal_prop05/elsevier/main.pdf) | Elsevier Computers & Security / JISA (USD 0 — NOT both Elsevier & MDPI!) |
| **13** | Wave 3 | Tier A | Journal Prop #21: Counterfactual Control Barrier Functions (CBF) | [Packet](papers/13_journal_prop21_counterfactual_cbf.md) | [1p Brief](briefs/13_journal_prop21_counterfactual_cbf_collab_brief.pdf) | [PDF (10p)](../thesis_and_preprints/journal_prop21/elsevier/main.pdf) | Elsevier Automatica / Control Eng. Practice / MSSP (USD 0 — pick 1 venue!) |
| **14** | Wave 3 | Tier A | Journal Prop #22: Disentangled Beta-VAE Representation Safety | [Packet](papers/14_journal_prop22_disentangled_bvae.md) | [1p Brief](briefs/14_journal_prop22_disentangled_bvae_collab_brief.pdf) | [PDF (10p)](../thesis_and_preprints/journal_prop22/elsevier/main.pdf) | Elsevier Neural Networks / Pattern Recognition / EAAI (USD 0 — pick 1!) |
| **15** | Wave 3 | Tier A | Journal Prop #26: TRiSM & CBF-Bounded AI Copilot | [Packet](papers/15_journal_prop26_trism_cbf_copilot.md) | [1p Brief](briefs/15_journal_prop26_trism_cbf_copilot_collab_brief.pdf) | [PDF (10p)](../thesis_and_preprints/journal_prop26/elsevier/main.pdf) | Elsevier Computers & Security / EAAI (USD 0 — pick Elsevier OR MDPI!) |
| **16** | Wave 3 | Tier A | Journal: Sentinel Sovereign Air-Gapped SOC | [Packet](papers/16_journal_sentinel_sovereign_soc.md) | [1p Brief](briefs/16_journal_sentinel_sovereign_soc_collab_brief.pdf) | [PDF (9p)](../thesis_and_preprints/journal_sentinel_sovereign_soc/main.pdf) | Elsevier Computers & Security / JISA (USD 0 Subscription) |
| **17** | Wave 4 | Tier B (Hold Until Wave 1-2 DOIs) | SoK: Projects #0-#6 & Sovereign CPS Synthesis | [Packet](papers/17_sok_projects0_to_6.md) | [1p Brief](briefs/17_sok_projects0_to_6_collab_brief.pdf) | [PDF (6p)](../thesis_and_preprints/sok_projects0_to_6_and_sovereign_cps/main.pdf) | Submit AFTER #01-#10 have preprint DOIs / acceptances (ACM CSUR / IEEE ComST / Elsevier CSR) |
| **18** | Wave 4 | Tier B (Instant DOI Anchor) | Preprint: Industrial Qualification v2 Technical Report (23 pp.) | [Packet](papers/18_preprint_industrial_qualification_v2.md) | [1p Brief](briefs/18_preprint_industrial_qualification_v2_collab_brief.pdf) | [PDF (23p)](../thesis_and_preprints/preprint_industrial_qualification_v2/main.pdf) | Open DOI Preprint (CERN / Zenodo + SSRN) for instant citations |

