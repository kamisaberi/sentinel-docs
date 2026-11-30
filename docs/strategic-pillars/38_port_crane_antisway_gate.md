# Pillar 38: Autonomous Container Port & Ship-to-Shore (STS) Crane Anti-Sway Gate (`aryo port-crane`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 38 secures automated maritime terminal logistics hubs (such as the Ports of Rotterdam, Singapore, and Antwerp-Bruges) deploying **Automated Stacking Cranes (ASCs) and 100-meter Ship-to-Shore (STS) gantry cranes**. Handling 40-foot, 30-ton intermodal shipping containers at trolley velocities up to $20\,\text{m/s}$, crane control drives must continuously damp pendular swing. `aryo port-crane` intercepts trolley and hoist inverter commands, enforcing a nonlinear **input-shaping anti-sway Control Barrier Function** in **$< 2\,\text{ms}$** to prevent containers from smashing into vessel superstructures, crushing dock workers, or collapsing container stack yards.

* **Architectural Layer:** Tier 2 — Trust Enclaves & High-Speed Transport Logistics
* **Governing Component:** `motion-guard` (`aryo-motion`) & `vision-guard`
* **Primary Command:** `aryo port-crane status` | `aryo port-crane verify-sway-bounds`
* **Sway Suppression SLA:** Sub-2 millisecond drive frequency clamping limiting swing to $|\theta| \le 1.5^\circ$.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Remote cyber-physical penetration of crane Programmable Automation Controllers (PACs), terminal operating systems (TOS), or optical positioning LiDARs over industrial Wi-Fi/private 5G.
* **The Pendular Resonance Catastrophe:** A 30-ton container suspended by a 40-meter hoist cable acts as a spherical pendulum. An adversary injecting resonant square-wave trolley acceleration pulses ($\ddot{x}_{\text{trolley}}(t)$ at natural pendulum frequency $\omega_n = \sqrt{g/L}$) rapidly amplifies sway amplitude beyond $15^\circ$.
* **Catastrophic Impact:** Dropped containers, crane boom structural deformation, vessel hull breaches, and complete operational shutdown of critical sovereign maritime container corridors.

---

## 3. Mathematical & Kernel Implementation
The sentry evaluates the nonlinear **Pendulum Dynamics with Variable Hoisting Cable Length $L(t)$**:
$$\ddot{\theta}(t) + \frac{2 \dot{L}(t)}{L(t)} \dot{\theta}(t) + \frac{g}{L(t)} \sin\theta(t) = -\frac{\ddot{x}_{\text{trolley}}(t)}{L(t)} \cos\theta(t)$$

A continuous **Nagumo Control Barrier Function** bounds container swing angle $\theta(t)$ and angular velocity $\dot{\theta}(t)$ relative to allowable dock clearance envelopes:
$$h(\theta, \dot{\theta}) = \theta_{\text{max\_safe}}^2 - \theta(t)^2 - \frac{\dot{\theta}(t)^2}{\omega_n^2} \ge 0, \quad \text{where } \theta_{\text{max\_safe}} = 1.5^\circ$$

If an incoming PLC trolley drive command commands an acceleration profile where $\dot{h} < -\alpha h$, the kernel fast-path applies a real-time **Zero-Vibration-Derivative (ZVD) Input-Shaping Convolution Filter**:
$$u^*(t) = \sum_{j=1}^3 A_j \cdot u(t - t_j)$$
Clamping inverter output frequency in **$< 2\,\text{ms}$** to force zero residual pendular sway at trajectory end:

```cpp
bool PortCraneGuard::filter_trolley_command(double& trolley_accel_cmd, double theta_rad, double theta_dot_rad, double cable_len_m) noexcept {
    double omega_n = std::sqrt(GRAVITY_ACCEL / cable_len_m);
    double sway_energy = theta_rad * theta_rad + (theta_dot_rad * theta_dot_rad) / (omega_n * omega_n);
    
    if (sway_energy >= MAX_ALLOWABLE_SWAY_ENERGY) {
        // Automatically reshape command via ZVD anti-sway filter
        trolley_accel_cmd = compute_zvd_filtered_acceleration(trolley_accel_cmd, omega_n);
        return false; // Intercept dangerous pendular resonance
    }
    return true;
}
```

---

## 4. Hardware & Ingress Binding
* **Sensors:** 2D laser sway cameras, optical hoist encoders, spreader load cells (#449).
* **Ingress Bus:** Bus A (`AF_PACKET` raw Profinet / Industrial Ethernet) & Bus B (CANopen).
* **Braking Output:** Fast-acting hydraulic emergency rail clamp calipers and thruster brakes.

---

## 5. Operational & CLI Runbook

### Inspect Autonomous STS Gantry Crane Sentry Status
```bash
aryo port-crane status --crane-id sts_gantry_07
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM AUTONOMOUS CONTAINER PORT CRANE ANTI-SWAY SENTRY
================================================================================
Crane Identification: STS-Gantry-07 (Port of Rotterdam Maasvlakte II Terminal)
Trolley Speed       : 14.2 m/s (Position: 42.8 m Outreach along Boom)
Hoist Cable Length  : L = 32.4 m (Suspended Mass: 31.4 Tons intermodal Container)
Current Sway Angle  : theta = 0.42 deg (Safety Boundary Ceiling: <= 1.50 deg)
Pendular Frequency  : omega_n = 0.55 rad/s (Period: 11.42 seconds)
Anti-Sway Shaper    : ACTIVE (Sub-2 ms ZVD Input-Shaping Frequency Reshaping Armed)
Emergency Calipers  : STANDBY (Hydraulic Rail Clamp Calipers Operational)
Sovereign Posture   : Critical Maritime Logistics Corridor Integrity Assured
================================================================================
```

### Verify Dynamic Anti-Sway Invariance Bounds
```bash
aryo port-crane verify-sway-bounds --max-angle-deg 1.5 --container-mass-tons 32.0
```

---

## 6. Statutory & Insurance Compliance Mappings
* **EN 15011:** Cranes — Bridge and Gantry Cranes (Safety Requirements).
* **ISO 4301-1:** Cranes — Classification — Part 1: General.
* **OSHA 1917.45:** Cranes and Derricks in Marine Terminals.

---

## 7. Architectural Schematic

```mermaid
flowchart TD
    TOS["Terminal Operating System (TOS Autonomous Move Dispatch)'] --> CRANE_PAC['Crane Automation PAC (Trolley & Hoist VFD)"]
    CRANE_PAC --> INGRESS["Bus A: Industrial Ethernet Ingress (AF_XDP)"]
    
    SWAY_CAM["2D Optical Laser Sway Camera"] --> INGRESS
    HOIST_ENCODER["Cable Length Rotary Encoder"] --> INGRESS
    
    INGRESS --> CRANE_GUARD["Port Crane Anti-Sway Sentry (aryo port-crane)"]
    CRANE_GUARD --> EVAL{"Nonlinear Pendulum Barrier h(theta, theta_dot) ≥ 0"}
    
    EVAL -->|"Nominal: Sway Angle ≤ 1.5 deg"| PASS["Pass VFD Drive Acceleration"]
    EVAL -->|"Resonance Amplification Detected"| SHAPE["Apply ZVD Anti-Sway Reshaping (＜ 2 ms)"]
    
    SHAPE --> MOTORS["Trolley Inverter Drive: Container Landed With Zero Sway"]
```
