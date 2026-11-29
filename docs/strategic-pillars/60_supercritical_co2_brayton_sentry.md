# Pillar 60: Supercritical $\text{CO}_2$ ($s\text{CO}_2$) Closed-Loop Brayton Turbomachinery Sentry (`aryo sco2`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 60 secures **Supercritical Carbon Dioxide ($s\text{CO}_2$) closed-loop Brayton cycle power generation turbines** operating near the thermodynamic critical point ($T_c = 31.0^\circ\text{C}$, $P_c = 7.38\,\text{MPa}$). Achieving thermal conversion efficiencies exceeding $50\%$ in machinery one-tenth the size of steam turbines, $s\text{CO}_2$ compressors exhibit extreme fluid-density non-linearities near $P_c$. By evaluating the **Span-Wagner real-gas Equation of State (EoS)** in real time, the engine enforces compressor surge-margin invariants and trips rapid inventory bypass valves in **$< 2\,\text{ms}$** to protect $30{,}000\,\text{RPM}$ turbomachinery.

* **Architectural Layer:** Tier 1 — High-Speed Turbomachinery & Energy Conversion
* **Governing Component:** `ics-guard` (`aryo-ics`)
* **Primary Command:** `aryo sco2 status` | `aryo sco2 verify-surge-margin`
* **Reaction Window:** $< 2\,\text{ms}$ inventory bypass valve opening & turbine overspeed trip.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Compromise of Printed-Circuit Heat Exchanger (PCHE) precooler water valves, inventory control bypass PLCs, or magnetic bearing inverter controllers via industrial Ethernet.
* **Failure Mode Without Real-Gas EoS Gating:** Near the critical point, a $1.5^\circ\text{C}$ drop in compressor inlet temperature causes $\text{CO}_2$ density to spike or condense into a two-phase liquid-gas mixture. Entering the two-phase dome at $30{,}000\,\text{RPM}$ triggers instantaneous aerodynamic compressor surge and droplet impingement erosion.
* **Catastrophic Impact:** Explosive disintegration of multi-stage radial turbocompressors, rupture of $25\,\text{MPa}$ PCHE manifolds, and plant-wide thermal power outage.

---

## 3. Mathematical & Kernel Implementation
The engine computes real-time Helmholtz free-energy thermodynamic properties via the **Span-Wagner $s\text{CO}_2$ Equation of State**:
$$\frac{a(\rho, T)}{RT} = \alpha^0(\delta, \tau) + \alpha^r(\delta, \tau), \qquad \delta = \frac{\rho}{\rho_c}, \; \tau = \frac{T_c}{T}$$

Evaluating compressor pressure ratio $\Pi_c$ and corrected mass flow $\dot{m}_{\text{corr}}$, the **Nagumo CBF** enforces both single-phase supercriticality ($T_{\text{inlet}} > T_c + \Delta T_{\text{safe}}$, $P_{\text{inlet}} > P_c + \Delta P_{\text{safe}}$) and minimum compressor surge margin ($\text{SM} \ge 15\%$):
$$h(\text{SM}, T_{\text{inlet}}) = \min\left(\text{SM}(t) - 0.15, \; T_{\text{inlet}}(t) - 305.0\,\text{K}\right) \ge 0$$
If an adversarial precooler command threatens two-phase condensation or compressor surge, the fast-path immediately pops rapid gas-inventory bypass valves and engages active magnetic bearing centering in $< 2\,\text{ms}$.

---

## 4. Hardware & Ingress Binding
* **Network Ingress:** Bus A (`AF_XDP` Modbus TCP `:502` / Profinet) at $10\,\text{kHz}$ loop rate.
* **Sensors:** High-speed dynamic piezoelectric compressor discharge pressure taps, RTD inlet thermopiles, and magnetic bearing shaft-displacement eddy probes.
* **Physical Interlock:** Fast-acting pneumatic/solenoid inventory bypass valve and turbine emergency stop valve.

---

## 5. Operational & CLI Runbook

### Inspect $s\text{CO}_2$ Brayton Loop & Magnetic Bearing Status
```bash
aryo sco2 status --compressor-stage main_compressor_30k
```

### Verify Supercritical Span-Wagner Surge Margin Barrier
```bash
aryo sco2 verify-surge-margin --inlet-temp-c 32.5 --inlet-pressure-mpa 7.8
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM SUPERCRITICAL CO2 BRAYTON TURBOMACHINERY SENTRY
================================================================================
Compressor Stage    : main_compressor_30k (30,000 RPM | Active Mag-Bearings)
Inlet Fluid State   : 32.5 C (305.65 K) @ 7.80 MPa (Strictly Supercritical)
Span-Wagner Density : 568.4 kg/m^3 (Zero Two-Phase Condensation Risk)
Surge Margin (SM)   : 22.4% >= 15.0% Minimum Safe Invariance Threshold
Bypass Interlock    : ARMED (Inventory Dump & Bearing Guard < 2.0 ms)
Verdict             : [PASS - TURBOMACHINERY SURGE INVARIANCE VERIFIED]
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **ASME BPVC Section VIII:** High-Pressure Supercritical Vessel & PCHE Integrity.
* **API 617:** Axial and Centrifugal Compressors and Expander-Compressors.
* **IEC 61511:** Safety Instrumented Systems (SIL-3) for High-Speed Rotating Machinery.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    PCHE["Precooler RTDs & Dynamic Pressure Sensors"] --> EOS["Span-Wagner Real-Gas sCO2 EoS Solver"]
    PLC["Precooler Valve & Shaft Speed Commands"] --> GATE["ics-guard Turbomachinery Gate"]
    
    EOS --> CBF{"Surge & Phase Barrier<br/>SM ≥ 15% & T_in ≥ 32 C?"}
    GATE --> CBF
    
    CBF -->|"Breach: Two-Phase Dome or Surge"| BYPASS["Pop Inventory Bypass Valve & Trip Expander (＜ 2 ms)"]
    CBF -->|"Nominal: h ≥ 0"| TURBINE["30,000 RPM sCO2 Brayton Compressor"]
```
