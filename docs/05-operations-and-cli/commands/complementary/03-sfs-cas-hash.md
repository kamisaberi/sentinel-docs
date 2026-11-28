# Command: `sfs cas-hash`

## 1. Description & Architectural Duty
`sfs cas-hash` computes the authoritative **OpenSSL EVP SHA-256 Content-Addressable Storage (CAS) digest** for any binary asset (ONNX model, PCAP capture, `.spkg` package), matching the exact hash used by `sentinel::fs::CasStore` to deduplicate all 50 provisioned scenario recipes onto just 6 ONNX blobs and 7 PCAP blobs.

* **Architectural Tier:** Tier 0 — Foundational Core (`sentinel-fs`)
* **Underlying Binary:** `/usr/local/bin/sfs`

---

## 2. Command Syntax & Instructions
```bash
sfs cas-hash <file_path>
```

---

## 3. Arguments & Options
| Argument | Required | Description |
| :--- | :---: | :--- |
| `<file_path>` | Yes | Path to any local file to hash via `CasStore` OpenSSL EVP SHA-256. |

---

## 4. Practical Examples

### Example 1: Compute Canonical CAS SHA-256 Digest
```bash
printf 'SSFS_CAS_TEST_PAYLOAD' > /tmp/cas_probe.bin
sfs cas-hash /tmp/cas_probe.bin
```
**Verified Empirical Output:**
```text
2a7907cf123bff4326ef95c7f48d168d021c06ef7780abf1810f23060492a5a7
```

---

## 5. Real-World Operational Scenario
**Deduplication & Asset Integrity Verification:** Confirms whether two scenario ONNX models or PCAP traces share an identical SHA-256 CAS blob hash before staging or auditing air-gapped storage.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/complementary/01_sfs_status_resolve.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/complementary/01_sfs_status_resolve.sh --verbose
```
