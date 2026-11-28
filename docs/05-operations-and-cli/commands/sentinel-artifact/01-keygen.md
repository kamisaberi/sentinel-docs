# Command: `sentinel-artifact keygen`

## 1. Description & Architectural Duty
`sentinel-artifact keygen` generates a cryptographically secure **OpenSSL EVP Ed25519 asymmetric developer keypair** (`<prefix>_private.pem` and `<prefix>_public.pem`). This keypair is used to sign 4-way SHA-256 Merkle `.spkg` containers, `.spcap` captures, and Hub artifact uploads.

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo artifact keygen <prefix>` or `aryo package keygen <prefix>`

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact keygen <prefix>
# Via aryo umbrella:
aryo artifact keygen <prefix>
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<prefix>` | Yes | Output path prefix. Generates `<prefix>_private.pem` (Ed25519 signing key) and `<prefix>_public.pem` (verification key). |

---

## 4. Practical Examples

### Example 1: Generate Persistent Developer Keypair in SSFS PKI Store
```bash
mkdir -p ~/.sentinel/pki/certs
sentinel-artifact keygen ~/.sentinel/pki/certs/developer
```
**Verified Empirical Output:**
```text
[+] Generated Ed25519 Keypair:
    Private Key: /home/kami/.sentinel/pki/certs/developer_private.pem
    Public Key : /home/kami/.sentinel/pki/certs/developer_public.pem
```

### Example 2: Generate Ephemeral Keypair for CI/CD Signing
```bash
aryo artifact keygen /tmp/ci_release_key
ls -l /tmp/ci_release_key_*.pem
```

---

## 5. Real-World Operational Scenario
**First-Time Developer Onboarding:** Before authoring, sealing, or publishing custom Modbus/S7/IEC-104 `.spkg` extensions to `hub.aryorithm.com`, an OT security engineer mints their Ed25519 identity keypair so every edge appliance can cryptographically attest package provenance.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/01_keygen.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/01_keygen.sh --verbose
```
