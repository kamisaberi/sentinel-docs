# Cover Letter #02: 134.60 Million Sanitized Executions: Dictionary-Guided libFuzzer, Production -O3 Throughput, and Differential PCAP Benchmarking of C++20 CPS Wire Dissectors

**From:** Kamran Saberifard | Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Email:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | **Web:** https://www.aryorithm.com | **ORCID:** `[INSERT ORCID]`  
**Date:** `[Filing Date]`  
**To:** Editor-in-Chief, **IEEE Transactions on Dependable and Secure Computing (TDSC) / Computers & Security (Elsevier)** *(Backup: ACM TOPS)*  
**Track Requested:** Traditional Subscription / Non-Open-Access (**USD 0 APC**)

---

**Subject:** Submission of Original Manuscript — *"134.60 Million Sanitized Executions: Dictionary-Guided libFuzzer, Production -O3 Throughput, and Differential PCAP Benchmarking of C++20 CPS Wire Dissectors"*

Dear Editor-in-Chief,

Please consider our original manuscript entitled **"134.60 Million Sanitized Executions: Dictionary-Guided libFuzzer, Production -O3 Throughput, and Differential PCAP Benchmarking of C++20 CPS Wire Dissectors"** for publication in **IEEE Transactions on Dependable and Secure Computing (TDSC) / Computers & Security (Elsevier)** under the traditional subscription (USD 0 APC) publishing track.

**Contribution & Significance:** This manuscript combines 134,599,343 live Clang 21 libFuzzer, AddressSanitizer, and UndefinedBehaviorSanitizer executions (0 crashes/UB/hangs; +91.0% dictionary-guided edge gain on ics-guard) with 5,000,000 installed -O3 .so invocations (3.3-6.1 ns/pkt amortized, 13.0 MB RSS) compared against TShark 4.6.4, Zeek 9.0.2, and Suricata 8.0.3, while documenting real AppArmor and RTLD_NODELETE fixes.

**Highlights (<= 85 characters each for Elsevier portals):**
* 134.60M Clang 21 libFuzzer+ASan+UBSan runs with zero crashes or UB.
* Dictionary guidance lifts ics-guard edge coverage by +91.0%.
* 5M -O3 calls reach 3.3-6.1 ns/pkt vs. TShark, Zeek, and Suricata.

**Mandatory Editorial Declarations:**
1. **Originality & Exclusivity:** This manuscript is original, has not been published previously, and is **not** under simultaneous consideration at any other journal or conference (only one formatted copy is submitted).
2. **Preprints & Companion Manuscripts:** Prior open baselines are archived on CERN/Zenodo (`10.5281/zenodo.23598779`), Elsevier SSRN (`10.2139/ssrn.7753821`), and `[INSERT NEW DOI IF POSTED]`. This study covers memory-safe protocol dissection and differential fuzzing distinctly from our prior Zenodo/SSRN preprints.
3. **Funding & APC Track:** No undisclosed external funding supports this submission; we explicitly request the **subscription / non-OA (USD 0 APC)** option.
4. **Conflicts of Interest & Ethics:** The author declares no competing financial or personal interests. Strictly defensive memory safety and parser verification on open test corpora.
5. **Hardware & Maturity Honesty:** Experiments were executed on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover locally); limitations are disclosed explicitly in the text.
6. **Authorship Approval:** `[Sole author Kamran Saberifard — OR add approved co-author(s) ONLY with written consent and CRediT roles]`.

**Optional Suggested Reviewers (Fill Real Independent Experts Only):**
1. `[Name, Affiliation, Official Institutional Email, Area of Expertise]`
2. `[Name, Affiliation, Official Institutional Email, Area of Expertise]`
3. `[Name, Affiliation, Official Institutional Email, Area of Expertise]`
4. `[Name, Affiliation, Official Institutional Email, Area of Expertise]`

Thank you sincerely for your time and editorial consideration. All reproducible scripts, benchmark ledgers, and verification summaries are available upon request.

Sincerely,
**Kamran Saberifard** (Corresponding Author)  
Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran | kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com
