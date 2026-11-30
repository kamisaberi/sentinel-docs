# Pillar 87: Freight Train Electronically Controlled Pneumatic (ECP) Brake Sentry (`aryo ecp-train`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 87 defends heavy **bulk mineral and chemical freight trains** exceeding 3 kilometers in length and $20{,}000\,\text{tons}$ operating **Electronically Controlled Pneumatic (ECP)** trainline braking buses. Modeling distributed longitudinal pneumatic pipe propagation and coupler draft/buff forces across 180+ railcars in real time, it intercepts malicious brake-inhibit frames or asymmetric car braking commands, triggering uniform emergency full-service propagation in **$< 50\,\text{ms}$** to prevent coupler knuckle fractures and kinetic derailments.

* **Architectural Layer:** Tier 2 — Heavy Freight Rail & Longitudinal Kinematics
* **Governing Component:** `motion-guard` (`aryo-motion`) & `ics-guard` (`aryo-ics`)
* **Primary Command:** `aryo ecp-train status` | `aryo ecp-train verify-trainline-invariance`
* **Reaction Window:** $< 50\,\text{ms}$ uniform trainline emergency pneumatic dump.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** RF End-of-Train (EOT) telemetry spoofing or malware injected onto the locomotive Intra-Train Communication (ITC) powerline bus (AAR S-4200).
* **Failure Mode Without Longitudinal Gating:** Unlike conventional sequential air waves, ECP fires electronic braking commands simultaneously to all cars. If an attacker selectively suppresses braking on the rear 90 cars while applying full emergency brakes on the lead 90 cars, massive compressive "buff" forces buckle mid-train cars off the rails.
* **Catastrophic Impact:** High-energy kinetic derailments of hazardous chemical tank cars across bridges, tunnels, and populated corridors.

---

## 3. Mathematical & Kernel Implementation
The engine evaluates coupled 1D longitudinal multi-body train dynamics across $N_{\text{cars}}$ connected by nonlinear viscoelastic draft gears:
$$m_i \ddot{x}_i = F_{\text{coupler}, i}(x_{i-1}-x_i) - F_{\text{coupler}, i+1}(x_i-x_{i+1}) - F_{\text{brake}, i}(P_{\text{cyl}, i}) - F_{\text{grade}, i}$$

Verifying continuous ECP beacon acknowledgments from every Car Control Device (CCD) along the trainline, a **Control Barrier Function** enforces uniform longitudinal braking symmetry and coupler structural margins:
$$h(F_{\text{coupler}}, \Delta P_{\text{ECP}}) = \min\left(F_{\text{knuckle\_yield}} - \max_i |F_{\text{coupler}, i}|, \; \Delta P_{\text{tol}} - \max_i |P_{\text{cmd}} - P_{\text{car}, i}|\right) \ge 0$$
If an unauthorized trainline message commands asymmetric car braking or drops CCD heartbeats below quorum, the fast-path vents the main pneumatic brake pipe at both Head-of-Train and End-of-Train in $< 50\,\text{ms}$.

---

## 4. Hardware & Ingress Binding
* **Network & Bus Ingress:** Bus A (`AF_XDP` AAR S-4200 ECP powerline Ethernet bridge) & Bus B (`AF_CAN` locomotive brake controller).
* **Sensors:** Piezoelectric coupler force pins, per-car reservoir pressure transducers, and track gradient GPS/IMU beacons.
* **Physical Interlock:** Failsafe pneumatic vent valve on the locomotive equalizing reservoir.

---

## 5. Operational & CLI Runbook

### Inspect Heavy Freight Train ECP Consist Status
```bash
aryo ecp-train status --consist ore_train_20k
```

### Verify Longitudinal Coupler Force & Trainline Symmetry Barrier
```bash
aryo ecp-train verify-trainline-invariance --cars 180 --pipe-psi 90
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM FREIGHT TRAIN ECP BRAKE & COUPLER FORCE SENTRY
================================================================================
Train Consist       : ore_train_20k (180 Cars | 22,400 Tons | Length: 2.9 km)
ECP Trainline Bus   : 230 V DC Powerline (180/180 CCDs Synchronized)
Brake Pipe Pressure : 90.0 psi (Reservoir Charge Nominal Across All Cars)
Peak Coupler Force  : 1,120 kN <= 2,200 kN Grade-E Knuckle Yield Limit
Emergency Vent SLA  : < 50 ms Dual-End Uniform Pneumatic Propagation
Verdict             : [PASS - LONGITUDINAL TRAINLINE INVARIANCE VERIFIED]
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **AAR S-4200:** Electronically Controlled Pneumatic (ECP) Cable-Based Brake Systems.
* **US FRA 49 CFR Part 232:** Brake System Safety Standards for Freight Trains.
* **CENELEC EN 50126 / EN 50129:** SIL-4 Railway Braking Safety Assurance.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    CCD["180x Car Control Devices (Pressure & Force)"] --> LONG["Longitudinal Multi-Body Coupler ODE"]
    LOCO["Head-End Locomotive Brake Commands"] --> GATE["motion-guard / ics-guard Rail Gate"]
    
    LONG --> CBF{"Trainline Safe?<br/>F_coupler ＜ Yield & Uniform?"}
    GATE --> CBF
    
    CBF -->|"Breach: Asymmetric Brake Spoof"| DUMP["Vent Main Brake Pipe Both Ends (＜ 50 ms)"]
    CBF -->|"Synchronized: h ≥ 0"| BRAKES["Uniform 180-Car ECP Actuation"]
```
