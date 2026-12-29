# Action Packet #03: Project #1: Kernel eBPF/XDP & Synchronous W^X Enforcement

**Wave / Tier:** Wave 1 | **Tier S**  
**Primary Zero-APC Target:** Elsevier Computers & Security / IEEE TDSC (USD 0 Subscription)  
**Backup Target:** USENIX Security / NDSS (if travel funding / remote option confirmed)  
**Primary PDF:** [same_machine_kernel_ebpf_benchmark_papers/elsevier/main.pdf](../../thesis_and_preprints/same_machine_kernel_ebpf_benchmark_papers/elsevier/main.pdf) (11 pp.)  
**1-Page Collaboration Brief PDF:** [03_project1_kernel_ebpf_xdp_collab_brief.pdf](../briefs/03_project1_kernel_ebpf_xdp_collab_brief.pdf)  
**Exclusion Reminder:** `prop17` (`journal_prop17` / `thesis_prop17`) is strictly **excluded** from this kit.

## Live Extracted Context / Summary (Read-Only From Host)
# Project #1  Sovereign Kernel eBPF/XDP, W^X Containment & Syscall Security Master Summary ## Stage 1: Real Kernel xdp_drop.o vs. nftables, iptables & Suricata 8.0.3 - Real Kernel XDP (xdp_drop.o): 43.4 ns/pkt (59,296 IP drops + 29,649 5G GTP-U slice drops, 1024.0x faster per packet than Suricata 8.0.3 at 44.44 us/pkt and 529.93 MB RSS). - Linux nftables / iptables: 59,394 / 59,361 drops (incurring 118,787 sk_buff allocations; 0 5G GTP-U slice inspection). - Native C++20 net-guard: 13.2156 ns mean / 13.8093 ns P99...

## Available Formatted Variants (SUBMIT **EXACTLY ONE** ONLY!)
| Relative Path Under `thesis_and_preprints/` | Pages | Size |
| :--- | :---: | ---: |
| `same_machine_kernel_ebpf_benchmark_papers/acm/main.pdf` | 8 pp. | 526.9 KB |
| `same_machine_kernel_ebpf_benchmark_papers/elsevier/main.pdf` | 11 pp. | 520.4 KB |
| `same_machine_kernel_ebpf_benchmark_papers/ieee/main.pdf` | 8 pp. | 294.8 KB |
| `same_machine_kernel_ebpf_benchmark_papers/industrial_dossier/main.pdf` | 9 pp. | 211.6 KB |
| `same_machine_kernel_ebpf_benchmark_papers/mdpi/main.pdf` | 11 pp. | 342.2 KB |
| `same_machine_kernel_ebpf_benchmark_papers/springer/main.pdf` | 14 pp. | 411.5 KB |
| `same_machine_kernel_ebpf_benchmark_papers/usenix/main.pdf` | 10 pp. | 206.7 KB |

## Overlap / Ethics / Framing Safeguards
* **Overlap / Salami-Slicing Guard:** Cross-cite Track 1 (#01) clearly: Project #1 covers synchronous kernel-level W^X / XDP enforcement vs. Falco/Tetragon/Suricata.
* **Dual-Use / Screening Framing:** Frame around defensive runtime containment and elimination of userspace-daemon detection races.
* **Honest Environment Line:** Disclose local Ubuntu 26.04 virtualized setup (no physical TPM 2.0, ARM64, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover).

## 7-Stage Execution Checklist (Check Off In Order)
- [ ] **Stage 1 — Independence Check:** Confirm zero supervisor contribution & zero `prop17` thesis conflict (see `templates/05_non_thesis_independence_confirmation.md`).
- [ ] **Stage 2 — Overlap & Proof Check:** Verify figures, claims, and explicit cross-citations to existing Zenodo/SSRN preprints.
- [ ] **Stage 3 — Open Preprint DOI:** Upload **one** canonical PDF to **CERN / Zenodo** (reserve DOI, CC-BY-4.0) or **SSRN** (see `templates/01_zenodo_ssrn_preprint_upload_checklist.md`). Paste live DOI here: `[INSERT NEW DOI]`.
- [ ] **Stage 4 — Mirror Visibility:** Link the new DOI onto **ORCID**, **Google Scholar**, and **ResearchGate** (1 record per paper; see `templates/03_researchgate_orcid_scholar_mirror_guide.md`).
- [ ] **Stage 5 — Targeted Ethical Co-Author Outreach:** Send 10–15 tailored emails to **EU / UK / AU / JP / KR** postdocs & assistant professors (NOT U.S. freezes — see Aug 24, 2026 OFAC note) inviting genuine extension work below + attach `briefs/03_project1_kernel_ebpf_xdp_collab_brief.pdf`.
- [ ] **Stage 6 — Submit to Zero-APC Venue:** Either proceed **solo** or with your **new contributing co-author** after the extension is done; select **Subscription / Hybrid (USD 0 APC)** — NEVER both Elsevier & MDPI!
- [ ] **Stage 7 — Archive Receipt & Leverage:** Save Editorial Manager / ScholarOne confirmation PDF + Manuscript ID for PhDs, `CYBERSURE` / `SH` / `DAAD` / `MEXT`, UK Global Talent, and Australia 858.

## Zenodo / SSRN Metadata Copy-Paste Block
* **Author:** `Saberifard, Kamran` | **Affiliation:** `Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran` | **ORCID:** `[YOUR ORCID]`
* **License:** `CC-BY-4.0` | **Type:** `Publication / Preprint`
* **Keywords:** `eBPF, XDP, BPF-LSM, synchronous enforcement, Linux kernel security, runtime containment, Falco, Tetragon`
* **Related Identifiers:** `Zenodo 10.5281/zenodo.23598779 | SSRN 10.2139/ssrn.7753821 | Sentinel-50-CPS v1.0.0 (CC-BY-4.0)`

## Ethical Next-Stage Extension Hook (Real Co-Authorship — NOT Gift Authorship!)
* **Target Collaborators:** Linux kernel security, container runtime security, eBPF observability, and OS systems researchers (EU, UK, AU, JP, KR).
* **Proposed Joint Extension:** Extend with multi-kernel LTS regression evaluation, physical ARM64 / server-NIC line-rate profiling, or formal state-machine verification.

## Ready-to-Send Targeted Collaboration Email (EU / UK / AU / JP / KR)
**Subject:** Reproducible preprint (`[INSERT DOI]`) & potential joint extension — Kernel eBPF/XDP & Synchronous W^X Enforcement

Dear Dr. `[Lastname]`,

I read your recent work on **`[EXACT PAPER TITLE & VENUE]`**, particularly `[one genuine technical detail]`. I recently archived an open, reproducible preprint on a closely related topic (**DOI: `[INSERT NEW ZENODO/SSRN DOI]`**; 1-page visual summary attached).

My local work covers the initial empirical implementation and automated tests, and I would be genuinely interested in exploring a **joint follow-up extension** where your group's expertise could make a substantive contribution—specifically: **Extend with multi-kernel LTS regression evaluation, physical ARM64 / server-NIC line-rate profiling, or formal state-machine verification.**

If this aligns with your group (or a senior PhD student / postdoc), I would be delighted to share the full reproducible artifacts and discuss a scoped collaboration plan and clear author roles. Zero obligation at all—and thank you for your time.

Best regards,  
**Kamran Saberifard**  
Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com

## ResearchGate / LinkedIn / Academic Social Mirror Post
> New open preprint: **Project #1: Kernel eBPF/XDP & Synchronous W^X Enforcement** (DOI: `[INSERT NEW DOI]`). Defensive, reproducible benchmark work anchored in open artifacts (`Sentinel-50-CPS` / Zenodo / SSRN). Looking for technical critique and collaborators interested in the next-stage extension (Extend with multi-kernel LTS regression evaluation, physical ARM64 / server-NIC line-rate profiling, or formal state-machine verification.). Feedback welcome!

## Zero-APC Journal Submission Cover Letter
Dear Editor-in-Chief,

Please consider our manuscript **`[EXACT MANUSCRIPT TITLE]`** for publication in **`Elsevier Computers & Security / IEEE TDSC (USD 0 Subscription)`** (subscription / non-Open-Access track, USD 0 APC).

The manuscript presents a reproducible, strictly defensive contribution backed by verified artifacts and honest disclosure of experimental boundaries. Cross-cite Track 1 (#01) clearly: Project #1 covers synchronous kernel-level W^X / XDP enforcement vs. Falco/Tetragon/Suricata. We confirm that this manuscript is not under simultaneous consideration at any other venue, and that all listed authors have reviewed and approved this submission.

Sincerely,  
**Kamran Saberifard** (Corresponding Author) | `[Add co-author(s) ONLY if they made substantive contributions and approved in writing]`
