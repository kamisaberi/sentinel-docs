# Action Packet #06: SOC / SIEM Same-Machine Benchmark Suite

**Wave / Tier:** Wave 2 | **Tier A**  
**Primary Zero-APC Target:** Elsevier Computers & Security / JISA (USD 0 Subscription)  
**Backup Target:** IEEE TNSM (traditional zero-APC track)  
**Primary PDF:** [same_machine_soc_siem_benchmark_papers/elsevier/main.pdf](../../thesis_and_preprints/same_machine_soc_siem_benchmark_papers/elsevier/main.pdf) (12 pp.)  
**1-Page Collaboration Brief PDF:** [06_soc_siem_benchmark_collab_brief.pdf](../briefs/06_soc_siem_benchmark_collab_brief.pdf)  
**Exclusion Reminder:** `prop17` (`journal_prop17` / `thesis_prop17`) is strictly **excluded** from this kit.

## Live Extracted Context / Summary (Read-Only From Host)
# Project #6  Sovereign OT/IT SOC, SIEM, SOAR & .slab Benchmark Master Summary ## Stage 1: SIEM Storage & Ingestion (500,000 Authentic BGL + Suricata Events) | Engine | EPS | Disk (MB) | Query (ms) | Tamper Catch | | Elastic_Raw_JSONL | 689,857.2 | 70.44 | 41.27 | 0.0 | | Wazuh_Gzip_JSONL | 547,854.6 | 3.62 | 94.74 | 0.0 | | SQLite3_WAL_BTree | 1,339,465.0 | 39.6 | 3.37 | 0.0 | | SQLite3_FTS5_LuceneStyle | 468,435.0 | 62.88 | 4.38 | 0.0 | | Sentinel_SLAB_v2_CAS | 2,619,679.4 | 15.26 | 2.28 | 100.0 | | Sentinel_Nexu...

## Available Formatted Variants (SUBMIT **EXACTLY ONE** ONLY!)
| Relative Path Under `thesis_and_preprints/` | Pages | Size |
| :--- | :---: | ---: |
| `same_machine_soc_siem_benchmark_papers/acm/main.pdf` | 8 pp. | 542.2 KB |
| `same_machine_soc_siem_benchmark_papers/elsevier/main.pdf` | 12 pp. | 511.1 KB |
| `same_machine_soc_siem_benchmark_papers/ieee/main.pdf` | 8 pp. | 291.8 KB |
| `same_machine_soc_siem_benchmark_papers/industrial_dossier/main.pdf` | 10 pp. | 223.9 KB |
| `same_machine_soc_siem_benchmark_papers/mdpi/main.pdf` | 11 pp. | 356.2 KB |
| `same_machine_soc_siem_benchmark_papers/springer/main.pdf` | 15 pp. | 413.1 KB |
| `same_machine_soc_siem_benchmark_papers/usenix/main.pdf` | 10 pp. | 217.6 KB |

## Overlap / Ethics / Framing Safeguards
* **Overlap / Salami-Slicing Guard:** OVERLAP GUARD: Check carefully against #16 (journal_sentinel_sovereign_soc) — merge or clearly differentiate scope before submitting both!
* **Dual-Use / Screening Framing:** Defensive enterprise SOC observability, alert triage latency, and air-gapped reliability.
* **Honest Environment Line:** Disclose local Ubuntu 26.04 virtualized setup (no physical TPM 2.0, ARM64, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover).

## 7-Stage Execution Checklist (Check Off In Order)
- [ ] **Stage 1 — Independence Check:** Confirm zero supervisor contribution & zero `prop17` thesis conflict (see `templates/05_non_thesis_independence_confirmation.md`).
- [ ] **Stage 2 — Overlap & Proof Check:** Verify figures, claims, and explicit cross-citations to existing Zenodo/SSRN preprints.
- [ ] **Stage 3 — Open Preprint DOI:** Upload **one** canonical PDF to **CERN / Zenodo** (reserve DOI, CC-BY-4.0) or **SSRN** (see `templates/01_zenodo_ssrn_preprint_upload_checklist.md`). Paste live DOI here: `[INSERT NEW DOI]`.
- [ ] **Stage 4 — Mirror Visibility:** Link the new DOI onto **ORCID**, **Google Scholar**, and **ResearchGate** (1 record per paper; see `templates/03_researchgate_orcid_scholar_mirror_guide.md`).
- [ ] **Stage 5 — Targeted Ethical Co-Author Outreach:** Send 10–15 tailored emails to **EU / UK / AU / JP / KR** postdocs & assistant professors (NOT U.S. freezes — see Aug 24, 2026 OFAC note) inviting genuine extension work below + attach `briefs/06_soc_siem_benchmark_collab_brief.pdf`.
- [ ] **Stage 6 — Submit to Zero-APC Venue:** Either proceed **solo** or with your **new contributing co-author** after the extension is done; select **Subscription / Hybrid (USD 0 APC)** — NEVER both Elsevier & MDPI!
- [ ] **Stage 7 — Archive Receipt & Leverage:** Save Editorial Manager / ScholarOne confirmation PDF + Manuscript ID for PhDs, `CYBERSURE` / `SH` / `DAAD` / `MEXT`, UK Global Talent, and Australia 858.

## Zenodo / SSRN Metadata Copy-Paste Block
* **Author:** `Saberifard, Kamran` | **Affiliation:** `Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran` | **ORCID:** `[YOUR ORCID]`
* **License:** `CC-BY-4.0` | **Type:** `Publication / Preprint`
* **Keywords:** `SOC, SIEM, security operations, alert triage, air-gapped observability, benchmarking`
* **Related Identifiers:** `Zenodo 10.5281/zenodo.23598779 | SSRN 10.2139/ssrn.7753821 | Sentinel-50-CPS v1.0.0 (CC-BY-4.0)`

## Ethical Next-Stage Extension Hook (Real Co-Authorship — NOT Gift Authorship!)
* **Target Collaborators:** Enterprise SOC, SIEM engineering, network operations, and SecOps systems researchers (EU, UK, AU, JP, KR).
* **Proposed Joint Extension:** Extend with multi-node distributed cluster measurements (beyond single-VM baseline), analyst usability study, or synthetic-vs.-real alert fidelity.

## Ready-to-Send Targeted Collaboration Email (EU / UK / AU / JP / KR)
**Subject:** Reproducible preprint (`[INSERT DOI]`) & potential joint extension — SOC / SIEM Same-Machine Benchmark Suite

Dear Dr. `[Lastname]`,

I read your recent work on **`[EXACT PAPER TITLE & VENUE]`**, particularly `[one genuine technical detail]`. I recently archived an open, reproducible preprint on a closely related topic (**DOI: `[INSERT NEW ZENODO/SSRN DOI]`**; 1-page visual summary attached).

My local work covers the initial empirical implementation and automated tests, and I would be genuinely interested in exploring a **joint follow-up extension** where your group's expertise could make a substantive contribution—specifically: **Extend with multi-node distributed cluster measurements (beyond single-VM baseline), analyst usability study, or synthetic-vs.-real alert fidelity.**

If this aligns with your group (or a senior PhD student / postdoc), I would be delighted to share the full reproducible artifacts and discuss a scoped collaboration plan and clear author roles. Zero obligation at all—and thank you for your time.

Best regards,  
**Kamran Saberifard**  
Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com

## ResearchGate / LinkedIn / Academic Social Mirror Post
> New open preprint: **SOC / SIEM Same-Machine Benchmark Suite** (DOI: `[INSERT NEW DOI]`). Defensive, reproducible benchmark work anchored in open artifacts (`Sentinel-50-CPS` / Zenodo / SSRN). Looking for technical critique and collaborators interested in the next-stage extension (Extend with multi-node distributed cluster measurements (beyond single-VM baseline), analyst usability study, or synthetic-vs.-real alert fidelity.). Feedback welcome!

## Zero-APC Journal Submission Cover Letter
Dear Editor-in-Chief,

Please consider our manuscript **`[EXACT MANUSCRIPT TITLE]`** for publication in **`Elsevier Computers & Security / JISA (USD 0 Subscription)`** (subscription / non-Open-Access track, USD 0 APC).

The manuscript presents a reproducible, strictly defensive contribution backed by verified artifacts and honest disclosure of experimental boundaries. OVERLAP GUARD: Check carefully against #16 (journal_sentinel_sovereign_soc) — merge or clearly differentiate scope before submitting both! We confirm that this manuscript is not under simultaneous consideration at any other venue, and that all listed authors have reviewed and approved this submission.

Sincerely,  
**Kamran Saberifard** (Corresponding Author) | `[Add co-author(s) ONLY if they made substantive contributions and approved in writing]`
