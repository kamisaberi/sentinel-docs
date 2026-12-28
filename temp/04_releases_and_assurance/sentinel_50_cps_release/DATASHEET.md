# Datasheet for Dataset: `Sentinel-50-CPS` (v1.0.0)
*Structured in strict accordance with Gebru et al., "Datasheets for Datasets" (Communications of the ACM, 2021).*

---

## 1. Motivation
* **Purpose:** `Sentinel-50-CPS` was created to bridge the "Reality Gap" in cyber-physical systems (CPS) and industrial control systems (ICS) security research, where models are traditionally benchmarked on static offline tables rather than coupled physical differential equations and wire-level protocols.
* **Creators & Funding:** Engineered and curated by **Kamran Saberifard** (CTO) and **Aryorithm Technologies B.V.** (Science Park 402, 1098 XH Amsterdam, The Netherlands), anchored to foundational preprint DOI `10.5281/zenodo.23598779` | **14-D Sentinel Paper (SSRN):** https://dx.doi.org/10.2139/ssrn.7753821.
* **Open-Benchmarks / Closed-Enforcement Boundary:** This release publishes **only** reproducible benchmark traces, physical telemetry tables, and binary `.slab` / `.pcap` evaluation corpora. Proprietary C++20/eBPF kernel enforcement cartridges (`ics-guard`, `ccsds-guard`, `net-guard`, `motion-guard`, `vision-guard`) remain closed-source commercial IP.

---

## 2. Composition
* **Instances:** Multi-domain time-series telemetry (`.csv`), link-layer Ethernet/IPv4/OT packet captures (`.pcap` / `.pcapng`), and zero-copy `.slab` (`0x534C4142`) tensor vaults spanning **13 live multi-container Docker digital twins (`Scenarios 51–63`)** plus deduplicated external real-world traces:
  * **Industrial OT & SCADA (`ics`):** Substation IEC 60870-5-104, 570-sensor coupled water distribution, BESS thermal runaway, motorized valve water-hammer, and authentic `TRITON` (`896` `pcapng` packets), `DNP3`, `ModbusTCP`, and `SKAB` physical loops.
  * **Aerospace & Autonomous Swarms (`ccsds`):** UAV swarm kinematics and telemetry trajectories.
  * **5G Telecom & Raw L2 (`net`):** 5G UPF GTP-U slice flood telemetry.
  * **Robotics & Cross-Bus (`motion` + `vision`):** 4-bus surgical/endoscopic deception streams and EtherCAT/S7Comm traces.
  * **Battery Degradation (`nasa`):** NASA Ames PCoE 18650 Li-Ion discharge cycles.
* **Labels & Ground Truth:** Each `.csv` includes `timestamp_ns`, domain sensor channels, binary/multi-class `label`, and formal Control Barrier Function (`cbf_h`, `cbf_derivative`) ground truth.

---

## 3. Collection Process
* **Live Twin Acquisition:** Generated inside isolated `/24` Docker bridge networks (`10.240.151–163.0/24`) using coupled Fourth-Order Runge-Kutta (RK4) physical ODE simulators (`core/physics_ode_simulators.py`) and `core/artifact_bootstrapper.py`.
* **External Real Corpora:** Standardized and verified alongside authentic `TRITON` (`pcapng`), `DNP3`, `Modbus`, `IEC 104`, `EtherCAT`, `SKAB`, and `NASA 18650` captures.
* **Privacy & PII:** Contains **zero** personally identifiable information (PII); all network addresses belong to isolated RFC 1918 / `10.240.x.0/24` synthetic lab subnets or sanitized public academic captures.

---

## 4. Preprocessing, Cleaning & Integrity
* **Cryptographic Provenance:** Every file in the release is indexed in `MANIFEST.json` with its exact byte length, verified binary magic header (`SLAB_OK`, `LIBPCAP_OK`, `PCAPNG_OK`, `CSV_UTF8`), and **SHA-256** digest.

---

## 5. Uses & Distribution
* **Recommended Uses:** Benchmarking out-of-distribution (OOD) detection, amortized explainable AI (XAI) across high-dimensional coupled sensors, survival Time-to-Barrier-Breach ($\text{TTB}$) prediction, and Control Barrier Function (CBF) safety verification.
* **License:** Distributed under **Creative Commons Attribution 4.0 International (CC-BY-4.0)**.
* **Dual-Use Safeguard:** Packet traces contain defensive evaluation payloads only and exclude weaponized zero-day exploit droppers.

---

## 6. Maintenance
* **Maintainer:** Aryorithm Technologies B.V. (`https://aryorithm.com` | `https://docs.aryorithm.com`).
* **Versioning:** Semantic versioning (`v1.0.0`); future expansions (`Scenarios 64–66`) will increment minor versions cleanly on Zenodo and HuggingFace Datasets.