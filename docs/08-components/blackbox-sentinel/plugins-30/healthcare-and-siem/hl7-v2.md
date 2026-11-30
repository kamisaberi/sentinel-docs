# HL7 v2 Clinical Protocol Dissector (`libsentinel_plugin_hl7.so`)

The HL7 v2 dissector inspects electronic health record (EHR) and clinical messaging streams communicated over Minimal Lower Layer Protocol (MLLP) on TCP port **2575**. It parses pipe-delimited segment structures (`MSH`, `PID`, `PV1`, `OBX`) to prevent patient identifier tampering, clinical prescription injection, and SQL/Command injections embedded in patient data fields.

---

## 1. MLLP Framing & HL7 Structure

```mermaid
flowchart TD
    S1["MLLP Framing: [ Start Block 0x0B: 1B ] • [ HL7 Text Payload: N Bytes ] • [ End Block: 0x1C 0x0D: 2B ]"]
    S2["HL7 Segment Hierarchy • • MSH: Message Header (Field separator '•', Encoding chars) • • PID: Patient Identification (MRN, Name, DOB) • • ..."]
    S3["Traps Buffer Overflow / Long / Traps Dosage Multipliers & • Strings in PID/OBX Segments / Unsigned Drug Injections • Violation Detected •..."]
    S1 --> S2
    S2 --> S3
```

---

## 2. Invariants & Speed

* **Zero Memory Allocation:** Uses `std::string_view` segment tokenization directly over the incoming network buffer.
* **Dissection SLA:** Validates full admission, discharge, and transfer (ADT) messages in **$< 1.8\,\mu\text{s}$**.

