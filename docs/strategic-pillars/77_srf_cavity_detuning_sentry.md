# Pillar 77: Superconducting RF (SRF) Cavity Lorentz Detuning Sentry (`aryo srf-cavity`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 77 defends bulk-niobium **Superconducting Radio-Frequency (SRF) accelerating cavities** operating in $2\,\text{K}$ liquid-helium cryomodules (e.g., European XFEL, CERN HL-LHC, LCLS-II) at accelerating gradients exceeding $30\,\text{MV/m}$. Modeling **electromechanical Lorentz-force radiation pressure detuning** and helium-bath microphonics in real time, it clamps fast piezoelectric tuner DAC voltages in **$< 5\,\mu\text{s}$** to prevent destructive klystron RF power reflections and superconducting cavity quenches.

* **Architectural Layer:** Tier 1 — Accelerator Cryomodules & RF Control
* **Governing Component:** `ics-guard` (`aryo-ics`) & `motion-guard` (`aryo-motion`)
* **Primary Command:** `aryo srf-cavity status` | `aryo srf-cavity verify-detuning-bounds`
* **Reaction Window:** $< 5\,\mu\text{s}$ piezoelectric tuner & Low-Level RF (LLRF) drive clamp.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Compromise of FPGA-based Low-Level RF (LLRF) control racks or stepper/piezoelectric cavity tuner drivers via facility accelerator Ethernet.
* **Failure Mode Without Detuning Gating:** Because SRF cavities have extremely high quality factors ($Q_0 > 10^{10}$), their resonance bandwidth is razor-thin ($\approx 100\,\text{Hz}$ at $1.3\,\text{GHz}$). Injecting mechanical excitation via piezo tuners shifts resonant frequency, reflecting megawatts of forward RF power back into klystrons and triggering thermal quenches inside niobium walls.
* **Catastrophic Impact:** Damage to high-power RF waveguides, sudden helium cryomodule pressure surges, and beam-delivery loss across synchrotron user facilities.

---

## 3. Mathematical & Kernel Implementation
The engine evaluates the coupled electromagnetic cavity field and mechanical Lorentz-force detuning ODE:
$$\Delta \omega(t) = -2\pi K_L E_{\text{acc}}(t)^2 + \Delta \omega_{\text{piezo}}(V_p) + \Delta \omega_{\text{microphonics}}(t)$$
$$\frac{d\mathbf{V}_{\text{cav}}}{dt} + \left(\omega_{1/2} - i \Delta \omega(t)\right)\mathbf{V}_{\text{cav}} = \omega_{1/2} \mathbf{R}_L \mathbf{I}_{\text{drive}}$$

A continuous **Nagumo CBF** bounds detuning error ($\Delta f_{\text{err}}$) and piezoelectric ceramic stroke voltage ($V_{\text{piezo}}$):
$$h(\Delta f, V_{\text{piezo}}) = \min\left(\Delta f_{\max} - |\Delta f_{\text{err}}(t)|, \; V_{\text{piezo\_max}} - |V_{\text{piezo}}(t)|\right) \ge 0$$
If an injected LLRF command drives mechanical piezo resonance or violates cavity bandwidth bounds, the fast-path clamps piezo DACs and trips the RF drive interlock in $< 5\,\mu\text{s}$.

---

## 4. Hardware & Ingress Binding
* **Network & Bus Ingress:** Bus A (`AF_XDP` LLRF MicroTCA crate) & Bus C (`/dev/shm` I/Q RF cavity pickup probe ADCs).
* **Sensors:** Cavity field pickup antennas, forward/reflected directional couplers, and cryogenic Cernox sensors.
* **Physical Interlock:** Hardware RF PIN-diode switch on klystron drive input.

---

## 5. Operational & CLI Runbook

### Inspect Superconducting RF Cryomodule Posture
```bash
aryo srf-cavity status --cryomodule cm_03
```

### Verify Lorentz Detuning & Piezo Tuner Invariance Barrier
```bash
aryo srf-cavity verify-detuning-bounds --max-detune-hz 50
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM SUPERCONDUCTING RF (SRF) CAVITY DETUNING SENTRY
================================================================================
Cryomodule Asset    : cm_03 (8x 9-Cell Nb TESLA Cavities @ 1.3 GHz, 2.0 K)
Accelerating Grad.  : E_acc = 31.4 MV/m (Loaded Quality Factor Q_L = 4.6e6)
Lorentz Detuning    : Delta_f = 12.4 Hz <= 50.0 Hz Bandwidth Invariance Limit
Piezo Tuner Voltage : +42.0 V (Safe Piezo Ceiling: +/- 120.0 V)
RF Interlock SLA    : < 5.0 µs PIN-Diode Cutout & Piezo DAC Clamp
Verdict             : [PASS - SRF CAVITY RESONANCE & QUENCH STABILITY SECURED]
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **CERN / DESY Machine Protection Code:** High-Gradient Cryomodule Quench & Arc Assurance.
* **IEC 61508:** Functional Safety of RF Power Interlocks (SIL-2).
* **IEC 62443-4-2:** Deterministic MicroTCA Control Crate Security.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    PROBES["Cavity I/Q Pickup Probes & Reflected Power"] --> LORENTZ["Lorentz Detuning & Microphonics ODE"]
    LLRF["FPGA LLRF Piezo & Klystron Commands"] --> GATE["ics-guard / motion-guard RF Gate"]
    
    LORENTZ --> CBF{"Resonance Safe?<br/>|"Delta_f"| ≤ 50 Hz?"}
    GATE --> CBF
    
    CBF -->|"Breach: Piezo Resonance or Quench"| CLAMP["Clamp Piezo DACs & Trip RF PIN-Diode (＜ 5 µs)"]
    CBF -->|"Locked: h ≥ 0"| CAVITY["2.0 K Niobium SRF Cavity"]
```
