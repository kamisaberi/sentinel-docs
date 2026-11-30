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

