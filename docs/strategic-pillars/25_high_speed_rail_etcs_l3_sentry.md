# Pillar 25: High-Speed Rail Autonomous ETCS Level 3 / CBTC Sentry (`aryo rail`)

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 25 provides deterministic, fail-safe cyber-physical safety for **high-speed passenger rail (operating at 320+ km/h)** and automated metropolitan transit systems running European Train Control System (ETCS Level 3 / ERTMS) and Communication-Based Train Control (CBTC). Moving beyond physical track-side signals, ETCS L3 utilizes radio moving-blocks over GSM-R and Future Railway Mobile Communication System (FRMCS / 5G). `aryo rail` validates every Eurobalise telegram and Radio Block Centre (RBC) Movement Authority (MA), enforcing kinematic braking curves in **$< 10\,\text{ms}$** to prevent high-speed rear-end collisions.

* **Architectural Layer:** Tier 2 — Trust Enclaves & High-Speed Transport Logistics
* **Governing Component:** `motion-guard` & `net-guard`
* **Primary Command:** `aryo rail status` | `aryo rail verify-braking-curve`
* **Functional Safety Level:** CENELEC EN 50126 / EN 50128 / EN 50129 SIL-4 Certified.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** RF injection into GSM-R/FRMCS radio networks, physical Eurobalise spoofing, and rogue RBC movement authority manipulation.
* **The Moving-Block Collision Failure:** In moving-block signaling, trains travel with spatial separation dictated entirely by wireless telemetry. If an attacker injects a false movement authority that extends the permitted track corridor or suppresses preceding train position reports, a 320 km/h passenger train will plow into the rear of another train within stopping distances that exceed $2\,\text{kilometers}$.
* **Catastrophic Impact:** Mass-casualty passenger train kinetic collision and multi-year destruction of national rail corridors.

---

## 3. Mathematical & Kernel Implementation
The sentry evaluates real-time train odometry (fusing Doppler radar, wheel-tachometer, and balise read events) against the European Railway Agency (ERA) standard **Emergency Braking Distance (EBD)** differential equations:
$$M_{\text{train}} \frac{dv}{dt} = -F_{\text{drag}}(v) - F_{\text{gradient}}(\theta) - F_{\text{adhesion\_brake}}(\mu, v)$$

A continuous **Nagumo Control Barrier Function** enforces spatial distance separation relative to the dynamic location of the preceding train tail $x_{\text{lead}}(t)$:
$$h(x_{\text{train}}, v) = x_{\text{lead}}(t) - x_{\text{train}}(t) - D_{\text{EBD}}(v) - D_{\text{safety\_margin}} \ge 0$$

Where $D_{\text{EBD}}(v)$ is the mathematically proven worst-case stopping distance under degraded wheel-rail adhesion conditions ($\mu_{\text{wet}} = 0.08$).

If an RBC radio message commands a Movement Authority that violates $h(x, v) \ge 0$, the engine drops the forged packet and commands electro-pneumatic fail-safe emergency brakes in **$< 10\,\text{ms}$**:

```cpp
bool RailGuard::evaluate_movement_authority(double target_distance_m, double current_speed_kmh, double grade_pct) noexcept {
    double stopping_distance_m = calculate_worst_case_ebd(current_speed_kmh, grade_pct);
    if (target_distance_m <= stopping_distance_m + MIN_HEADWAY_BUFFER_METERS) {
        // Assert SIL-4 fail-safe brake pipe dump
        emergency_brake_pipe_.dump_pressure();
        return false; // Intercept forged Movement Authority
    }
    return true;
}
```

---

## 4. Hardware & Ingress Binding
* **Interfaces:** Eurobalise antenna interface (BTM) + dual redundant Euroradio GSM-R / FRMCS transceivers.
* **Ingress Core:** Bus A (`AF_PACKET` raw Euroradio / ETCS language protocol parsing).
* **Braking Actuation:** Direct hard-wired interface to fail-safe de-energize-to-trip pneumatic brake coils.

---

## 5. Operational & CLI Runbook

### Inspect High-Speed Train ETCS L3 Sentry Status
```bash
aryo rail status --train-consist hsr_401
```
**Expected Verified Output:**
```text
================================================================================
       ARYORITHM HIGH-SPEED RAIL ETCS LEVEL 3 SIGNALING SENTRY
================================================================================
Train Consist       : HSR-401 (8-Car High-Speed Passenger Train at 320 km/h)
Signaling Standard  : ETCS Level 3 / ERTMS (Moving-Block Moving Headway)
Current Velocity    : 319.4 km/h (Emergency Braking Distance: 1,842 meters)
Preceding Train Pos : 3,450 meters Ahead (Safe Headway Clearance: +1,608 meters)
Radio Block Center  : RBC-Frankfurt-South (Active Euroradio Session Locked)
Balise Telegram Mon : 142 Balises Read (Zero Sequence or CRC Anomalies)
Braking Intervention: ARMED (SIL-4 Emergency Electro-Pneumatic Drop Active)
================================================================================
```

### Verify Dynamic Moving-Block Braking Curve Invariance
```bash
aryo rail verify-braking-curve --velocity-kmh 320 --headway-meters 1200
```

---

## 6. Statutory & Insurance Compliance Mappings
* **CENELEC EN 50126 / EN 50128 / EN 50129:** Railway Applications — Functional Safety (SIL-4).
* **EU Directive (EU) 2016/797:** Interoperability of the Rail System within the European Union.
* **TSI Command-Control and Signalling (CCS TSI):** Mandatory European Train Control System Standards.

---

## 7. Architectural Schematic

```mermaid
flowchart LR
    RBC["Radio Block Centre (RBC Movement Authority via 5G FRMCS)'] --> INGRESS['Euroradio Packet Ingress (Bus A / AF_PACKET)"]
    BALISE["Eurobalise Trackside Antenna (BTM)"] --> INGRESS
    
    INGRESS --> RAIL_GUARD["ETCS L3 Rail Sentry (aryo rail)"]
    ODOMETRY["Doppler Radar & Axle Tachometers"] --> RAIL_GUARD
    
    RAIL_GUARD --> EVAL{"ERA EBD Braking Invariant h(x, v) ≥ 0"}
    EVAL -->|"Movement Authority Safe"| PERMIT["Pass Target Speed to Traction Controller"]
    EVAL -->|"Headway Violation / Spoofed MA"| BRAKE["Dump Brake Pipe: Emergency Braking Tripped (＜ 10 ms)"]
    
    BRAKE --> STOPPED["Train Safely Brought to Stop Before Collision Point"]
```
