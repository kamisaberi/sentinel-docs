# Command: `aryo vision vision-down`

## 1. Description & Architectural Duty
`aryo vision vision-down` cleanly dismantles the running **`vision_edge_grid`** Docker Compose project, stops and removes all 8 containers, deletes `matrix_vision_edge_grid_vision-edge-net`, and purges its temporary SSFS workspace.

* **Architectural Tier:** Tier 2 (`vision-guard`) -> Tier 3 (`sentinel-matrix`)
* **Underlying Binary:** `/usr/local/bin/aryo-vision`

---

## 2. Command Syntax & Instructions
```bash
aryo vision vision-down
# Direct binary invocation:
aryo-vision vision-down
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `vision-down` | Yes | Stops and removes all `vision_edge_grid` containers and bridge networks. |

---

## 4. Practical Examples

### Example 1: Dismantle Running Vision Mesh
```bash
aryo vision vision-down
```
**Verified Empirical Output:**
```text
[*] Dismantling scenario project: matrix_vision_edge_grid...
[+] Scenario 'vision_edge_grid' dismantled successfully.
```

### Example 2: Confirm Clean Port Release
```bash
aryo vision vision-down && aryo vision vision-status
```

---

## 5. Real-World Operational Scenario
**Post-Exercise Range Teardown:** Frees host C2 ports (`:50051`, `:9443`, `:9444`) after completing an edge vision privacy or optical-blinding test so other scenarios can boot cleanly.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/09_vision_down.sh`
* **Backed Live Scenario:** `vision_edge_grid`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-vision/09_vision_down.sh --verbose
```
