# Command: `aryo net telco-status`

## 1. Description & Architectural Duty
`aryo net telco-status` inspects the live Docker container status, health checks, port bindings, and subnets of the active 5G/FinTech simulation mesh (`telco_5g_fintech_grid` or any running `matrix-*` network scenario).

* **Architectural Tier:** Tier 2 (`net-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-net`

---

## 2. Command Syntax & Instructions
```bash
aryo net telco-status
# Direct binary invocation:
aryo-net telco-status
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `telco-status` | Yes | Displays running `matrix-*` 5G UPF, GOOSE IED, ITCH matching engine, and Nexus containers. |

---

## 4. Practical Examples

### Example 1: Inspect Active 5G UPF Simulation Containers
```bash
aryo net telco-status
```
**Verified Empirical Output (while `21_5g_upf_slicing_governor` is live):**
```text
NAMES                                         STATUS                    PORTS
matrix-edge-01-21_5g_upf_slicing_governor     Up 5 seconds
matrix-nexus                                  Up 10 seconds (healthy)   0.0.0.0:9443-9444->9443-9444/tcp, 0.0.0.0:50051->50051/tcp
matrix-device-01-21_5g_upf_slicing_governor   Up 10 seconds             2152/udp, 0.0.0.0:15701->502/tcp
```

---

## 5. Real-World Operational Scenario
**Telecom/FinTech Range Health Check:** Confirms `matrix-ran-gnb-01`, `matrix-edge-upf-01`, `matrix-goose-ied-02`, `matrix-itch-matching-03`, and `matrix-nexus` are healthy before launching slice-hopping or fat-finger drills.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/09_telco_status.sh`
* **Backed Live Scenario:** `21_5g_upf_slicing_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/09_telco_status.sh --verbose
```
