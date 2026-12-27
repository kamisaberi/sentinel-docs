# Track 1 Master Empirical Summary — Signed CO-RE eBPF & `#![no_std]` Wasm3 `.spkg` Hot-Patching

**Author:** Kamran Saberifard (Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran)  
**Test Host:** Ubuntu 26.04 LTS (`x86_64`, Kernel `7.0+` with `bpf` LSM active), 16-vCPU VMware guest (`Intel Core i9-14900K`, `avx2`/`avx_vnni`), `60 GiB` RAM  
**Master Title (Rank #1):** *Cryptographically Sealed Multi-Tier Bytecode Hot-Patching for Cyber-Physical Edge Appliances: Same-Machine Evaluation of CO-RE eBPF Vaccines, Panic-Elided Rust WebAssembly, and Native Dissectors*

## Stage 0: Compiled Artifact & Ed25519 Sealing Ledgers (`37 / 37` PASS)
* **Tier 0 CO-RE eBPF Vaccines (`12 / 12` PASS, `stage0_ebpf_all12_ledger.json`):** Compiled with `clang 21.1.8`, stripped via `llvm-strip -g` preserving `.BTF` and `.BTF.ext` (`12/12`), `4,336–8,392 B` payloads, `6,354–10,764 B` `.spkg`, `2.47–6.41 ms` (`3.00 ms` mean) Ed25519 verify, `12/12` 1-byte tamper rejected.
* **Tier 1 Rust `#![no_std]` Wasm3 Dissectors (`25 / 25` PASS, `stage0_wasm_all25_ledger.json`):** Compiled with `rustc 1.99.0` (`wasm32-unknown-unknown`, `-C opt-level=s -C panic=abort`), `425–720 B` payloads after `libcore` panic-elision (`862x–1,109x` reduction from `620 KB`), `1,910–2,890 B` `.spkg`, `2.46–4.00 ms` (`2.80 ms` mean) verify, `25/25` 1-byte tamper rejected.

## Stage 1: `Without .spkg` vs. `With .spkg` (`stage1_without_vs_with_spkg.json`)
* **Without `.spkg`:** `sentinel` binary `2,338,968 B`; `5` native `.so` plugins `21,800–26,320 B` (mean `23,724.8 B`); `dlopen` load `673.1–3,409.1 us`; cold CLI launch `8.32 ms` mean; **unsigned 1-byte-tampered `.wasm` accepted into `wasm3` (`0.0%` cryptographic rejection)**.
* **With `.spkg`:** `1,910–10,764 B` signed hot-patches (`8.2x–12.4x` smaller than `.so` for Wasm3, `~810x–1,224x` smaller than full daemon); `2.80–3.00 ms` mean verify + `29.3–117.6 us` Wasm3 load; **`100.0%` (`37/37`) tamper rejection**; **`0.0 ms` packet-loop restart downtime**.

## Stage 2: Native `Tier A` vs. `Tier 1` Wasm3 & Core-Pinning (`stage2_*.json`)
* **All `25` Wasm3 (`100K` frames each, `2.5M` total):** Fixed binary (`21/25`) `41.8–58.0 ns` unpinned / `37.9–61.3 ns` `taskset -c 0` (`51.0–81.0 ns` p99); linear scan (`bgp_bmp_guard`) `96.2 / 107.3 ns`; text scan (`mqtt_sparkplugb`, `rtsp_sdp`, `hl7_mllp`) `243.7–634.7 ns`. Hypervisor preemption caused `max` spikes up to `970.9 us` even on pinned runs (native C++20 also hit `50.98–77.53 us` max), proving multi-sample hysteresis is required over 1-strike watchdog eviction.
* **Apple-to-Apple Native vs. Wasm3 (`taskset -c 0`, `100K` frames):** `iec104` `17.8` vs. `37.9 ns` (`2.13x`), `modbus` `17.4` vs. `50.4 ns` (`2.90x`), `dnp3` `17.9` vs. `47.9 ns` (`2.68x`), `canfd` `16.6` vs. `46.1 ns` (`2.78x`), `gtpu` `18.2` vs. `61.2 ns` (`3.36x`), `hl7` `30.5` vs. `627.9 ns` (`20.59x`).

## Stage 3: Live Linux `7.0` Kernel BPF Verifier (`stage3_kernel_ebpf_verifier.json`)
* **`12 / 12` CO-RE eBPF objects PASSED `bpftool prog loadall`** (`10.89–14.79 ms` verifier load, `368–1,272 B` xlated, **`227–739 B` JITed native x86_64 kernel code**).

## Stage 4: External World Baselines (`stage4_external_world_benchmarks.json`)
* **`10,000`-packet mixed Modbus/IEC-104/GTP-U PCAP (same host):** Suricata `8.0.3` `12,952.94 ms` (`1,295.29 us/pkt` incl. init, `641,520 KB` max RSS); Zeek `9.0.2` `421 ms` inner (`42.1 us/pkt`, `664.07 ms` Docker wall); `nftables` `100`-rule atomic apply `9.02 ms`.
* **Prior Same-Machine Kernel Benchmarks (`kernel_master_scores.json`):** `xdp_drop.o` `43.4 ns/pkt` vs. Suricata `44.44 us/pkt` (`529.93 MB` RSS); CO-RE eBPF `SIGKILL` `435.7 ns` (`0.0%` exploit survival) vs. `auditd` `0.51 ms`, CNCF Falco `61.4 ms` (`147.5 MB`), Cilium Tetragon `v1.8.0` `61.57 ms` (`104.9 MB`, `100%` survival).