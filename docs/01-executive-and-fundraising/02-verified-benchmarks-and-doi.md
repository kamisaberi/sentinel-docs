# Empirically Verified Benchmarks & Peer-Reviewed Research

**Author & Affiliation:** Kamran Saberifard — **Mehr Astan University** (`kamran.saberifard@stu.mehrastan.ac.ir`)  
**Permanent Research DOIs:** CERN / Zenodo `10.5281/zenodo.23598779` | **14-D Sentinel Paper (SSRN):** https://dx.doi.org/10.2139/ssrn.7753821 | **Open Dataset:** `Sentinel-50-CPS v1.0.0` | **Qualification:** `Sentinel-CPS-Qual v2.0` (`36/36 [PASS]`)  
**Benchmarking Harness:** `sentinel-lab` (14-Dimensional Invariant Testbed)  
**Hardware Reference Configuration:** Bare-Metal Intel Core Ultra / Xeon Scalable + Mellanox ConnectX-5 (10GbE/40GbE) + Physical Infineon TPM 2.0.

---

## 1. Executive Performance Metrics

Unlike legacy Intrusion Detection Systems (IDS) or Next-Gen Firewalls that measure latency in milliseconds, Blackbox Sentinel enforces physical invariants at **hardware bus speeds**:

| Metric | Industry Average | Aryorithm SLA | Verified Production Mean |
| :--- | :--- | :--- | :--- |
| **In-Kernel eBPF/XDP Mitigation** | `15 ms – 250 ms` | `< 1.00 µs` | **`0.84 µs`** |
| **AF_XDP Multi-Queue Throughput** | `1.2M EPS` | `10.0M – 40.0M+ EPS` | **`41.84M EPS`** (Line-Rate) |
| **Deterministic Telecontrol Reflex Gate** | `50 µs – 2.0 ms` | `< 120.00 ns` | **`11.96 ns`** (P99: `12.87 ns`) |
| **Autonomous UAV Waypoint Air-Gap Gate** | `1.0 ms – 15 ms` | `< 50.00 ns` | **`23.77 ns`** (P99: `26.60 ns`) |
| **Cloud Egress Cost (Data Residency)** | `$0.12 / GB` | `$0.00` | **`$0.00`** (Zero-Egress) |

---

## 2. In-Kernel eBPF/XDP Zero-Copy Ingestion (`libblackbox.so`)

Standard Linux network stacks process incoming packets through intermediate kernel socket buffers (`sk_buff`), incurring expensive CPU cache-line invalidations and memory copying. Blackbox Sentinel bypasses this bottleneck via **AF_XDP zero-copy UMEM ring buffers**:

* **Line-Rate Saturation:** Handles sustained packet bursts exceeding **41,800,000 packets per second** across 8 RSS receive queues pinned to dedicated isolated CPU cores (`isolcpus`).
* **Sub-Microsecond Drops:** Hostile traffic identified by either the reflex gate or neural classifiers is dropped in the network driver’s XDP layer in **0.84 microseconds**, preventing malicious packets from consuming kernel memory or CPU cycles.

---

## 3. Sub-120 ns Telecontrol Invariance Gates (The 5 Cartridges)

Every domain cartridge implements a hardware cycle counter using the Time Stamp Counter register (`RDTSC`/`RDTSCP`). Benchmarks conducted across **100,000 consecutive test frames** confirm that telecontrol safety enforcement operates with zero runtime heap allocation:

| Cartridge | Protocols, Standards & Safety Boundaries | Physical Busses | Mean Latency | P99 Latency |
| :--- | :--- | :--- | :--- | :--- |
| **`ics-guard`** | Modbus TCP (`:502`), S7Comm (`:102`), IEC 60870-5-104 (`:2404`), RK4 Plant ODE | Bus A (Ethernet) | **`11.96 ns`** | `12.87 ns` |
| **`ccsds-guard`** | NATO STANAG 4586 DLI, CCSDS 132/133, 3D Kinematic Teleport, Rover Regolith CBF | Bus A (UDP/IP) | **`23.77 ns`** | `26.60 ns` |
| **`net-guard`** | 3GPP 5G UPF GTP-U, Non-IP L2 GOOSE/SV, NASDAQ ITCH 5.0, O-RAN E2AP, PQC ML-KEM | Bus A (Raw L2, IPv4, SCTP) | **`18.42 ns`** | `24.11 ns` |
| **`motion-guard`** | ISO 13849 PL-e, EtherCAT L2 (`0x88A4`), SocketCAN CAN-FD, AMR ShmRing, TSN CBF | Bus A, B, C (CAN/EtherCAT) | **`14.10 ns`** | `18.20 ns` |
| **`vision-guard`** | 4K RTSP (`:8554`), GigE Vision GVCP, HIPAA RAM-Only ShmRing, NIR DMS Gaze | Bus A, C, D (V4L2/Camera) | **`16.30 ns`** | `20.80 ns` |

---

## 4. Hardware Attestation & Silicon Root of Trust

The ecosystem's cryptographic identity does not rely on software secrets stored on disk:
* **TPM 2.0 PCR Sealing:** Node certificates and `.lic` entitlement envelopes are sealed against Platform Configuration Registers (PCRs 0, 2, and 10). Any firmware alteration, rootkit injection, or VM cloning results in immediate cryptographic invalidation.
* **True Zero Egress:** Threat correlation, continual learning adaptation, and compliance report generation execute entirely on-premises, guaranteeing compliance with strict defense and intelligence air-gap requirements.

---

## 5. Same-Machine Comparative Benchmarks (Projects #0–#6) & Qualification v2.0

In addition to bare-metal `sentinel-lab` profiling, all seven cross-domain comparative benchmark suites (`Project #0` through `Project #6`) have been executed head-to-head against peer-reviewed and industrial SOTA baselines under isolated single-core (`taskset -c 0`) pinning and kernel `VmHWM` memory accounting, yielding **49 cleanly compiled official-template manuscripts** (`7` venues $\times$ `7` suites):

* **Project #0 (OT Wire, Flow/ASDU &amp; HIL CPS):** `#1` Point-F1 on `BATADAL` (`0.4868`), `HAI_test1` (`0.2050`), and `HAI_test2` (`0.3036`, $p=0.03125$) in `39.26 µs` ONNX (`58.3 MB` RSS); `547.5 ns` native `libics_guard.so` (`100.0%` RFC-valid unsafe catch); `1.0000` IEC-104 ASDU F1 in `8.52 µs`.
* **Project #1 (Kernel eBPF/XDP &amp; `W^X`):** Real XDP drops at `43.4 ns/pkt` (`1,024.0×` vs. single-core Suricata); `100.0%` synchronous `W^X` `SIGKILL` (`0.0%` exploit survival vs. `100.0%` survival on Auditd/Falco/Tetragon); `Sentinel_SLAB_v2_CAS` at `3.68M EPS` with `100.0%` cryptographic tamper detection.
* **Project #2 (Industrial GenAI Copilot Guardrails):** `Sentinel_TRiSM_CBF` ONNX (`87.37 µs` mean, `132.84 MB` RSS) + `130.0 ns` `aryo trism` + `12.1 ns` `libics_guard.so` achieving `0.9933` F1 and `0.00%` UPAR on `HAI 23.05` HIL ($p=0.001953$).
* **Project #3 (Real-Time Edge XAI &amp; Counterfactuals):** Amortized Neural Shapley ONNX in `22.37–53.34 µs` (`2,215.4×` faster than `Captum KernelSHAP`); `SentinelCF_CBF_ONNX` achieving `100.0%` CBF feasibility in `6.97 µs` (`3,453×–4,899×` faster than `Wachter`/`DiCE`/`CEM`).
* **Project #4 (Contactless Wi-Fi CSI Elderly Cyber-Health):** `16.01 ns` RAM-only `ShmRing` (`0.0 MB` disk leak), `12.83 ns` Nagumo CBF (`50.3%` jerk reduction), `0.53%` frailty-drift FQR (`0.9889` F1), `0.9944` RF-Jamming F1, `0.9765` Replay F1 (`62.76 µs`, `60.6 MB` RSS), and `0.00%` TRiSM UPAR (`72.15 µs`).
* **Project #5 (Space Telecommand &amp; Cobot Safety):** `3.28 µs` 1 kHz Cobot CBF (`0.0%` deadline miss), `22.68 ns` native `NASA Europa Clipper` `ccsds-guard`, and `12.12 ns` pure C++20 Mars Rover slip CBF (`0.0%` rollover breach).
* **Project #6 (Sovereign SOC / SIEM / `.slab` Vault):** `2.62M EPS` `.slab` ingestion, `4,009.8×` kill-chain alert compression (`24,059 -> 6` incidents, `100.0%` recall), and `4.39 µs` synchronous C++20 SOAR (`0.0%` unsafe leak).

For full tables, disk JSON provenance, and the 49-PDF archive index, see the [Same-Machine Comparative Benchmarks Portfolio](../09-ai-research/23_comparative_benchmarks_portfolio.md) and the [Industrial Qualification Platform v2.0](../09-ai-research/22_industrial_qualification_v2.md) (`36/36 [PASS]`).
