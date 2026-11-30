# Pillar 41: Sovereign Bulk Power Black-Start & Islanded Grid Synchronization Sentry (`aryo blackstart`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 41 secures the most fragile operational maneuver in national power engineering: **post-blackout Bulk Power "Black-Start" restoration and islanded microgrid re-synchronization**. Following a wide-area electrical collapse, transmission system operators (TSOs) energize dead transmission lines using black-start hydro or diesel generators and sequentially close intertie circuit breakers to merge electrical islands. `aryo blackstart` evaluates IEEE C37.118 synchrophasor vectors at wire speed, enforcing a deterministic **synchrocheck relay barrier in $< 500\,\text{ns}$** to block out-of-phase breaker closures and Ferranti overvoltage energization events that would permanently shear turbine shafts and collapse restoration.

* **Architectural Layer:** Tier 4 — Sovereign Strategic Hegemony & National Grid Resilience
* **Governing Component:** `ics-guard` (`aryo-ics`) & `net-guard` (`aryo-net`)
* **Primary Command:** `aryo blackstart status` | `aryo blackstart verify-synchrocheck`
* **Interlock SLA:** Sub-500 nanosecond deterministic breaker close veto.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Secondary-wave cyberattacks targeting SCADA Energy Management Systems (EMS) or substation IEC-104/GOOSE relays precisely during blackout recovery windows when grid inertia is critically low.
* **The Out-of-Phase Closure Catastrophe:** Closing a 500 kV circuit breaker connecting an islanded generator to an active bus when the phase angle difference exceeds $\Delta \delta > 10^\circ$ generates massive electromagnetic air-gap torque spikes ($> 5\times$ rated full-load torque). This instantaneously twists multimillion-euro steam/hydro turbine rotor shafts and trips the generator back offline permanently.
* **Catastrophic Impact:** Permanent mechanical destruction of scarce black-start generation units, extending a multi-hour national blackout into a multi-month civil crisis.

---

## 3. Mathematical & Kernel Implementation
The sentry ingests synchronized three-phase voltage phasors ($\mathbf{V}_{\text{bus}}, \mathbf{V}_{\text{gen}}$) from dual IEEE C37.118 PMUs anchored to PTP IEEE 1588v2 over Bus A:
$$\Delta \delta(t) = \arg(\mathbf{V}_{\text{gen}}(t)) - \arg(\mathbf{V}_{\text{bus}}(t))$$
$$\Delta f(t) = f_{\text{gen}}(t) - f_{\text{bus}}(t), \quad \Delta V(t) = \frac{|\mathbf{V}_{\text{gen}}(t)| - |\mathbf{V}_{\text{bus}}(t)|}{|\mathbf{V}_{\text{bus}}(t)|}$$

A continuous **Synchrocheck Control Barrier Function** defines the exact permissible zero-crossing closure envelope, accounting for mechanical breaker closing time ($\tau_{\text{close}} \approx 40\,\text{ms}$):
$$h_1(\Delta \delta, \Delta f) = \delta_{\text{max}} - \left| \Delta \delta(t) + 360^\circ \cdot \Delta f(t) \cdot \tau_{\text{close}} \right| \ge 0$$
$$h_2(\Delta f) = f_{\text{slip\_max}} - |\Delta f(t)| \ge 0, \quad h_3(V_{\text{line}}) = 1.10\,\text{p.u.} - V_{\text{Ferranti}}(t) \ge 0$$

If a remote SCADA IEC-104 or Layer-2 GOOSE `CLOSE` command arrives while any invariant is violated ($|\Delta \delta| > 5^\circ$, $|\Delta f| > 0.05\,\text{Hz}$, or $|\Delta V| > 2\%$), the fast-path drops the frame in **$< 500\,\text{ns}$** and holds the breaker open:

```cpp
bool BlackStartGuard::authorize_breaker_close(double delta_deg, double slip_hz, double delta_v_pct) noexcept {
    double predicted_angle_deg = std::abs(delta_deg + 360.0 * slip_hz * BREAKER_CLOSE_TIME_SEC);
    if (predicted_angle_deg > MAX_SYNC_ANGLE_DEG || std::abs(slip_hz) > MAX_SLIP_HZ || std::abs(delta_v_pct) > MAX_VOLTAGE_DIFF_PCT) {
        // Veto out-of-phase breaker closure in < 500 ns
        goose_interlock_.drop_close_command();
        return false;
    }
    return true;
}
```

---

## 4. Hardware & Ingress Binding
* **Protocols:** IEEE C37.118.2 Synchrophasor + Non-IP Layer-2 IEC 61850 GOOSE (`0x88B8`) + IEC-104 (`:2404`).
* **Ingress Core:** Bus A (`AF_PACKET` + hardware PTP `SO_TIMESTAMPING`).
* **Physical Output:** Hard-wired optocoupled series contact interrupting the breaker close coil circuit.

---

## 5. Operational & CLI Runbook

### Inspect Intertie Breaker Synchrocheck Sentry Status
```bash
aryo blackstart status --intertie-breaker brk_substation_500kv
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM BULK POWER BLACK-START SYNCHRONIZATION SENTRY
================================================================================
Intertie Breaker    : BRK-Substation-500kV-North (Island A <-> Island B)
Phase Angle Delta   : Delta_delta = +1.84 deg (Limit: <= 5.00 deg | Safe)
Slip Frequency      : Delta_f = +0.012 Hz (Limit: <= 0.050 Hz | Safe)
Voltage Magnitude   : Delta_V = +0.45% (Ferranti Margin: 1.01 p.u. | Nominal)
Predicted Close Deg : +2.01 deg (Compensated for 40 ms Mechanical Travel)
Synchrocheck Gate   : ARMED (Sub-500 ns Out-of-Phase Close Veto Active)
Restoration State   : SYNCHRONIZATION WINDOW OPEN (Safe Breaker Close Permitted)
================================================================================
```

### Verify Synchrocheck Invariance Envelope
```bash
aryo blackstart verify-synchrocheck --max-delta-deg 5.0 --max-slip-hz 0.05
```

---

## 6. Statutory & Insurance Compliance Mappings
* **NERC EOP-005-3:** System Restoration from Blackstart Resources.
* **ENTSO-E Network Code ER (EU 2017/2196):** Electricity Emergency and Restoration.
* **IEEE C37.118.2:** Standard for Synchrophasor Data Transfer for Power Systems.

---

## 7. Architectural Schematic

```mermaid
flowchart TD
    EMS["Transmission EMS / SCADA (Remote Breaker CLOSE Command)'] --> INGRESS['Bus A: IEC-104 / GOOSE L2 Ingress (AF_PACKET)"]
    PMU_BUS["Bus-Side IEEE C37.118 PMU (PTP Synchronized)"] --> INGRESS
    PMU_GEN["Generator-Side IEEE C37.118 PMU (PTP Synchronized)"] --> INGRESS
    
    INGRESS --> BS_GUARD["Black-Start Synchrocheck Sentry (aryo blackstart)"]
    BS_GUARD --> EVAL{"Zero-Crossing Phase, Slip & Ferranti Barrier h ≥ 0"}
    
    EVAL -->|"Within Safe Window ("|Delta_d|"≤ 5 deg,"|Delta_f|"≤ 0.05 Hz)"| PERMIT["Authorize Breaker Close Coil Energization"]
    EVAL -->|"Out-of-Phase / Ferranti Surge Detected"| VETO["Drop Close Command & Latch Coil (＜ 500 ns)"]
    
    VETO --> PROTECTED["Turbine Rotor Shaft Preserved: Grid Restoration Intact"]
```
