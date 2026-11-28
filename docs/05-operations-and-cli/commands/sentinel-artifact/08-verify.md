# Command: `sentinel-artifact verify`

## 1. Description & Architectural Duty
`sentinel-artifact verify` recomputes the 4-way SHA-256 Merkle digest across the container's **Manifest**, **Payload**, **Auditable Source**, and **Pre-Flight Test Vector**, and cryptographically verifies the 64-byte **Ed25519** signature in `SpkgHeader` against a supplied public key PEM file. Any single-bit mutation anywhere in the container causes immediate rejection.

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo artifact verify <pub_key.pem> <file.spkg>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact verify <pub_key.pem> <file.spkg>
# Via aryo umbrella:
aryo artifact verify <pub_key.pem> <file.spkg>
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<pub_key.pem>` | Yes | Path to the Ed25519 public key PEM file (developer or Authority CA). |
| `<file.spkg>` | Yes | Path to the `.spkg` container to verify. |

---

## 4. Practical Examples

### Example 1: Verify Authentic `.spkg` Signature
```bash
sentinel-artifact verify dev_public.pem verify_rule/verify_rule.spkg
```
**Verified Empirical Output:**
```text
[VERIFIED] Sentinel Artifact Merkle signature is 100% AUTHENTIC and TAMPER-FREE!
```

### Example 2: Gate Automated Deployment on Cryptographic Verification
```bash
aryo artifact verify /etc/sentinel/authority_key_public.pem modbus_guard.spkg && \
  sudo aryo appliance install modbus_guard.spkg
```

---

## 5. Real-World Operational Scenario
**Air-Gapped Supply-Chain Attestation:** When transferring `.spkg` rules onto an air-gapped industrial site via USB sneakernet, operators verify every package against the organization's offline Authority public key before permitting installation.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/08_verify.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/08_verify.sh --verbose
```
