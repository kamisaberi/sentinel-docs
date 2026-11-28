# Command: `sfs status`

## 1. Description & Architectural Duty
`sfs status` is the Tier-0 **Sovereign Sentinel Filesystem (`sentinel-fs`)** diagnostic command. It displays every canonical privilege-aware directory resolved by `libsentinelfs.so` (`PathResolver`) for the current user (`~/.sentinel` for non-root, `/var/lib/sentinel` for root, or `$SENTINEL_ROOT` when overridden): Authority Root, Scenarios Catalog, Installed Packs, Models CAS Registry, PCAP Store, and Runtime Sockets.

* **Architectural Tier:** Tier 0 — Foundational Core (`sentinel-fs`)
* **Underlying Binary:** `/usr/local/bin/sfs` (dynamically linked to `/usr/local/lib/libsentinelfs.so`)

---

## 2. Command Syntax & Instructions
```bash
sfs status
# Inspect with custom root override:
SENTINEL_ROOT=/tmp/custom_ssfs sfs status
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `status` | Yes | Prints all authoritative SSFS object-class directory anchors for the current execution context. |

---

## 4. Practical Examples

### Example 1: Inspect Active User SSFS Anchor Roots
```bash
sfs status
```
**Verified Empirical Output:**
```text
Authority Root : /home/kami/.sentinel
Scenarios Dir  : /home/kami/.sentinel/scenarios/catalog
Packs Dir      : /home/kami/.sentinel/spkg/installed
Models CAS Dir : /home/kami/.sentinel/models/registry
PCAP Dir       : /home/kami/.sentinel/artifacts/pcaps
Runtime Sockets: /home/kami/.sentinel/runtime/sockets
```

---

## 5. Real-World Operational Scenario
**Zero-Hardcoding Storage Verification:** Confirms that Tier 0–4 binaries resolve paths deterministically under `/var/lib/sentinel`, `~/.sentinel`, or `$SENTINEL_ROOT` with zero legacy `/home/kami` fragmentation.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/complementary/01_sfs_status_resolve.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/complementary/01_sfs_status_resolve.sh --verbose
```
