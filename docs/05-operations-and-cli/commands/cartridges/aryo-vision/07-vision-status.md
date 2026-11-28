# Command: `aryo vision vision-status`

## 1. Description & Architectural Duty
`aryo vision vision-status` inspects the live Docker container status, health states, exposed ports, and bridge networks of the active edge vision simulation mesh (`vision_edge_grid` or any running `matrix-*` vision scenario).

* **Architectural Tier:** Tier 2 (`vision-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-vision`

---

## 2. Command Syntax & Instructions
```bash
aryo vision vision-status
# Direct binary invocation:
aryo-vision vision-status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `vision-status` | Yes | Displays running `matrix-*` vision edge, apparatus, and Nexus containers. |

---

## 4. Practical Examples

### Example 1: Inspect Active Edge Vision Containers
```bash
aryo vision vision-status
```
**Verified Empirical Output (while `38_hipaa_patient_fall_eye` is live):**
```text
NAMES                                        STATUS                    PORTS
matrix-edge-01-38_hipaa_patient_fall_eye     Up 5 seconds
matrix-nexus                                 Up 10 seconds (healthy)   0.0.0.0:9443-9444->9443-9444/tcp, 0.0.0.0:50051->50051/tcp
matrix-device-01-38_hipaa_patient_fall_eye   Up 10 seconds             8554/tcp, 0.0.0.0:15701->502/tcp
```

---

## 5. Real-World Operational Scenario
**Edge Vision Range Health Audit:** Confirms `matrix-edge-breach-01`, `matrix-edge-conveyor-02`, `matrix-edge-hipaa-03`, and `matrix-nexus` are healthy before launching RTSP hijack or GigE Vision tamper drills.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/07_vision_status.sh`
* **Backed Live Scenario:** `38_hipaa_patient_fall_eye`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/07_vision_status.sh --verbose
```
