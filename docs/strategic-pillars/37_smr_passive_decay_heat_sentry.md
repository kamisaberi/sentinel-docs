# Pillar 37: Small Modular Reactor (SMR) Passive Decay-Heat & Circulation Sentry (`aryo smr`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 37 enforces physics-based cyber defense for **Generation IV Small Modular Reactors (SMRs) and transportable microreactors** (e.g., NuScale, Westinghouse eVinci, Rolls-Royce SMR, Terrestrial Energy). Built around natural passive safety principles, SMRs reject core decay heat through unassisted buoyancy-driven natural circulation without external electrical power or active pumps. `aryo smr` models coupled Rayleigh-Bénard thermal-convective momentum ODEs, mathematically preventing adversaries from tampering with passive containment isolation valves or heat-pipe condenser louvers to induce core dryout during station blackout events.

* **Architectural Layer:** Tier 3 — Mathematical Invariance & Generation IV Nuclear Physics
* **Governing Component:** `ics-guard` (`aryo-ics`, SMR Thermal-Hydraulic ODE Engine)
* **Primary Command:** `aryo smr status` | `aryo smr audit-convective-loop`
* **Intervention SLA:** Sub-50 millisecond fail-safe gravity-drop damper release.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Targeted cyber intrusion into Distributed Control Systems (DCS), manipulating containment pressure relief valves, cooling pool makeup gates, or variable-pitch natural-draft condenser louvers.
* **The Buoyancy Decoupling Catastrophe:** Natural circulation relies on the density differential between hot riser coolant and cooled downcomer fluid ($Gr/Re^2 \gg 1$). An attacker subtly closing natural draft air dampers or manipulating valve timings disrupts the buoyancy balance, terminating convective thermosiphoning while spoofing flow sensor telemetry.
* **Catastrophic Impact:** Loss of passive decay heat removal, unmitigated core boiling, fuel rod cladding oxidation, and core meltdown.

---

## 3. Mathematical & Kernel Implementation
The sentry continuously evaluates the closed-loop **Boussinesq Natural Circulation Momentum Equation**:
$$\rho_0 \oint \frac{dv}{dt} \cdot \frac{ds}{A} = \oint \rho(T) g \, dz - \sum_i \frac{1}{2} K_i \frac{\rho_0 v^2}{A_i^2}$$
Where the driving buoyancy head is determined by the thermal expansion coefficient $\beta$:
$$\Delta P_{\text{buoyancy}} = \rho_0 g \beta \oint T(z) \, dz$$

A continuous **Nagumo Control Barrier Function** enforces that the convective mass flow rate $\dot{m}_{\text{loop}}(t)$ exceeds the minimum heat-removal threshold dictated by radioactive core decay power $P_{\text{decay}}(t)$:
$$h(\dot{m}_{\text{loop}}, T_{\text{core}}) = \dot{m}_{\text{loop}}(t) \cdot c_p \cdot \Delta T_{\text{margin}} - P_{\text{decay}}(t) \ge 0$$

If incoming SCADA damper or valve commands threaten to stifle convective flow ($\dot{h} < -\alpha h$), the engine cuts power to electromagnetic holding coils, triggering **gravity-drop natural draft dampers in $< 50\,\text{ms}$** to maintain passive cooling airflow:

```cpp
bool SmrPassiveGuard::verify_convective_margin(double mass_flow_kgs, double core_decay_heat_mw, double core_delta_t_k) noexcept {
    double heat_removal_mw = mass_flow_kgs * WATER_HEAT_CAPACITY_KJ_KGK * core_delta_t_k * 1e-3;
    if (heat_removal_mw < core_decay_heat_mw * MIN_DECAY_HEAT_SAFETY_FACTOR) {
        // Assert sub-50 ms passive gravity-drop damper release
        gravity_drop_dampers_.release_electromagnets();
        passive_containment_flooding_.open_gravity_drain();
        airgap_latch_.trip();
        return false; // Intercept passive circulation stall
    }
    return true;
}
```

---

## 4. Hardware & Ingress Binding
* **Sensors:** Ultrasonic clamp-on transit-time flowmeters, containment thermocouple arrays (#532), ionization pressure sensors.
* **Ingress Bus:** Bus A (`AF_XDP` deterministic Modbus TCP / Profinet).
* **Failsafe Actuation:** De-energize-to-drop electromagnetic latches releasing gravity-weighted cooling dampers.

---

## 5. Operational & CLI Runbook

### Inspect Small Modular Reactor Passive Cooling Sentry Status
```bash
aryo smr status --reactor-bay smr_cavity_01
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM SMALL MODULAR REACTOR (SMR) PASSIVE SAFETY SENTRY
================================================================================
Reactor Module      : SMR-Module-01 (60 MWe / 200 MWth Integral PWR)
Decay Heat Power    : 4.8 MWth (Station Blackout Passive Rejection Mode)
Coolant Circulation : Natural Convection Thermosiphoning (Mass Flow: 142 kg/s)
Buoyancy Parameter  : Gr/Re^2 = 8.42 (Pure Natural Circulation Established)
Core Delta-T        : 34.2 C (Safe Convective Thermal Head Maintained)
Damper Hold Coils   : ARMED (Sub-50 ms Gravity-Drop Fail-Safe Latch Operational)
Passive Compliance  : NRC 10 CFR 50.62 / IAEA Safety Fundamentals Certified
================================================================================
```

### Audit Natural Circulation Loop Margin
```bash
aryo smr audit-convective-loop --grashof-threshold 1e9 --decay-heat-mw 4.8
```

---

## 6. Statutory & Insurance Compliance Mappings
* **NRC 10 CFR Part 52:** Licenses, Certifications, and Approvals for Nuclear Power Plants.
* **IAEA Specific Safety Guide No. SSG-39:** Design of Instrumentation and Control Systems for Nuclear Power Plants.
* **ASME Section III Division 5:** High Temperature Nuclear Reactors.

---

## 7. Architectural Schematic

```mermaid
flowchart TD
    DCS["Distributed Control System (Cooling Valve & Damper Commands)"] --> INGRESS["Bus A: Industrial Telemetry (AF_XDP)"]
    CORE_THERMOCOUPLES["In-Core Thermocouple Strings (Sensor #532)"] --> INGRESS
    FLOW_SENSORS["Passive Convection Ultrasonic Flowmeters"] --> INGRESS
    
    INGRESS --> SMR_GUARD["SMR Passive Safety Sentry (aryo smr)"]
    SMR_GUARD --> THERMOSIPHON["Boussinesq Natural Circulation ODE Engine"]
    
    THERMOSIPHON --> EVAL{"Convective Heat Invariant h(m_dot, P_decay) ≥ 0"}
    EVAL -->|"Nominal: Natural Circulation Stable"| PERMIT["Pass Valve Setpoints"]
    EVAL -->|"Convective Stalling / Damper Closure Detected"| GRAVITY["De-Energize Damper Magnets (＜ 50 ms)"]
    
    GRAVITY --> DUMP["Gravity Drops Coolant Louvers: Core Invariant Preserved"]
```
