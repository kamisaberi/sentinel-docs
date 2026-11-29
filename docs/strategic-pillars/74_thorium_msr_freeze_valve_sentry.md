# Pillar 74: Thorium Molten Salt Reactor (MSR / LFTR) Freeze-Valve Sentry (`aryo msr`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 74 protects Generation IV **Liquid Fluoride Thorium Reactors (LFTRs / Molten Salt Reactors)** that dissolve fissile uranium-233 and fertile thorium-232 directly inside molten fluoride salt coolants at $650^\circ\text{C}$ under ambient atmospheric pressure. Monitoring the **passive freeze-plug drain valve** at the base of the reactor vessel via continuous **Stefan phase-change heat conduction ODEs**, it ensures that adversarial cooling-blower overrides can never prevent passive salt-plug melting and gravity drainage into subcritical dump tanks in **$< 50\,\text{ms}$**.

* **Architectural Layer:** Tier 4 — Generation IV Nuclear Safety & Passive Physics
* **Governing Component:** `ics-guard` (`aryo-ics`)
* **Primary Command:** `aryo msr status` | `aryo msr verify-freeze-drain-readiness`
* **Reaction Window:** $< 50\,\text{ms}$ cooling-jacket blower cutoff & backup pyrotechnic drain latch.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Compromise of reactor auxiliary cooling PLCs via Modbus TCP / S7Comm (`:502` / `:102`), commanding maximum-speed cryogenic/chilled air blowing onto the freeze-plug jacket during an over-temperature reactivity transient.
* **Failure Mode Without Freeze-Valve Gating:** The freeze valve is an actively cooled frozen plug of reactor salt ($T_{\text{melt}} \approx 500^\circ\text{C}$) designed to passively melt and drain the liquid core into passively cooled, geometrically subcritical catch tanks during station blackout or thermal excursion. Maliciously over-cooling the plug traps hot fuel salt inside the core.
* **Catastrophic Impact:** Vessel alloy creep failure, primary loop rupture, and radionuclide release inside reactor containment.

---

## 3. Mathematical & Kernel Implementation
The engine evaluates the 1D radial **Stefan moving-boundary phase-change differential equation** across the solid-liquid salt interface radius $s(t)$ inside the freeze-plug pipe:
$$L_{\text{fusion}} \rho_{\text{salt}} \frac{ds}{dt} = k_{\text{solid}} \left.\frac{\partial T_s}{\partial r}\right|_{r=s} - k_{\text{liquid}} \left.\frac{\partial T_l}{\partial r}\right|_{r=s}$$

A continuous **Nagumo CBF** enforces that freeze-plug cooling heat extraction ($q_{\text{blower}}$) is strictly bounded whenever core temperature exceeds nominal operating limits ($T_{\text{core}} > T_{\text{scram}}$):
$$h(T_{\text{core}}, q_{\text{blower}}) = \begin{cases} q_{\text{nominal}} - q_{\text{blower}}(t) \ge 0 & \text{if } T_{\text{core}} \le T_{\text{scram}} \\ -q_{\text{blower}}(t) \ge 0 \text{ (Zero Forced Cooling)} & \text{if } T_{\text{core}} > T_{\text{scram}} \end{cases}$$
If $T_{\text{core}} > T_{\text{scram}}$ and an attacker commands active cooling on the freeze valve, the fast-path physically cuts power to the cooling blowers and triggers redundant induction heaters / pyrotechnic drain latches in $< 50\,\text{ms}$.

---

## 4. Hardware & Ingress Binding
* **Network Ingress:** Bus A (`AF_XDP` Modbus TCP `:502` / S7Comm `:102`).
* **Sensors:** High-temperature Inconel-sheathed thermocouples, ultrasonic liquid-salt level transducers, and blower air-mass flowmeters.
* **Physical Interlock:** Dual-redundant dry-contact Form-C relay cutting freeze-valve blower VFDs.

---

## 5. Operational & CLI Runbook

### Inspect Molten Salt Reactor Freeze-Valve Readiness
```bash
aryo msr status --freeze-valve core_drain_01
```

### Verify Stefan Phase-Change Drain Readiness Barrier
```bash
aryo msr verify-freeze-drain-readiness --salt-temp-c 650
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM THORIUM MOLTEN SALT REACTOR (MSR) FREEZE-VALVE SENTRY
================================================================================
Freeze Valve ID     : core_drain_01 (FLiBe Salt Plug | Melt Point: 459 C)
Core Fuel Salt Temp : 650.4 C (Scram Threshold: 720.0 C | Margin: +69.6 C)
Stefan Plug Radius  : Solid Thickness 14.2 mm (Calculated Melt Time: 42.0 s)
Cooling Blower Gate : ARMED (Forced Cutoff < 50 ms on Core Temp > 720 C)
Dump Tank Status    : SUBCRITICAL & DRY (Passive Air-Cooled Catch Geometry)
Verdict             : [PASS - PASSIVE GRAVITY DRAIN INVARIANT VERIFIED]
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **IAEA Safety Standards (SSR-2/1):** Design of Nuclear Power Plants (Passive Core Cooling & Reactivity Control).
* **IEC 61513:** Nuclear Power Plants — Instrumentation and Control Important to Safety.
* **IEC 62443-4-2:** SL-4 Deterministic Reactor Auxiliary Interlock.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    THERMO["Salt Thermocouples & Ultrasonic Level Sensors"] --> STEFAN["Stefan Phase-Change Melt-Time Solver"]
    PLC["Blower VFD & Auxiliary Cooling Commands"] --> GATE["ics-guard Nuclear Passive Gate"]
    
    STEFAN --> CBF{"Core Excursion?<br/>T_core > T_scram & Blower ON?"}
    GATE --> CBF
    
    CBF -->|"Malicious Over-Cooling During Excursion"| CUT["Cut Blowers & Fire Induction Drain (＜ 50 ms)"]
    CBF -->|"Nominal: h ≥ 0"| VALVE["FLiBe Freeze-Plug Drain Valve"]
```
