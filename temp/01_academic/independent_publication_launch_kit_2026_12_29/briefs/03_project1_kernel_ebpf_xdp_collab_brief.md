# Collaboration Brief: 03 Project1 Kernel Ebpf Xdp

**Author:** Kamran Saberifard | Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Note:** Exact Markdown twin of the 1-page pure B&W PDF brief.

## Executive Snapshot (Extracted Read-Only From Verified Local Files)
# Project #1 Sovereign Kernel eBPF/ XDP, W\^X Containment & Syscall Security Master Summary ## Stage 1: Real Kernel xdp_ drop.o vs. nftables, iptables & Suricata 8.0.3 - Real Kernel XDP (xdp_ drop.o): 43.4 ns/ pkt (59,296 IP drops + 29,649 5G GTP-U slice drops, 1024.0x faster per packet than Suricata 8.0.3 at 44.44 us/ pkt and 529.93 MB RSS). - Linux nftables / iptables: 59,394 / 59,361 drops (incurring 118,787 sk_ buff allocations; 0 5G GTP-U slice inspection). - Native C++20 net-guard: 13.2156 ns mean / 13.8093 ns P99...

## Why I Am Reaching Out: Substantive Next-Stage Extension (Ethical Co-Authorship)
-2 -2 Joint Extension: Extend with multi-kernel LTS regression evaluation, physical ARM64 / server-NIC line-rate profiling, or formal state-machine verification. [2pt]Target Collaborator Profile: Linux kernel security, container runtime security, eBPF observability, and OS systems researchers (EU, UK, AU, JP, KR).

## Provenance, Ethics & Transparent Limitations
Existing Open Baseline: Zenodo 10.5281/ zenodo.23598779 | SSRN 10.2139/ ssrn.7753821 | Sentinel-50-CPS v1.0.0 (CC-BY-4.0) Available Canonical PDF: same_ machine_ kernel_ ebpf_ benchmark_ papers/ elsevier/ main.pdf (11 pp.; one venue submitted at a time). Overlap & Authorship Integrity: Cross-cite Track 1 (#01) clearly: Project #1 covers synchronous kernel-level W\^X / XDP enforcement vs. Falco/ Tetragon/ Suricata. Authorship on any joint extension strictly follows COPE / IEEE / Elsevier intellectual-contribution rules (no gift/guest authorship). Framing & Hardware Honesty: Frame around defensive runtime containment and elimination of userspace-daemon detection races. Evaluated on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover locally).

## Suggested Collaboration Steps (Low-Friction)
Review the full open preprint PDF via the DOI above (full reproducible artifacts available immediately upon reply). Hold a brief 20-minute online call to scope the exact next-stage extension and realistic CRediT author roles. Draft a short shared milestone memo and target a zero-APC subscription / hybrid Q1 journal or peer-reviewed workshop. 4pt : eBPF, XDP, BPF-LSM, synchronous enforcement, Linux kernel security, runtime containment, Falco, Tetragon
