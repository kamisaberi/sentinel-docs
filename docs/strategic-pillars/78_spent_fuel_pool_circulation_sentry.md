# Pillar 78: Nuclear Spent-Fuel Pool Passive Natural Circulation Sentry (`aryo spent-fuel`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 78 safeguards nuclear **Spent-Fuel Pools (SFPs)** and Independent Spent Fuel Storage Installations (ISFSIs) housing thousands of high-decay-heat irradiated reactor fuel assemblies submerged under protective water shielding. Evaluating **transient pool energy and boiling void-fraction ODEs** against ultrasonic water-level and hydrogen recombiner telemetry, it guarantees minimum water submergence ($h_{\text{water}} \ge 7.0\,\text{m}$) and actuates gravity-fed emergency make-up tanks in **$< 2\,\text{seconds}$**, eliminating Zircaloy cladding oxidation and hydrogen explosions.

* **Architectural Layer:** Tier 3 — Mathematical Invariance & Legacy Nuclear Containment
* **Governing Component:** `ics-guard` (`aryo-ics`)
* **Primary Command:** `aryo spent-fuel status` | `aryo spent-fuel audit-decay-heat-margin`
* **Reaction Window:** $< 2\,\text{seconds}$ emergency make-up valve actuation & pump isolation.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Compromise of balance-of-plant cooling heat-exchanger PLCs via Modbus TCP / S7Comm (`:502` / `:102`) to covertly open drain/siphon valves or throttle closed-loop service water pumps while masking pool level telemetry.
* **Failure Mode Without Circulation Gating:** If spent-fuel pool cooling is interrupted or water drains below assembly tops, water reaches saturation boiling ($100^\circ\text{C}$), exposing Zircaloy fuel cladding to steam. Above $800^\circ\text{C}$, an exothermic zirconium-water reaction generates massive volumes of explosive hydrogen gas.
* **Catastrophic Impact:** Zircaloy cladding fire, hydrogen detonation inside reactor buildings, and widespread atmospheric radionuclide release.

---

## 3. Mathematical & Kernel Implementation
The engine integrates pool thermal inertia, decay heat power $Q_{\text{decay}}(t)$, evaporation mass loss, and heat-exchanger rejection:
$$\rho V(h) c_p \frac{dT_{\text{pool}}}{dt} = Q_{\text{decay}}(t) - \dot{m}_{\text{cool}} c_p (T_{\text{pool}} - T_{\text{HX}}) - \dot{m}_{\text{evap}} h_{fg}$$

A continuous **Nagumo CBF** enforces simultaneous thermal subcooling and minimum radiation-shielding water depth:
$$h(T_{\text{pool}}, z_{\text{water}}) = \min\left(T_{\text{boil\_margin}} - T_{\text{pool}}(t), \; z_{\text{water}}(t) - 7.0\,\text{m}\right) \ge 0$$
If an adversarial valve command attempts to open drain lines or drops cooling capacity such that $h < 0$ is approached, the fast-path locks drain isolation valves and opens passive gravity-fed borated make-up tanks in $< 2\,\text{s}$.

---

## 4. Hardware & Ingress Binding
* **Network Ingress:** Bus A (`AF_XDP` Modbus TCP `:502` & Siemens S7Comm `:102`).
* **Sensors:** Redundant guided-wave radar & ultrasonic pool level sensors, RTD pool temperature grids, and passive autocatalytic recombiner (PAR) hydrogen monitors.
* **Physical Interlock:** Failsafe DC battery-backed solenoid actuators on gravity-fed borated water reserves.

---

## 5. Operational & CLI Runbook

### Inspect Nuclear Spent-Fuel Pool Thermal & Level Posture
```bash
aryo spent-fuel status --pool-bay sfp_unit_02
```

### Audit Pool Decay-Heat Rejection & Water Submergence Margin
```bash
aryo spent-fuel audit-decay-heat-margin --pool-temp-c 42.0
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM NUCLEAR SPENT-FUEL POOL CIRCULATION & LEVEL SENTRY
================================================================================
Pool Bay Asset      : sfp_unit_02 (1,240 Irradiated Fuel Assemblies | 4.8 MWth)
Pool Water Level    : 11.42 m >= 7.00 m Minimum Shielding & Cooling Submergence
Bulk Temperature    : 34.8 C (Audit Reference: 42.0 C | Time-to-Boil: > 72 hrs)
Hydrogen Conc.      : 0.00% Vol (Passive Recombiners Ready | Zero Zircaloy Risk)
Make-Up Interlock   : ARMED (Gravity Borated Reserve < 2.0 s Actuation)
Verdict             : [PASS - PASSIVE COOLING & CONTAINMENT INVARIANT VERIFIED]
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **IAEA SSR-2/1:** Safety of Nuclear Power Plants (Spent Fuel Pool Cooling & Level Monitoring).
* **US NRC 10 CFR 50.155:** Mitigation of Beyond-Design-Basis Events (Spent Fuel Pool Instrumentation).
* **IEC 61513:** Safety-Class Nuclear I&C Systems.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    LEVEL["Ultrasonic Level & Pool RTD Grids"] --> ODE["Decay-Heat & Evaporation Mass-Balance Solver"]
    PLC["Drain Valve & HX Pump Commands"] --> GATE["ics-guard Nuclear Pool Gate"]
    
    ODE --> CBF{"Pool Safe?<br/>Depth ≥ 7.0m & Subcooled?"}
    GATE --> CBF
    
    CBF -->|"Breach: Siphon Drain or HX Loss"| MAKEUP["Lock Drain Valves & Open Gravity Make-Up (＜ 2 s)"]
    CBF -->|"Nominal: h ≥ 0"| POOL["Submerged Spent Fuel Assemblies"]
```
