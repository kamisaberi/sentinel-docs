# Command: `sentinel-artifact new <name> cpp`

## 1. Description & Architectural Duty
`sentinel-artifact new <name> cpp` scaffolds a complete **Tier A Native C++20 (`< 120 ns` SLA)** shared-object dissector project. It creates `CMakeLists.txt`, `src/plugin.cpp` (pre-wired with `SENTINEL_REGISTER_PLUGIN`, `PacketView`, and `VerdictBuilder`), `manifest.json`, and `tests/preflight_frame.bin`.

* **Architectural Tier:** Tier 1 — Cryptographic SDK (`blackbox-sentinel/tools/sdk`)
* **Underlying Binary:** `/usr/local/bin/sentinel-artifact`
* **Umbrella Equivalent:** `aryo artifact new <name> cpp` or `aryo package new <name> cpp`

---

## 2. Command Syntax & Instructions
```bash
sentinel-artifact new <name> cpp
# Aliases accepted: cpp, c++, native
aryo artifact new <name> native
```

---

## 3. Arguments & Options
| Argument / Flag | Required | Description |
| :--- | :---: | :--- |
| `<name>` | Yes | Project directory name, shared library stem (`<name>.so`), and manifest slug. |
| `cpp` \| `c++` \| `native` | Yes | Selects Tier A Native C++20 (`latency_sla_ns: 120`, hidden symbol visibility). |

---

## 4. Practical Examples

### Example 1: Scaffold a Tier A C++20 Dissector Project
```bash
sentinel-artifact new water_dosing_cpp cpp
ls -la water_dosing_cpp/ water_dosing_cpp/src/
```
**Verified Empirical Output:**
```text
[+] Successfully scaffolded artifact project in ./water_dosing_cpp/
```

### Example 2: Build the Scaffolded Shared Library & Seal into `.spkg`
```bash
sentinel-artifact new fast_iec104_guard cpp
cmake -S fast_iec104_guard -B fast_iec104_guard/build && cmake --build fast_iec104_guard/build -j
sentinel-artifact pack fast_iec104_guard
```

---

## 5. Real-World Operational Scenario
**Ultra-Low-Latency Wire-Speed Protocol Dissection:** Used by systems engineers implementing custom proprietary SCADA, HFT, or avionics protocol dissectors that require bare-metal C++20 execution (`< 120 ns`) with zero garbage collection or VM overhead.

---

## 6. Automated Verification Script Reference
* **Script Path:** `/home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/03_new_cpp.sh`
* **Backed Live Scenario:** `05_drinking_water_dosing_guard`
* **Run Verification:**
```bash
bash /home/kami/sentinel-stack/tests/cli_individual/sentinel-artifact/03_new_cpp.sh --verbose
```
