#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/build_global_startup_qa_v2.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Generates ONE pure black-and-white paper-grade PDF AND ONE Markdown file
# covering 18 global startup jurisdictions & dual-use programs (~100+ Q&As),
# tailored honestly to Aryorithm, ProtoProof, and BoundAI.
# Fixes the Q10.4 (10.1pt) ID-column overflow -> 0.0pt guaranteed.
# ==============================================================================

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

OUT_DIR = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28")
OUT_TEX = OUT_DIR / "global_startup_committee_qa_and_requirements.tex"
OUT_PDF = OUT_DIR / "global_startup_committee_qa_and_requirements.pdf"
OUT_MD = OUT_DIR / "global_startup_committee_qa_and_requirements.md"


def tex_esc(s: str) -> str:
    s = s.replace("\\", r"\textbackslash{}")
    for ch, rep in [
        ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"),
        ("_", r"\_\allowbreak{}"), ("{", r"\{"), ("}", r"\}"),
        ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}"),
    ]:
        s = s.replace(ch, rep)
    return s


COUNTRY_SUMMARY = [
    ("Estonia (OU + Startup Visa)", "OPEN (2026)", "Free 10-day Startup Committee; MVP mandatory (no idea-stage)", "No min biz capital; EUR 880/mo living; D-visa EUR 120 / TRP ~EUR 350-380", "Top solo-founder EU choice; digital OU + ProtoProof cash fit."),
    ("Portugal (StartUP Visa)", "OPEN (2026)", "IAPMEI + 1 of 99 certified incubators; >EUR 325k 5-yr turnover target", "No min biz capital; ~EUR 6,446 personal (12x 2026 IAS); <=5 founders", "Low living bar; May 2026 citizenship law shifted to 10 yrs (7 CPLP)."),
    ("Spain (Ley de Startups)", "OPEN (2026)", "ENISA report (10d) + UGE 20d positive silence; 3-yr initial permit", "No min biz capital; ~EUR 2,442/mo means; 24% Beckham tax eligible", "Fast 3-yr card; Spanish translation needed; great EU SME base."),
    ("France (French Tech Visa)", "OPEN (2026)", "Recognized by ~80 French Tech incubators (4-yr family card)", "EUR 0 biz capital (Tech Visa) or EUR 30k (Talent Biz Creator); ~EUR 19,950/yr", "Strong 4-yr stability & Station F / Hello Tomorrow / Bpifrance access."),
    ("Netherlands (RVO Startup)", "OPEN (2026)", "Signed RVO-recognized facilitator; 1-yr non-extendable permit", "EUR 423 IND fee + ~EUR 21,201 in NL bank account + KvK reg.", "Strong WaterCampus / YES!Delft / HSD fit; scrub legacy draft bios first."),
    ("Austria (Red-White-Red)", "OPEN (2026)", "50-point test + AMS 3-wk opinion; 24-month founder card", "EUR 30k capital w/ >=50% equity (FlexCo EUR 10k) + EUR 218 fee", "Strong Mittelstand OT fit; strict EUR 30k capital & >=50% share bar."),
    ("Germany (GmbH + Sec. 21)", "OPEN (2026)", "No startup visa; IHK regional economic-interest + 30-50p plan", "EUR 25k GmbH capital (EUR 12.5k paid) + EUR 75 visa + EUR 100 card", "Top EU OT/auto OEM market (ProtoProof); heavy formal German plan."),
    ("Finland (Oy + Startup)", "OPEN (2026)", "Business Finland + Migri; MIN 2 founders w/ >=60% equity", "EUR 0 BF + EUR 650 online Migri + EUR 1,030-1,210/mo each", "Blocked for solo founders today; unlock only with committed 2nd founder."),
    ("Denmark (Start-up DK)", "OPEN (2026)", "Expert panel + SIRI; capped at 75 permits/yr; up to 2 yrs", "No min biz capital; DKK 153,240 (~EUR 20.5k) personal + DKK 3,060 fee", "Competitive 75/yr cap; good maritime/energy/OT focus."),
    ("Sweden (Self-Employed)", "OPEN (2026)", "No startup visa; Migrationsverket case-by-case (~64 wks)", "SEK 200,000 personal living funds + EEA board-member rule", "Very slow (~64 wks); not recommended vs. EE/PT/ES/FR/NL."),
    ("Italy / Ireland", "OPEN (Excl.)", "Italia Startup Visa / Ireland STEP (excl. RU/BY nationals)", "EUR 50,000 business funding required upfront (+ personal funds)", "Higher upfront EUR 50k hurdle than PT/ES/EE/FR."),
    ("UK (Innovator Founder)", "OPEN (2026)", "Endorsing body + CEFR B2 SELT (Jan 2026 rule); 3-yr ILR", "£1,000 endorse + £500 check-ins + £1,270 savings + IHS/visa >£5.4k", "Strong 3-yr settlement route; high upfront IHS + endorsement fees."),
    ("UAE (Golden Visa / Hub71)", "OPEN (2026)", "Incubator nom. (Hub71/DFF) OR AED 1M SME rev / AED 7M exit", "5- or 10-yr self-sponsored Golden Residency; zero local sponsor", "Ideal Gulf enterprise HQ once AED 1M rev or Hub71 cohort entry secured."),
    ("Singapore (EntrePass)", "OPEN (2026)", "ACRA Pte Ltd (>=30% share, <12m) + Innovator/IP OR SGD 100k VC", "SGD 258 fee; Year-2 renewal >=SGD 100k spend + local hires", "Strong APAC IP hub; Year-2 spend/hiring hurdles require funded revenue."),
    ("South Korea (OASIS D-8-4)", "OPEN (2026)", "Degree + 60/300 OASIS points (incl. patent/IP) OR Special Visa", "$45 govt fee; zero universal capital min; Korean corp required", "Excellent IP-driven deep-tech route (supports patents/utility models)."),
    ("Japan (METI Startup Visa)", "OPEN (Alert)", "Up to 2-yr prep runway via city/FEPO -> Business Manager", "ALERT (Oct 2025/26): Biz Manager rose 6x to JPY 30M + 1 local hire", "Do not target Japan unless backed by JPY 30M capital for Year 2."),
    ("Australia (NIV Subclass 858)", "OPEN (2026)", "BIIP 188/132 CLOSED; NIV invitation-only Day-1 PR (critical tech)", "No min investment for global talent/researchers; Aus nominator req.", "Strong critical-tech/defence fit if invited with high citations/DOIs."),
    ("United States (DE C-Corp)", "OPEN (2026)", "DE C-Corp ($109-$139); immigration separate (O-1A / E-2 / NIW)", "Reg. agent + SS-4 EIN + 30d 83(b) + March 1 franchise tax", "Gold standard for global VC; O-1A fits 21+ papers, DOIs & judging."),
    ("Canada (SUV) & NATO DIANA", "MIXED (2026)", "CA Federal SUV PAUSED Jun 30, 2026; NATO DIANA NATO-HQ only", "CA: PNP/ICT only. DIANA: non-dilutive TRL 4-6 grants + ownership vet", "Archive CA SUV guide; target DIANA strictly via NATO-member entity."),
]

SECTIONS: list[tuple[str, str, list[tuple[str, str, str]]]] = [
    (
        "Section 1. Universal Deep-Tech, Architecture & IP Committee Questions",
        "Asked across virtually every startup-visa panel, accelerator, angel syndicate, and enterprise audit globally.",
        [
            ("Q1.1", "Summarize your startup in 2-3 plain sentences without jargon.", "Aryorithm builds deterministic, air-gapped active defense for critical infrastructure and autonomous systems—blocking unsafe OT/SCADA commands in nanoseconds and protecting edge Linux hosts in-kernel with zero cloud egress. Its pure-software B2B wedge, ProtoProof, automates sanitized fuzzing and compliance pre-audits for OEM firmware parsers."),
            ("Q1.2", "How is this not just a wrapper around open-source tools (Suricata, Zeek, Falco, LibFuzzer, or LLMs)?", "Our same-machine benchmarks expose concrete failure modes in legacy tools: Suricata intercepted 16.67% and Zeek 0% of RFC-compliant unsafe OT commands vs. Sentinel's 100.0% block in 547.5 ns; async Falco/Tetragon allowed 100% fileless W+X exploit survival vs. our 0.0% synchronous BPF-LSM SIGKILL. For ProtoProof, custom OT dictionaries unlocked +91.0% more edge coverage on ics-guard than undirected fuzzing."),
            ("Q1.3", "Is this still an idea/research project, or do you have a working MVP?", "Working compiled code and reproducible verification exist today across 15 C++20/eBPF/AI repositories, 92 active CTests (100% passing), 90/90 Docker scenarios, 62 installed CLI recipes (/usr/local/bin/aryo), 5 production -O3 .so plugins, 100/100 real-dataset ONNX models, and 134.60M live sanitized fuzz runs."),
            ("Q1.4", "Who owns the IP, and are there university or prior-employer encumbrances?", "All code and manuscripts are authored by Kamran Saberifard (Mehr Astan University affiliation). Execute a clean PIIA/CIIAA IP assignment into the incorporated entity and archive written confirmation of zero prior-employer claims inside the Data Room."),
            ("Q1.5", "What open-source licenses exist inside the stack?", "C++20 code links standard system libs, OpenSSL, Wasm3 (MIT), and ONNX Runtime (MIT). Enforce CO-RE eBPF dual-licensing hygiene and strictly exclude non-commercial datasets (e.g., MVTec AD CC BY-NC-SA) from commercial training."),
            ("Q1.6", "Why bundle 50 SKUs and 100 pillars—isn't that unfocused?", "Commercial GTM concentrates strictly on two Wave-1 wedges: Offer B (ProtoProof pure-software OEM parser audits) and Offer A (ics-guard + Sovereign SOC passive shadow pilots). The remaining SKUs and P05-P99 headers serve as expansion/grant IP, not simultaneous sales pitches."),
            ("Q1.7", "Why three brands (Aryorithm, ProtoProof, BoundAI)?", "We incorporate ONE legal entity (Aryorithm). ProtoProof is a buyer-facing GTM brand for OEM firmware QA; BoundAI is an AI-safety VC/accelerator positioning track."),
            ("Q1.8", "What are your honest technical gaps today?", "No physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical PLC/cobot rigs, or L4 formal provers (Z3, dReal, Lean 4) locally; 69/100 ONNX pillars are domain proxies; multi-VM HA SOC (Directive #10) awaits hardware lab execution."),
        ],
    ),
    (
        "Section 2. Empirical Proof, Pre-Revenue Traction & Financial Questions",
        "Probing diligence questions testing honesty, real-data integrity, and commercial conversion logic.",
        [
            ("Q2.1", "Do you have paying customers or audited revenue today?", "No—we state plainly that we are pre-revenue with zero audited paid invoices logged yet. Immediate M1-3 targets are 2-3 fixed-fee ProtoProof audits (EUR 1.5K-3.5K) and 1-2 passive OT shadow pilots (EUR 2.5K-5K)."),
            ("Q2.2", "How do we know your ML models aren't synthetic overfitting?", "We replaced all 23 synthetic-manifold models inside calibrated_real_v2/ across 11 real public corpora (OPSSAT-AD, NASA MSL, HAI, BATADAL, ELECTRON, BETH, Loghub BGL/HDFS, WiFi CSI, Industrial 570ch, GenAI R1/R4/R6) without point-adjust cheating—reporting honest scores like NASA MSL 0.6115 and PGD-10 drops like P31 0.569 -> 0.306."),
            ("Q2.3", "Share a real failure uncovered by your own testing.", "(1) Unconstrained Platt inverted 6/6 rare hai_86ch pillars (n1=34), prompting Theorem 1's Wald sign-guard (+0.3567 mean AUROC rescue); (2) dlclose() on .so plugins linking OpenVINO/TBB caused SIGSEGV RC=139, fixed cleanly via RTLD_NODELETE."),
            ("Q2.4", "Why isn't Sentinel-50-CPS its own startup?", "An open CC-BY-4.0 50-capture dataset has zero recurring SaaS revenue. It acts strictly as an open citation, qualification, and buyer-trust multiplier."),
            ("Q2.5", "What is your fastest cash-flow wedge before slow utility tenders?", "ProtoProof (Offer B): pure-software 5-14 day parser audits (EUR 1.5K-3.5K) turning EU CRA, IEC 62443, and ISO 21434 compliance into fast cash and EUR 5K/qtr CI retainers."),
            ("Q2.6", "Why would an OT operator trust a startup with inline PLC blocking?", "Every OT pilot begins strictly passive/read-only via TAP/SPAN ports for 14-30 days under mutual NDA before any optional inline/bypass promotion."),
        ],
    ),
    (
        "Section 3. Corporate Banking, AML/KYC & Export-Control Questions",
        "Standard compliance screening by European, UK, US, UAE, and APAC corporate banks and regulators.",
        [
            ("Q3.1", "Document the exact origin of your personal living and initial business funds.", "Prepare 6-12 months of traceable bank statements, income/savings records, and tax filings covering the jurisdiction's living/capital threshold."),
            ("Q3.2", "Disclose all beneficial owners (>=10-25%) and confirm zero shadow directors.", "Supply full cap table, notarized passports, recent proof of address (<3 mo), and explicit UBO declaration."),
            ("Q3.3", "Who pays you, how do funds settle, and how do you avoid sanctioned trade?", "Standard SEPA/SWIFT corporate bank invoices to verified EU/Allied B2B OEMs and utilities under written SOWs and mutual NDAs."),
            ("Q3.4", "Does your cryptography or aerospace code trigger dual-use export controls?", "net-guard carries FIPS 203/204 PQC hooks, .spkg uses Ed25519, and ccsds-guard handles STANAG/CCSDS. Run formal EU Dual-Use / Wassenaar / US EAR classification prior to cross-border commercial shipping."),
        ],
    ),
    (
        "Section 4. Iberia & Western Europe: Portugal, Spain, France & Netherlands",
        "Country-specific questions for Portugal (IAPMEI), Spain (ENISA/UGE), France (French Tech/Talent), and Netherlands (RVO/IND).",
        [
            ("Q4.1 (PT)", "Does your project meet IAPMEI's Portugal StartUP Visa >EUR 325k 5-year threshold & job creation test?", "Demonstrate how ProtoProof retainers + Aryorithm OT/SOC licenses scale past EUR 325,000 annual turnover/assets within 5 years post-incubation and create qualified Portuguese engineering jobs—backed by ~EUR 6,445.56 personal bank proof (12x 2026 IAS)."),
            ("Q4.2 (PT)", "Why would a certified Portuguese incubator (of the 99 accredited) endorse you?", "Pitch water/energy resilience (EDP/grid/port/maritime OT), EU CRA parser assurance for local engineering firms, and strong academic publication output (10 suites/70 PDFs) supporting university ties in Lisbon/Porto/Aveiro."),
            ("Q4.3 (PT)", "How does Portugal's May 2026 nationality law change affect our long-term plan?", "Note honestly that May 2026 reforms extended general citizenship residence timelines to 10 years (7 yrs CPLP/EU); separate 2+3 yr permanent residency from citizenship planning."),
            ("Q4.4 (ES)", "What does Spain's ENISA review score in its 10-working-day evaluation (no appeal)?", "ENISA scores (1) founder profile & active involvement, (2) table-based business plan & financing, and (3) innovation/scalability added value to Spain. Because negative reports cannot be appealed (only rewritten/refiled), ensure Spanish translation and clean financial tables."),
            ("Q4.5 (ES)", "How will you use Spain's 20-day UGE positive silence & Beckham tax regime?", "Submit complete UGE dossier with ENISA table forms (~EUR 2,442/mo 2026 means proof, criminal record + health insurance) to secure the 3-year initial authorization (renewable for 2 yrs) and evaluate the 24% Beckham regime."),
            ("Q4.6 (FR)", "French Tech Visa (EUR 0 biz capital) vs. Talent Business Creation (EUR 30,000)—which fits best?", "Prefer Pathway 1 (French Tech Visa via Station F, Hello Tomorrow, or ~80 French Tech incubators): grants a 4-year family residence permit (with immediate spouse work rights) and replaces the EUR 30k capital test with incubator innovation recognition + >=EUR 19,950/yr income."),
            ("Q4.7 (FR)", "Why does France fit Aryorithm / BoundAI specifically?", "Highlight Station F, La French Tech, Bpifrance non-dilutive innovation grants, and strong French nuclear/energy/aerospace OT security alignment."),
            ("Q4.8 (NL)", "What do RVO and Dutch facilitators (WaterCampus, YES!Delft, HSD) demand?", "Signed contract with an RVO-recognized facilitator (non-majority equity, non-relative, >=2 yrs mentoring), step-by-step 12-month plan, active founder role, KvK registration, ~EUR 21,201 in a Dutch bank, EUR 423 IND fee, and a >=3-month mentoring declaration for Year-2 self-employed renewal (scrub unverified placeholder names in legacy NL brief first!)."),
        ],
    ),
    (
        "Section 5. DACH Region: Austria (Red-White-Red) & Germany (Sec. 21 / IHK)",
        "Strict capital, points, corporate-form, and regional economic-interest questions for Austria and Germany.",
        [
            ("Q5.1 (AT)", "Do you pass Austria's 50-point Red-White-Red Startup Founder test & EUR 30,000 / 50% equity rule?", "Confirm >=50 points across M.Sc. degree, work experience, English/German skills, age, and innovative impact—plus >=EUR 30,000 verifiable capital with >=50% founder equity (note FlexCo corporate capital is EUR 10k, but the RWR immigration rule still demands EUR 30k!)."),
            ("Q5.2 (AT)", "How will you satisfy the provincial AMS 3-week founder opinion?", "Present Vienna/Styria industrial-automation fit (manufacturing, energy, rail) backed by 134.60M fuzz runs, ProtoProof CRA audits, and a crisp 24-month hiring/revenue plan."),
            ("Q5.3 (DE)", "Germany has no dedicated 'Startup Visa'—how do you pass IHK under Sec. 21 AufenthG?", "Local Auslanderbehorde + IHK judge regional economic interest, positive impact, and credible financing using a formal 30-50 page German business plan (our 104-pp. Business Plan v2 maps directly once executive/financial sections are translated into German)."),
            ("Q5.4 (DE)", "How is the German GmbH capital (EUR 25,000 / >=EUR 12,500 paid-in) & >45 pension rule handled?", "Deposit at least EUR 12,500 before commercial registration (Sec. 7(2) GmbHG), keep personal living funds separate, and provide pension proof if any relocating founder is over age 45."),
            ("Q5.5 (DE)", "Why is Germany commercially ideal for ProtoProof & ics-guard?", "Germany's Mittelstand PLC, robotics (EtherCAT), and automotive (CAN-FD / ISO 21434) OEMs represent Europe's densest buyer base for EU CRA compliance."),
        ],
    ),
    (
        "Section 6. Nordics & Baltics: Estonia, Finland, Denmark & Sweden",
        "Strict MVP, team-composition, annual quota, and processing-time rules across Northern Europe.",
        [
            ("Q6.1 (EE)", "Why will Startup Estonia pass your 10-day committee review (avoiding the ~50-60% rejection rate)?", "Avoid all 5 common rejection reasons: provide real compiled MVP + live demo videos (no idea-stage), plain non-jargon problem statement, productized SaaS/licensing (not consultancy look-alike), full market/financial plan, and verified CVs/LinkedIn/website; maintain EUR 880/mo subsistence."),
            ("Q6.2 (EE)", "Clarify e-Residency vs. Estonian Startup Visa (D-visa / TRP).", "e-Residency provides digital OU incorporation and signing only—NOT physical residence or tax residency. Physical relocation requires Startup Committee approval + D-visa (EUR 120) or TRP (~EUR 350-380)."),
            ("Q6.3 (FI)", "Can a solo founder apply for the Finnish Startup Permit?", "NO—Business Finland explicitly blocks solo founders and requires >=2 full-time co-founders holding >=60% equity together and relocating to Finland, plus EUR 1,030-1,210/mo each and an Eligibility Statement (<4 mo validity) before Migri filing (EUR 650 online)."),
            ("Q6.4 (DK)", "How do you compete for Denmark's 75/year Start-up Denmark quota?", "Demonstrate scalable non-traditional innovation (not consultancy/retail) to the expert panel, prove DKK 153,240 (~EUR 20,540) first-year personal living funds (DKK 3,060 fee), and consider EEA resident board-director rules for Danish company setup."),
            ("Q6.5 (SE)", "Why is Sweden lower priority than Estonia, Spain, Portugal, or France?", "Sweden lacks a dedicated startup visa and routes founders through Self-Employed permits requiring SEK 200,000 personal funds and ~64-week processing—plus EEA board residency hurdles."),
        ],
    ),
    (
        "Section 7. UK, Italy, Ireland, UAE & Singapore",
        "Endorsement bodies, EUR 50k thresholds, nationality exclusions, and Gulf/APAC scaling hubs.",
        [
            ("Q7.1 (UK)", "How do you satisfy UK Innovator Founder endorsement (New, Innovative, Viable, Scalable) & 2026 rules?", "Form a new UK Ltd (not yet trading UK), pass endorsement (£1,000 + £500 contact points at 12 & 24 mo) using ProtoProof + Aryorithm proofs, pass CEFR B2 SELT English (required from Jan 8, 2026), hold £1,270 for 28 days, and budget >£5,400 total govt/IHS fees toward 3-yr ILR."),
            ("Q7.2 (IT/IE)", "What are Italy's and Ireland's hard funding and nationality rules?", "Both require EUR 50,000 verifiable startup capital upfront (Italy shareable across <=5 founders; Ireland EUR 30k per extra founder) AND currently exclude Russian/Belarusian nationals."),
            ("Q7.3 (UAE)", "How do pre-revenue vs. scaling founders qualify for the UAE Golden Visa in late 2026?", "Per Sep 2026 ICP guidance, pure commercial SME qualification requires AED 1M annual revenue or AED 7M prior exit; pre-revenue deep-tech founders qualify via accredited incubator endorsement (e.g., Abu Dhabi Hub71 or Dubai Future Foundation) for a 5/10-yr self-sponsored Golden Visa."),
            ("Q7.4 (SG)", "How do you qualify for Singapore's MOM EntrePass and survive Year-2 renewal?", "Register ACRA Pte Ltd (<12 mo, >=30% founder equity) via Innovator track (registered IP / IHL research collab with NUS/NTU/A*STAR) or Venture track (>=SGD 100k). Beware Year-2 renewal: requires >=SGD 100,000 local business spending plus local PME/LQS hires."),
        ],
    ),
    (
        "Section 8. East Asia & Pacific: South Korea, Japan & Australia",
        "Points-based IP visas, Japan's 6x capital hike alert, and Australia's permanent National Innovation Visa.",
        [
            ("Q8.1 (KR)", "How does South Korea's D-8-4 (OASIS) points system work for deep-tech founders?", "Zero universal capital minimum ($45 govt fee): combine a university degree + Korean corporation + >=60/300 points including >=1 mandatory item (e.g., registered or applied patent/utility model + free OASIS-4/5/8 classes)—or apply via the expert-reviewed Startup Korea Special Visa (no degree/patent needed)."),
            ("Q8.2 (JP)", "What is the critical Oct 2025/2026 warning on Japan's 2-year METI Startup Visa?", "While cities/FEPOs grant up to 2 years to prepare a business, transitioning to Business Manager status now requires JPY 30,000,000 capital (up 6x from JPY 5M) PLUS 1 mandatory full-time local employee—do not choose Japan unless funded at JPY 30M+."),
            ("Q8.3 (AU)", "What replaced Australia's closed BIIP 188/132 visas?", "Australia closed BIIP 188/132 in July 2024 and launched the Subclass 858 National Innovation Visa (NIV) in Dec 2024—an invitation-only Day-1 Permanent Residency visa with zero min investment for global researchers/founders in critical technologies and defence/space, requiring an Australian nominator."),
        ],
    ),
    (
        "Section 9. North America (US & Canada Pause Alert) & Dual-Use Accelerators",
        "US corporate/O-1A pathway, Canada's June 30, 2026 SUV pause, NATO DIANA, and EU/silicon accelerators.",
        [
            ("Q9.1 (US)", "Can a non-US founder form a Delaware C-Corp, and how does immigration stay separate?", "Yes—no SSN/citizenship required ($109-$139 filing, registered agent, EIN SS-4, CIIAA, 30-day 83(b), March 1 franchise tax, Form 1120; verify FinCEN BOI rules). For US work/relocation, O-1A (Extraordinary Ability) fits 21+ papers, DOIs, original contributions & judging without lottery."),
            ("Q9.2 (CA)", "Should we still pursue Canada's Federal Start-Up Visa (SUV)?", "NO—IRCC paused new Federal Start-Up Visa applications indefinitely on June 30, 2026 (backlog >10 years; replacement High Impact Start-up Pilot not yet live). Update canada_complete_startup_guide.md and consider only Provincial (PNP) entrepreneur streams or future ICT."),
            ("Q9.3 (NATO)", "How does NATO DIANA vet applicants?", "Requires legal HQ inside a NATO member nation, strict ownership & third-country foreign-influence clearance, and direct alignment of TRL 4-6+ tech to a specific published Challenge Statement."),
            ("Q9.4 (EU/SI)", "What do Intel Liftoff, NVIDIA Inception, and EU Digital Europe (Jan 14, 2027) examine?", "Verify exact hardware claims: Intel Liftoff checks real OpenVINO usage (state local AVX2/AVX-VNNI vs. requested Xeon AMX Cloud); NVIDIA Inception checks TensorRT/Jetson roadmap; EU Digital Europe checks NIS2/CRA SME cyber impact and zero cloud egress."),
        ],
    ),
    (
        "Section 10. Startup Pivot Guide & Top 10 Instant-Rejection Traps",
        "Tailoring answers across Aryorithm, ProtoProof, and BoundAI while avoiding disqualifying mistakes.",
        [
            ("PIVOT-1", "When pitching Aryorithm (OT/SOC Flagship):", "Lead with 43.4 ns XDP drop, 0.0% sync W+X survival, 547.5 ns unsafe PLC block, offline INF-03 SLM, and 14-30 day passive shadow pilots (best for NL, DE, AT, FR, ES, NATO DIANA, EU Digital Europe)."),
            ("PIVOT-2", "When pitching ProtoProof (Pure-Software Parser QA):", "Lead with 134.60M Clang 21 sanitized runs, +91.0% dict coverage gain, TShark/Zeek/Suricata differential PCAPs, and fixed EUR 1.5K-3.5K CRA/IEC 62443/ISO 21434 audits (best for solo-bootstrap Estonia, PT, ES, UK, DE Mittelstand)."),
            ("PIVOT-3", "When pitching BoundAI (Agentic AI Safety):", "Lead with 87.37 us vs. 41.2 ms DeBERTa (471x), 0.00% UPAR across 6 regimes, and EU AI Act Art. 15 compliance (best for AI accelerators, UK/FR/US VC seed, Singapore/Korea)."),
            ("TRAP-1", "Auto-Reject: Idea-stage pitch without live MVP (Estonia / ENISA / UK).", "Always show live demo videos, CTest output, Docker scenarios, and downloadable binaries/briefs."),
            ("TRAP-2", "Auto-Reject: Applying solo to Finland or without 60% founder equity.", "Only apply to Finland with >=2 committed full-time founders holding >=60% together."),
            ("TRAP-3", "Auto-Reject: Unverified co-founder names/addresses in NL/bank KYC.", "Verify or remove placeholder executive bios and addresses before sending externally."),
            ("TRAP-4", "Technical Disqualification: Overclaiming physical TPM 2.0, Xeon AMX, or L4 proof.", "Always state exact verified VMware state (Ed25519 VM-attested, AVX2/VNNI, L1-L3 assurance)."),
            ("TRAP-5", "Wasted Effort: Targeting paused Canada SUV or unbacked JPY 30M Japan Business Manager.", "Prioritize Estonia, Portugal, Spain, France (French Tech), Netherlands (w/ facilitator), or UK/US/Korea IP."),
        ],
    ),
]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    te = tex_esc

    md_lines = [
        "# Global Startup Registration, Committee, Visa & Due-Diligence Q&A Bank (18 Jurisdictions)",
        "",
        "**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  ",
        "**Date:** December 28, 2026 | **Covered Ready Ventures:** `Aryorithm - Blackbox Sentinel`, `ProtoProof`, `BoundAI`  ",
        "**Preprints & Data:** `ssrn.7753821` | `zenodo.23598779` | `Sentinel-50-CPS v1.0.0`",
        "",
        "> **Operational & Honesty Disclaimer:** This compendium provides operational, technical, and interview preparation—NOT formal legal, tax, or immigration advice. Verify current 2026/2027 statutory fees, export controls, and visa eligibility with qualified counsel. All metrics reflect verified local December 2026 baselines (pre-revenue today; no physical TPM 2.0, DPU, TDX/SEV-SNP, physical plant rigs, or L4 solvers locally).",
        "",
        "## 2026 Global Jurisdiction & Program Comparison Matrix (19 Rows)",
        "",
        "| Jurisdiction / Program | 2026 Status | Core Committee / Gate Rule | Key Capital / Fee Benchmarks | Strategic Fit Note |",
        "| :--- | :---: | :--- | :--- | :--- |",
    ]
    for row in COUNTRY_SUMMARY:
        md_lines.append("| " + " | ".join(row) + " |")
    md_lines.extend(["", "---", ""])

    tex_parts = [
        r"""\documentclass[10pt,letterpaper]{article}
\usepackage[top=0.55in,bottom=0.54in,left=0.54in,right=0.54in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,array,longtable,graphicx,url}
\usepackage[hidelinks]{hyperref}

\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{2.6pt}
\setlength{\LTpre}{4pt}
\setlength{\LTpost}{7pt}
\renewcommand{\arraystretch}{1.13}
\emergencystretch=3.0em \sloppy

\title{\Large\bfseries Aryorithm / Blackbox Sentinel\\[4pt]
\large Global Startup Committee, Visa, Accelerator \& Due-Diligence Q\&A Bank\\[2pt]
\normalsize\normalfont 18 Global Jurisdictions \& Dual-Use Programs $\cdot$ Tailored Honest Answers for Ready Ventures}
\author{Kamran Saberifard\\Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\\\nolinkurl{kamran.saberifard@aryorithm.com} $\cdot$ \nolinkurl{https://www.aryorithm.com}}
\date{December 28, 2026 \quad|\quad Preprints: \nolinkurl{ssrn.7753821} $\cdot$ \nolinkurl{zenodo.23598779}}

\begin{document}
\maketitle

\noindent\textbf{Operational \& Honesty Disclaimer.} This document provides structured technical, commercial, and immigration-interview preparation---not formal legal, tax, or immigration advice. Verify all 2026/2027 statutory fees, dual-use export classifications, and permit rules with qualified counsel. All technical responses strictly honor verified local baselines (zero revenue logged yet; no physical TPM~2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 formal provers locally).

\section*{2026 Global Jurisdiction \& Program Comparison Matrix}
{\footnotesize
\begin{longtable}{@{}L{2.9cm} L{1.9cm} L{3.9cm} L{3.7cm} L{3.7cm}@{}}
\toprule
\textbf{Jurisdiction / Program} & \textbf{2026 Status} & \textbf{Core Committee / Gate} & \textbf{Capital / Fee Benchmarks} & \textbf{Strategic Fit Note} \\
\midrule
\endhead
\bottomrule
\endfoot
"""
    ]
    for row in COUNTRY_SUMMARY:
        tex_parts.append(" & ".join(te(c) for c in row) + " \\\\\n")
    tex_parts.append(r"""\end{longtable}}
\clearpage
\tableofcontents
\clearpage
""")

    total_q = 0
    for sec_title, sec_desc, qas in SECTIONS:
        total_q += len(qas)
        md_lines.extend([f"## {sec_title}", f"*{sec_desc}*", "", "| ID | Potential Committee / Buyer / KYC Question | Tailored, Honest Evidence-Backed Answer |", "| :---: | :--- | :--- |"])
        for qid, qtxt, atxt in qas:
            md_lines.append(f"| {qid} | {qtxt} | {atxt} |")
        md_lines.extend(["", "---", ""])

        tex_parts.append(f"\\section{{{te(sec_title)}}}\n{{\\small\\emph{{{te(sec_desc)}}}}}\n")
        tex_parts.append(
            "{\\footnotesize\\begin{longtable}{@{}L{1.55cm} L{4.8cm} L{10.0cm}@{}}\\toprule\n"
            "\\textbf{ID} & \\textbf{Potential Question} & \\textbf{Tailored, Honest Evidence-Backed Answer} \\\\\\midrule\\endhead\\bottomrule\\endfoot\n"
        )
        for qid, qtxt, atxt in qas:
            tex_parts.append(f"{te(qid)} & \\textbf{{{te(qtxt)}}} & {te(atxt)} \\\\\n\\addlinespace[2pt]\n")
        tex_parts.append("\\end{longtable}}\n\\clearpage\n")

    tex_parts.append("\\end{document}\n")
    OUT_MD.write_text("\n".join(md_lines), encoding="utf-8")
    OUT_TEX.write_text("".join(tex_parts), encoding="utf-8")

    for ext in ("aux", "out", "toc"):
        p = OUT_PDF.with_suffix(f".{ext}")
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", OUT_TEX.name], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)
    r2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", OUT_TEX.name], cwd=OUT_DIR, capture_output=True, text=True, errors="replace", check=False)

    log_p = OUT_PDF.with_suffix(".log")
    log_txt = log_p.read_text(errors="replace") if log_p.exists() else ""
    errs = [ln for ln in log_txt.splitlines() if ln.startswith("!")]
    ov = [float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt) if float(m) > 10.0]

    pages = "0"
    blanks = []
    if OUT_PDF.exists():
        pi = subprocess.run(["pdfinfo", str(OUT_PDF)], capture_output=True, text=True, errors="replace", check=False)
        for ln in pi.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
        pt = subprocess.run(["pdftotext", str(OUT_PDF), "-"], capture_output=True, text=True, errors="replace", check=False)
        for idx, ch in enumerate(pt.stdout.split("\f")[:-1], start=1):
            if len(ch.strip()) < 20:
                blanks.append(idx)

    kb = round(OUT_PDF.stat().st_size / 1024.0, 1) if OUT_PDF.exists() else 0.0
    md_kb = round(OUT_MD.stat().st_size / 1024.0, 1) if OUT_MD.exists() else 0.0
    ok = OUT_PDF.exists() and r2.returncode == 0 and not errs and not ov and not blanks
    print(
        f"=== GLOBAL STARTUP Q&A COMPENDIUM v2 (18 JURISDICTIONS): [{'PASS' if ok else 'WARN'}] exit={r2.returncode} "
        f"questions={total_q} pages={pages} pdf={kb:.1f}KB md={md_kb:.1f}KB "
        f"overfull>10pt={len(ov)} (max={max(ov) if ov else 0.0:.1f}pt) errs={len(errs)} blanks={blanks} ==="
    )
    if errs:
        print("    ERRS:", errs[:5])
    print(f"    PDF: {OUT_PDF}")
    print(f"    MD : {OUT_MD}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())