# Reusable Toolkit 03: Co-Founder Brief, Freelance LOI, Commercial Outreach & Preservation Checklist

**Owner:** Kamran Saberifard | **Note:** Strictly date-free, reusable templates. Scrub **every** `[BRACKET]` before external transmission—never insert unverified co-founder names, fake leases, or invented revenue. For all 18-country startup-committee Q&As (114 venture-specific items), always refer canonically to `../../startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.{md,pdf}`.

---

## 1. Transparent 1-Page Co-Founder Recruitment Brief (No Placeholders Left Hidden!)

**Looking for:** Commercial / GTM Co-Founder (EU/UK-based) to launch **`[ProtoProof | BoundAI | CalibEdge | SigPatch]`**  
**Technical Founder:** Kamran Saberifard (M.Sc. Computer Engineering, Iran; **German B2, English near-C1**; open to relocating via Finland 2-founder Startup Permit, Netherlands facilitator route, France *Talent – Porteur de Projet*, Germany *Chancenkarte*, or Estonia).

* **What Already Exists (Pre-Revenue, Verified Engineering Engine):**
  * **`ProtoProof` Wedge (Tier S cash-flow product):** Defensive parser fuzzing & memory-safety audit engine — 134.6M live libFuzzer+ASan+UBSan runs (0 crashes/UB), 5M `-O3` `.so` calls at 3.3–6.1 ns/pkt (13.0 MB RSS).
  * **`BoundAI` / `CalibEdge` Wedge:** 100 single-file opset-17 ONNX models (9.4 KB ea., 3.37× lower ECE, 3.4–3.8 us latency, 31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY).
  * **`SigPatch` Wedge:** 37/37 CO-RE eBPF + `#![no_std]` Rust Wasm3 `.spkg` hot-patch payloads.
  * Full technical & commercial documentation already written (pure B&W offer sheet, pitch blueprints, business plans v1/v2, 92/92 CTests, 90/90 Docker scenarios).
* **What You Bring:** Enterprise cybersecurity / OT / DevSecOps sales & customer discovery in Europe, warm design-partner intros, and legitimate EU residency enabling transparent entity incorporation, compliant banking, and dual-founder startup-visa eligibility (notably **Finland's ≥2-founder / ≥60% combined equity requirement**).
* **Transparency & Governance:** Full disclosure on day one regarding Iranian nationality, residence, IP assignment/licensing via European startup counsel, and honest vesting/equity split (**no nominee/straw arrangements**).
* **Contact:** `kamran.saberifard@aryorithm.com` | `https://www.aryorithm.com`

---

## 2. Co-Founder Matchmaking Short DM (Antler / EF / YC Matching / LinkedIn)

"Hi `[Name]` — technical founder here (C++20, eBPF, Rust/Wasm3, libFuzzer, Edge AI; German B2, English ~C1; Iran-based, relocating to EU). Rather than pitching a slide deck, I already built a verified engine (134.6M zero-crash fuzz runs, 3.3–6.1 ns/pkt parsers, 100 calibrated ONNX models, 92/92 CTests). Looking for an EU-based commercial/GTM co-founder in DevSecOps / OT / AI safety to sign first design partners and apply jointly to `[Antler / EF / Business Finland / NL facilitator]`. Transparent on nationality, IP & equity from day one. Open to a 20-min call?"

---

## 3. Client Letter of Intent (LOI) Template — Germany `Freiberufler §21(5)` & NL `ZZP`

> *For real, non-sanctioned prospective clients ONLY (never fabricate). Put on the client's official letterhead and verify sanctions/export-control eligibility prior to signing.*

**Subject:** Non-Binding Letter of Intent — Independent Systems / Software Verification Consulting (`[Company Name]`)

To Whom It May Concern,  
**`[Client Legal Entity Name, Registration No., Address]`** confirms its intent to engage **Kamran Saberifard** as an independent contractor (`Freiberufler` / self-employed consultant) subject to execution of a formal Statement of Work and applicable work authorization.

* **Planned Scope:** Defensive software reliability and verification services — specifically `[e.g., C++/Rust parser fuzzing with Clang libFuzzer/ASan/UBSan, eBPF/observability performance profiling, or lightweight ONNX Runtime latency/calibration benchmarking]`.
* **Estimated Engagement Volume:** `[Hours / Days per Month]` over an initial `[Duration, e.g., 6–12 months]`, with an indicative fee of **`[EUR Rate / Monthly Retainer]`** (subject to final SOW).
* **Location & Independence:** Services will be performed independently as a freelance engineering specialist with no obligation of exclusive employment.

Signed for **`[Client Legal Entity Name]`**  
`[Authorized Signatory Name, Title, Email, Phone, Signature, Company Stamp]`

*(German note: Bei Vorlage in Deutschland kann derselbe Text als „Absichtserklärung über eine freiberufliche Zusammenarbeit“ zweisprachig ausgestellt werden.)*

---

## 4. `ProtoProof` Fixed-Scope Audit Outreach Email (Pre-Relocation / Post-Bridge Commercial Wedge)

*Subject:* Fixed-scope memory-safety & fuzzing audit for `[Company / Open-Source Parser]`

Hi `[Name]`,

Small protocol and file-format parsers are a frequent source of silent memory-safety faults—yet full penetration tests rarely run deep sanitizer-guided differential fuzzing. Under **`ProtoProof`**, I run a fixed-scope, **defensive** audit using Clang 21 libFuzzer + ASan + UBSan + cross-tool differential harnesses (my latest public benchmark executed **134.6M zero-crash runs** and caught **8/33** naive OOB/length-lie faults).

**Deliverables:** (1) reproducible fuzz harness + golden/malformed seed corpus; (2) root-cause report of crashes, UB, or length-mismatch bugs; (3) patch verification and latency/RSS regression check (`-O3`).

*(Compliance note: Engagements are accepted strictly from lawful, non-sanctioned entities via compliant corporate billing once jurisdiction/onboarding requirements are cleared.)* Would a quick 15-minute scoping call on `[target component]` be useful?

Best regards, **Kamran Saberifard** (`kamran.saberifard@aryorithm.com` | `https://www.aryorithm.com`)

---

## 5. Accelerator / Grant / Visa Short-Answer Bank (Reusable, Honest Pre-Revenue)

* **Problem (2 sentences):** Security and embedded teams must enforce strict protocol parsing and anomaly checks under tight microsecond and memory budgets, yet existing analyzers trade away latency/RAM or introduce memory-safety faults and uncalibrated AI errors.
* **Solution (2 sentences):** Our modular engine pairs sanitizer-verified `C++20` parsers (`3.3–6.1 ns/pkt`), panic-elided `#![no_std]` Rust/Wasm3 eBPF live-patch payloads, and tiny calibrated opset-17 ONNX models (`9.4 KB`, `3.37×` lower ECE) inside one reproducible test framework.
* **Traction (Honest Pre-Revenue Status):** Pre-revenue technically mature prototype: `92/92` active CTests, `90/90` Docker scenarios, `sentinel-cps-qual-v3` `50/50 [PASS]`, `134.6M` libFuzzer runs, `100/100` real-dataset ONNX models, open dataset `Sentinel-50-CPS v1.0.0`, and archived preprints (`10.5281/zenodo.23598779`, `10.2139/ssrn.7753821`). Zero paid customer revenue claimed yet; first wedge is fixed-scope `ProtoProof` audits.
* **Why Relocate / Why This Ecosystem:** Direct access to European industrial OT, automotive, observability, and research design partners, compliant corporate banking, and talent recruiting under transparent EU governance.

---

## 6. Permanent Vault Preservation & Pre-Send Checklist

### Vault Map (Never Lose These Files Again)
* `../relocation_and_visa_master_playbook_2026_12_29.{md,pdf}` — Vol. 1 (PhDs, Jobs, Co-Founder, Bridge Hubs, Asset Map)
* `../alternative_relocation_pathways_vol2_2026_12_29.{md,pdf}` — Vol. 2 (12 Non-Startup Alternative Pathways)
* `../dach_execution_plan_vol3_2026_12_29.{md,pdf}` — Vol. 3 (Personalized DACH Ranking, `Chancenkarte`, DE/EN Outreach)
* `../verified_targets_and_scholarship_kit_vol4_2026_12_29.{md,pdf}` — Vol. 4 (All-Solutions Index, Real DACH Labs, Scholarship Kit)
* `../outbound_dossier_{en,de}_2026_12_29.{md,pdf}` — Standalone 2-Page Attachments (EN & DE B2)
* `./01_job_and_chancenkarte_kit.{md,pdf}` — This toolkit (Jobs + `Chancenkarte`)
* `./02_phd_rse_and_scholarship_kit.{md,pdf}` — This toolkit (PhD + RSE + Scholarships + Referees)
* `./03_cofounder_freelance_and_advisory_kit.{md,pdf}` — This toolkit (Co-Founder + Freelance LOI + Audits)
* `../../startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.{md,pdf}` — Canonical 18-Country Startup Q&A Bank

### Mandatory 6-Point Pre-Send Gate (Every External Application)
1. Zero remaining `[BRACKET]` markers anywhere in the exported PDF or email body.
2. Zero unverified co-founder names, placeholder street addresses, or invented revenue claims.
3. Exact factual consistency across CV, diplomas, publications, and institutional screening forms.
4. Defensive, civil-infrastructure framing (de-emphasize dual-use/space/UAV modules during first-stage screening).
5. **UK Global Talent exception:** Never paste AI-generated prose into a Tech Nation endorsement form; author personally.
6. Confirm live official portal thresholds/fees and AML/sanctions rules on the exact day of filing.
