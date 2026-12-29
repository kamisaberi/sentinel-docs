# Action Packet #01: Track 1 (Paper A): .spkg Bytecode Hot-Patching (eBPF + Rust Wasm3)

**Wave / Tier:** Wave 1 | **Tier S**  
**Primary Zero-APC Target:** Elsevier Computers & Security (Subscription / USD 0 APC)  
**Backup Target:** IEEE TDSC (Traditional Track) or USENIX Security / ACM CCS (if funded)  
**Primary PDF:** [same_machine_spkg_bytecode_hotpatch_papers/elsevier/main.pdf](../../thesis_and_preprints/same_machine_spkg_bytecode_hotpatch_papers/elsevier/main.pdf) (10 pp.)  
**1-Page Collaboration Brief PDF:** [01_track1_spkg_ebpf_wasm3_collab_brief.pdf](../briefs/01_track1_spkg_ebpf_wasm3_collab_brief.pdf)  
**Exclusion Reminder:** `prop17` (`journal_prop17` / `thesis_prop17`) is strictly **excluded** from this kit.

## Live Extracted Context / Summary (Read-Only From Host)
# Track 1 Master Empirical Summary  Signed CO-RE eBPF & #![no_std] Wasm3 .spkg Hot-Patching Author: Kamran Saberifard (Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran) Test Host: Ubuntu 26.04 LTS (x86_64, Kernel 7.0+ with bpf LSM active), 16-vCPU VMware guest (Intel Core i9-14900K, avx2/avx_vnni), 60 GiB RAM Master Title (Rank #1): *Cryptographically Sealed Multi-Tier Bytecode Hot-Patching for Cyber-Physical Edge Appliances: Same-Machine Evaluation of CO-RE eBPF Vaccines, Pani...

## Available Formatted Variants (SUBMIT **EXACTLY ONE** ONLY!)
| Relative Path Under `thesis_and_preprints/` | Pages | Size |
| :--- | :---: | ---: |
| `same_machine_spkg_bytecode_hotpatch_papers/acm/main.pdf` | 8 pp. | 575.8 KB |
| `same_machine_spkg_bytecode_hotpatch_papers/elsevier/main.pdf` | 10 pp. | 613.7 KB |
| `same_machine_spkg_bytecode_hotpatch_papers/ieee/main.pdf` | 8 pp. | 311.4 KB |
| `same_machine_spkg_bytecode_hotpatch_papers/industrial_dossier/main.pdf` | 9 pp. | 337.1 KB |
| `same_machine_spkg_bytecode_hotpatch_papers/mdpi/main.pdf` | 11 pp. | 387.3 KB |
| `same_machine_spkg_bytecode_hotpatch_papers/springer/main.pdf` | 15 pp. | 448.9 KB |
| `same_machine_spkg_bytecode_hotpatch_papers/usenix/main.pdf` | 9 pp. | 231.3 KB |

## Overlap / Ethics / Framing Safeguards
* **Overlap / Salami-Slicing Guard:** Check cross-citation vs. Paper #03 (Project #1 eBPF/XDP) — clearly separate hot-patch supply-chain signing/Wasm3 ABI from synchronous W^X enforcement.
* **Dual-Use / Screening Framing:** Frame as safe, downtime-free defensive policy updates & NIS2/Cbw resilience (avoid kernel-evasion wording).
* **Honest Environment Line:** Disclose local Ubuntu 26.04 virtualized setup (no physical TPM 2.0, ARM64, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover).

## 7-Stage Execution Checklist (Check Off In Order)
- [ ] **Stage 1 — Independence Check:** Confirm zero supervisor contribution & zero `prop17` thesis conflict (see `templates/05_non_thesis_independence_confirmation.md`).
- [ ] **Stage 2 — Overlap & Proof Check:** Verify figures, claims, and explicit cross-citations to existing Zenodo/SSRN preprints.
- [ ] **Stage 3 — Open Preprint DOI:** Upload **one** canonical PDF to **CERN / Zenodo** (reserve DOI, CC-BY-4.0) or **SSRN** (see `templates/01_zenodo_ssrn_preprint_upload_checklist.md`). Paste live DOI here: `[INSERT NEW DOI]`.
- [ ] **Stage 4 — Mirror Visibility:** Link the new DOI onto **ORCID**, **Google Scholar**, and **ResearchGate** (1 record per paper; see `templates/03_researchgate_orcid_scholar_mirror_guide.md`).
- [ ] **Stage 5 — Targeted Ethical Co-Author Outreach:** Send 10–15 tailored emails to **EU / UK / AU / JP / KR** postdocs & assistant professors (NOT U.S. freezes — see Aug 24, 2026 OFAC note) inviting genuine extension work below + attach `briefs/01_track1_spkg_ebpf_wasm3_collab_brief.pdf`.
- [ ] **Stage 6 — Submit to Zero-APC Venue:** Either proceed **solo** or with your **new contributing co-author** after the extension is done; select **Subscription / Hybrid (USD 0 APC)** — NEVER both Elsevier & MDPI!
- [ ] **Stage 7 — Archive Receipt & Leverage:** Save Editorial Manager / ScholarOne confirmation PDF + Manuscript ID for PhDs, `CYBERSURE` / `SH` / `DAAD` / `MEXT`, UK Global Talent, and Australia 858.

## Zenodo / SSRN Metadata Copy-Paste Block
* **Author:** `Saberifard, Kamran` | **Affiliation:** `Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran` | **ORCID:** `[YOUR ORCID]`
* **License:** `CC-BY-4.0` | **Type:** `Publication / Preprint`
* **Keywords:** `eBPF, WebAssembly, Wasm3, Rust no_std, live patching, runtime verification, CO-RE, Ed25519, software supply chain`
* **Related Identifiers:** `Zenodo 10.5281/zenodo.23598779 | SSRN 10.2139/ssrn.7753821 | Sentinel-50-CPS v1.0.0 (CC-BY-4.0)`

## Ethical Next-Stage Extension Hook (Real Co-Authorship — NOT Gift Authorship!)
* **Target Collaborators:** eBPF/XDP, WebAssembly sandboxing, OS security, and formal-verification postdocs / assistant professors (DE, AT, NL, FR, SE, FI, UK, AU, JP, KR).
* **Proposed Joint Extension:** Extend with formal Z3 / Lean 4 verifier safety proofs, physical ARM64 / TPM 2.0 attestation benchmarks, or SmartNIC/DPU (BlueField-3) deployment measurements.

## Ready-to-Send Targeted Collaboration Email (EU / UK / AU / JP / KR)
**Subject:** Reproducible preprint (`[INSERT DOI]`) & potential joint extension — .spkg Bytecode Hot-Patching (eBPF + Rust Wasm3)

Dear Dr. `[Lastname]`,

I read your recent work on **`[EXACT PAPER TITLE & VENUE]`**, particularly `[one genuine technical detail]`. I recently archived an open, reproducible preprint on a closely related topic (**DOI: `[INSERT NEW ZENODO/SSRN DOI]`**; 1-page visual summary attached).

My local work covers the initial empirical implementation and automated tests, and I would be genuinely interested in exploring a **joint follow-up extension** where your group's expertise could make a substantive contribution—specifically: **Extend with formal Z3 / Lean 4 verifier safety proofs, physical ARM64 / TPM 2.0 attestation benchmarks, or SmartNIC/DPU (BlueField-3) deployment measurements.**

If this aligns with your group (or a senior PhD student / postdoc), I would be delighted to share the full reproducible artifacts and discuss a scoped collaboration plan and clear author roles. Zero obligation at all—and thank you for your time.

Best regards,  
**Kamran Saberifard**  
Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com

## ResearchGate / LinkedIn / Academic Social Mirror Post
> New open preprint: **Track 1 (Paper A): .spkg Bytecode Hot-Patching (eBPF + Rust Wasm3)** (DOI: `[INSERT NEW DOI]`). Defensive, reproducible benchmark work anchored in open artifacts (`Sentinel-50-CPS` / Zenodo / SSRN). Looking for technical critique and collaborators interested in the next-stage extension (Extend with formal Z3 / Lean 4 verifier safety proofs, physical ARM64 / TPM 2.0 attestation benchmarks, or SmartNIC/DPU (BlueField-3) deployment measurements.). Feedback welcome!

## Zero-APC Journal Submission Cover Letter
Dear Editor-in-Chief,

Please consider our manuscript **`[EXACT MANUSCRIPT TITLE]`** for publication in **`Elsevier Computers & Security (Subscription / USD 0 APC)`** (subscription / non-Open-Access track, USD 0 APC).

The manuscript presents a reproducible, strictly defensive contribution backed by verified artifacts and honest disclosure of experimental boundaries. Check cross-citation vs. Paper #03 (Project #1 eBPF/XDP) — clearly separate hot-patch supply-chain signing/Wasm3 ABI from synchronous W^X enforcement. We confirm that this manuscript is not under simultaneous consideration at any other venue, and that all listed authors have reviewed and approved this submission.

Sincerely,  
**Kamran Saberifard** (Corresponding Author) | `[Add co-author(s) ONLY if they made substantive contributions and approved in writing]`
