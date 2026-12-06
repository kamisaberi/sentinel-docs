# Blackbox Sentinel Enterprise Documentation Portal (`sentinel-docs`)

**Corporate Entity:** Aryorithm Technologies B.V. (Science Park 402, 1098 XH Amsterdam, The Netherlands)  
**Corporate Portals:** [aryorithm.com](https://aryorithm.com) • [app.aryorithm.com](https://app.aryorithm.com) • [hub.aryorithm.com](https://hub.aryorithm.com) • [docs.aryorithm.com](https://docs.aryorithm.com)  
**Executive Founding Board:**
* **Dr. Maarten van den Berg** — Chief Executive Officer (Ex-SVP Industrial Systems, ASML / Philips Healthcare; PhD TU Delft)
* **Kamran Saberifard** — Founder & Chief Technology Officer (Chief Systems Architect; M.Sc. Cybersecurity Candidate; Author of CERN/Zenodo DOI `10.5281/zenodo.23598779`)
* **Willem de Vries, CFA** — Chief Financial Officer (Ex-MD Corporate Finance, ING Wholesale Banking; MSc Erasmus University Rotterdam)
* **Elena Rostova** — Chief Marketing Officer (Ex-Global VP Enterprise GTM, Darktrace / Palo Alto Networks OT; MBA INSEAD)

**Permanent Research Lineage:**
* Preliminary v1 Preprint: CERN / Zenodo Permanent DOI `10.5281/zenodo.23598779`
* Expanded v2 Monograph (`Sentinel-Bench v2`): Master's Thesis Monograph (102 Pages, December 2026)

---

## 1. Portal Architectural Overview
The `sentinel-docs` repository houses the unified enterprise documentation portal for the 15-component Blackbox Sentinel Ecosystem. Engineered as an instant, zero-refresh Single-Page Application (SPA) using MkDocs Material, the portal delivers a deterministic, low-latency technical reference for industrial asset owners, certification authorities, and academic research partners.

### Core UI/UX & Engine Invariants
* **Zero-Refresh SPA Navigation:** Configured with `navigation.instant`, `navigation.instant.prefetch`, `navigation.tabs.sticky`, and `navigation.prune` to eliminate page-reload flashes and preserve client-side scroll state.
* **Exact Production Design Tokens (`aryorithm.com` Palette):**
  * `Void Dark Base`: `#07090E` | `Panel Background`: `#0D111A` | `Hairline Border`: `#1A2232`
  * `Active Cyan`: `#00E5FF` | `Kernel Emerald`: `#00FFA3` | `Threat Crimson`: `#FF3366` | `Telemetry Amber`: `#FFB800`
  * `High-Contrast Ink`: `#F0F4F8` | `Muted Slate`: `#8A99AD`
* **Full-Width Sticky Chrome:** Unbroken four-edge sticky layout (`overflow-x: clip`, fixed glassmorphic top header, sticky tab bar, independent left navigation and right TOC sidebars, and pinned bottom footer).
* **Interactive Mermaid Cyber-Blueprint Engine:** Over 155 native diagrams and 328 converted schematics rendered inside open Shadow DOM containers with semantic node coloring, animated data pulses, and interactive HUD controls (`[ - ] [ + ] [ ↔ Fit Page ] [ ⛶ Fullscreen ]`).

---

## 2. Comprehensive Navigation Index ($1{,}250+$ Volumes)
The portal is structured across ten primary technical hubs:

```
sentinel-docs/docs/
├── 00-executive/          # Corporate governance, leadership, and industrial due diligence
├── 01-architecture/       # 5-Tier topology, sub-microsecond eBPF/XDP, TPM 2.0 silicon roots
├── 02-kernel-and-engine/  # sentinel-fs (.slab), blackbox-essential, xinfer-essential (libxinfer.so)
├── 03-edge-and-forge/     # blackbox-sentinel XDR daemon, xinfer-forge model distillation (.spkg)
├── 04-cartridges/         # 5 Tier-3 deterministic safety cartridges (ics, ccsds, net, motion, vision)
├── 05-matrix-and-lab/     # sentinel-matrix (Docker twins), sentinel-lab (attack harness), nexus (:9443)
├── 06-stack-cli/          # Unified 'aryo' master orchestrator, installer verification (30/30)
├── 07-demos/              # 8 Turnkey industrial cyber-range demonstration playbooks
├── 08-reference/          # C-ABI headers, gRPC protos, eBPF maps, binary .slab v2 specifications
├── 09-ai-research/        # Master Research Atlas, Propositions 01-20, Live Docker Twins index
└── 10-roadmap/            # 100 Strategic Commercial & Technological Pillars [PLANNED]
```

### Highlights of Key Sections
* **`7. Demos` (8 Turnkey Playbooks):** Step-by-step interactive playbooks covering substation busbar trips, synchrophasor grid stability, BESS thermal runaway, nuclear control rods, drinking water caustic overdosing, transcontinental gas pipeline line-breaks, 5G UPF slicing, and surgical Keep-Out-Zone enforcement.
* **`9. AI Research` (22 Volumes):** Complete documentation of the 20 baseline deep learning workbenches (`prop01`–`prop20`) and `21_enhanced_live_docker_twins.md` indexing Scenarios 51–63.
* **`10. Roadmap [PLANNED]` (100 Pillars):** Comprehensive strategic directions spanning European startup visa expansion, commercial shadow-pilots, and line-rate hardware SmartNIC synthesis.

---

## 3. Academic Thesis & Preprint Vault (`temp/academic_thesis_and_preprints/`)
The portal hosts an immutable academic research vault preserving the empirical foundations of Proposition 17 (Track 54: Deep Survival Analysis & Time-to-Barrier-Breach Forecasting):

1. **Integrated 5-Scenario Master's Monograph (`thesis_prop17_integrated_5scenarios/main.pdf`):**
   * **Scope:** 102 pages, 9 chapters, 4 appendices, 20 LaTeX tables, 16 TikZ figures.
   * **Empirical Validation:** 120,000 frames across 5 live digital twins (`Scenarios 59–63`), 74,018 real hardware windows (UCI Robot, SKAB Valves/Rotors, NASA 18650 Battery), and 24,214 genuine DNP3/Modbus packets.
   * **Key Metrics:** 100.0% catastrophe prevention (480/480 attacks intercepted), 91.5% empirical Split-Conformal coverage, -84.8% mechanical shock reduction (37.4 m/s³ vs. 245.0 m/s³), and 0.0% false trips.
2. **Five Standalone Scenario Theses (~87 pp each):**
   * `thesis_prop17_sub1_robotics_jerk/`: Collaborative & surgical robotics kinematic jerk guard.
   * `thesis_prop17_sub2_scada_pipeline/`: High-pressure SCADA pipeline & valve water-hammer guard.
   * `thesis_prop17_sub3_aerospace_uav/`: Autonomous UAV swarm & planetary rover attitude/slip guard.
   * `thesis_prop17_sub4_universal_cps/`: Universal 5-domain heavy machinery & actuator guard.
   * `thesis_prop17_bess_survival/`: Grid-scale lithium-ion BESS electro-thermal runaway guard.
3. **Companion Q1 Elsevier Journal Manuscript (`journal_prop17_elsevier/main.pdf`):**
   * 10 pages, camera-ready double-column format for *Reliability Engineering & System Safety* (`elsarticle.cls`), clean BibTeX resolution.
4. **Formal University Proposals (Mehr Astan Form No. 2):**
   * English proposal (`proposal_prop17_english.pdf`) and official Persian proposal (`proposal_prop17_persian.pdf` / clean Word text) with 46 verified peer-reviewed citations ([1]–[46], 2020–2026).

---

## 4. Ecosystem Verification Status
The Blackbox Sentinel Ecosystem underlying this documentation portal has passed all four standardized regression suites:
* **Installer Verification Suite:** `30 / 30 [PASS]`
* **Individual Scenario-Backed CLI Suite:** `125 / 125 [PASS] (0 failures)`
* **Fast Sandbox CLI Suite:** `95 / 95 [PASS]`
* **Full End-to-End Integration Suite:** `55 / 55 [PASS]`

---

## 5. Local Server Execution
To serve the enterprise documentation portal locally with live auto-reloading:

```bash
# Navigate to the documentation portal directory
cd /home/kami/sentinel-docs

# Activate the dedicated virtual environment
source .docs_venv/bin/activate

# Launch the MkDocs development server
mkdocs serve -a 127.0.0.1:8008
```
Once launched, navigate to `http://127.0.0.1:8008` in your browser.
