# Pillar 86: Automated Straddle Carrier Container Collision Sentry (`aryo agv-carrier`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 86 secures heavy **Automated Straddle Carriers (ASCs)** operating at speeds up to $30\,\text{km/h}$ across high-density maritime container mega-terminals while hoisting 30-ton, 40-foot ISO containers. Fusing 3D LiDAR point clouds with **4-Wheel Independent Steering (4WIS) Ackermann kinematics** and suspended-load Center-of-Gravity (CoG) rollover dynamics over `MOT1` shared memory, it activates regenerative and hydraulic braking in **$< 20\,\text{ms}$** to prevent lateral rollovers or multi-tier stack collisions.

* **Architectural Layer:** Tier 2 — Autonomous Port Logistics & Heavy Kinematics
* **Governing Component:** `motion-guard` (`aryo-motion`) & `vision-guard` (`aryo-vision`)
* **Primary Command:** `aryo agv-carrier status` | `aryo agv-carrier verify-kinematic-bounds`
* **Reaction Window:** $< 20\,\text{ms}$ regenerative + hydraulic brake clamp.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Compromise of terminal Fleet Management Systems (FMS) or vehicle CANopen wheel-steering controllers, injecting tight-radius steering overrides at full speed or spoofing 3D LiDAR obstacle returns.
* **Failure Mode Without Rollover & Collision Gating:** With a 30-ton container hoisted $12\,\text{meters}$ high, a straddle carrier's Zero-Moment Point (ZMP) margin is narrow. Commanding a sharp turn above $18\,\text{km/h}$ exceeds the lateral acceleration rollover threshold ($a_{\text{lat}} > a_{\text{rollover}}$).
* **Catastrophic Impact:** Multi-ton carrier toppling across terminal lanes, crushing dockside infrastructure, and halting port vessel turnaround operations.

---

## 3. Mathematical & Kernel Implementation
The engine evaluates real-time 4WIS lateral dynamics and dynamic load-transfer rollover stability ($R_{\text{LTR}}$):
$$R_{\text{LTR}}(t) = \frac{2 \, h_{\text{CoG}}(z_{\text{hoist}}) \cdot m_{\text{total}} \cdot v(t)^2}{g \cdot w_{\text{track}} \cdot R_{\text{turn}}(\delta_{\text{steer}})} < 1.0$$
Where $h_{\text{CoG}}$ varies continuously with container hoist height $z_{\text{hoist}}$.

A continuous **Nagumo CBF** bounds both lateral rollover ratio and minimum 3D spatial clearance ($d_{\text{obs}}$) to neighboring container stacks:
$$h(R_{\text{LTR}}, d_{\text{obs}}) = \min\left(0.75 - R_{\text{LTR}}(t), \; d_{\text{obs}}(t) - d_{\text{stop}}(v)\right) \ge 0$$
If an adversarial steering or acceleration frame breaches $h \ge 0$, the fast-path clamps steering angle rates, limits wheel-drive torque, and applies hydraulic service brakes in $< 20\,\text{ms}$.

---

## 4. Hardware & Ingress Binding
* **Ingress Core:** Bus B (`AF_CAN` CANopen wheel drives & hoist encoders) & Bus C (`/dev/shm` `MOT1` 3D LiDAR point-cloud ring).
* **Sensors:** Dual 3D solid-state LiDARs, hoist wire-rope load cells, and wheel steering resolvers.
* **Physical Interlock:** Hardwired Safe Torque Off (STO) & electro-hydraulic fail-safe brake valves.

---

## 5. Operational & CLI Runbook

### Inspect Automated Straddle Carrier Kinematic Posture
```bash
aryo agv-carrier status --carrier-id asc_carrier_42
```

### Verify 4WIS Rollover & LiDAR Collision Barrier
```bash
aryo agv-carrier verify-kinematic-bounds --speed-kmh 25.0
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM AUTOMATED STRADDLE CARRIER COLLISION & ROLLOVER SENTRY
================================================================================
Carrier Asset       : asc_carrier_42 (4WIS Electric | Hoist Load: 28.4 Tons)
Velocity & Turn     : 25.0 km/h (6.94 m/s) | Steering Radius: 84.0 m
Rollover Ratio LTR  : 0.34 <= 0.75 Stability Ceiling (Hoist Height: 9.2 m)
3D LiDAR Clearance  : +14.8 m Clear Ahead (Stopping Envelope: 6.2 m)
Brake Clamp SLA     : < 20 ms Regenerative & Hydraulic Emergency Stop
Verdict             : [PASS - AUTONOMOUS TERMINAL KINEMATICS VERIFIED]
================================================================================
```

---

## 6. Statutory & Insurance Compliance Mappings
* **ISO 3691-4:** Industrial Trucks — Safety Requirements for Driverless Industrial Trucks and Systems.
* **ISO 13849-1:** Functional Safety of Control Systems (PL-d / PL-e).
* **IEC 62443-4-2:** Deterministic CANopen Fieldbus Security.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    LIDAR["3D LiDAR & Hoist Load Cells (MOT1)"] --> DYN["4WIS Kinematics & Rollover (LTR) Solver"]
    FMS["FMS Dispatch & Steering Commands"] --> GATE["motion-guard / vision-guard Port Gate"]
    
    DYN --> CBF{"Kinematics Safe?<br/>LTR ≤ 0.75 & Clearance Safe?"}
    GATE --> CBF
    
    CBF -->|"Breach: Rollover or Stack Impact"| BRAKE["Clamp Steering Rate & Fire Brakes (＜ 20 ms)"]
    CBF -->|"Safe: h ≥ 0"| DRIVES["4WIS Traction & Hoist Drives"]
```
