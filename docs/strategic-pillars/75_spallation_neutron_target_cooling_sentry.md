# Pillar 75: High-Flux Spallation Neutron Target Cooling Sentry (`aryo spallation`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 75 protects multi-megawatt **high-flux neutron spallation research facilities** (such as the European Spallation Source / ESS in Lund and SNS Oak Ridge) where $2\,\text{GeV}$ proton linac pulses ($5\,\text{MW}$ average beam power) strike rotating liquid-mercury or helium-cooled tungsten target wheels. Synchronizing optical wheel-rotation encoders and coolant mass-flow transmitters with accelerator timing networks, it triggers fast magnetic beam-extraction kickers in **$< 500\,\text{ns}$** if target rotation slows or coolant flow drops, preventing instantaneous heavy-metal target vaporization.

* **Architectural Layer:** Tier 1 — High-Energy Particle Accelerator & Target Protection
* **Governing Component:** `ics-guard` (`aryo-ics`) & `motion-guard` (`aryo-motion`)
* **Primary Command:** `aryo spallation status` | `aryo spallation verify-rotation-beam-interlock`
* **Reaction Window:** $< 500\,\text{ns}$ proton linac kicker extraction / RFQ beam inhibit.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Cyber compromise of helium circulator VFDs, target-wheel servo drives, or accelerator master timing generators via facility control networks.
* **Failure Mode Without Synchronized Target Gating:** Each $2.86\,\text{ms}$ proton pulse deposits over $350\,\text{kJ}$ into a single tungsten brick sector. Continuous rotation ($25\,\text{RPM}$) distributes this thermal spike across 36 sectors while pressurized helium removes the heat. Stopping target rotation or dropping helium flow while proton pulses continue vaporizes solid tungsten within two pulses.
* **Catastrophic Impact:** Explosive breach of the spallation target monolith, intense radioactive spallation product aerosol release, and multi-year facility shutdown.

---

## 3. Mathematical & Kernel Implementation
The engine couples proton pulse energy deposition ($E_{\text{pulse}}$) with rotating target wheel angular velocity ($\omega$) and convective helium mass flow ($\dot{m}_{\text{He}}$):
$$\Delta T_{\text{sector}}(t) = \frac{E_{\text{pulse}}}{\rho_W c_{p,W} V_{\text{hit}}}, \qquad q_{\text{removed}} = \dot{m}_{\text{He}} c_{p,\text{He}} \Delta T_{\text{He}}$$

A continuous **Nagumo CBF** enforces strict synchronization between beam pulse authorization ($P_{\text{beam\_enable}}$) and target mechanical/thermal readiness:
$$h(\omega, \dot{m}_{\text{He}}) = \min\left(\omega(t) - \omega_{\min}, \; \dot{m}_{\text{He}}(t) - \dot{m}_{\min}\right) \ge 0$$
If target wheel encoders report $\omega < \omega_{\min}$ or helium mass flow drops below $\dot{m}_{\min}$, the kernel fast-path drops the hardware RF Quadrupole (RFQ) chopper permit and fires beam-dump kickers in $< 500\,\text{ns}$.

---

## 4. Hardware & Ingress Binding
* **Network & Sensor Ingress:** Bus A (`AF_XDP` EPICS / White Rabbit timing network) & Bus C (`/dev/shm` optical wheel encoders & Venturi helium flowmeters).
* **Physical Interlock:** Direct fiber-optic Machine Protection System (MPS) beam-inhibit line to the proton source RFQ chopper.

---

## 5. Operational & CLI Runbook

### Inspect Rotating Tungsten Target & Helium Loop Status
```bash
aryo spallation status --target-wheel ess_tungsten_01
```

### Verify Target Wheel Rotation & Beam-Pulse Interlock
```bash
aryo spallation verify-rotation-beam-interlock --min-rpm 25.0
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM HIGH-FLUX SPALLATION NEUTRON TARGET COOLING SENTRY
================================================================================
Target Assembly     : ess_tungsten_01 (Rotating 36-Sector Tungsten Wheel)
Linac Beam Power    : 5.0 MW @ 2.0 GeV (14 Hz Pulse Repetition)
Wheel Angular Speed : 25.4 RPM >= 25.0 RPM Sector-Distribution Floor
Helium Coolant Flow : 3.05 kg/s @ 1.1 MPa (Peak Sector Temp: 412 C Safe)
Beam Kicker Gate    : ARMED (RFQ Chopper & Fast Extraction < 500 ns)
Verdict             : [PASS - TARGET THERMAL & MECHANICAL ENVELOPE SECURED]
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **EU / SSM Radiation Safety Code:** High-Power Spallation Monolith Containment Assurance.
* **IEC 61508:** Functional Safety of Accelerator Machine Protection Systems (SIL-3).
* **IEC 62443-4-2:** SL-4 Deterministic Timing & PLC Isolation.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    ENC["Optical Wheel Encoders & Helium Flowmeters'] --> THERMAL['Sector Energy & Convective Cooling Solver"]
    TIMING["White Rabbit Linac Beam Pulse Trigger'] --> GATE['ics-guard / motion-guard MPS Gate"]
    
    THERMAL --> CBF{"Target Safe?<br/>RPM ≥ 25 & Flow_He ≥ min?"}
    GATE --> CBF
    
    CBF -->|"Breach: Wheel Stall or Coolant Loss"| KICK["Inhibit RFQ Chopper & Fire Kicker (＜ 500 ns)"]
    CBF -->|"Synchronized: h ≥ 0"| TARGET["2 GeV / 5 MW Tungsten Target Wheel"]
```
