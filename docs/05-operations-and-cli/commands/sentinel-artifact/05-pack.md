# Command: `sentinel-artifact pack`

## 1. Description & Architectural Duty
`sentinel-artifact pack` automatically discovers a project's `manifest.json`, compiled payload (`.so`, `.wasm`, or `.lua`), auditable source code, pre-flight test vector (`tests/preflight_frame.bin`), and Ed25519 private key via the SSFS PKI hierarchy, then seals all four sections into a **4-way SHA-256 Merkle Ed25519-signed `.spkg` container** (`SpkgHeader` magic `ARYOSPKG`).

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo artifact pack [dir] [key.pem]` or `aryo package pack [dir] [key.pem]`

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact pack [dir] [priv_key.pem]
# Via aryo umbrella:
aryo artifact pack [dir] [priv_key.pem]
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `[dir]` | Optional | Project directory containing `manifest.json` (defaults to `.`). |
| `[priv_key.pem]` | Optional | Explicit Ed25519 signing private key. If omitted, searches SSFS `PkiCerts` and auto-generates a persistent developer keypair if none exists. |

---

## 4. Practical Examples

### Example 1: Auto-Pack & Sign with Explicit Ed25519 Key
```bash
sentinel-artifact pack water_pack_rule /path/to/dev_private.pem
```
**Verified Empirical Output:**
```text
[+] Automatically enrolled 64-char Hex author_public_key into manifest.json
[*] Auto-Packing Project Directory: water_pack_rule
    ├── Manifest : water_pack_rule/manifest.json
    ├── Binary   : water_pack_rule/water_pack_rule.lua
    ├── Source   : water_pack_rule/water_pack_rule.lua
    ├── Key      : /path/to/dev_private.pem
    └── Target   : water_pack_rule/water_pack_rule.spkg
[+] Successfully packed unified Sentinel Artifact: water_pack_rule/water_pack_rule.spkg
    ├── Header Size      : 108 bytes
    ├── Executable Binary: 398 bytes
    ├── Auditable Source : 398 bytes
    └── Pre-flight Packet: 8 bytes
```
> **Audit Note (Defect `#1` Logged):** When an explicit `[priv_key.pem]` differs from the enrolled key saved in `~/.sentinel/config/credentials.json`, `cmd_pack_dir()` currently injects `credentials.json`'s `author_public_key` into `manifest.json`, causing `sentinel-ctl install` to reject the signature unless the enrolled key is used.

### Example 2: Auto-Pack Current Working Directory Using Default SSFS Key
```bash
cd water_pack_rule && aryo artifact pack
```

---

## 5. Real-World Operational Scenario
**Release Packaging for Fleet Distribution:** Converts an audited extension workspace into a single immutable, tamper-evident `.spkg` binary ready for `sentinel-artifact test`, `aryo publish`, or air-gapped USB deployment.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/05_pack.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/05_pack.sh --verbose
```
