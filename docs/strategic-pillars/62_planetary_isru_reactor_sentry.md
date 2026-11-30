# Pillar 62: Planetary In-Situ Resource Utilization (ISRU) Bi-Propellant Reactor Sentry (`aryo isru`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 62 safeguards autonomous extraterrestrial **In-Situ Resource Utilization (ISRU) chemical plants** (e.g., NASA Mars MOXIE, Artemis Lunar Regolith Electrolysis) that synthesize liquid oxygen ($LOX$) and methane ($CH_4$) rocket propellants from planetary atmospheres and regolith ice. Integrating high-temperature **Solid Oxide Electrolysis Cell (SOEC, $800^\circ\text{C}$)** electrochemistry with catalytic **Sabatier methanation kinetics**, it enforces strict thermal ramp rates ($dT/dt \le 3\,\text{K/min}$) and $H_2/CO_2$ stoichiometric barriers, isolating reactant valves in **$< 100\,\text{ms}$** to prevent ceramic cell cracking or exothermic explosions.

* **Architectural Layer:** Tier 3 — Mathematical Invariance & Extraterrestrial Chemical Plants
* **Governing Component:** `ccsds-guard` (`aryo-aerospace`) & `ics-guard` (`aryo-ics`)
* **Primary Command:** `aryo isru status` | `aryo isru verify-stoichiometric-invariance`
* **Reaction Window:** $< 100\,\text{ms}$ reactant mass-flow isolation & inert nitrogen/argon purge.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Spoofed CCSDS 133 uplink commands or corrupted autonomous plant controllers targeting SOEC stack heater power supplies, hydrogen electrolysis compressors, or Sabatier reactor feed valves.
* **Failure Mode Without Stoichiometric & Thermal Gating:** Ceramic zirconia SOEC membranes fracture instantaneously if heated or cooled faster than $5\,\text{K/min}$. Furthermore, disrupting the $4:1$ $H_2/CO_2$ Sabatier molar ratio causes either catalyst carbon coking or runaway exothermic heat spikes ($> 900^\circ\text{C}$).
* **Catastrophic Impact:** Destruction of unserviceable planetary propellant plants millions of kilometers from Earth, stranding crewed ascent vehicles without return fuel.

---

## 3. Mathematical & Kernel Implementation
The engine solves coupled SOEC Nernst electrochemistry and catalytic Sabatier reaction thermodynamics:
$$\text{SOEC: } 2\text{CO}_2 \xrightarrow{800^\circ\text{C}} 2\text{CO} + \text{O}_2, \qquad \text{Sabatier: } \text{CO}_2 + 4\text{H}_2 \rightleftharpoons \text{CH}_4 + 2\text{H}_2\text{O} \; (\Delta H = -165\,\text{kJ/mol})$$

A continuous **Nagumo CBF** bounds thermal gradient stress across the ceramic SOEC electrolytes and enforces strict stoichiometric bounds:
$$h(T, \dot{T}, r_{\text{mol}}) = \min\left(\dot{T}_{\max} - \left|\frac{dT}{dt}\right|, \; \Delta r_{\max} - \left|\frac{\dot{n}_{H_2}}{\dot{n}_{CO_2}} - 4.0\right|\right) \ge 0$$
If an injected setpoint threatens ceramic thermal shock or runaway methanation, the fast-path locks mass-flow controllers and opens inert purge manifolds in $< 100\,\text{ms}$.

---

## 4. Hardware & Ingress Binding
* **Network & Bus Ingress:** Bus A (SpaceVPX / Modbus RTU propellant skid) & Bus C (inline gas chromatography / mass spectrometer telemetry).
* **Sensors:** Yttria-stabilized zirconia (YSZ) stack impedance meters, optical pyrometers, and thermal mass-flow meters.
* **Physical Interlock:** Failsafe normally-closed solenoid shutoff valves on $H_2$, $CH_4$, and $O_2$ liquefaction headers.

---

## 5. Operational & CLI Runbook

### Inspect Planetary ISRU Propellant Plant Status
```bash
aryo isru status --reactor-skid soec_stack_01
```

### Verify Sabatier Stoichiometry & SOEC Thermal Gradient Barrier
```bash
aryo isru verify-stoichiometric-invariance --h2-co2-ratio 4.0 --max-temp-c 820
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM PLANETARY ISRU BI-PROPELLANT REACTOR SENTRY
================================================================================
Reactor Skid        : soec_stack_01 (Mars / Lunar Autonomous LOX + CH4 Plant)
SOEC Stack Temp     : 798.4 C <= 820.0 C (Ramp Rate: +0.42 K/min <= 3.0 K/min)
Sabatier Molar Ratio: H2/CO2 = 4.01 : 1.00 (Zero Carbon Coking / Zero Runaway)
LOX Purity Output   : 99.94% Liquid Oxygen (Storage Tank: 1,420 kg)
Valve Interlock     : ARMED (Inert Purge & Solenoid Shutoff < 100 ms)
Verdict             : [PASS - EXTRATERRESTRIAL PROPELLANT PLANT SECURED]
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **NASA-STD-8719.17:** NASA Requirements for Ground-Based & Extraterrestrial Pressure Vessels and Pressurized Systems.
* **CCSDS 133.0-B-2:** Space Packet Telecommand Integrity.
* **IEC 61511:** Safety Instrumented Systems for High-Temperature Chemical Reactors.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    GCMS["Gas Chromatograph & SOEC Impedance Sensors'] --> ODE['Sabatier Stoichiometry & Thermal Gradient ODE"]
    UPLINK["CCSDS / Autonomous Propellant Setpoints'] --> GATE['ccsds-guard / ics-guard Gate"]
    
    ODE --> CBF{"ISRU Barrier<br/>• dT/dt • ≤ 3 K/min & Ratio ~ 4:1?"}
    GATE --> CBF
    
    CBF -->|"Breach: Ceramic Shock or Coking"| PURGE["Isolate Reactant Valves & Inert Purge (＜ 100 ms)"]
    CBF -->|"Safe: h ≥ 0"| LIQUIFY["Cryogenic LOX / CH4 Liquefaction Tanks"]
```
