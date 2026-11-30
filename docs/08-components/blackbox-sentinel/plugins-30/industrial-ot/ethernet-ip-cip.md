# EtherNet/IP & CIP Dissector (`libsentinel_plugin_enip.so`)

The EtherNet/IP dissector inspects Rockwell Automation (Allen-Bradley) control networks operating on TCP/UDP port **44818**. It parses encapsulation headers and internal Common Industrial Protocol (CIP) commands, validating tag reads, tag writes, and assembly data integrity.

---

## 1. Common Industrial Protocol (CIP) Inspection

```mermaid
flowchart TD
    S1["EtherNet/IP Encapsulation Header (24 Bytes) • [ Command: 2B ] [ Length: 2B ] [ Session Handle: 4B ] • Command: SendRRData / SendUnitData"]
    S2["Common Industrial Protocol (CIP) Packet • [ Service: 1B ] [ Path Size: 1B ] [ Request Path: N Bytes ]"]
    S3["Service 0x4C / Service 0x4E / Service 0x0E • Read Tag / Write Tag / Get Attribute • (Authorized) / (Inspected) / (Telemetry)"]
    S4["Safety Invariant Breach -＞ Trigger eBPF Drop"]
    S5["Tag: 'ESTOP_BYPASS' == 1"]
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
```

---

## 2. Threat Vector: Unauthorized CIP Tag Writes

Attackers exploit CIP by submitting unauthenticated `Write Tag` (Service `0x4D` / `0x4E`) requests to manipulate safety logic tags (e.g., `EMERGENCY_STOP_BYPASS` or `PRESSURE_RELIEF_OVERRIDE`). 

`libsentinel_plugin_enip.so` parses symbolic CIP paths in memory and drops unauthorized mutations before the Rockwell ControlLogix controller updates its output table.

