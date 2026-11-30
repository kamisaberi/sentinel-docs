# HART-IP Industrial Wireless Dissector (`libsentinel_plugin_hart.so`)

The HART-IP dissector monitors process automation networks, chemical refineries, and smart wireless instrumentation communicating over TCP/UDP port **5094**. It decodes HART-IP protocol framing, token-passing PDU structures, and commands to detect transmitter calibration tampering.

---

## 1. Frame Structure & Dissection

```mermaid
flowchart TD
    S1["HART-IP Header (Version 1, Message Type, Message ID, Status)"]
    S2["HART Token-Passing Protocol Data Unit (PDU) • [ Delimiter: 1B ] [ Address: 5B ] [ Command: 1B ] • Operational Polling Calibration Overwrite"]
    S3["Command 01: Read Primary Var / Command 42: Perform Reset • Command 03: Read All Vars / Command 45: Trim DAC Zero"]
    S4["[ Malicious Sensor Desensitization Blocked ]"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
```

---

## 2. Detecting Physical Sensor Spoofing

Adversaries targeting chemical plants often issue **HART Command 45 (Trim DAC Zero)** or **Command 46 (Trim DAC Gain)** to alter pressure and temperature sensor calibrations, making dangerous pressure buildups appear normal to plant operators. The dissector traps and drops unauthorized Command 45/46 requests at the perimeter.
```

---

### File: `blackbox-sentinel/docs/plugins-30/industrial-ot/mitsubishi-melsec.md`

```markdown
# Mitsubishi MELSEC Protocol Dissector (`libsentinel_plugin_melsec.so`)

The Mitsubishi MELSEC dissector inspects communications targeting **Mitsubishi Electric iQ-R, Q, and FX Series PLCs** using the MC Protocol (3E/4E frame variants) on TCP port **5007 / 5006**. It verifies batch memory reads, bit/word device writes, and remote CPU execution commands.

---

## 1. MC Protocol Frame Inspection

```mermaid
flowchart TD
    S1["MC Protocol 3E Subheader (0x5000: Request / 0xD000: Response) • [ Network No: 1B ] [ PC No: 1B ] [ Module I/O: 2B ]"]
    S2["Command & Subcommand Parsing • Batch Read (0x0401) Batch Write (0x1401) Remote CPU Control"]
    S3["Inspect D/M / Word Write: / Command 0x1001 • Device Read / Target: D1000 / Remote STOP • (Passive) / (Tampering) / (CRITICAL)"]
    S4["[ Attacker IP Dropped in Kernel Space in ＜ 0.84 µs ]"]
    S5["Threat Trapped"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
```

---

## 2. Invariants & Speed

* **Protected Registers:** Enforces write barriers over critical MELSEC file registers (`R`, `ZR`) and internal relays (`M`).
* **Dissection SLA:** Evaluates MC Protocol frames in **$< 0.48\,\mu\text{s}$**.
```

---

### File: `blackbox-sentinel/docs/plugins-30/industrial-ot/omron-fins.md`

```markdown
# Omron FINS Protocol Dissector (`libsentinel_plugin_fins.so`)

The Omron FINS (Factory Interface Network Service) dissector inspects communications across **Omron CP, CJ, and NJ/NX Series automation controllers** communicating over TCP/UDP port **9600**. It parses FINS frames to detect unauthorized memory area writes, CPU execution state changes, and cycle time alterations.

---

## 1. FINS Packet Topology & Dissection

```mermaid
flowchart TD
    S1["FINS Header (ICF, RSV, GCT, Destination & Source Nodes)"]
    S2["Command Code: [ Main Code: 1B ] [ Sub Code: 1B ] • Memory Read (01 01) Memory Write (01 02) Control Commands"]
    S3["Area: DM/CIO / Overwrites / 04 01: Forced • Register Read / Holding Bits / Set/Reset • (Authorized) / (Inspected) / 04 02: Clear"]
    S4["[ Forced State Overrides Purged at Wire Speed ]"]
    S5["Violation Logged"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
```

---

## 2. Guarding Packaging & Conveyor Logic

* Traps **FINS Command `04 01` (Forced Set/Reset)** and **Command `04 02` (Forced Set/Reset Clear)**, which bypass standard ladder logic execution and force physical digital output bits on field equipment.
* Enforces memory bounds on Omron DM Area (Data Memory) words, preventing recipe tampering in automated packaging lines.

