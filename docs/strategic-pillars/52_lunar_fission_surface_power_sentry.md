# Pillar 52: Lunar Surface Nuclear Fission Power (Kilopower / FSP) Thermal-Stirling Sentry (`aryo lunar-fission`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 52 protects autonomous extraterrestrial **nuclear fission surface power reactors** (e.g., NASA/DoE Fission Surface Power, Kilopower KRUSTY, $40\,\text{kWe}$ continuous output) engineered to sustain lunar and Martian habitats through 14-day lunar nights ($-180^\circ\text{C}$ to $+120^\circ\text{C}$ ambient swings). It models capillary sodium-potassium (NaK) liquid-metal heat pipes and closed-loop Stirling engine thermodynamics, preventing adversarial control-drum jamming or alternator load-shedding from causing liquid-metal freeze-up or core thermal runaway.

* **Architectural Layer:** Tier 3 — Mathematical Invariance & Planetary Systems
* **Governing Component:** `ccsds-guard` (`aryo-aerospace`) & `ics-guard` (`aryo-ics`)
* **Primary Command:** `aryo lunar-fission status` | `aryo lunar-fission audit-heatpipe-flux`
* **Reaction Window:** $< 15\,\text{ms}$ radial beryllium reflector spring-ejection scram.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Compromised cislunar CCSDS 133 telecommands targeting reactor control-drum stepper motors or Stirling power-conversion alternator bus controllers.
* **Failure Mode Without Thermal-Stirling Gating:** During full-power operation ($1{,}100\,\text{K}$), abruptly disconnecting electrical alternator loads stalls Stirling piston stroke heat extraction, driving core temperatures above uranium-molybdenum alloy limits. Conversely, over-cooling during lunar night freezes NaK heat pipes, blocking decay-heat removal.
* **Catastrophic Impact:** Permanent loss of habitat life-support electricity during the 336-hour lunar night or core structural breach on the lunar surface.

---

## 3. Mathematical & Kernel Implementation
The engine solves coupled capillary heat-pipe vapor-pressure limits and Stirling thermodynamic PV-cycle equations:
$$Q_{\text{cap\_max}}(T) = \frac{2\sigma(T) \cos\theta}{r_{\text{eff}}} \cdot \frac{\rho_l h_{fg} K A_w}{\mu_l L_{\text{eff}}}, \qquad P_{\text{Stirling}} = \oint P(V, \theta_{\text{phase}})\,dV$$

A continuous **Nagumo CBF** enforces thermal invariance across both extreme bounds ($T_{\text{freeze}} < T_{\text{NaK}} < T_{\text{melt\_limit}}$):
$$h(T_{\text{core}}, \theta_{\text{phase}}) = \min\left(T_{\text{core}} - T_{\text{freeze}}, \; T_{\text{max}} - T_{\text{core}}\right) \ge 0$$
If an adversarial command decouples the Stirling alternator load without simultaneously inserting negative reactivity, the engine triggers mechanical radial beryllium-oxide (BeO) reflector spring-ejection latches in $< 15\,\text{ms}$, passively dropping the reactor subcritical.

---

## 4. Hardware & Ingress Binding
* **Network & Bus Ingress:** SpaceVPX / CCSDS 133 telecommand link (Bus A) & Bus B (`AF_CAN` Stirling alternator controller).
* **Sensors:** Radiation-hardened Type-K/Type-C thermocouples, Stirling linear alternator phase encoders, and neutron flux fission chambers.
* **Physical Interlock:** Dual-redundant spring-loaded BeO reflector release solenoids.

---

## 5. Operational & CLI Runbook

### Inspect Lunar Fission Surface Power Reactor Status
```bash
aryo lunar-fission status --reactor-skid fsp_unit_01
```

### Audit Liquid-Metal Heat-Pipe Flux & Stirling Load Balance
```bash
aryo lunar-fission audit-heatpipe-flux --max-core-temp-k 1150 --stirling-load-kw 40.0
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM LUNAR FISSION SURFACE POWER (FSP) THERMAL-STIRLING SENTRY
================================================================================
Reactor Skid        : fsp_unit_01 (40 kWe Continuous | Lunar South Pole)
Core Temperature    : 1,074.2 K (Safe Envelope: 400 K - 1,150 K)
NaK Heat-Pipe Flux  : 72.4% of Capillary Limit (Zero Dry-Out / Zero Freeze)
Stirling Alternators: 4/4 Synchronized (Phase Angle: 90.0 deg | Load: 40.0 kW)
Reflector Scram Gate: ARMED (Mechanical Spring-Ejection < 15 ms)
Verdict             : [PASS - LUNAR NIGHT LIFE-SUPPORT POWER SECURED]
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **NASA-STD-8719.24:** Nuclear Safety Requirements for Space Flight Systems.
* **IAEA Safety Framework:** Nuclear Power Source Applications in Outer Space.
* **CCSDS 133.0-B-2:** Authenticated Space Packet Telecommand Security.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    TC["CCSDS 133 Uplink Telecommands"] --> AUTH["ccsds-guard SDLS & Anti-Replay Gate"]
    HEAT["NaK Heat-Pipe & Core Thermocouples"] --> ODE["Capillary Heat-Pipe & Stirling PV Solver"]
    
    AUTH --> CBF{"Thermal Barrier<br/>T_freeze ＜ T_core ＜ T_max?"}
    ODE --> CBF
    
    CBF -->|"Breach: Load Drop or Core Excursion"| SCRAM["Release BeO Reflector Spring Latches (＜ 15 ms)"]
    CBF -->|"Nominal: h ≥ 0"| HABITAT["40 kWe Lunar Habitat Microgrid"]
```
