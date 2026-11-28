# Command: `aryo net bench`

## 1. Description & Architectural Duty
`aryo net bench` runs a deterministic **100,000-sample 3GPP 5G GTP-U slice decapsulation benchmark** inside the Tier-2 Telecom, Raw L2 & FinTech cartridge (`net-guard` / `/usr/local/bin/aryo-net`), proving sub-120 nanosecond wire-speed enforcement with zero heap allocation.

* **Architectural Tier:** Tier 2 — Domain Cartridge (`net-guard`)
* **Underlying Binary:** `/usr/local/bin/aryo-net` (linked to `libsentinelfs.so`)

---

## 2. Command Syntax & Instructions
```bash
aryo net bench
# Direct binary invocation:
aryo-net bench
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `bench` | Yes | Runs 100,000 GTP-U slice decapsulation and enforcement cycles and prints mean nanosecond latency. |

---

## 4. Practical Examples

### Example 1: Standard 100k GTP-U Benchmark
```bash
aryo net bench
```
**Verified Empirical Output:**
```text
[aryo-net] Mean Latency (100k GTP-U frames): 11.9027 ns
```

### Example 2: Benchmark Alongside Live 5G UPF Slicing Twin
```bash
aryo scenario up 21_5g_upf_slicing_governor
aryo net bench
aryo scenario down 21_5g_upf_slicing_governor
```

---

## 5. Real-World Operational Scenario
**Private 5G UPF Line-Rate Qualification (`21_5g_upf_slicing_governor`):** Telecom engineers validate that N3 GTP-U (`UDP :2152`) TEID/slice inspection adds under 15 ns per frame on edge UPF appliances before enabling URLLC industrial slicing.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/01_bench.sh`
* **Backed Live Scenario:** `21_5g_upf_slicing_governor`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/cartridges/aryo-net/01_bench.sh --verbose
```
