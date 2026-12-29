# Action Packet #02: Paper C v2: Sanitized libFuzzer + 10K -O3 Protocol Dissectors

**Wave / Tier:** Wave 1 | **Tier S**  
**Primary Zero-APC Target:** IEEE TDSC / Elsevier Computers & Security (USD 0 Subscription Track)  
**Backup Target:** ACM TOPS / RAID / ESORICS (or co-located fuzzing workshop for fast review)  
**Primary PDF:** [same_machine_libfuzzer_dissectors_papers/elsevier/main.pdf](../../thesis_and_preprints/same_machine_libfuzzer_dissectors_papers/elsevier/main.pdf) (11 pp.)  
**1-Page Collaboration Brief PDF:** [02_paper_c_v2_libfuzzer_dissectors_collab_brief.pdf](../briefs/02_paper_c_v2_libfuzzer_dissectors_collab_brief.pdf)  
**Exclusion Reminder:** `prop17` (`journal_prop17` / `thesis_prop17`) is strictly **excluded** from this kit.

## Live Extracted Context / Summary (Read-Only From Host)
# Paper C Expanded v2 Master Summary - 134.60M Sanitized libFuzzer & 10K -O3 Dissectors Author: Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran Updated: December 27, 2026 Toolchain: Ubuntu Clang 21.1.8 (-std=c++20 -O1 -g -fsanitize=fuzzer,address,undefined), GNU 15.2.0 (-O3), TShark 4.6.4, Zeek 9.0.2 (Docker), Suricata 8.0.3 RELEASE ## Combined Sanitized Fuzzing Totals (Stage 1 + Stage 6 Verbatim) * Stage 1 Undirected Runs (12s/guard): 50,702,246 * Stage 6 D...

## Available Formatted Variants (SUBMIT **EXACTLY ONE** ONLY!)
| Relative Path Under `thesis_and_preprints/` | Pages | Size |
| :--- | :---: | ---: |
| `same_machine_libfuzzer_dissectors_papers/acm/main.pdf` | 9 pp. | 490.5 KB |
| `same_machine_libfuzzer_dissectors_papers/elsevier/main.pdf` | 11 pp. | 226.1 KB |
| `same_machine_libfuzzer_dissectors_papers/ieee/main.pdf` | 9 pp. | 255.4 KB |
| `same_machine_libfuzzer_dissectors_papers/industrial_dossier/main.pdf` | 10 pp. | 298.9 KB |
| `same_machine_libfuzzer_dissectors_papers/mdpi/main.pdf` | 13 pp. | 233.0 KB |
| `same_machine_libfuzzer_dissectors_papers/springer/main.pdf` | 16 pp. | 399.0 KB |
| `same_machine_libfuzzer_dissectors_papers/usenix/main.pdf` | 11 pp. | 199.5 KB |

## Overlap / Ethics / Framing Safeguards
* **Overlap / Salami-Slicing Guard:** Distinct memory-safety & differential-fuzzing focus; explicitly cite Paper #04 (Project #0) and Zenodo/SSRN base preprints.
* **Dual-Use / Screening Framing:** EXCELLENT defensive civil framing: memory safety, crash elimination, and differential parser testing vs. TShark/Zeek/Suricata.
* **Honest Environment Line:** Disclose local Ubuntu 26.04 virtualized setup (no physical TPM 2.0, ARM64, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover).

## 7-Stage Execution Checklist (Check Off In Order)
- [ ] **Stage 1 — Independence Check:** Confirm zero supervisor contribution & zero `prop17` thesis conflict (see `templates/05_non_thesis_independence_confirmation.md`).
- [ ] **Stage 2 — Overlap & Proof Check:** Verify figures, claims, and explicit cross-citations to existing Zenodo/SSRN preprints.
- [ ] **Stage 3 — Open Preprint DOI:** Upload **one** canonical PDF to **CERN / Zenodo** (reserve DOI, CC-BY-4.0) or **SSRN** (see `templates/01_zenodo_ssrn_preprint_upload_checklist.md`). Paste live DOI here: `[INSERT NEW DOI]`.
- [ ] **Stage 4 — Mirror Visibility:** Link the new DOI onto **ORCID**, **Google Scholar**, and **ResearchGate** (1 record per paper; see `templates/03_researchgate_orcid_scholar_mirror_guide.md`).
- [ ] **Stage 5 — Targeted Ethical Co-Author Outreach:** Send 10–15 tailored emails to **EU / UK / AU / JP / KR** postdocs & assistant professors (NOT U.S. freezes — see Aug 24, 2026 OFAC note) inviting genuine extension work below + attach `briefs/02_paper_c_v2_libfuzzer_dissectors_collab_brief.pdf`.
- [ ] **Stage 6 — Submit to Zero-APC Venue:** Either proceed **solo** or with your **new contributing co-author** after the extension is done; select **Subscription / Hybrid (USD 0 APC)** — NEVER both Elsevier & MDPI!
- [ ] **Stage 7 — Archive Receipt & Leverage:** Save Editorial Manager / ScholarOne confirmation PDF + Manuscript ID for PhDs, `CYBERSURE` / `SH` / `DAAD` / `MEXT`, UK Global Talent, and Australia 858.

## Zenodo / SSRN Metadata Copy-Paste Block
* **Author:** `Saberifard, Kamran` | **Affiliation:** `Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran` | **ORCID:** `[YOUR ORCID]`
* **License:** `CC-BY-4.0` | **Type:** `Publication / Preprint`
* **Keywords:** `fuzzing, libFuzzer, AddressSanitizer, UBSan, differential testing, protocol parsing, memory safety, C++20`
* **Related Identifiers:** `Zenodo 10.5281/zenodo.23598779 | SSRN 10.2139/ssrn.7753821 | Sentinel-50-CPS v1.0.0 (CC-BY-4.0)`

## Ethical Next-Stage Extension Hook (Real Co-Authorship — NOT Gift Authorship!)
* **Target Collaborators:** Fuzzing, software testing, program analysis, memory safety, and sanitizer researchers (CISPA, MPI-SP, TU Wien, Inria, Aalto, KTH, ETH, UK, AU).
* **Proposed Joint Extension:** Extend with multi-hour / multi-core fuzzing campaigns (AFL++/LibAFL), symbolic execution / concolic testing, or additional real-world OSS parsers.

## Ready-to-Send Targeted Collaboration Email (EU / UK / AU / JP / KR)
**Subject:** Reproducible preprint (`[INSERT DOI]`) & potential joint extension — Sanitized libFuzzer + 10K -O3 Protocol Dissectors

Dear Dr. `[Lastname]`,

I read your recent work on **`[EXACT PAPER TITLE & VENUE]`**, particularly `[one genuine technical detail]`. I recently archived an open, reproducible preprint on a closely related topic (**DOI: `[INSERT NEW ZENODO/SSRN DOI]`**; 1-page visual summary attached).

My local work covers the initial empirical implementation and automated tests, and I would be genuinely interested in exploring a **joint follow-up extension** where your group's expertise could make a substantive contribution—specifically: **Extend with multi-hour / multi-core fuzzing campaigns (AFL++/LibAFL), symbolic execution / concolic testing, or additional real-world OSS parsers.**

If this aligns with your group (or a senior PhD student / postdoc), I would be delighted to share the full reproducible artifacts and discuss a scoped collaboration plan and clear author roles. Zero obligation at all—and thank you for your time.

Best regards,  
**Kamran Saberifard**  
Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com

## ResearchGate / LinkedIn / Academic Social Mirror Post
> New open preprint: **Paper C v2: Sanitized libFuzzer + 10K -O3 Protocol Dissectors** (DOI: `[INSERT NEW DOI]`). Defensive, reproducible benchmark work anchored in open artifacts (`Sentinel-50-CPS` / Zenodo / SSRN). Looking for technical critique and collaborators interested in the next-stage extension (Extend with multi-hour / multi-core fuzzing campaigns (AFL++/LibAFL), symbolic execution / concolic testing, or additional real-world OSS parsers.). Feedback welcome!

## Zero-APC Journal Submission Cover Letter
Dear Editor-in-Chief,

Please consider our manuscript **`[EXACT MANUSCRIPT TITLE]`** for publication in **`IEEE TDSC / Elsevier Computers & Security (USD 0 Subscription Track)`** (subscription / non-Open-Access track, USD 0 APC).

The manuscript presents a reproducible, strictly defensive contribution backed by verified artifacts and honest disclosure of experimental boundaries. Distinct memory-safety & differential-fuzzing focus; explicitly cite Paper #04 (Project #0) and Zenodo/SSRN base preprints. We confirm that this manuscript is not under simultaneous consideration at any other venue, and that all listed authors have reviewed and approved this submission.

Sincerely,  
**Kamran Saberifard** (Corresponding Author) | `[Add co-author(s) ONLY if they made substantive contributions and approved in writing]`
