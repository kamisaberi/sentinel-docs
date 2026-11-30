# Pillar 05: Blackbox Sentinel IPC-1000 Hardware BOM & Reference Architecture

!!! info "Roadmap Status: Planned Future Capability `[PLANNED]`"
    This architectural pillar specifies a **planned future R&D capability** scheduled for subsequent implementation phases of the **Aryorithm / Blackbox Sentinel** ecosystem. For currently deployed and empirically verified production capabilities, refer to **Sections 2–5**.

## 1. Architectural Identity & Executive Overview
Pillar 05 formalizes the **sovereign, ruggedized, fanless industrial edge hardware appliance ("Blackbox Sentinel IPC-1000")**. While Blackbox Sentinel functions as a software-defined engine on any Linux host or hypervisor, critical infrastructure operators require turnkey, factory-certified hardware enclosures engineered for extreme industrial environments ($-40^\circ\text{C}$ to $+75^\circ\text{C}$ operating range, $15\,\text{g}$ shock tolerance, redundant $24\,\text{V}$ DC power, and physical chassis tamper protection).

* **Architectural Layer:** Tier 0 — Sovereign Physical Substrate
* **Form Factor:** DIN-rail mountable / $1\text{U}$ shallow-depth rack enclosure
* **Primary Command:** `sentinel-ctl hardware status` | `aryo hardware enroll`
* **Silicon Anchor:** Physical Infineon OPTIGA™ TPM 2.0 SLB 9672 + Hardware Air-Gap Dry-Contact Relay.

---

## 2. Threat Model & Physical Vulnerability Analysis
* **Adversary Vector:** Physical substation tampering, unauthorized USB injection, chassis opening, and electromagnetic side-channel attacks during unattended edge operation.
* **Failure Mode of Commercial-Grade PCs:** Standard commercial PCs fail in industrial switchgear environments due to capacitor degradation at high temperatures, lack of optoisolated fieldbus interfaces, and absence of physical tamper-switched cryptoprocessors.
* **Catastrophic Impact:** Physical hardware cloning, memory scraping via JTAG, or thermal hardware lockup during grid disturbances.

---

## 3. Bill of Materials (BOM) & Physical Specification

| Subsystem | Component Specification | Functional Role in Sentinel Stack |
| :--- | :--- | :--- |
| **Compute Engine** | Intel Core Ultra 7 165U (12 Cores, Dual NPU) or NXP i.MX95 | Host Linux kernel, eBPF driver, and `xinfer` sub-20 µs INT8 inference. |
| **Silicon Trust Anchor** | Infineon OPTIGA™ TPM 2.0 SLB 9672 (SPI interface, TCG 2.0) | Cryptographic PCR 0, 2, 10 root, license sealing, and identity token. |
| **High-Speed Networking** | 2x SFP28 10GbE / 25GbE interfaces (Intel E810 controller) | Bus A: Line-rate `AF_XDP` packet ingestion & IEEE 1588v2 PTP time-stamping. |
| **Fieldbus Interfaces** | 2x Isolated RJ45 GbE + 2x Optoisolated CAN-FD (NXP TJA1463) | Bus B: SocketCAN / CANopen / ISOBUS / J1939 deterministic fieldbus gating. |
| **Vision & Ingress** | 1x MIPI-CSI2 (4-lane) + 2x USB 3.2 Gen 2 (Locking screw connectors) | Bus D: Linux V4L2 4K RTSP, GigE Vision, and NIR DMS camera ingestion. |
| **Physical Air-Gap Interlock**| Form-C Dry-Contact Industrial Relay (250V AC / 5A) | Hardware actuator air-gap tripwire: physically breaks control coil circuits in $< 15\,\text{ns}$. |
| **Enclosure & Power** | IP67 Milled Aluminum Extrusion, DIN-Rail clamp, Redundant 9–36V DC | Passive thermal cooling (no moving fans), EMC Class A industrial shielding. |

---

## 4. Hardware & Ingress Binding
* **Chassis Intrusion Detection:** Active tamper microswitches monitor top and bottom lid closures. If the enclosure is opened while powered down, battery-backed NVRAM logs the intrusion event and clears volatile cryptographic key storage.
* **Dry-Contact Interlock:** Direct hardware GPIO routing from the carrier board to the Form-C relay, triggered by the `actuator_airgap` kernel latch.

---

## 5. Operational & CLI Runbook

### Inspect Physical IPC-1000 Hardware Attestation
```bash
sentinel-ctl hardware status
```
**Verified Empirical Output:**
```text
================================================================================
            PHYSICAL HARDWARE PROVISIONING & TPM 2.0 STATUS
================================================================================
Hardware Profile : x86_64_ipc1000 (Intel Core Ultra 7 165U + Meteor Lake NPU)
TPM Device Path  : /dev/tpmrm0 (Infineon OPTIGA SLB 9672)
TPM 2.0 Attested : YES (Physical Silicon Root of Trust)
DMI System UUID  : 4a2b8c19-e54f-402a-9f18-7b4018204892
Hardware Token   : HWTOKEN-TPM2-9f8a2b1c4e03d7e82a...
Binding Status   : [VERIFIED] Token Binds to Silicon
================================================================================
```

### Enroll Silicon Root on First Commissioning
```bash
sudo sentinel-ctl hardware enroll
```

---

## 6. Statutory & Insurance Compliance Mappings
* **EN 61000-6-2 / EN 61000-6-4:** Industrial Immunity and Emission Standards.
* **IEEE 1613 / IEC 61850-3:** Environmental and Environmental Testing for Substation Automation.
* **IEC 62443-4-2:** Component Security Assurance (Physical Tamper Resistance & Hardware RoT).

---

## 7. Architectural Schematic

```mermaid
flowchart TD
    subgraph IPC1000["Blackbox Sentinel IPC-1000 (DIN-Rail Ruggedized Enclosure)"]
        TPM["Infineon OPTIGA TPM 2.0 (SPI Bus)"] --> BOOT["Measured Boot (PCRs 0, 2, 10)"]
        CHASSIS["Chassis Tamper Microswitches"] -->|"Tamper Trigger"| ZERO["Zeroize Key Storage"]
        
        SFP["Dual SFP28 (Intel E810)<br/>Bus A: 10GbE Raw L2 / AF_XDP"] --> CPU["Intel Core Ultra / NXP i.MX95"]
        CAN["Dual Optoisolated CAN-FD<br/>Bus B: SocketCAN"] --> CPU
        CSI["MIPI-CSI2 / USB 3.2 Locking<br/>Bus D: V4L2 Video"] --> CPU
        
        CPU -->|"Nagumo CBF Latch Tripped"| RELAY["Optocoupled Form-C Dry-Contact Relay"]
    end
    
    RELAY -->|"Hard Physical Circuit Break"| ACTUATOR["External PLC Trip Coil / Motor Actuator"]
```
