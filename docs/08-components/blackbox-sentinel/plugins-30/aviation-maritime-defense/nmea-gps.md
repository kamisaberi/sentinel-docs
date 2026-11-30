# NMEA 0183/2000 GPS Navigation Dissector (`libsentinel_plugin_nmea.so`)

The NMEA dissector monitors marine and aviation GPS/GNSS receiver sentences communicated over UDP/TCP networks (ports **10110, 2000**) or RS-422 serial bridges. It verifies sentence checksums, Horizontal Dilution of Precision (HDOP), and position continuity across `$GPGGA`, `$GPRMC`, and `$GPVTG` sentences.

---

## 1. Sentence Parsing & Validation

```mermaid
flowchart TD
    S1["[ Sentence: $GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47 ]"]
    S2["1. Hardware XOR Checksum Verification (Must match 0x47) • 2. Satellite Fix Quality Check (0 = Invalid, 1 = GPS Fix) • 3. Satellite Tracki..."]
    S3["Positional Delta Engine • Traps instantaneous coordinate teleportation • Flags satellite count drops accompanied by sudden jumps"]
    S1 --> S2
    S2 --> S3
```

---

## 2. Invariants & Speed

* **SIMD XOR Checksumming:** Validates NMEA ASCII checksums using AVX2 instructions in **$< 40\,\text{ns}$**.
* **Spoofing Alert:** When HDOP reports optimal geometry ($< 1.0$) but satellite constellation counts drop to zero, GPS jamming/spoofing is flagged immediately.

