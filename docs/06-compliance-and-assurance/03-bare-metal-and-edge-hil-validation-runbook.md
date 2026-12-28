# Bare-Metal Silicon, Edge Hardware & Physical HIL Validation Runbook (P4 / TRL 7–8)

<div class="aryo-hero" markdown="1">
<span class="aryo-hero-badge">TRL 6 &rarr; TRL 7/8 Hardware Qualification Playbook • Tracks 5A–5D • Zero-Shortcut Acceptance Gates</span>

This operational runbook specifies the exact bare-metal Linux kernel configuration, physical NIC zero-copy `AF_XDP` procedures, discrete TPM 2.0 silicon attestation steps, constrained ARM64 edge power/thermal profiling, and physical Hardware-in-the-Loop (HIL) acceptance criteria required to qualify **Blackbox Sentinel** on physical silicon outside virtualization.

* **Author &amp; Institutional Affiliation:** Kamran Saberifard — **Mehr Astan University** (Astaneh-ye Ashrafiyeh, Iran) | `kamran.saberifard@stu.mehrastan.ac.ir` • `kamran.saberifard@aryorithm.com` • `kamisaberi@gmail.com`
* **Software Baseline:** `Sentinel-CPS-Qual v3.0` (`50/50 [PASS]`, `6.3 MB` archive) &bull; Objective 4 Assurance Ledger (`1.25M` ASan/UBSan mutations, `5M`-frame `0`-alloc soak)
* **Automated Pre-Flight Auditor:** `/home/kami/sentinel-docs/temp/04_releases_and_assurance/baremetal_edge_hil_p4/preflight_hardware_audit.sh`
</div>

---

## 1. Tiered Hardware Bill of Materials (BOM)

| Tier | Tracks Enabled | Required Physical Hardware | Est. Cost | Qualification Outcome |
| :--- | :---: | :--- | :---: | :--- |
| **Tier 1 — Entry Edge Lab** | **5C &amp; 5D** | 1&times; ARM64 Edge Board (Raspberry Pi 5 8GB or NVIDIA Jetson Orin Nano); 2&times; ESP32-S3 DevKits (Wi-Fi CSI Tx/Rx); *(opt.)* USB-to-CAN-FD (`SocketCAN`) | `~$150–$350` | Native `aarch64` `50/50` qualification, Watts/thermal envelope, live OpenPLC Modbus/TCP HIL, and physical 64-subcarrier Wi-Fi CSI capture. |
| **Tier 2 — Bare-Metal Network &amp; TPM** | **5A &amp; 5B** | 1&times; Bare-metal x86-64 Linux host (Ubuntu 24.04/26.04) with discrete TPM 2.0 (`/dev/tpmrm0`); 1&times; Dual-port XDP-native 10GbE NIC (Intel X710/E810 or Mellanox ConnectX-5/6 Lx) + SFP+ DAC loopback | `~$200–$400` *(existing PC)* | True driver-level `XDP_FLAGS_DRV_MODE` / zero-copy `AF_XDP` wire-rate drops and physical TPM 2.0 PCR 0/2/10 hardware attestation. |
| **Tier 3 — Industrial HIL Rig** | **5A–5D (Full)** | Physical DIN-rail PLC (Siemens S7-1200 / Schneider Modicon / Beckhoff EtherCAT EK1100), managed switch with SPAN mirror port, inline power meter (INA219 / Joulescope) | `~$1,500–$5,000+` | Third-party IEC 62443 / ISO/TS 15066 laboratory FAT/SAT certification on real industrial control hardware. |

---

## 2. Step 0 — Mandatory Pre-Flight Hardware Audit

Before running any physical track on a provisioned machine, execute the read-only pre-flight auditor to verify bare-metal boot status, kernel eBPF/XDP flags, `/dev/tpmrm0`, NIC driver capabilities, CPU isolation, and power sensors:

```bash
bash /home/kami/sentinel-docs/temp/04_releases_and_assurance/baremetal_edge_hil_p4/preflight_hardware_audit.sh
```

---

## 3. Track 5A — Bare-Metal Zero-Copy `AF_XDP` & Real-Time Determinism

### Kernel &amp; NIC Preparation
1. Configure GRUB kernel boot parameters for deterministic core isolation (example pinning cores 2–7):
   ```text
   GRUB_CMDLINE_LINUX_DEFAULT="quiet isolcpus=2-7 nohz_full=2-7 rcu_nocbs=2-7 intel_iommu=on iommu=pt"
   ```
2. Pin physical NIC RSS queues and attach `xdp_filter.o` in **native driver mode** (`xdpdrv`, rejecting Generic SKB fallback):
   ```bash
   sudo ethtool -L <NIC_IFACE> combined 4
   sudo ip link set dev <NIC_IFACE> xdpdrv obj /usr/local/lib/blackbox/xdp_filter.o sec xdp
   sudo ip -details link show dev <NIC_IFACE> | grep -E "xdp|prog/xdp"
   ```
3. **Acceptance Gate (`5A`):** `XDP_FLAGS_DRV_MODE` active on physical NIC, `0` kernel `sk_buff` allocations on dropped flows, `< 1.0 µs` driver drop latency verified via `perf stat` / `bpf_prog_info.run_time_ns`, and sustained `10GbE` loopback stability without packet ring overrun.

---

## 4. Track 5B — Physical Discrete TPM 2.0 Silicon Attestation

1. Verify physical hardware device exposure and read live SHA-256 PCR banks `0, 2, 10`:
   ```bash
   ls -l /dev/tpmrm0
   sudo tpm2_getcap properties-fixed | grep -E "TPM2_PT_MANUFACTURER|TPM2_PT_FIRMWARE"
   sudo tpm2_pcrread sha256:0,2,10
   ```
2. Generate a hardware-bound identity token and verify negative tamper invalidation:
   ```bash
   sudo sentinel-ctl hardware status
   ```
3. **Acceptance Gate (`5B`):** Non-virtualized `/dev/tpmrm0` manufacturer string (e.g., Infineon/Nuvoton), valid signed AIK quote over PCRs `0, 2, 10`, and verified seal invalidation when an unauthorized PCR extension is simulated on a test PCR bank.

---

## 5. Track 5C — Constrained ARM64 Edge Qualification &amp; Power Profiling

1. Unpack the `6.3 MB` portable release archive (`sentinel-cps-qual-v3.0.tar.gz`) on the ARM64 board (Raspberry Pi 5 or Jetson Orin Nano) and execute the full offline suite:
   ```bash
   tar -xzf sentinel-cps-qual-v3.0.tar.gz
   cd sentinel-cps-qual-v3
   python3 -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   python3 run_deep_qualification_v3.py --mode closed-loop-hil --target virtual-rk4
   ```
2. Compile and run `soak_zero_alloc_cert` natively on `aarch64` (`g++ -std=c++20 -O3`) while recording board power (`tegrastats` on Jetson or `vcgencmd pmic_read_adc` / INA219 on Raspberry Pi 5).
3. **Acceptance Gate (`5C`):** **`50 / 50 [PASS]`** on `aarch64`, **`0`** hot-path heap allocations over `5,000,000` frames, `VmHWM < 150 MB` across all ONNX models, and P99 inference latency strictly `< 10 ms` (1 PLC scan cycle) within the passive thermal envelope (`< 75 °C`).

---

## 6. Track 5D — Physical Hardware-in-the-Loop (HIL) Fieldbus &amp; RF Transceivers

1. **Physical PLC / OpenPLC Shadow-Audit:**
   ```bash
   python3 run_deep_qualification_v3.py --mode shadow-audit --target openplc --host <PLC_IP> --port 502
   ```
   Verify **`0` unauthorized FC05/FC06/FC16 write frames** emitted on the physical wire while logging SHA-256-sealed `.slab` and `.pcap` captures.
2. **Physical `SocketCAN` CAN-FD (`motion-guard`):** Bring up `can0` (`ip link set can0 up type can bitrate 500000 dbitrate 2000000 fd on`) and stream live frames through `libmotion_guard.so`, confirming sub-microsecond semantic violation interception.
3. **Physical Wi-Fi CSI Transceiver (`Project #4`):** Capture live 64-subcarrier ESP32-S3 CSI frames into volatile RAM-only `ShmRing`, confirming `0.0 MB` persistent disk writes and stable inference under physical motion and narrowband RF interference.

---

## 7. Master TRL 7/8 Sign-Off Checklist

| Track | Primary Hardware Target | Quantitative Pass Criterion | Evidence Artifact to Archive |
| :---: | :--- | :--- | :--- |
| **5A** | Physical 10GbE NIC (`xdpdrv`) | `< 1.0 µs` driver drop, `0` `sk_buff` on drop | `track5a_xdp_baremetal.json` |
| **5B** | Discrete TPM 2.0 (`/dev/tpmrm0`) | Valid PCR `0,2,10` quote + tamper reject | `track5b_tpm2_attestation.json` |
| **5C** | ARM64 Edge Board (RPi 5 / Jetson) | `50/50 PASS`, `0` allocs, `< 10 ms` P99 | `track5c_arm64_power_soak.json` |
| **5D** | Physical PLC / CAN-FD / ESP32 CSI | `0` shadow writes, `0.0 MB` CSI disk leak | `track5d_physical_hil.json` |
