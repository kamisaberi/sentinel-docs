# Command: `sentinel-ctl slab stream`

## 1. Description & Architectural Duty
`sentinel-ctl slab stream` blasts zero-copy binary SLAB (`0x534C4142`) telemetry records over UDP loopback (`127.0.0.1:<port>`) at wire rate (`65,000+ EPS`) for high-throughput ingestion testing of local Sentinel daemons and `sentinel-lab` harnesses.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo slab stream <file.slab> [port]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-ctl slab stream <file.slab> [port]
# Via aryo umbrella:
aryo slab stream <file.slab> [port]
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<file.slab>` | Yes | Path to the binary `.slab` dataset file to stream. |
| `[port]` | Optional | Target UDP port on `127.0.0.1` (defaults to `9999`). |

---

## 4. Practical Examples

### Example 1: Stream Binary SLAB Records Over UDP Port 19999
```bash
sentinel-ctl slab stream stream_sample.slab 19999
```
**Observed Output (Note: Anomaly `#3` Logged in Master Audit):**
```text
[*] Blasting zero-copy SLAB stream from stream_sample.slab to 127.0.0.1:19999...
[SUCCESS] Streamed 0 records in 0 ms (0 EPS line rate!)
```
> **Audit Note (Defect `#3` Logged):** `cmd_slab_stream()` currently reads fixed 144-byte chunks (32-dimensional tensors: 16 B header + 32×4 B), so datasets smaller than 144 bytes (such as 4D 64-byte files) stream `0` records. Convert with `<dim>=32` (`sentinel-artifact slab convert in.csv out.slab 32`) until dynamic header-stride parsing is applied.

### Example 2: Stream 32-Dimensional SLAB Telemetry to Default Port 9999
```bash
aryo slab convert telemetry_32d.csv telemetry_32d.slab 32
aryo slab stream telemetry_32d.slab 9999
```

---

## 5. Real-World Operational Scenario
**Edge Inference Load Testing:** Feeds deterministic high-rate binary feature tensors directly into a running Sentinel edge node to measure sustained EPS throughput and neural latency distribution.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/22_slab_stream.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/22_slab_stream.sh --verbose
```
