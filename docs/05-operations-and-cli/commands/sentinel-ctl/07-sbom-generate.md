# Command: `sentinel-ctl sbom generate`

## 1. Description & Architectural Duty
`sentinel-ctl sbom generate` computes cryptographic **SHA-256 digests, filesystem inodes, and byte sizes** across all core installed ecosystem binaries and shared libraries (`/usr/local/bin/{sentinel,mock_plc,sentinel-artifact,nexus-ctl,aryo}` and `/usr/local/lib/{libblackbox.so,libxinfer.so,libsentinelfs.so}`), emitting a **CycloneDX 1.6 Runtime Live-SBOM manifest** (`live_sbom.json`) anchored to `TPM_2_0_PCR10_ATTESTED` with `HARD_SIGKILL` W^X enforcement.

* **Architectural Tier:** Tier 1 — Edge Appliance Operator (`blackbox-sentinel`)
* **Underlying Binary:** `/usr/local/bin/sentinel-ctl`
* **Umbrella Equivalent:** `aryo sbom generate`

---

## 2. Command Syntax & Instructions
```bash
# Production system manifest (/etc/sentinel/live_sbom.json):
sudo sentinel-ctl sbom generate
# Non-root / sandboxed SSFS manifest ($SENTINEL_ROOT/config/live_sbom.json):
sentinel-ctl sbom generate
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `sbom generate` | Yes | Hashes installed Sentinel binaries/libraries and writes `live_sbom.json`. |

---

## 4. Practical Examples

### Example 1: Generate Live-SBOM Inside Isolated SSFS Root
```bash
SENTINEL_ROOT=/tmp/ssfs_sbom sentinel-ctl sbom generate
```
**Verified Empirical Output:**
```text
================================================================================
        GENERATING ARYORITHM LIVE-SBOM RUNTIME INTEGRITY MANIFEST
================================================================================
  [CERTIFIED] /usr/local/bin/sentinel          (Inode: 131237 | 2894dec7ae03511b...)
  [CERTIFIED] /usr/local/bin/mock_plc          (Inode: 131303 | 12b3370bfdf5484b...)
  [CERTIFIED] /usr/local/bin/sentinel-artifact (Inode: 131399 | b60495c174e2697c...)
  [CERTIFIED] /usr/local/bin/nexus-ctl         (Inode: 136150 | 0771cc8f929ad853...)
  [CERTIFIED] /usr/local/bin/aryo              (Inode: 131336 | 148df88868d24186...)
  [CERTIFIED] /usr/local/lib/libblackbox.so    (Inode: 135897 | 89968519960c2c3f...)
  [CERTIFIED] /usr/local/lib/libxinfer.so      (Inode: 131353 | 8f541c601c5b8726...)
  [CERTIFIED] /usr/local/lib/libsentinelfs.so  (Inode: 131395 | c2540ea9aa81294f...)
--------------------------------------------------------------------------------
[+] Successfully generated signed Live-SBOM manifest: /tmp/ssfs_sbom/config/live_sbom.json
================================================================================
```

### Example 2: Generate System Manifest & Activate Enforcement
```bash
sudo aryo sbom generate && sudo aryo sbom enforce
```

---

## 5. Real-World Operational Scenario
**EU NIS2 / CRA Runtime Supply-Chain Baseline (`23_airgapped_cwpp_host_integrity`):** Establishes the immutable cryptographic baseline of every authorized executable and `.so` library immediately after appliance installation.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/07_sbom_generate.sh`
* **Backed Live Scenario:** `23_airgapped_cwpp_host_integrity`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-ctl/07_sbom_generate.sh --verbose
```
