# Aryorithm Technologies B.V. — Master Documentation Portal (`sentinel-docs`)

**Corporate Entity:** Aryorithm Technologies B.V. (Science Park 402, Amsterdam, The Netherlands | Besloten Vennootschap)  
**Web Ecosystem:** [aryorithm.com](https://aryorithm.com) • [app.aryorithm.com](https://app.aryorithm.com) • [hub.aryorithm.com](https://hub.aryorithm.com) • [docs.aryorithm.com](https://docs.aryorithm.com)  
**Permanent Research Lineage:** CERN / Zenodo Permanent DOI [`10.5281/zenodo.23598779`](https://doi.org/10.5281/zenodo.23598779)  
**Executive Founding Board:**
* **Chief Executive Officer (CEO):** Dr. Maarten van den Berg (Ex-SVP Industrial Systems, ASML / Philips Healthcare; PhD TU Delft)
* **Chief Technology Officer (CTO):** Kamran Saberifard (Founder & Chief Systems Architect; M.Sc. Cybersecurity Candidate; CERN/Zenodo Author)
* **Chief Financial Officer (CFO):** Willem de Vries, CFA (Ex-MD Corporate Finance, ING Wholesale Banking; MSc Erasmus University Rotterdam)
* **Chief Marketing Officer (CMO):** Elena Rostova (Ex-Global VP Enterprise GTM, Darktrace / Palo Alto Networks OT; MBA INSEAD)

---

## 1. Enterprise Portal Architecture & UX Engine

The `sentinel-docs` repository houses the unified documentation and architectural governance portal for the 15-component **Blackbox Sentinel Ecosystem**. Built on MkDocs Material, the portal operates as a zero-refresh Single-Page Application (SPA) designed to meet institutional due diligence and academic defense standards:

* **Zero-Refresh SPA Chrome:** Fully leverages `navigation.instant`, `navigation.instant.prefetch`, `navigation.tabs.sticky`, `navigation.prune`, and `overflow-x: clip` across all four edges (sticky glassmorphic header, top navigation bar, sticky dual sidebars, and pinned bottom footer).
* **Production Design Tokens:** Exact synchronization with `aryorithm.com` dark mode palette (`#07090E` Void, `#0D111A` Panel, `#1A2232` Hairline, `#00E5FF` Active Cyan, `#00FFA3` Kernel Emerald, `#FF3366` Threat Crimson, `#FFB800` Telemetry Amber, `#F0F4F8` Ink, and `#8A99AD` Muted).
* **Interactive Shadow-DOM Mermaid HUD:** Custom cyber-blueprint engine unlocking shadow DOMs across 155+ architectural diagrams with semantic node coloring, animated data-pulse edges, and an interactive HUD (`[ - ] [ + ] [ ↔ Fit Page ] [ ⛶ Fullscreen ]`).

---

## 2. Comprehensive Volume Index ($1{,}250+$ Volumes)

The portal indexes over **$1{,}250$ technical and operational volumes** structured across ten primary pillars:

1. **Executive Governance & Corporate Identity:** Corporate charter, board governance, technical invariants, and enterprise risk controls.
2. **Architecture & Invariants:** Sub-microsecond eBPF/XDP drops (`< 0.84 µs`), line-rate multi-queue `AF_XDP` RSS ingestion (`10.25M–41.84M EPS`), sub-$30\,\text{ns}$ zero-allocation CBF gates, and physical TPM 2.0 silicon roots (PCRs 0, 2, 10).
3. **Core Platform Components (Tiers 1–2):** Architectural blueprints for `sentinel-fs` (immutable `.slab` vaults), `blackbox-essential` (eBPF core), `xinfer-essential` (`libxinfer.so` C++20 runtime), `blackbox-sentinel` (host XDR agent), and `xinfer-forge` (distillation & `.spkg` vaccines).
4. **Deterministic Domain Safety Cartridges (Tier 3):** Nanosecond execution specifications for `ics-guard` ($12.05\,\text{ns}$), `ccsds-guard` ($26.73\,\text{ns}$), `net-guard` ($11.90\,\text{ns}$), `motion-guard` ($14.02\,\text{ns}$), and `vision-guard` ($16.36\,\text{ns}$).
5. **Cyber-Range & Multi-Container Engines (Tier 4):** Documentation for `sentinel-matrix` (isolated `10.240.x.0/24` scenario engine), `sentinel-lab` (calibrated attack harness), and `sentinel-nexus` (fleet telemetry aggregator on port `:9443`).
6. **Operational Runbooks & Production Deployment:** Turnkey installation, zero-downtime upgrades, hardware sizing (OpenVINO, TensorRT, RKNN), and network topologies.
7. **Demonstration Playbooks (`7. Demos`):** Eight end-to-end turnkey playbooks demonstrating live cyber-attack containment across substations, water plants, UAV swarms, surgical robots, and 5G slices.
8. **Empirical Benchmarks:** Complete regression records across the 30/30 installer, 125/125 scenario CLI, 95/95 sandbox CLI, and 55/55 full E2E test suites.
9. **AI Research Atlas (`9. AI Research`):** 22 comprehensive volumes detailing the Master Research Atlas, 20 baseline deep-learning propositions, and the verified multi-container digital twins (`Scenarios 51–63`).
10. **Strategic Product Roadmap (`10. Roadmap [PLANNED]`):** 100 numbered technical milestones spanning quantum-resistant TLS, SmartNIC hardware offload, and autonomous safety certificates.

---

## 3. Academic Thesis, Preprint & Journal Vault (`temp/`)

Under `temp/academic_thesis_and_preprints/`, the repository preserves the complete, defense-ready scholarly deliverables for Proposition 17 (Track 54: Deep Survival Analysis & Time-to-Barrier-Breach $\text{TTB}$ Hazard Forecasting):

* **The 102-Page Master Monograph (`thesis_prop17_integrated_5scenarios/main.pdf`):** Nine chapters, four appendices, $20$ LaTeX tables, $16$ PGFPlots/TikZ figures, formal GSN safety case, and Stage 8 world-impact analysis proving **$100.0\%$ catastrophe prevention** ($480/480$ attacks), **$91.5\%$ empirical Split-Conformal coverage**, **$-84.8\%$ jerk reduction**, and **$0.0\%$ false trips**.
* **Five Dedicated Scenario Theses (~87 pp each):**
  * `thesis_prop17_sub1_robotics_jerk/`: Collaborative & Surgical Robotics Kinematic Jerk Guard (`Scenario 60`).
  * `thesis_prop17_sub2_scada_pipeline/`: High-Pressure SCADA Pipeline & Valve Water-Hammer Guard (`Scenario 61`).
  * `thesis_prop17_sub3_aerospace_uav/`: Autonomous UAV Swarm & Rover Attitude/Slip Guard (`Scenario 62`).
  * `thesis_prop17_sub4_universal_cps/`: Universal Multi-Domain Heavy Machinery & Actuator Guard (`Scenario 63`).
  * `thesis_prop17_bess_survival/`: Grid-Scale Li-Ion BESS Electro-Thermal Runaway Guard (`Scenario 59`).
* **Companion Q1 Elsevier Journal Article (`journal_prop17_elsevier/main.pdf`):** 10-page camera-ready double-column manuscript formatted for *Reliability Engineering & System Safety* (`elsarticle.cls`).
* **University Thesis Proposals:** Official M.Sc. proposal for Mehr Astan Institute (Form No. 2) in English (`proposal_prop17_english.pdf`) and formal academic Persian (`proposal_prop17_persian.pdf` / plain Word text).
* **PRISMA 2020 Bibliographic Corpus:** 46 consecutively numbered peer-reviewed articles ([1]–[46], 2020–2026) across Elsevier and IEEE with active DOI links.

---

## 4. Local Deployment & Build Verification

The documentation portal is served locally using Python 3 within the `.docs_venv` virtual environment:

```bash
# Launch the live zero-refresh documentation server on port 8008
cd /home/kami/sentinel-docs
source .docs_venv/bin/activate
mkdocs serve -a 127.0.0.1:8008

# Execute strict syntax and link verification
mkdocs build --strict
```
```

---

### Step 2: Content for `/home/kami/sentinel-research-workbench/README.md`

Save the complete standalone markdown below into `/home/kami/sentinel-research-workbench/README.md`.
