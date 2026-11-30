# Pillar 20: Autonomous eVTOL Fly-By-Wire & Flight Envelope Guard (`aryo evtol`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 20 provides deterministic, hard real-time safety gating for **autonomous Electric Vertical Takeoff and Landing (eVTOL) passenger aircraft and Urban Air Mobility (UAM)** platforms. Operating over redundant multi-lane avionics buses (AFDX / ARINC 664, CANaerospace, and deterministic Ethernet), it intercepts control inputs commanding distributed electric propulsion (DEP) motors and aerodynamic tilt-wings. The engine models continuous 6-DOF nonlinear aerodynamic equations of motion, overriding commands that would induce aerodynamic stall, vortex-ring-state (VRS), or excessive descent rates with a certified **Safe Autonomous Recovery Trajectory** in **$< 20\,\mu\text{s}$**.

* **Architectural Layer:** Tier 4 — Sovereign Strategic Hegemony & Urban Aviation Safety
* **Governing Component:** `motion-guard` & `ccsds-guard`
* **Primary Command:** `aryo evtol status` | `aryo evtol verify-flight-envelope`
* **Functional Safety Level:** FAA Part 135 / EASA SC-VTOL Enhanced ($10^{-9}$ Catastrophic Failure Tolerance).

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Remote avionics bus injection (over 5G/satellite wireless connectivity), supply-chain firmware backdoors in flight management systems, or multi-rotor asymmetric thrust sabotage.
* **Failure Mode of eVTOL Aerodynamics:** Transitioning between vertical hover and horizontal wing-borne flight is aerodynamically precarious. An adversary commanding asymmetric tilt-rotor angles or cutting power to leading-edge motor pairs during transition induces unrecoverable vehicle stalls and flat spins over populated urban centers.
* **Catastrophic Impact:** Hull loss and passenger fatalities in metropolitan low-altitude airspace.

---

## 3. Mathematical & Kernel Implementation
The engine taps triple-redundant avionics lanes over Bus A / Bus B, executing asynchronous consensus voting.

It integrates a full nonlinear 6-DOF rigid-body aerodynamic aircraft model:
$$m \dot{\mathbf{v}} + \mathbf{\omega} \times (m \mathbf{v}) = \mathbf{F}_{\text{gravity}} + \mathbf{F}_{\text{aerodynamic}} + \sum_{i=1}^{N} \mathbf{T}_i(u_i)$$
$$\mathbf{I} \dot{\mathbf{\omega}} + \mathbf{\omega} \times (\mathbf{I} \mathbf{\omega}) = \mathbf{M}_{\text{aerodynamic}} + \sum_{i=1}^{N} \mathbf{r}_i \times \mathbf{T}_i(u_i)$$

The safe flight envelope $\mathcal{C}_{\text{flight}}$ is mathematically bounded by a vector of **Nagumo Control Barrier Functions**:
$$h_1(\mathbf{v}, \alpha) = \alpha_{\text{stall}} - \alpha(t) \ge 0 \quad \text{(Stall Prevention)}$$
$$h_2(v_z, v_x) = v_{\text{VRS}} - |v_z| \cdot \mathbf{1}_{\{v_x < v_{\text{crit}}\}} \ge 0 \quad \text{(Vortex Ring State)}$$
$$h_3(Q_{\text{battery}}, z) = Q_{\text{battery}}(t) - E_{\text{reserve}}(z) \ge 0 \quad \text{(Energy Reserve)}$$

If an incoming autonomous flight-control command commands rotor inputs where $\dot{h}_k < -\gamma(h_k)$, the kernel fast-path replaces the command vector with the optimal quadratic-programming recovery vector $u^*(t)$ in **$< 20\,\mu\text{s}$**:

```cpp
Vector8D EvtolGuard::enforce_flight_safety(const Vector8D& commanded_rotors, const FlightState& state) noexcept {
    if (!cbf_evaluator_.is_control_invariant(commanded_rotors, state)) {
        // Automatically project command onto safe invariant boundary
        return cbf_evaluator_.compute_recovery_projection(commanded_rotors, state);
    }
    return commanded_rotors;
}
```

---

## 4. Hardware & Ingress Binding
* **Avionics Interfaces:** Triple-redundant ARINC 664 (AFDX) / Ethernet + dual CANaerospace (Bus B).
* **Ingress Core:** Bus A (`AF_PACKET` raw deterministic frame parsing).
* **Verification Rate:** Evaluated at 1,000 Hz ($1\,\text{ms}$ control cycle) with sub-20 µs execution headroom.

---

## 5. Operational & CLI Runbook

### Inspect eVTOL Multi-Lane Flight Envelope Guard Status
```bash
aryo evtol status --flight-lane triple_redundant
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM AUTONOMOUS eVTOL FLIGHT ENVELOPE SENTRY
================================================================================
Airframe Profile    : 6-Passenger Tilt-Rotor eVTOL (8 Distributed Electric Motors)
Avionics Ingress    : Triple-Redundant AFDX / ARINC 664 + Dual CANaerospace
Flight Regime       : Transition Phase (Hover to Wing-Borne Flight at 120 knots)
Angle-of-Attack (a) : 4.8 deg (Stall Margin: +8.2 deg below alpha_stall)
Sink Rate Margin    : 1.2 m/s (Vortex-Ring State Boundary Fully Cleared)
Battery Energy Mass : Reserve Valid (Sufficient for Divert to Alternate Vertiport)
CBF Clamping Engine : ACTIVE (Sub-20 µs Safe Trajectory Intervention Armed)
Airworthiness Level : EASA SC-VTOL Cat Enhanced / FAA Part 135 Compliant
================================================================================
```

### Verify Transition Flight Corridor Bounds
```bash
aryo evtol verify-flight-envelope --bounds transition_corridor.yaml
```

---

## 6. Statutory & Insurance Compliance Mappings
* **EASA SC-VTOL-17:** Special Condition for small-category VTOL aircraft (Cat Enhanced $10^{-9}$).
* **FAA Order 8110.4C:** Type Certification Process for Novel Aircraft Concepts.
* **DO-178C / DO-254:** Software and Electronic Hardware Considerations in Airborne Systems (Design Assurance Level A).

---

## 7. Architectural Schematic

```mermaid
flowchart TD
    FMS["Autonomous Flight Management System (FMS Telecommands)'] --> VOTER['Multi-Lane Asynchronous Voter (AFDX / ARINC 664)"]
    VOTER --> GUARD["eVTOL Flight Envelope Sentry (aryo evtol)"]
    
    AERO_SENSORS["Air Data Probes (Alpha, Beta, Dynamic Pressure)"] --> GUARD
    IMU["Redundant Fiber-Optic Gyros & Accelerometers"] --> GUARD
    
    GUARD --> EVAL{"Nagumo CBF Evaluator (Stall, VRS, Energy Bounds)"}
    EVAL -->|"Command Within Safe Envelope"| PERMIT["Pass Commanded DEP Motor RPM & Tilt Angles"]
    EVAL -->|"Command Violates Flight Safety"| OVERRIDE["Sub-20 µs Quadratic Programming Recovery Override"]
    
    PERMIT --> MOTORS["DEP Motor Inverters & Tilt-Wing Actuators"]
    OVERRIDE --> MOTORS
```
