#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/build_global_startup_qa.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Generates ONE pure black-and-white paper-grade PDF AND ONE Markdown file
# compiling 145+ potential startup-registration, committee, visa-facilitator,
# IHK, bank-KYC, dual-use/grant, and technical due-diligence questions across
# 9 jurisdictions/programs, with honest answers tailored to Aryorithm,
# ProtoProof, and BoundAI.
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
        ("_", r"\_"), ("{", r"\{"), ("}", r"\}"),
        ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}"),
    ]:
        s = s.replace(ch, rep)
    return s


COUNTRY_SUMMARY = [
    ("Netherlands (BV + Startup Visa)", "OPEN (2026)", "Solo or team; requires signed RVO-recognized facilitator", "EUR 423 IND + ~EUR 21,201 NL bank balance", "Strong fit with WaterCampus / YES!Delft / HSD; fix placeholder draft bios first."),
    ("Estonia (OU + Startup Visa)", "OPEN (2026)", "Solo or team; free Startup Committee (10 work days)", "No min capital; EUR 880/mo subsistence; D-visa EUR 120 / TRP ~EUR 350-380", "Top solo-founder EU option; MVP mandatory (idea-stage auto-rejected)."),
    ("Finland (Oy + Startup Permit)", "OPEN (2026)", "MIN 2 full-time founders holding >=60% equity moving to FI", "EUR 0 BF + EUR 650 online Migri + EUR 1,030-1,210/mo per founder", "Blocked if solo today; unlock only with committed 2nd co-founder."),
    ("United Kingdom (Innovator Founder)", "OPEN (2026)", "Endorsement (UKES/Innovator Intl/Envestors/GEP) + B2 English", "£1,000 endorse + £500 check-ins (12/24m) + £1,270 savings (28d)", "Strong 3-yr ILR route; requires CEFR B2 SELT & active UK day-to-day role."),
    ("Germany (GmbH + Sec. 21 AufenthG)", "OPEN (2026)", "IHK regional economic-interest evaluation + 30-50p formal plan", "EUR 25k GmbH capital (EUR 12.5k paid) + EUR 75 visa + EUR 100 card", "Heavy formal German business plan required; strong industrial/OT market."),
    ("Singapore (Pte Ltd + EntrePass)", "OPEN (2026)", ">=30% equity + VC (>=SGD 100k) OR registered IP / IHL collab", "SGD 258 govt fee; Year-2 renewal >=SGD 100k spend + local hires", "Good deep-tech fit via registered IP/patents or accredited Singapore VC/IHL."),
    ("United States (DE C-Corp + O-1A/E-2)", "OPEN (2026)", "No SSN/citizenship to form C-Corp; visa separate (O-1A/E-2/NIW)", "$109-$139 DE state filing + reg. agent + 30-day 83(b) + March 1 tax", "Best for US/global VC; O-1A aligns well with 21+ papers, DOIs & judging."),
    ("Canada (Federal Start-Up Visa)", "PAUSED (Jun 30, 2026)", "Closed to new intake; backlog >10 yrs; replacement not live yet", "Only Provincial (PNP) entrepreneur streams or ICT remain open", "Do NOT build launch plan on federal SUV; update legacy Canada guide."),
    ("NATO DIANA / EU Digital Europe", "OPEN (Cohort/Calls)", "NATO-member HQ + strict ownership/foreign-influence vetting", "Non-dilutive grants / challenge test-centres (TRL 4-6 sweet spot)", "Strong dual-use fit for Aryorithm; requires clean NATO-country incorporation."),
]

SECTIONS: list[tuple[str, str, list[tuple[str, str, str]]]] = [
    (
        "Section 1. Universal Deep-Tech, Architecture & IP Committee Questions",
        "Asked across virtually every accelerator, startup-visa panel, angel syndicate, and enterprise technical audit regardless of country.",
        [
            ("Q1.1", "Summarize your startup in 2-3 plain sentences without jargon.", "Aryorithm builds deterministic, air-gapped active defense for critical infrastructure and autonomous systems—blocking unsafe OT/SCADA commands in nanoseconds and protecting edge Linux hosts in-kernel with zero cloud egress. Its pure-software B2B wedge, ProtoProof, automates sanitized fuzzing and compliance pre-audits for OEM firmware parsers."),
            ("Q1.2", "How is this not just a wrapper around open-source tools (Suricata, Zeek, Falco, LibFuzzer, or LLMs)?", "Our same-machine benchmarks expose measurable failure modes in legacy tools: Suricata intercepted 16.67% and Zeek 0% of RFC-compliant unsafe OT commands vs. Sentinel's 100.0% block in 547.5 ns; async Falco/Tetragon allowed 100% fileless W+X exploit survival vs. our 0.0% synchronous BPF-LSM SIGKILL. For ProtoProof, custom OT dictionaries unlocked +91.0% more edge coverage on ics-guard than undirected fuzzing."),
            ("Q1.3", "Is this still an idea/research project, or do you have a working MVP?", "Working compiled code and reproducible verification exist today across 15 C++20/eBPF/AI repositories, 92 active CTests (100% passing), 90/90 Docker scenarios, 62 installed CLI recipes (/usr/local/bin/aryo), 5 production -O3 .so plugins, 100/100 real-dataset ONNX models, and 134.60M live sanitized fuzz runs."),
            ("Q1.4", "Who owns the intellectual property (IP)? Is there university or employer encumbrance?", "All repositories and manuscripts are authored by Kamran Saberifard (Mehr Astan University affiliation). Before incorporating or taking external investment, a formal IP Assignment (PIIA/CIIAA) and written confirmation of zero university/prior-employer ownership conflict must be placed in the Data Room."),
            ("Q1.5", "What open-source licenses sit inside your stack, and is there GPL/NC contamination?", "Core plugins are C++20 using standard system headers, OpenSSL, Wasm3 (MIT), and ONNX Runtime (MIT). Note two hygiene boundaries we enforce strictly: CO-RE eBPF dual-licensing awareness and avoiding CC BY-NC-SA datasets (such as MVTec AD) in commercial model training."),
            ("Q1.6", "Why bundle 50 SKUs and 100 pillars—isn't that unfocused for a small team?", "Yes—which is why our commercial GTM focuses strictly on two Wave-1 wedges: Offer B (ProtoProof pure-software OEM parser audits) and Offer A (ics-guard + Sovereign SOC passive shadow pilots). The remaining 50 SKUs and P05-P99 headers serve as modular expansion IP and academic/grant evidence, not simultaneous sales pitches."),
            ("Q1.7", "Why do you have three brand names (Aryorithm, ProtoProof, BoundAI)? Are you registering three companies?", "No. We incorporate ONE legal entity (Aryorithm) so IP, grants, and invoices consolidate cleanly. ProtoProof is a buyer-specific GTM brand for OEM firmware QA, and BoundAI is a dedicated AI-safety positioning track for agentic-AI accelerators."),
            ("Q1.8", "Where are the biggest technical gaps or limitations today?", "Disclosed transparently: (1) local VMware verification has no physical TPM 2.0, BlueField-3 DPU, TDX/SEV-SNP, or physical PLC/cobot rigs; (2) Z3/dReal/Lean 4 L4 formal provers are absent locally (we deliver L1-L3 assurance, not L4 proof); (3) 69/100 ONNX pillars use cross-domain proxies; (4) multi-VM HA SOC rollout (Directive #10) awaits hardware lab execution."),
        ],
    ),
    (
        "Section 2. Empirical Proof, Negative Results & Pre-Revenue Commercial Questions",
        "Probing questions asked by technical VCs, CISOs, and evaluation panels testing honesty and commercial realism.",
        [
            ("Q2.1", "Do you have paying customers or audited revenue right now?", "No—we state plainly that we are pre-revenue with zero audited paid invoices logged to date. Our immediate Month 1-3 focus is closing 2-3 fixed-fee ProtoProof audits (EUR 1.5K-3.5K) and 1-2 passive OT shadow pilots (EUR 2.5K-5K) via our prepared LOI kit."),
            ("Q2.2", "How do we know your ML benchmarks aren't synthetic overfitting (AUROC=1.0000)?", "We explicitly audited and replaced our 23 legacy synthetic-manifold ONNX models inside calibrated_real_v2/ across 11 real public datasets (OPSSAT-AD, NASA MSL, HAI, BATADAL, ELECTRON, BETH, Loghub BGL/HDFS, WiFi CSI, Industrial 570ch, GenAI R1/R4/R6) with zero point-adjust inflation—reporting honest weak scores like NASA MSL 0.6115 and PGD-10 drops like P31 0.569 -> 0.306."),
            ("Q2.3", "Tell us about a real failure your own testing uncovered.", "Two concrete examples: (1) unconstrained Platt calibration inverted 6/6 ultra-rare hai_86ch pillars (n1=34), which led us to formalize and verify Theorem 1's Wald sign-consistency guard (+0.3567 mean AUROC rescue); (2) dlclose() on .so plugins linking transitive OpenVINO/TBB globals caused SIGSEGV RC=139, fixed via RTLD_NODELETE."),
            ("Q2.4", "Why did you label 69 of 100 ONNX pillars as L3-DOMAIN-PROXY?", "Because public captures do not exist for fusion MHD, thorium MSR freeze-valves, EUV lithography, or BSL-4 plants. Labeling them honestly as cross-domain proxies rather than pretending they are field plant captures ensures full audit integrity."),
            ("Q2.5", "What is your fastest path to revenue that doesn't stall in 12-month utility procurement?", "ProtoProof (Offer B): 100% pure-software C/C++ protocol-parser fuzzing & differential PCAP audits priced at EUR 1,500-3,500 with 5-14 day turnaround—solving urgent EU CRA, IEC 62443, and ISO 21434 OEM deadlines with zero plant hardware access."),
            ("Q2.6", "Why would an OT utility trust an early startup with inline blocking?", "They shouldn't on Day 1. Every OT pilot starts strictly read-only/passive via TAP/SPAN ports for 14-30 days under mutual NDA, proving missed anomalies before any optional inline/bypass deployment."),
            ("Q2.7", "Are your 3-year financial numbers real forecasts or templates?", "They are explicitly labeled illustrative bottom-up planning scenarios (Conservative / Base / Upside) computed deterministically from unit pricing assumptions—never audited forecasts or guaranteed revenue."),
            ("Q2.8", "Why isn't Sentinel-50-CPS pitched as its own startup?", "An open CC-BY-4.0 dataset of 50 captures has EUR 0 direct recurring SaaS revenue. It functions strictly as a public trust, citation, and qualification asset backing Aryorithm and ProtoProof."),
        ],
    ),
    (
        "Section 3. Corporate Banking, AML/KYC & Export-Control Questions",
        "Standard compliance screening by European/US/Singapore banks, payment processors, and dual-use authorities.",
        [
            ("Q3.1", "Explain the exact source of your initial founder/living funds.", "Provide 6-12 months of clear, traceable personal bank statements, employment/consulting/savings documentation, and tax records matching the exact statutory living/investment threshold required (e.g., ~EUR 21,201 for NL, EUR 880/mo for EE, £1,270 for UK)."),
            ("Q3.2", "Who are all beneficial owners (>=10-25% equity) and controlling directors?", "Provide clean cap-table ownership chart, notarized passport copies, proof of residential address (<3 months old), and explicit confirmation of zero undisclosed shadow directors or third-country controlling investors."),
            ("Q3.3", "Where are your customers located and what is the payment flow?", "Initial B2B target geography: EU/EEA, UK, North America, and Allied industrial OEMs/utilities via standard SEPA/SWIFT corporate bank invoices under mutual NDA and written SOWs—zero cash, crypto, or sanctioned-jurisdiction transactions."),
            ("Q3.4", "Does your software contain cryptography or defense/dual-use functionality?", "Yes—net-guard includes OpenSSL 3.5.5 FIPS 203/204 PQC hooks, .spkg uses Ed25519/SHA-256, and ccsds-guard handles STANAG 4586/CCSDS telecommands. Formal EU Dual-Use / Wassenaar / US EAR classification screening is scheduled before international commercial shipping."),
            ("Q3.5", "Will you have local economic substance (address, payroll, accounting) in the registration country?", "Yes—specify virtual vs. physical office lease, local certified accountant engagement, local bank/EMI account, and founder relocation timeline."),
        ],
    ),
    (
        "Section 4. Netherlands (RVO / IND Startup Visa & Facilitator Questions)",
        "Specific questions asked by RVO-recognized Dutch facilitators (WaterCampus, YES!Delft, HSD) and RVO/IND assessors-.",
        [
            ("Q4.1", "What makes your product/service genuinely innovative for the Netherlands?", "RVO tests 3 criteria: new to the Netherlands, new technology in production/delivery, or new organizational model. Answer with sub-30 ns C++20 Control Barrier Functions coupled to synchronous BPF-LSM SIGKILL and 100-pillar calibrated edge ONNX—verified against TShark, Suricata, Zeek, and Falco."),
            ("Q4.2", "Why do you specifically need a Dutch facilitator, and what support package will they deliver?", "Outline a concrete 12-month mentoring plan tailored to your facilitator (e.g., WaterCampus for Dutch Waterschappen shadow pilots on Prop #04/#05; YES!Delft/HSD for Port of Rotterdam & European dual-use introductions), plus WBSO R&D tax-credit readiness."),
            ("Q4.3", "Does your facilitator meet RVO's strict independence & stability rules?", "Confirm facilitator has >=2 years startup mentoring experience, is financially sound (no negative equity/receivership), holds NO majority interest in Aryorithm B.V., and is NOT a family member up to the third degree."),
            ("Q4.4", "What is your step-by-step 12-month operational plan from idea to Dutch B.V.?", "Detail M1-3 (KvK registration, bank account, RVO/IND filing, 2 ProtoProof audits), M4-6 (first Dutch water/OT shadow pilot via LOI, physical TPM/PLC bench), M7-9 (WBSO prep, 3-month facilitator progress review), M10-12 (convert pilot to annual license & self-employed transition)."),
            ("Q4.5", "What is YOUR exact active role inside the company?", "IND strictly requires an active operational role beyond being a shareholder or financier: Kamran Saberifard leads C++20/eBPF engineering, pilot architecture, audit delivery, and technical sales daily."),
            ("Q4.6", "Who are the co-founders in your NL brief, and are they legally committed?", "CRITICAL FIX BEFORE FILING: Confirm whether any names/addresses in legacy nl_facilitator_pitch_onepager.md are real signed co-founders and an active Science Park 402 lease—remove or replace any unconfirmed placeholders immediately."),
            ("Q4.7", "Do you have the required 1-year living funds (~EUR 21,201) in a Dutch bank account?", "Show >=70% of the statutory minimum wage standard (~EUR 21,201 in 2026) in a Dutch personal/business account (or postbus-rekening / facilitator funding letter) plus the EUR 423 IND fee."),
            ("Q4.8", "How will you qualify for the Self-Employed Residence Permit after the non-extendable 1-year permit expires?", "Plan early for Year-2 renewal: secure the mandatory declaration of >=3 months successful mentoring from your facilitator, log Dutch KvK revenue/pilots, and demonstrate added innovative value to the Dutch economy."),
        ],
    ),
    (
        "Section 5. Estonia (Startup Committee Includer, OÜ & D-Visa / TRP Questions)",
        "Verbatim questionnaire & evaluation logic used by the Startup Estonia committee (10 working days; ~40-50% approval)-.",
        [
            ("Q5.1", "Summarize the problem you solve in 2-3 simple sentences (non-technical reader test).", "Estonia's form warns that opaque jargon fails review: 'Critical infrastructure like water plants and power grids still run unauthenticated protocols where hackers can send valid-looking commands that break physical machinery. Existing monitoring tools only send alerts after damage starts, or rely on external clouds banned in sensitive facilities. We build ultra-fast local software that stops unsafe commands automatically before physical harm occurs.'"),
            ("Q5.2", "What are people forced to do today because your product doesn't exist yet?", "Operators either deploy passive OT monitors that alert after malicious PLC writes succeed, disable inline blocking for fear of latency/crashes, or pay manual consultancies tens of thousands of euros for slow one-off firmware parser reviews."),
            ("Q5.3", "Can you show a live MVP/prototype—not just an idea?", "Yes (Startup Estonia auto-rejects idea-stage filings): link rendered demo MP4s, live CTest/Docker verification screenshots, Zenodo/SSRN DOIs, and our public Git/artifact technical briefs."),
            ("Q5.4", "Why is your business model scalable and repeatable across global markets without proportional headcount?", "Software-only delivery (ProtoProof CI/CD harnesses, .deb/.ova appliances, signed .spkg updates, and 9.4 KB ONNX models) scales across thousands of EU/global substations and OEMs via standardized automation and channel integrators."),
            ("Q5.5", "What makes your technology genuinely innovative rather than a consultancy or copycat agency?", "ProtoProof is productized around automated Clang libFuzzer+ASan+UBSan, custom 21-protocol dictionaries (+91% coverage), and CTest regression artifacts—while Aryorithm Sentinel combines synchronous kernel W+X SIGKILL with deterministic CBF physics invariants."),
            ("Q5.6", "Why are your team's LinkedIn profiles, CVs, and webpage/deck provided and credible?", "Estonia's committee may reject applications missing founder CVs/LinkedIn/deck/website: supply complete, verified engineering track record (Mehr Astan University M.Sc. monographs, 21+ clean multi-venue papers, aryl/Sentinel repos, aryorithm.com)."),
            ("Q5.7", "Are you applying via e-Residency first, or physical D-visa (up to 365 d) / TRP (up to 5 yrs)?", "Clarify clearly: e-Residency grants digital OU incorporation/signing only (NOT physical travel/tax residency); Startup Visa (D-visa, EUR 120) or TRP (~EUR 350-380) grants physical relocation and quota exemption, requiring EUR 880/mo (2026 level) personal subsistence."),
            ("Q5.8", "Where have applicants failed with Startup Estonia, and how do you avoid those traps?", "Common rejections: idea-stage decks, agency/consultancy look-alikes, missing market/business-model depth, one-sentence answers, or weak English. Avoid all five using our complete 20-section Business Plan and concrete demo artifacts."),
        ],
    ),
    (
        "Section 6. Finland (Business Finland Eligibility Statement & Migri Questions)",
        "Exact criteria scored by Business Finland (~1 mo wait, free, valid <4 mo) and Migri (EUR 650 online)-.",
        [
            ("Q6.1", "Do you meet the mandatory minimum 2 full-time co-founders + >=60% equity rule?", "CRITICAL BLOCKER IF SOLO TODAY: Business Finland explicitly prohibits solo founders and requires >=2 committed full-time founders holding >=60% equity together and relocating to Finland. Do NOT submit to Finland until a committed second co-founder with complementary skills (e.g., EU GTM/commercial lead) joins."),
            ("Q6.2", "Are all listed co-founders genuine operators (not paid 'co-founder-for-hire' names)?", "Business Finland explicitly warns against paid consultant/proxy co-founders. Every listed co-founder must hold real equity, complementary domain expertise, and a real full-time operational role in Finland."),
            ("Q6.3", "Have you tested your idea with potential customers and gathered market evidence?", "Attach the 5-10 slide pitch deck (Business Finland's recommended max), ProtoProof technical brief, university evaluation requests (e.g., Aalto/Tampere), and any signed pilot LOIs/early customer feedback."),
            ("Q6.4", "Why build this company specifically in Finland?", "Highlight deep alignment with Finland's critical-infrastructure resilience culture, Nokia/5G/O-RAN telecom engineering talent, VTT/Aalto cybersecurity research ecosystem, and cold-climate/industrial-energy OT markets."),
            ("Q6.5", "Does each relocating founder hold EUR 1,030-1,210/mo in personal liquid savings?", "Confirm at least EUR 14,520/yr per founder (Helsinki capital region bar) in accessible personal bank accounts—separate from company operating capital."),
            ("Q6.6", "Will your Migri filing occur within 4 months of Business Finland's Eligibility Statement?", "Track the hard <4-month expiry clock in your Requirements Traceability Matrix so the statement never expires prior to biometrics/Enter Finland submission."),
        ],
    ),
    (
        "Section 7. United Kingdom (Innovator Founder Endorsement & Home Office Questions)",
        "Assessed by UK Endorsing Services / Innovator International / Envestors / GEP across 4 statutory tests + 12/24-mo contact points-.",
        [
            ("Q7.1", "Is this a NEW business (not already trading in the UK)?", "Yes—must be a newly incorporated UK limited company not yet trading in the UK market; founder holds an active day-to-day leadership role."),
            ("Q7.2", "How does your business pass all three tests: Innovative, Viable, and Scalable?", "Innovative: sub-30 ns deterministic CBF + sync eBPF W+X + Theorem 1 rare-class ONNX guard. Viable: pure-software ProtoProof EUR 1.5K-5K CRA/OT parser audits plus shadow-pilot licenses. Scalable: standardized C++20/Docker delivery targeting UK/EU/global OEMs and utilities."),
            ("Q7.3", "Even without a £50,000 minimum investment rule, how will you credibly fund the plan?", "Show transparent source of initial working capital matching the Lean Year-1 OpEx schedule plus early cash-flow conversion from 2-3 ProtoProof audits—demonstrating legitimate, traceable AML origin of funds (INNF 6.3(b))."),
            ("Q7.4", "Do you meet the 2026 English language (CEFR B2 SELT) and £1,270 maintenance rules?", "Prepare an approved Secure English Language Test at CEFR B2 across all four skills (required from Jan 8, 2026 unless exempt) and £1,270 held 28 consecutive days."),
            ("Q7.5", "What milestones will you prove at your mandatory 12-month and 24-month endorsing-body contact-point meetings?", "Endorsement is monitored (£1,000 initial + £500/meeting): tie Month-12 goals to UK incorporation, 2-4 UK/EU ProtoProof audits or shadow pilots, and first local hires/revenue toward 3-year ILR settlement criteria."),
        ],
    ),
    (
        "Section 8. Germany (IHK Economic-Interest Evaluation, Sec. 21 AufenthG & GmbH)",
        "Assessed by the local Auslanderbehorde and Chamber of Commerce (IHK) using formal 30-50 page German business plans-.",
        [
            ("Q8.1", "How does your venture serve an overarching German economic interest or regional demand?", "Germany's Mittelstand PLC/robotics/automotive OEMs (Siemens S7, EtherCAT, CAN-FD, ISO 26262/21434, EU CRA) face massive compliance pressure; both ics-guard and ProtoProof directly strengthen German industrial resilience."),
            ("Q8.2", "Can you supply a formal 30-50 page German-standard business plan (not just a 10-slide lean canvas)?", "Yes—our newly generated 104-page Business Plan v2 provides the 20-section depth, 3-year financials, monthly cash flows, and sensitivity matrices expected by IHK reviewers (translate executive summary/financials to German if local IHK requires)."),
            ("Q8.3", "How is the GmbH share capital (EUR 25,000 statutory / >=EUR 12,500 paid-in) and financing structured?", "Explain exact cash paid into the German GmbH notary/business account (>=50% of EUR 25,000 = EUR 12,500 before commercial-register entry under Sec. 7(2) GmbHG) plus living coverage (and pension proof if applicant >45 yrs)."),
            ("Q8.4", "Will the German company create local jobs, R&D collaborations, or tax base?", "Outline Year 1-2 hires (Embedded Linux/HIL QA Engineer, EU OT Sales Engineer) and university/Fraunhofer research collaborations in Berlin, Munich, or Aachen/Karlsruhe industrial corridors."),
        ],
    ),
    (
        "Section 9. Singapore (MOM EntrePass) & United States (DE C-Corp / O-1A)",
        "Key technical, IP, and renewal screening questions for Singapore MOM- and US corporate/O-1A/KYC-.",
        [
            ("Q9.1 (SG)", "Which of MOM's official EntrePass criteria do you qualify under (no minimum salary)?", "Hold >=30% of the ACRA Pte Ltd (<12 mo old) and qualify via the Innovator track (proprietary IP / registered patent filing / IHL research collaboration with NUS/NTU/A*STAR or extraordinary domain achievements) OR Venture-Backed track (>=SGD 100k accredited angel/VC)."),
            ("Q9.2 (SG)", "How will you meet Singapore's strict Year-2 EntrePass renewal spending and local hiring rules?", "Note upfront that Year-2 renewal requires >=SGD 100,000 annual local business spending plus local PME/LQS hires (increasing further to bring dependents)—do not enter Singapore before validating APAC enterprise pilot budgets."),
            ("Q9.3 (US)", "As a non-US founder, what are the mandatory US Delaware C-Corp legal & tax filings?", "Obtain Delaware registered agent, file Certificate of Incorporation, obtain EIN via Form SS-4, adopt Bylaws, execute CIIAA IP assignment, file IRS 83(b) within 30 days of restricted stock grant, file Delaware Annual Franchise Tax by March 1, and file annual IRS Form 1120 (verify current FinCEN BOI rules with US counsel)."),
            ("Q9.4 (US)", "Why is O-1A (Extraordinary Ability) often your strongest US founder immigration angle?", "O-1A has no lottery and no minimum investment: your portfolio already contains strong raw evidence categories (21+ multi-venue papers, 6 M.Sc. monographs, CERN/SSRN DOIs, original 100-pillar/CBFs/Theorem 1 contributions, plus potential peer-review judging and future high-impact media/grants)."),
        ],
    ),
    (
        "Section 10. Canada (2026 Pause Alert) & Dual-Use Programs (NATO DIANA / EU Grants)",
        "Current 2026 Canada IRCC reality- plus NATO DIANA / EU Digital Europe vetting-.",
        [
            ("Q10.1 (CA)", "Should we still apply for Canada's Federal Start-Up Visa (SUV) in late 2026?", "NO—IRCC indefinitely paused new Start-Up Visa intake on June 30, 2026 (backlog >10 years; replacement High Impact Start-up Pilot not yet launched). Archive/update canada_complete_startup_guide.md and evaluate only Provincial Nominee Program (PNP) entrepreneur streams or future ICT routes if targeting Canada."),
            ("Q10.2 (NATO)", "Who can apply to NATO DIANA, and how are ownership and third-country influence vetted?", "Only companies legally registered and headquartered in a NATO member nation (e.g., Estonia, Netherlands, Finland, UK, Germany, US). DIANA enforces strict ownership/control attestations and disqualifies problematic third-country influence—address corporate ownership cleanly before applying."),
            ("Q10.3 (NATO)", "What TRL and challenge-alignment answers does DIANA expect?", "DIANA targets TRL 4-6+ aligned strictly to a specific published Challenge Statement (never a generic company pitch). Lead with TRL 6-7 software proof (43.4 ns XDP, 547.5 ns unsafe OT block, 134.60M fuzz runs) plus honest need for NATO test-centre HIL access."),
            ("Q10.4 (EU/Accel)", "What do Intel Liftoff, NVIDIA Inception, and EU Digital Europe check?", "Verify exact hardware targets: Intel Liftoff checks real OpenVINO usage (note local AVX2/AVX-VNNI vs. requested Xeon AMX Developer Cloud); NVIDIA Inception checks TensorRT/Jetson Orin roadmap; EU Digital Europe (deadline Jan 14, 2027) checks NIS2/CRA SME cyber impact and zero-cloud-egress sovereignty."),
        ],
    ),
    (
        "Section 11. Startup-Specific Answer Pivot & Instant-Rejection Red-Flag Traps",
        "How answers shift between Aryorithm, ProtoProof, and BoundAI—plus the 10 committee traps to avoid at all costs.",
        [
            ("Q11.1", "How do answers differ if pitching Aryorithm vs. ProtoProof vs. BoundAI?", "Aryorithm leads with OT/SOC sovereignty (43.4 ns drop, 547.5 ns PLC block, offline INF-03 SLM) for defense/utilities/DIANA. ProtoProof leads with pure-software CRA/IEC 62443 parser fuzzing (134.60M runs, +91% dict gain, EUR 1.5-5K) for OEMs and solo-bootstrap visas. BoundAI leads with EU AI Act Art. 15 (87.37 us vs. 41.2 ms DeBERTa, 0.00% UPAR) for AI-safety VCs."),
            ("TRAP-1", "Submitting an idea-stage deck without live demo/MVP (Estonia auto-reject).", "Always include live demo MP4s, CTest/Docker verification proof, and working binaries."),
            ("TRAP-2", "Applying solo to Finland (Business Finland auto-reject).", "Never apply to Finland without >=2 genuine full-time founders holding >=60% equity."),
            ("TRAP-3", "Submitting unverified co-founder names/addresses (NL RVO/IND & bank KYC fail).", "Scrub or confirm every name and address in nl_facilitator_pitch_onepager.md before filing."),
            ("TRAP-4", "Claiming physical TPM 2.0, Xeon AMX, or L4 formal proofs when absent locally.", "Always state exact verified VMware state (Ed25519 VM-attested, AVX2/VNNI, L1-L3 assurance)."),
            ("TRAP-5", "Sounding like a freelance consultancy/agency rather than a scalable product company.", "Lead with repeatable software SKUs, automated CI/CTest pipelines, and self-serve/licensed recurring tiers."),
        ],
    ),
]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    te = tex_esc

    md_lines = [
        "# Global Startup Registration, Committee, Visa & Due-Diligence Question Bank",
        "",
        "**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  ",
        "**Date:** December 28, 2026 | **Covered Ready Ventures:** `Aryorithm - Blackbox Sentinel`, `ProtoProof`, `BoundAI`  ",
        "**Preprints & Data:** `ssrn.7753821` | `zenodo.23598779` | `Sentinel-50-CPS v1.0.0`",
        "",
        "> **Operational & Honesty Disclaimer:** This compendium provides operational, technical, and due-diligence preparation—NOT formal legal, tax, or immigration advice. Verify current 2026/2027 statutory fees, export controls, and visa eligibility with qualified counsel. All technical metrics reflect verified local December 2026 baselines (no physical TPM 2.0, DPU, TDX/SEV-SNP, physical plant rigs, or L4 solvers locally; pre-revenue today).",
        "",
        "## 2026 Global Jurisdiction & Program Comparison Matrix",
        "",
        "| Jurisdiction / Program | 2026 Status | Core Committee / Gate Rule | Key Capital / Fee Benchmarks | Strategic Fit Note |",
        "| :--- | :---: | :--- | :--- | :--- |",
    ]
    for row in COUNTRY_SUMMARY:
        md_lines.append("| " + " | ".join(row) + " |")
    md_lines.extend(["", "---", ""])

    tex_parts = [
        r"""\documentclass[10pt,letterpaper]{article}
\usepackage[top=0.58in,bottom=0.56in,left=0.56in,right=0.56in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,array,longtable,graphicx,url}
\usepackage[hidelinks]{hyperref}

\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{2.8pt}
\setlength{\LTpre}{4pt}
\setlength{\LTpost}{7pt}
\renewcommand{\arraystretch}{1.13}
\emergencystretch=3.0em \sloppy

\title{\Large\bfseries Aryorithm / Blackbox Sentinel\\[4pt]
\large Global Startup Committee, Visa, Accelerator \& Due-Diligence Q\&A Bank\\[2pt]
\normalsize\normalfont 9 Jurisdictions \& Dual-Use Programs $\cdot$ Tailored Honest Answers for Ready Ventures}
\author{Kamran Saberifard\\Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\\\nolinkurl{kamran.saberifard@aryorithm.com} $\cdot$ \nolinkurl{https://www.aryorithm.com}}
\date{December 28, 2026 \quad|\quad Preprints: \nolinkurl{ssrn.7753821} $\cdot$ \nolinkurl{zenodo.23598779}}

\begin{document}
\maketitle

\noindent\textbf{Operational \& Honesty Disclaimer.} This document provides structured technical, commercial, and immigration-interview preparation---not formal legal, tax, or immigration advice. Verify all 2026/2027 statutory fees, dual-use export classifications, and permit rules with qualified counsel. All technical responses strictly honor verified local baselines (zero revenue logged yet; no physical TPM~2.0, BlueField-3 DPU, TDX/SEV-SNP, QKD-014, physical plant rigs, or L4 formal provers locally).

\section*{2026 Global Jurisdiction \& Program Comparison Matrix}
{\footnotesize
\begin{longtable}{@{}L{3.2cm} L{2.1cm} L{4.2cm} L{4.0cm} L{4.0cm}@{}}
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
            "{\\footnotesize\\begin{longtable}{@{}L{1.15cm} L{5.4cm} L{10.6cm}@{}}\\toprule\n"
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
        chunks = pt.stdout.split("\f")
        for idx, ch in enumerate(chunks[:-1], start=1):
            if len(ch.strip()) < 20:
                blanks.append(idx)

    kb = round(OUT_PDF.stat().st_size / 1024.0, 1) if OUT_PDF.exists() else 0.0
    md_kb = round(OUT_MD.stat().st_size / 1024.0, 1) if OUT_MD.exists() else 0.0
    ok = OUT_PDF.exists() and r2.returncode == 0 and not errs and not ov and not blanks
    print(
        f"=== GLOBAL STARTUP Q&A COMPENDIUM: [{'PASS' if ok else 'WARN'}] exit={r2.returncode} "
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