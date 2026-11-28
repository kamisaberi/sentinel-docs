# Command: `aryo motion verify-shm`

## 1. Description & Architectural Duty
`aryo motion verify-shm` validates **POSIX `/dev/shm` lock-free shared-memory ring (`MOT1`, Bus C) obstacle-collision and brake-thermal safety enforcement** inside `motion-guard`. It proves that autonomous mobile robot (AMR) velocity commands contradicting 3D LiDAR obstacle proximity are deterministically halted in zero-copy memory.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`motion-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-motion`
* **Ingress Core:** Bus C — POSIX `/dev/shm` `ShmRing` (`MOT1`)

---

## 2. Command Syntax & Instructions
```bash
aryo motion verify-shm
# Direct binary invocation:
aryo-motion verify-shm
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `verify-shm` | Yes | Evaluates an AMR ShmRing motion vector violating LiDAR obstacle clearance and verifies rejection. |

---

## 4. Practical Examples

### Example 1: Standard ShmRing AMR Obstacle Verification
```bash
aryo motion verify-shm
```
**Verified Empirical Output:**
```text
[aryo-motion] ShmRing Obstacle Stop: REJECT_SHM_OBSTACLE_COLLISION
```

### Example 2: Verify Against Live AMR 3D Pallet Obstacle Twin
```bash
aryo scenario up 29_amr_3d_pallet_obstacle
aryo motion verify-shm
aryo scenario down 29_amr_3d_pallet_obstacle
```

### Example 3: Pair with Lab AMR ShmRing Harness
```bash
aryo motion verify-shm && aryo lab motion-shm-obstacle
```

---

## 5. Real-World Operational Scenario
**Warehouse Autonomous Mobile Robot Fleet (`29_amr_3d_pallet_obstacle`):** Ensures that even if a high-level ROS 2 / DDS navigation planner is hijacked, the zero-copy `MOT1` ShmRing safety gate enforces an immediate collision stop when a pallet or worker enters the 3D LiDAR safety cone.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/04_verify_shm.sh`
* **Backed Live Scenario:** `29_amr_3d_pallet_obstacle`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-motion/04_verify_shm.sh --verbose
```
