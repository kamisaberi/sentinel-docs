# Pillar 85: Tunnel Boring Machine (TBM) Earth Pressure Balance Sentry (`aryo tbm`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 85 protects mega-diameter ($15\,\text{m}$) **Earth Pressure Balance (EPB) Tunnel Boring Machines** excavating subterranean rail and highway arteries directly beneath densely populated urban centers. Evaluating **Rankine active/passive earth pressure equilibrium** and screw-conveyor excavated-volume mass balance in real time, it locks cutterhead advance jacks and screw-conveyor extraction drives in **$< 100\,\text{ms}$** if adversarial PLC setpoints threaten tunnel-face collapse or surface sinkhole formation.

* **Architectural Layer:** Tier 2 — Subterranean Civil Infrastructure & Geotechnical Safety
* **Governing Component:** `ics-guard` (`aryo-ics`) & `motion-guard` (`aryo-motion`)
* **Primary Command:** `aryo tbm status` | `aryo tbm verify-face-pressure`
* **Reaction Window:** $< 100\,\text{ms}$ screw-conveyor discharge lock & bentonite foam injection clamp.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Compromise of TBM Profinet / Modbus TCP control cabinets (`:502` / `:102`) manipulating hydraulic thrust cylinders, bentonite conditioning foam pumps, or Archimedes screw-conveyor discharge RPM.
* **Failure Mode Without Geotechnical Gating:** Beneath water-saturated urban soil, the pressurized excavation chamber must precisely balance ground overburden and pore-water pressure. Over-excavating via excessive screw-conveyor RPM drops chamber pressure below the active Rankine collapse limit, causing loose earth to flood into the tunnel face.
* **Catastrophic Impact:** Massive surface ground subsidence, urban sinkholes collapsing multi-story buildings and utility mains, and entrapment of subterranean tunneling crews.

---

## 3. Mathematical & Kernel Implementation
The engine computes allowable chamber support pressure bounds via **Rankine geotechnical earth-pressure theory** coupled with excavated muck mass conservation:
$$P_{\text{active}}(z) = K_a \sigma'_v(z) + u_{\text{pore}}(z) \le P_{\text{chamber}}(t) \le K_p \sigma'_v(z) + u_{\text{pore}}(z) = P_{\text{passive}}(z)$$
$$\dot{V}_{\text{excavated}} = A_{\text{face}} \cdot v_{\text{advance}}(t) \approx \dot{V}_{\text{screw}}(\omega_{\text{screw}}, \rho_{\text{muck}})$$

A continuous **Nagumo CBF** bounds chamber earth pressure strictly between active collapse and passive ground-heave blowout thresholds:
$$h(P_{\text{chamber}}, \omega_{\text{screw}}) = \min\left(P_{\text{chamber}}(t) - 1.10\,P_{\text{active}}, \; 0.90\,P_{\text{passive}} - P_{\text{chamber}}(t)\right) \ge 0$$
If an adversarial command accelerates screw discharge past advance excavation volume or drops foam pressure below $h \ge 0$, the fast-path freezes screw-conveyor rotation and locks hydraulic thrust jacks in $< 100\,\text{ms}$.

---

## 4. Hardware & Ingress Binding
* **Network Ingress:** Bus A (`AF_XDP` Profinet / Modbus TCP `:502` & S7Comm `:102`).
* **Sensors:** Diaphragm chamber earth-pressure cells, laser advance stroke encoders, and belt-scale muck mass-flow sensors.
* **Physical Interlock:** Hydraulic pilot-valve lockout on main thrust jacks and screw-conveyor drive gates.

---

## 5. Operational & CLI Runbook

### Inspect Urban Tunnel Boring Machine Chamber Posture
```bash
aryo tbm status --cutterhead-chamber tbm_berlin_01
```

### Verify Rankine Earth-Pressure Face Stability Barrier
```bash
aryo tbm verify-face-pressure --overburden-bar 3.2
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM TUNNEL BORING MACHINE (TBM) EARTH PRESSURE BALANCE SENTRY
================================================================================
TBM Asset           : tbm_berlin_01 (14.8 m EPB Shield | Depth: 28.5 m)
Overburden Pressure : 3.20 bar (Active Collapse: 1.95 bar | Blowout: 5.40 bar)
Chamber Pressure    : 3.24 bar (Mass Balance Variance: +0.4% | Zero Over-Excavation)
Screw Conveyor Gate : ARMED (Discharge & Foam Pressure Lock < 100 ms)
Surface Settlement  : < 1.2 mm (Zero Urban Sinkhole or Heave Risk)
Verdict             : [PASS - SUBTERRANEAN FACE STABILITY INVARIANT VERIFIED]
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **ITA / AITES Guidelines:** International Tunneling Association Mechanized Tunneling Safety.
* **ISO 12100 / EN 16191:** Safety Requirements for Tunneling Machinery.
* **IEC 62443-4-2:** SL-3/4 Industrial PLC & Hydraulic Actuator Protection.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    CELLS["Chamber Earth-Pressure Cells & Belt Scales'] --> RANK['Rankine Earth Pressure & Mass-Balance Solver"]
    PLC["Screw-Conveyor & Advance Jack Commands'] --> GATE['ics-guard / motion-guard TBM Gate"]
    
    RANK --> CBF{"Face Stable?<br/>1.1*P_act ≤ P_ch ≤ 0.9*P_pass?"}
    GATE --> CBF
    
    CBF -->|"Breach: Sinkhole or Blowout Risk"| LOCK["Freeze Screw Conveyor & Lock Thrust Jacks (＜ 100 ms)"]
    CBF -->|"Balanced: h ≥ 0"| SHIELD["14.8 m EPB Tunneling Shield"]
```
