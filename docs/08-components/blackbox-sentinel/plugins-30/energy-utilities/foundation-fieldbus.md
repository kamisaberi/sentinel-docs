# FOUNDATION Fieldbus HSE & H1 Dissector (`libsentinel_plugin_fieldbus.so`)

The FOUNDATION Fieldbus dissector inspects process automation communication across oil refineries, chemical reactors, and nuclear processing loops. It analyzes High-Speed Ethernet (HSE) on TCP/UDP ports **1089 / 1090** and H1 field device bridges.

---

## 1. Protocol Architecture & Function Block Execution

```mermaid
flowchart TD
    S1["Fieldbus HSE Header: [ PDU Type: 2B ] [ Length: 2B ]"]
    S2["Function Block Application Protocol (FBAP) • • Resource Block (Hardware Device State) • • Transducer Block (Calibrated Physical Sensors) ..."]
    S3["Cyclic PV / Modify SP / Shift Block • (Process Var) / (Inspected) / Mode to Out • (Authorized) / of-Service"]
    S4["[ Destabilizing Chemical Plant Overrides Blocked ]"]
    S5["Violation Trapped"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
```

---

## 2. Preventing Process Runaway

Traps unauthorized transitions of critical PID Function Blocks from **Automatic (`AUTO`)** or **Cascade (`CAS`)** mode into **Manual (`MAN`)** or **Out of Service (`OOS`)**, which attackers use to blind automated safety loops during runaway chemical reactions.

