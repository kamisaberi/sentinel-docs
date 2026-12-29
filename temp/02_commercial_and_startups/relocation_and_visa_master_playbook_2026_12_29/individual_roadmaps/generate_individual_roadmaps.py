#!/usr/bin/env python3
"""
Deterministic generator for individual Topic & Country relocation roadmaps (.md + pure B&W .pdf).
Owner: Kamran Saberifard, Dept. of Computer Engineering, Mehr Astan University, Iran.
Note: Strictly phase-based checklists inside each roadmap; no fabricated personal dates/names/addresses.
"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/individual_roadmaps")
TOPIC_DIR = ROOT / "by_topic"
COUNTRY_DIR = ROOT / "by_country"
BUILD_DIR = ROOT / "_tex_build"

for d in (TOPIC_DIR, COUNTRY_DIR, BUILD_DIR):
    d.mkdir(parents=True, exist_ok=True)

PROFILE_NOTE = (
    "Age 35+ [CONFIRM: 35 / 36-40 / 41+] | German B2 [CONFIRM cert] | "
    "English near-C1 [CONFIRM cert] | M.Sc. Computer Engineering [CONFIRM completion] | "
    "Single | Accessible liquid savings outside Iran: USD 30,000 (~EUR 28,098 at EUR/USD 1.0677)"
)

ECOSYSTEM_HOOK = (
    "92/92 active CTests | 90/90 Docker scenarios | sentinel-cps-qual-v3 50/50 [PASS] | "
    "Paper C v2: 134.6M live Clang 21 libFuzzer+ASan+UBSan runs (0 crashes/UB), 5M -O3 calls at 3.3-6.1 ns/pkt | "
    "Track 1: 37/37 CO-RE eBPF + #![no_std] Rust Wasm3 .spkg payloads (2.5M libm3.a runs) | "
    "Paper B v2: 100 real opset-17 ONNX models (3.37x lower ECE, 31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY) | "
    "Preprints: 10.5281/zenodo.23598779, 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0 (CC-BY-4.0)"
)

# Each entry: (slug, title, status, snapshot, assets, phases, pitfalls, portals)
TOPICS = [
    (
        "topic_01_phd_and_research",
        "Topic Roadmap 01: Funded PhD & Salaried Research Appointments",
        "TIER 1 -- Highest Probability / Lowest Cash Outlay",
        "Target salaried doctoral contracts (no tuition, full income) in Germany (§18d / TV-L E13), France (Talent - Chercheur, Art. L421-14 CESEDA, Cerfa 16079*03, CIFRE), Netherlands, Austria, and Nordics.",
        "Lead with defensive, civil-safety assets: Paper C v2 (memory-safe fuzzing), Paper B v2 (calibrated edge AI), Track 1 (safe live patching), Sentinel-50-CPS v1.0.0, Zenodo/SSRN preprints, 6 M.Sc. monographs (576 pp.), and Toolkit 02.",
        [
            ("Phase 1 -- Targeting & Screening Prep", "Shortlist 30-50 active labs in defensive systems security, fuzzing, runtime safety, and trustworthy AI (MPI-SP, CISPA, Fraunhofer AISEC/SIT/FKIE, DFKI, TU Wien, SBA Research, TU Graz, Inria, CNRS, Aalto, KTH). Review recent faculty papers carefully."),
            ("Phase 2 -- Defensive Packet Assembly", "Finalize Academic CV, 2-page Research Proposal / Exposé (Track A/B/C from Toolkit 02), outbound_dossier_{en,de}.pdf, transcripts, and factual defensive ATAS / knowledge-security statement."),
            ("Phase 3 -- Direct Faculty Outreach", "Send personalized emails referencing one specific paper per professor; attach CV + 2-page dossier. Follow up politely once after 10-14 days."),
            ("Phase 4 -- Interview, Offer & Screening", "Present reproducible benchmarks and state hardware/L4 gaps honestly (no TPM 2.0, ARM64, Z3/Lean 4 locally). Complete ATAS / institutional knowledge-security review transparently with consistent CV facts."),
            ("Phase 5 -- Visa & Onboarding", "Apply for §18d (DE), Talent - Chercheur (FR), or national researcher permit using signed hosting agreement / contract. Arrange housing and health insurance prior to arrival."),
        ],
        "De-emphasize dual-use/space/UAV modules (ccsds-guard, OrbitLock) on first-stage applications. Never misrepresent prepared preprints as peer-reviewed acceptances or conceal Iran-based education.",
        "mpi-sp.org | cispa.de | aisec.fraunhofer.de | sit.fraunhofer.de | fkie.fraunhofer.de | jobs.dfki.de | secpriv.wien | sba-research.org | euraxess.ec.europa.eu",
    ),
    (
        "topic_02_on_site_job_offer",
        "Topic Roadmap 02: Salaried On-Site Engineering Jobs & Sponsorship",
        "TIER 1 -- Best Financial ROI (EUR 0 Blocked Account)",
        "Leverage C++20 (-Werror), Linux eBPF/XDP, Rust #![no_std]/Wasm3, Clang libFuzzer/ASan/UBSan, ONNX Runtime/OpenVINO, and German B2 for EU Blue Card (DE EUR 48,108.60 grad/IT; NL EUR 4,935/mo grad), AT RWR Shortage (55/90), FR Talent, EE, or JP IT hiring.",
        "Use Toolkit 01 (ATS EN CV, German B2 Lebenslauf, cover letters, cold emails, LinkedIn DM) paired with outbound_dossier_{en,de}.pdf. Highlight 134.6M-run fuzz benchmarks, 3.3-6.1 ns/pkt parsing, and 92/92 CTests.",
        [
            ("Phase 1 -- Employer Filtering", "Target non-defense commercial firms: cloud-native observability/eBPF, industrial OT/automotive edge AI, developer tooling, and DACH Mittelstand quality/verification teams (minimizing defense export-control rejections)."),
            ("Phase 2 -- Dual-Language Application Kit", "Prepare tailored German B2 and English C1 CVs plus concise benchmark-first cover notes matching each job description's exact stack."),
            ("Phase 3 -- Direct Manager Outreach", "Combine formal applications with direct notes to Principal Engineers and Hiring Managers (2-page dossier attached); prioritize German-speaking DACH postings where B2 German cuts competition sharply."),
            ("Phase 4 -- Technical Interviews", "Walk through architecture trade-offs, CMake/CTest hygiene, sanitizer debugging, AppArmor/RTLD_NODELETE root-cause fixes, and honest performance/maturity limits."),
            ("Phase 5 -- Contract & Sponsorship Visa", "Confirm salary clears the applicable legal threshold on decision date; request employer declaration/hosting paperwork; file EU Blue Card, AT RWR Shortage, or national work visa."),
        ],
        "Avoid defense/munitions contractors requiring national security clearances. Remember NL age-30+ HSM is EUR 6,168/mo - use the NL EU Blue Card recent-grad tier (EUR 4,935/mo) instead.",
        "make-it-in-germany.com | migration.gv.at | ind.nl | workinestonia.com | france-visas.gouv.fr",
    ),
    (
        "topic_03_job_seeker_visas",
        "Topic Roadmap 03: Enter-First Job-Seeker Visas (No Prior Offer)",
        "TIER 1 -- Germany Chancenkarte #1 / Sweden 9-Mo Backup",
        "Relocate legally before securing a contract using Germany Chancenkarte (§20a/§20b; EUR 13,092 blocked account, DE B2 = +3 pts), Sweden 9-mo Advanced-Degree Job-Seeker (SEK 117,000), or UAE short-term seeker visas. Note Austria 6-mo (70/100) language cap & Portugal closure.",
        "Use Vol. 3 §20b points audit, Toolkit 01 Motivationsschreiben (DE/EN), degree recognition docs, official language certificates, and funded blocked account / bank proof.",
        [
            ("Phase 1 -- Degree & Certificate Audit", "Check B.Sc. and Mehr Astan University on anabin.kmk.org; file ZAB Zeugnisbewertung (EUR 208) immediately if not fully H+/equivalent. Verify official German B2 and English C1 certificates."),
            ("Phase 2 -- Points & Funds Check", "Score §20b (need 6/6 if using points route, or 0 points via §18(3) direct degree recognition). Confirm blocked-account provider accepts Iranian passports before wiring EUR 13,092 (or SEK 117,000 for Sweden)."),
            ("Phase 3 -- Embassy Queue Strategy", "Check live appointment wait times (e.g., teheran.diplo.de / Visametric). Keep Armenia bridge residency in reserve if queues exceed 4-6 months."),
            ("Phase 4 -- Pre-Arrival Interview Pipeline", "Begin sending German/English outreach 4-8 weeks before departure so on-site interviews and permitted 2-week paid trial shifts begin immediately upon landing."),
            ("Phase 5 -- In-Country Conversion", "Convert directly into EU Blue Card (21-mo PR in Germany with B1+ German!), PhD §18d, or Freiberufler §21(5) before the job-seeker permit expires."),
        ],
        "Do NOT plan around Portugal's Job-Seeker Visa (old visa terminated, replacement Art. 57-A pending ministerial Portaria). Verify BAföG / blocked-account statutory updates prior to filing.",
        "make-it-in-germany.com | anabin.kmk.org | zab.kmk.org | teheran.diplo.de | migrationsverket.se | migration.gv.at",
    ),
    (
        "topic_04_startup_and_founder_visas",
        "Topic Roadmap 04: Startup & Founder Visas (Cross-Linked to Canonical Q&A)",
        "TIER 2/3 -- Strongest With Co-Founder or Initial Revenue",
        "Direct founder routes across Netherlands (RVO facilitator, EUR 21,201/yr, tight solo on USD 30k), Finland (>=2 founders / >=60% equity), France (Talent - Porteur de Projet), Estonia (10-day committee), UK Innovator Founder (strict AML), Austria (EUR 30k - short!), and Germany (§21).",
        "CANONICAL SOURCE (do not duplicate): startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.{md,pdf} (18 jurisdictions, AML/export control, Top 10 Traps, 114 title-specific Q&As). Pair with pure B&W pitch blueprints, BP v2, and ProtoProof offer sheet.",
        [
            ("Phase 1 -- Venture Wedge Selection", "Lead with pure-software, low-export-friction wedges: ProtoProof (Title #10) or BoundAI (Title #12) rather than space/UAV modules (#5, #15) or dual-use defense framing."),
            ("Phase 2 -- Placeholder Scrub", "Remove EVERY dummy co-founder name, placeholder address, and [TO BE VERIFIED] marker across nl_facilitator_pitch_onepager.md, decks, and business plans."),
            ("Phase 3 -- Endorsement / Facilitator Application", "Apply to RVO-listed facilitators (NL), Business Finland (needs >=2 founders!), recognized French incubators, Startup Estonia, or UK endorsing bodies with honest pre-revenue disclosures."),
            ("Phase 4 -- Banking & AML Preparation", "Prepare spotless source-of-funds trails (especially UK INNF 6.3(b) and NL Dutch bank-account requirement). Disclose nationality and beneficial ownership honestly."),
            ("Phase 5 -- Incorporation & Permit Filing", "Execute IP assignment/licensing via European startup counsel, incorporate entity, and file the startup residence permit."),
        ],
        "Never use nominee/straw co-founders, fake addresses, or borrowed payment accounts. Austria RWR Start-up (EUR 30,000 capital) currently exceeds USD 30,000 (~EUR 28,098) before living expenses.",
        "rvo.nl | ind.nl | businessfinland.com | migri.fi | startupestonia.ee | france-visas.gouv.fr | gov.uk",
    ),
    (
        "topic_05_cofounder_matching",
        "Topic Roadmap 05: Co-Founder Matching (Unlocking Visas & Banking)",
        "HIGH-LEVERAGE MULTIPLIER -- Unlocks FI, NL, FR & Revenue",
        "Recruit a complementary EU/UK-based commercial/GTM co-founder to unlock Finland's >=2-founder / >=60% equity mandate, compliant corporate banking, warm enterprise design partners, and stronger committee endorsement odds.",
        "Use Toolkit 03 (Transparent 1-Page Co-Founder Recruitment Brief + Matchmaking DM) alongside ProtoProof 2-page offer sheet, BoundAI/CalibEdge benchmarks, and 92/92 CTests.",
        [
            ("Phase 1 -- Clean One-Pager", "Finalize the placeholder-free Co-Founder Brief stating clearly what is already built (pre-revenue), what role you seek (EU enterprise DevSecOps/OT/AI-safety GTM), and full day-one transparency on nationality and IP."),
            ("Phase 2 -- Platform Outreach", "Apply to Antler (RVO-recognized NL facilitator across Europe), Entrepreneur First, Station F, YES!Delft, Aalto Startup Center, KTH Innovation, UnternehmerTUM, YC Co-Founder Matching (EU/UK), and F6S."),
            ("Phase 3 -- Technical & Values Vetting", "Screen candidates for genuine enterprise buyer access, willingness to run discovery calls before incorporation, and comfort with transparent Iran/sanctions compliance."),
            ("Phase 4 -- Trial Sprint", "Run a 4-8 week unpaid discovery sprint targeting 10-20 buyer interviews and 1-3 LOIs/pilots BEFORE splitting equity or incorporating."),
            ("Phase 5 -- Legal Agreement & Visa Filing", "Draft vesting, IP licensing/assignment, and beneficial-ownership documents with EU startup counsel; file Business Finland, NL facilitator, or FR incubator applications jointly."),
        ],
        "Never enter informal equity splits without written vesting/cliff terms, and never use a co-founder as a hidden nominee owner.",
        "antler.co | joinef.com | stationf.co | yesdelft.com | aalto.fi | startuplist.ee | ycombinator.com/cofounder-matching",
    ),
    (
        "topic_06_scholarships_and_fellowships",
        "Topic Roadmap 06: Fully Funded Scholarships & Joint Master's",
        "TIER 1/2 -- Keeps USD 30,000 Intact (Check Active Windows)",
        "Low-cash entry via CYBERSURE EMJM (EUR 16,800/yr), Stipendium Hungaricum (EUR 0 fee, no upper age limit, Iran sending partner: bud.consulate@mfa.gov.ir), CYBERUS EMJM (tuition waivers), Japan MEXT (JPY 143k-145k/mo), Germany DAAD (EUR 992/1,400/mo), and Italy regional DSU.",
        "Use Toolkit 02 (Academic CV, Universal Motivation Letter, Study Plan, editable Recommendation Drafts, Defensive ATAS/Research-Security Statement) + outbound_dossier_en.pdf.",
        [
            ("Phase 1 -- Eligibility & Sending-Partner Check", "Verify nationality/age rules, sending-partner nominations (e.g., bud.consulate@mfa.gov.ir for Hungary), and required English certificates directly on official portals."),
            ("Phase 2 -- Document Legalization & Referees", "Collect diplomas, transcripts, GPA conversions, official language scores, and 2-3 signed academic/technical referee letters on letterhead."),
            ("Phase 3 -- Tailored Narrative", "Customize Motivation Letter and Study Plan to exact courses/labs inside each consortium; emphasize civil dependability, formal assurance, and open reproducible benchmarks."),
            ("Phase 4 -- Dual-Use / Safety Compliance", "Where required (e.g., DAAD a436 dual-use form or ATAS), provide clear, consistent, strictly defensive descriptions."),
            ("Phase 5 -- Submission & Backup Tracking", "Submit well ahead of each portal's official cutoff; prepare for technical interviews; maintain >=3 independent scholarship/visa tracks concurrently."),
        ],
        "Check age caps (e.g., Eiffel Master's/PhD restrict birth years). Remember EMJM caps applications at 3 consortia per cycle, and CYBERUS offers tuition waivers rather than full living stipends.",
        "cybersure-master.eu | master-cyberus.eu | stipendiumhungaricum.hu | funding-guide.de | studyinjapan.go.jp",
    ),
    (
        "topic_07_freelance_and_dnv",
        "Topic Roadmap 07: Freelance Permits & Digital Nomad Visas (DNVs)",
        "TIER 2/3 -- Viable After Clean Contracts / Bridge Hub",
        "Independent consulting without startup-capital minimums: Germany Freiberufler (§21(5) AufenthG), Netherlands ZZP (Art. 3.30 Vb, 90+ pts; NOT US-only DAFT), Spain Autonomo/DNV (EUR 3,000.67/mo), Portugal Residency D8 (EUR 3,680/mo), Italy DNV (Art. 27-quater, ~EUR 24.8k-28k/yr).",
        "Use Toolkit 03 (Client LOI Template, ProtoProof Fixed-Scope Audit Outreach Email) + Paper C v2 benchmarks (134.6M fuzz runs, 8/33 naive faults caught).",
        [
            ("Phase 1 -- Compliant Billing Jurisdiction", "Establish legal, non-sanctioned contracting/invoicing eligibility first (directly or after relocating to a bridge hub such as Armenia/UAE). Never borrow/rent Stripe or Wise accounts."),
            ("Phase 2 -- Anchor Clients & LOIs", "Deliver ProtoProof defensive fuzzing or CalibEdge calibration audits to lawful SMEs/open-source projects; collect signed client LOIs (Toolkit 03) or recurring contracts."),
            ("Phase 3 -- Revenue Forecast & Insurance", "Compile 6-12 month bank statements, tax/invoice history, health insurance, and realistic business/revenue forecast covering local living costs."),
            ("Phase 4 -- Select Correct Permit Variant", "In Portugal pick Residency D8 (PR-eligible), NOT Temporary-Stay D8. In Germany distinguish Freiberufler (§21(5), no EUR 30k rule) from commercial trade (§21(1))."),
            ("Phase 5 -- Tax & Renewal Compliance", "Register locally with tax office, assess options such as Spain Beckham Law (if remote employee), and maintain spotless bookkeeping for PR renewal."),
        ],
        "Never attempt to hide Iranian residence from payment processors or banks; AML violations permanently destroy UK/EU source-of-funds eligibility.",
        "make-it-in-germany.com | ind.nl | exteriores.gob.es | vistoportugal.mne.gov.pt | esteri.it",
    ),
    (
        "topic_08_elite_no_sponsor_talent",
        "Topic Roadmap 08: Elite No-Sponsor PR / IP Visas (UK GTV, AU 858, KR D-8-4)",
        "MEDIUM-TERM CROWN JEWEL -- Build Evidence Over 6-18 Mo",
        "Maximal autonomy with zero job offer/sponsor: UK Global Talent (Tech Nation / Royal Society; ILR 3 or 5 yrs), Australia National Innovation Visa Subclass 858 (direct PR, A$6,235, no age/points/sponsor, Form 1000), and South Korea D-8-4 / D-10-2 (zero capital, 60/300 IP points).",
        "Anchor evidence in peer-reviewed acceptances (Track 1, Paper B v2, Paper C v2, Triad 2), open-source adoption, Sentinel-50-CPS citations, technical book/patents, and 3 independent international referees.",
        [
            ("Phase 1 -- Convert Preprints to Accepted Papers", "Submit Track 1, Paper B v2, Paper C v2, and Triad 2 to recognized IEEE/ACM/USENIX/Elsevier venues to transform internal suites into independently peer-reviewed evidence."),
            ("Phase 2 -- Build Independent International Referees", "Ship defensive fuzzing/verification PRs to CNCF (Cilium, Tetragon, Falco), Linux Foundation, Suricata, Zeek, or Wasm3; present at conferences to earn credible non-Iranian nominators/referees."),
            ("Phase 3 -- Choose Jurisdiction Evidence Map", "For UK GTV gather 3 strong letters + 10 evidentiary items; for AU 858 secure a Form 1000 nominator with national Australian reputation; for Korea D-8-4 accumulate patents/utility models/OASIS courses."),
            ("Phase 4 -- Authentic Self-Authored Filing", "CRITICAL: For UK Tech Nation, write 100% of every narrative personally (strict ban on AI-generated application text). Verify every link and artifact independently."),
            ("Phase 5 -- Endorsement & Direct Settlement", "Submit Stage 1 endorsement / EOI, complete biometrics and security/ATAS checks if required, and transition cleanly to unrestricted residency/PR."),
        ],
        "Never use AI prose in a UK Tech Nation endorsement application. Do not apply to AU 858 without a credible Form 1000 nominator and verifiable international recognition.",
        "gov.uk/global-talent | immi.homeaffairs.gov.au | oasis.kotra.or.kr | hikorea.go.kr",
    ),
    (
        "topic_09_bridge_hubs_and_embassies",
        "Topic Roadmap 09: Two-Step Regional Bridge Hubs (AM / TR / UAE)",
        "SAFETY VALVE -- Fast Exit, Compliant Banking & Embassies",
        "If Tehran national-visa queues or Iranian banking bottlenecks stall direct EU entry, relocate temporarily to a lawful regional hub to hold clean tax residency, compliant bank rails, travel freedom, and accredited EU/UK embassy access.",
        "Retain clean proof of savings (USD 30,000), M.Sc./B.Sc. legalized diplomas, and income/entity documentation. Keep Armenia (AMD 1M-2M) vs. Türkiye (LLC / Decision 11994 USD 150k/200k) vs. UAE cost comparisons honest.",
        [
            ("Phase 1 -- Pre-Move Banking & Quota Check", "Confirm bank account KYC policies for Iranian passports in writing BEFORE relocating (rules differ sharply per bank). Check Armenia's post-reform residency quotas."),
            ("Phase 2 -- Legal Residency & Entity Setup", "Register lawful Armenian LLC/IE (AMD 2M/1M basis), Turkish LLC + work route, or UAE free-zone company; obtain official residency card and tax ID."),
            ("Phase 3 -- Clean Compliance & Invoice Rails", "Operate exclusively through transparent corporate banking with compliant non-sanctioned clients; keep every FX/transfer certificate (e.g., DAB in Türkiye)."),
            ("Phase 4 -- Onward EU / UK Embassy Filing", "Once eligible as a local resident (check minimum residency duration, typically 6+ months per embassy), schedule faster in-person EU/UK visa interviews and attend European conferences."),
            ("Phase 5 -- Exit / Upgrade", "Transition seamlessly to Germany Blue Card / Chancenkarte, Sweden 9-mo, NL Blue Card, Finland Startup, or UK Global Talent."),
        ],
        "Türkiye Decision 11994 ($150k/$200k) grants NO work right and NO citizenship (and exceeds USD 30,000). Never assume a tourist stay allows filing long-term EU national visas at third-country embassies.",
        "migration.e-gov.am | goc.gov.tr | u.ae | teheran.diplo.de",
    ),
    (
        "topic_10_rse_oss_book_ip_and_ict",
        "Topic Roadmap 10: RSE Roles, OSS Referees, Book, IP, Standards & EU ICT",
        "STRATEGIC MULTIPLIER -- Zero-Cash Authority & Mobility",
        "Five overlooked levers outside classic PhDs/jobs: (1) Salaried Research Software Engineer (RSE) roles; (2) CNCF/Linux Foundation/Suricata/Zeek/Wasm3 PRs & LFX/GSoC; (3) Springer/Apress/Manning book; (4) IETF/ETSI/OASIS/RISC-V standards; (5) EU ICT Directive (2014/66/EU).",
        "Leverage 576 pp. of M.Sc. monographs, Paper C v2 harnesses, Track 1 eBPF/Wasm3 toolchain, Paper B v2 calibration framework, and Sentinel-50-CPS CC-BY-4.0 benchmark.",
        [
            ("Phase 1 -- Remote Open-Source Visibility", "Submit small, clean, defensive fuzzing/parser/doc PRs to Cilium, Tetragon, Falco, Suricata, Zeek, or Wasm3 to build verifiable public engineering reputation and international referees."),
            ("Phase 2 -- RSE / Lab Engineering Outreach", "Apply to non-PhD salaried RSE roles at European research centers using Toolkit 02 + outbound_dossier_{en,de}.pdf (often faster hiring than PhD cycles)."),
            ("Phase 3 -- Technical Book Proposal", "Draft a concise practitioner book proposal (Springer / Apress / Manning / No Starch / Packt) unifying memory-safe parsing, eBPF/Wasm3 live patching, and calibrated edge AI."),
            ("Phase 4 -- Standards & IP Licensing", "Join zero-cost remote working groups (IETF, ETSI, OASIS, CNCF) and explore clean licensing/advisory retainers for Sentinel-50-CPS or sanitized fuzzing harnesses."),
            ("Phase 5 -- Multinational ICT Track", "If employed at a multinational hub in TR/UAE/AM/MY/QA for 6-12 months, request an internal transfer to EU offices under Directive 2014/66/EU."),
        ],
        "Verify platform sanctions/payout rules before applying to LFX/GSoC or bug-bounty sites (Immunefi, HackerOne, Code4rena, Sherlock largely block Iranian residents).",
        "cncf.io | linuxfoundation.org | ietf.org | etsi.org | link.springer.com | eur-lex.europa.eu",
    ),
]

# Each entry: (slug, country_title, priority_verdict, best_routes, cost_and_thresholds, steps, iran_notes, portals)
COUNTRIES = [
    ("country_01_germany", "Country Roadmap 01: Germany (OVERALL #1 TARGET)", "RANK #1 -- Best Fit for Age 35+ / DE B2 / USD 30,000",
     "Chancenkarte (§20a/§20b) -> EU Blue Card (§18g, 21-mo PR at B1+ German!); Direct Blue Card; PhD (§18d / TV-L E13); Freiberufler (§21(5)); DAAD; §21 self-emp.",
     "Chancenkarte blocked account: EUR 1,091/mo x 12 = EUR 13,092 (~USD 13,978), leaving ~USD 15,700 reserve! EU Blue Card: EUR 53,100 standard / EUR 48,108.60 shortage, IT & recent-grad. Min wage EUR 14.60/hr; Minijob EUR 633/mo. Fee ~EUR 75.",
     ["Verify B.Sc. & Mehr Astan on anabin.kmk.org; file ZAB Zeugnisbewertung (EUR 208) immediately if needed.",
      "Ensure official German B2 (Goethe/telc/OSD/TestDaF) and optionally English C1 certificates are valid.",
      "Score §20b points (DE B2 +3, shortage +1, EN C1 +1, age <=35 +2 / 36-40 +1 / 41+ 0, exp +2/+3) OR use §18(3) direct degree route (0 points!).",
      "Check teheran.diplo.de / Visametric waitlists & BAföG blocked-account updates; confirm Iran onboarding with blocked-account provider pre-wire.",
      "Run parallel DE B2 outreach to Mittelstand OT/embedded/observability teams + MPI-SP, CISPA, Fraunhofer AISEC/SIT/FKIE, DFKI.",
      "Arrive, attend interviews/2-wk trials, convert to EU Blue Card -> Permanent Residency in 21 months (with B1+ German)."],
     "Huge unfair advantage from B2 German. Watch Tehran embassy queue lengths (Armenia bridge hub as fallback). DAAD requires host dual-use form a436.",
     "make-it-in-germany.com | anabin.kmk.org | zab.kmk.org | teheran.diplo.de | funding-guide.de"),

    ("country_02_austria", "Country Roadmap 02: Austria (TOP DIRECT-OFFER DACH #2)", "RANK #2 (Direct Offer) -- Avoid Startup EUR 30k & Tight 6-Mo Seeker",
     "Direct Red-White-Red Card Shortage Occupation (55/90 pts -- EASY with DE B2 + EN ~C1!); Funded PhD/RSE (TU Wien, SBA Research, TU Graz); Cat. D 6-mo Job-Seeker (70/100); RWR Start-up (EUR 30k -- currently short!).",
     "RWR Shortage: 30 degree + 15 DE B1 + 10 EN B1 = 55/90 BEFORE age/experience! Cat. D Job-Seeker: EUR 195 fee, language capped at 10 pts total (verify math carefully). RWR Start-up: EUR 30,000 capital (>=50% equity) + EUR 218 fee.",
     ["Target German/English job offers first to qualify for RWR Shortage Occupation (55/90) instead of 70/100 Job-Seeker.",
      "Apply directly to TU Wien Security & Privacy (secpriv.wien), SBA Research (Vienna), and TU Graz (CYBERSURE partner).",
      "Prepare legal diploma translation, B2 German & English certificates, and employer declaration (Arbeitgebererklärung).",
      "Only pursue RWR Start-up if clean capital rises comfortably above EUR 30,000 + living buffer."],
     "Verify Austrian embassy queue/appointment rules in Tehran; B2 German unlocks nearly every domestic Vienna/Graz engineering team.",
     "migration.gv.at | secpriv.wien | sba-research.org | tugraz.at"),

    ("country_03_netherlands", "Country Roadmap 03: Netherlands (Blue Card Recent-Grad > HSM 30+)", "RANK #3 (Via Offer) -- Avoid HSM 30+ Cliff & Tight Solo Startup",
     "EU Blue Card Recent-Grad (EUR 4,935/mo -- saves EUR 1,233/mo vs. HSM 30+!); Paid PhD / RSE; Startup Visa (RVO facilitator, EUR 21,201/yr); ZZP (Art. 3.30 Vb, 90+ pts; NOT US-only DAFT).",
     "HSM 30+: EUR 6,168/mo (excl. 8% holiday pay). Blue Card recent-grad (<=3 yrs post-M.Sc.): EUR 4,935/mo. Orientation-year: EUR 3,241/mo. Startup living funds: EUR 21,201.24/yr (Dutch bank account req.). IND fee EUR 438.",
     ["Target EU Blue Card recent-grad job offers in Delft/Eindhoven/Amsterdam (saves EUR 1,233/mo and requires no IND sponsor list).",
      "For Startup Visa, scrub all placeholders in nl_facilitator_pitch_onepager.md and contact RVO-listed facilitators (28 listed Dec 2026) — verify Dutch bank-account mechanics first.",
      "For PhDs/labs, frame strictly around defensive, civil reliability (anticipate National Knowledge Security Guideline screening)."],
     "Draft Wet screening kennisveiligheid & July 2026 revised guideline flag Iran for sensitive cyber/AI/quantum; keep disclosures 100% factual and defensive. DAFT is US-only.",
     "ind.nl | rvo.nl | loketkennisveiligheid.nl"),

    ("country_04_sweden", "Country Roadmap 04: Sweden (TOP NON-GERMAN JOB-SEEKER BACKUP)", "RANK #3 OVERALL -- SEK 117k Fits Easily Inside USD 30,000",
     "9-Month Advanced-Degree Job-Seeker / Business Exploration Permit; Funded PhD/RSE (KTH, Chalmers, Linköping); CYBERSURE EMJM; Work Permit.",
     "Job-Seeker funds: SEK 13,000/mo x 9 = SEK 117,000 (~EUR 10,416 / USD 11,121 at EUR/SEK 11.23) + return ticket + SEK 2,200 fee (~150 days processing). Leaves ~USD 18,880 buffer!",
     ["Complete M.Sc. degree validation (required before filing the Advanced-Degree permit).",
      "Arrange comprehensive health insurance covering 9 months and accessible bank proof of SEK 117,000+.",
      "Submit online at migrationsverket.se; authorize degree verification cleanly.",
      "No paid employment during the 9-month search — use it strictly for interviews, PhD meetings, and startup exploration.",
      "Convert to Swedish work permit or PhD contract in-country upon offer."],
     "Verify embassy biometrics logistics (Tehran) and factor ~150-day processing time into graduation planning.",
     "migrationsverket.se | kth.se | cybersure-master.eu"),

    ("country_05_finland", "Country Roadmap 05: Finland (Fastest EU Startup Permit With Co-Founder)", "HIGH POTENTIAL -- Requires >=2 Founders for Startup Permit",
     "Startup Permit (Business Finland + ~2-wk Migri); Funded PhD/RSE (Aalto, Helsinki); CYBERSURE EMJM; Specialist Work Permit.",
     "Business Finland Eligibility Statement: FREE. Migri online fee: EUR 650. Living funds: EUR 1,030-1,210/mo personal + startup runway. Initial term: 2 yrs (~2 wks typical Migri decision, max 2 mo).",
     ["Solo founders do NOT qualify: secure at least 1 complementary co-founder (combined >=60% equity) via Topic 05 first.",
      "Prepare clean ProtoProof or BoundAI pitch, runway plan, and equity table for Business Finland.",
      "After receiving Eligibility Statement, file Migri online immediately and complete biometrics."],
     "Excellent English-speaking engineering culture; verify Tehran/Ankara biometrics scheduling for Iranian passports.",
     "businessfinland.com | migri.fi | aalto.fi"),

    ("country_06_france", "Country Roadmap 06: France (TOP PhD / INCUBATOR ROUTE)", "TIER 1 (PhD) / TIER 2 (Startup) -- Skip Eiffel If Aged Out",
     "Talent - Chercheur (Art. L421-14 CESEDA, Cerfa 16079*03, CIFRE); Talent - Porteur de Projet (Innovative Project via incubator); Talent Employee (EUR 39,582 / EUR 59,373); CYBERUS EMJM.",
     "Talent - Chercheur: exempt from employee salary thresholds, up to 4 yrs, EUR 350 tax stamp, spouse full work rights. Innovative Project: no EUR 30k threshold (Business Creator needs EUR 30k + DRIEETS).",
     ["Target Inria, CNRS, CEA, Eurecom, UBS, and CIFRE industry-funded PhD groups directly with Toolkit 02.",
      "For startup track, apply to recognized French deep-tech/cyber incubators (Station F ecosystem, Paris/Toulouse/Lyon) — avoids the EUR 30k Business Creator rule.",
      "File via france-visas.gouv.fr using signed convention d'accueil or incubator endorsement."],
     "Verify Eiffel age ceilings (Master's born after Mar 31, 1997; PhD born after Mar 31, 1991) before applying. Strong multi-year family/stability permit.",
     "france-visas.gouv.fr | inria.fr | master-cyberus.eu"),

    ("country_07_estonia", "Country Roadmap 07: Estonia (Fast Digital Cyber Ecosystem)", "TIER 2 -- Best With MVP + Paying Users or Direct Job",
     "Startup Visa (10-working-day committee); Tech Jobs (Work in Estonia); Digital Nomad Visa (~EUR 4,500/mo); Tartu / TalTech programs (CYBERSURE / CYBERUS).",
     "Startup Committee review: FREE. D-visa EUR 120 / TRP abroad EUR 380. Living funds: EUR 880/mo (2026; spouse EUR 704; proj. EUR 924 in 2027). No EUR 65k capital minimum.",
     ["Note committee now expects MVP + paying customers/traction + balanced team (use ProtoProof pilot traction first).",
      "Prepare clean pitch, team roles, and product evidence for Startup Estonia portal.",
      "Schedule D-visa/TRP biometrics at an accredited mission (Ankara, Abu Dhabi, or Tbilisi)."],
     "No Estonian embassy in Tehran — plan travel cleanly to Ankara, Abu Dhabi, or Tbilisi.",
     "startupestonia.ee | workinestonia.com | politsei.ee | cybersure-master.eu"),

    ("country_08_united_kingdom", "Country Roadmap 08: United Kingdom (Global Talent Crown Jewel)", "MEDIUM-TERM TIER 1 (GTV) -- Strict AML & ATAS Rules",
     "Global Talent Visa (Tech Nation / Royal Society -- NO sponsor, NO salary floor); Innovator Founder (strict AML); Skilled Worker Self-Sponsorship; Funded PhD (ATAS req.).",
     "GTV: GBP 561 endorsement + GBP 205 visa + GBP 1,035/yr IHS (3-yr solo GBP 3,871; ILR 3/5 yrs). Innovator: GBP 1,000 + GBP 1,357 + GBP 3,105 IHS + 2x GBP 500 check-ins. Self-sponsor: GBP 41,700 / SOC 2134 GBP 49,400 + B2 English.",
     ["Build 3 strong independent international referees + peer-reviewed papers/open-source adoption for GTV.",
      "CRITICAL: Author 100% of Tech Nation endorsement narratives personally (strict prohibition on AI-written applications).",
      "For Innovator Founder, prepare spotless AML/sanctions-clean source-of-funds evidence (INNF 6.3(b)).",
      "For sensitive cyber/engineering PhDs, factor extra lead time for mandatory ATAS clearance."],
     "High scrutiny on Iranian source of funds and ATAS clearance; lead strictly with defensive, civil-reliability research.",
     "gov.uk/global-talent | gov.uk/innovator-founder-visa | gov.uk/guidance/academic-technology-approval-scheme"),

    ("country_09_hungary", "Country Roadmap 09: Hungary (FAST ZERO-CASH SCHOLARSHIP GATE)", "TIER 2 URGENT -- No Upper Age Limit on Stipendium Hungaricum",
     "Stipendium Hungaricum 2027/28 (full tuition + stipend + dorm + insurance, EUR 0 fee, min 18+, no upper age cap!); White Card DNV; Guest Investor (EUR 250k RBI).",
     "SH application fee: EUR 0. Full tuition waiver + monthly stipend + housing support + medical insurance — keeps your entire USD 30,000 untouched!",
     ["Confirm Iran sending partner nomination rules immediately: Embassy of Iran in Hungary (bud.consulate@mfa.gov.ir).",
      "Log in to apply.stipendiumhungaricum.hu and verify exact active portal deadline (treat Jan 15 hard; verify any reported extension directly).",
      "Submit Toolkit 02 Motivation Letter, Academic CV, transcripts, language proof, and defensive study plan.",
      "Use Hungary entry to build EU academic network, publish peer-reviewed papers, and pivot to DE/AT/NL if desired."],
     "Official sending partner active (bud.consulate@mfa.gov.ir). Confirm degree-level eligibility carefully if finishing an M.Sc. (check doctoral vs. second-Master's rules).",
     "stipendiumhungaricum.hu | apply.stipendiumhungaricum.hu"),

    ("country_10_spain", "Country Roadmap 10: Spain (TOP REMOTE-INCOME DNV IN EUROPE)", "TIER 2 (Post-Revenue) -- 3-Yr In-Country Permit + Beckham Law",
     "Digital Nomad Visa (Law 14/2013 / 28/2022); Autónomo (cuenta propia); EU ICT Transfer; Tech Jobs (Madrid / Barcelona).",
     "DNV income: EUR 2,849/mo (2026) -> EUR 3,000.67/mo (EUR 36,008/yr, RD 1013/2026). 1-yr consular / 3-yr in-country (20 workdays). Optional Beckham Law flat 24% tax for remote employees.",
     ["Build verifiable, sanctions-clean remote employment or contracting income exceeding EUR 3,000.67/mo.",
      "Gather degree/experience proof, clean criminal-record certificate + Apostille/legalization, and health insurance.",
      "Apply in-country for the 3-year UGE-CE permit if entering lawfully, or via consulate for 1 year."],
     "Requires clean international bank rails; verify Tehran consular appointment timelines before legalizing documents.",
     "exteriores.gob.es | inclusion.gob.es"),

    ("country_11_italy", "Country Roadmap 11: Italy (Regional Scholarships & Low-Floor DNV)", "TIER 2 -- Affordable Public EU Entry + DNV Option",
     "Regional Scholarships (DSU / EDISU / LazioDiSCo / ER.GO); Digital Nomad Visa (Art. 27-quater); Funded PhDs (Politecnico di Milano/Torino, Sapienza, Trento); Lavoro Autonomo.",
     "DNV: ~EUR 24,789-28,000/yr (no annual quota, 6+ mo remote experience, 1-yr renewable -> 5-yr PR). DSU: income-based tuition waiver + stipend + meals/dorm.",
     ["For DSU scholarships, prepare legalized family-income documentation and translations well ahead of university portals.",
      "For DNV, compile 6+ months of compliant remote contracts, degree, insurance, and lodging.",
      "Apply directly to English-taught systems/security PhD calls across Italian public universities."],
     "Popular Iranian student pathway; allow generous lead time for document legalization and consular interview slots.",
     "esteri.it | universitaly.it"),

    ("country_12_portugal", "Country Roadmap 12: Portugal (D8 DNV ONLY -- Avoid Closed Job-Seeker)", "CAUTION -- Job-Seeker Closed; D8 Needs High Remote Income",
     "D8 Digital Nomad Visa (Residency variant ONLY -> 5-yr PR); Startup Visa (check Dec 28 Q&A); D2 Entrepreneur; Tech Jobs.",
     "D8: EUR 3,680/mo (2026; prop. EUR 3,880 in 2027) + ~EUR 11,040 savings. Old Job-Seeker terminated Oct 23, 2025 (Lei n.º 61/2025); Art. 57-A still unavailable awaiting Portaria.",
     ["DO NOT apply or wait on Portugal's Job-Seeker Visa until consulates formally launch Art. 57-A.",
      "For D8, ALWAYS select Residency D8 (NOT Temporary-Stay D8, which accrues zero PR time).",
      "Prepare clean remote income proof, NIF, bank account, and long-term rental contract."],
     "See global_startup_committee_qa_and_requirements.md Section 4 for full Portugal Startup Visa Q&A.",
     "vistoportugal.mne.gov.pt | aima.gov.pt"),

    ("country_13_australia", "Country Roadmap 13: Australia (Direct PR via Subclass 858)", "MEDIUM-TERM PR TARGET -- No Age Limit / No Sponsor",
     "National Innovation Visa (Subclass 858 -- direct PR, critical tech/AI/cyber!); Skilled Points PR (Subclasses 189 / 190 / 491).",
     "Subclass 858: A$6,235 base charge (no points, no age cap, no job offer/sponsor). 2026-27 cap: 3,500 places; invitation-only EOI + Form 1000 nominator. Median 78d-4 mo.",
     ["Convert Paper C v2, Track 1, and Paper B v2 into peer-reviewed publications and external citations.",
      "Identify an eligible Australian citizen/PR/organization in cyber/AI willing to sign Form 1000.",
      "Submit Expression of Interest (EOI); upon invitation file full Subclass 858 PR dossier.",
      "In parallel, check ACS skills assessment + English score if considering Subclasses 189 / 190 / 491."],
     "No age cap makes Subclass 858 extraordinarily attractive at 35+; requires verifiable international standing first.",
     "immi.homeaffairs.gov.au"),

    ("country_14_japan", "Country Roadmap 14: Japan (MEXT Scholarship & Direct IT Hiring)", "TIER 2 -- Historically Accessible for Iranian Engineers",
     "MEXT Research Student Scholarship (Embassy / special selection English programs); Direct IT Hiring (Engineer/Specialist in Humanities/International Services).",
     "MEXT: full tuition + round-trip flights + JPY 143,000-145,000/mo! Embassy round opens ~Apr / closes ~May annually.",
     ["Confirm Tehran Embassy MEXT Research Student window and gather transcripts, research plan (Toolkit 02), and professor contacts.",
      "Note: general university-recommendation track discontinued; target Embassy route or special-selection English programs.",
      "For direct IT hiring, target Tokyo English-first C++/systems/security companies (JLPT N3/N2 multiplies offers)."],
     "Strong bilateral academic history for Iranian computer engineers; excellent fallback keeping USD 30,000 intact.",
     "studyinjapan.go.jp | ir.emb-japan.go.jp"),

    ("country_15_south_korea", "Country Roadmap 15: South Korea (Zero-Capital IP Startup Visa)", "TIER 2/3 -- Patent/IP Points Replace Cash Minimums",
     "D-8-4 Technology Startup Visa (60/300 IP/OASIS pts, zero capital minimum!); D-10-2 Startup Preparation Visa; E-7 Skilled Worker; K-Startup Grand Challenge; GKS Scholarship.",
     "D-8-4: NO minimum capital requirement (contrast with D-8-1 investor route). Earn >=60/300 pts via patents, utility models, designs, OECD IP, awards, or OASIS courses.",
     ["Prepare patentable specs from Sentinel / ProtoProof / BoundAI or enter K-Startup Grand Challenge (check Iran eligibility).",
      "Enter legally on D-10-2 or graduate study (OASIS courses require physical legal stay in Korea).",
      "Accumulate >=60/300 points, incorporate local entity, and convert to D-8-4."],
     "Unique zero-capital IP-driven route; verify banking KYC and sanctions compliance for Iranian nationals prior to moving.",
     "oasis.kotra.or.kr | hikorea.go.kr | k-startupgc.org"),

    ("country_16_armenia", "Country Roadmap 16: Armenia (Fast Low-Cost Regional Bridge Hub)", "SAFETY VALVE #1 -- Keeps Majority of USD 30,000 Intact",
     "Amended Law 'On Foreigners' (eff. Nov 1, 2026): Temporary/Permanent Residency via LLC or Individual Entrepreneur (IE); digital company setup; EU/UAE transit.",
     "Company capital: AMD 2,000,000 OR IE bank/60-day turnover: AMD 1,000,000. TRC fee: AMD 150,000 (+5,950 card); PR: AMD 250,000 (+5,950 card). Unified digital portal + quotas.",
     ["Verify Armenian bank KYC acceptance for Iranian passports BEFORE moving.",
      "Check annual quota availability under the post-Nov 1, 2026 unified electronic portal.",
      "Register LLC or IE cleanly, fund capital requirement, obtain TRC/PR card, and open compliant banking.",
      "Use Yerevan base for compliant remote contracting, conference travel, and onward EU/UK embassy filings."],
     "10-year special residency status was abolished Nov 1, 2026. Keep full tax/accounting records cleanly from day one.",
     "migration.e-gov.am | e-register.am"),

    ("country_17_turkiye", "Country Roadmap 17: Türkiye (Embassy, Transit & Tech Bridge Hub)", "SAFETY VALVE #2 -- Major Accredited EU/UK Embassies",
     "LLC + work/entrepreneur route; Presidential Decision No. 11994 investor residence (non-working); Istanbul/Ankara tech hiring; accredited EU embassies (Estonia/NL/DE/FR/UK).",
     "Decision 11994 (Nov 18, 2026, Gazette 33434): USD 150k (3 yr, hold 18 mo) or USD 200k (5 yr, hold 30 mo) in deposit/debt/REIF-VCIF/BES (exceeds USD 30,000; NO work/citizenship). LLC route far leaner.",
     ["Do NOT use Decision 11994 on a USD 30,000 budget (non-working and capital-intensive).",
      "If using Türkiye as a bridge, evaluate legitimate LLC + work permit or short-term lawful stays strictly matching embassy residency rules.",
      "Retain full DAB FX-conversion and lawful transfer documentation for every deposit."],
     "Hosting city for Estonia (Ankara) and major Western embassies; verify whether 6+ months Turkish residency is required before filing EU national visas there.",
     "goc.gov.tr"),

    ("country_18_uae_and_closed_advisory", "Country Roadmap 18: UAE Hub + US & Canada Closed/Paused Advisory", "UAE = Regional Hub | US & Canada SUV = DEPRIORITIZE",
     "UAE: Free-zone tech startup, 60/90/120-day Job-Seeker Visa, Golden Visa (eligible specialists/founders), embassy hub. US: PP 10998 SUSPENDED. Canada: SUV PAUSED (PhD / GTS employer only).",
     "UAE costs vary widely by free zone & AML onboarding. US: PP 10998 (Jan 1, 2026) suspends F-1/J-1/H-1B/O-1/EB-2 NIW for Iranian nationals outside US + USCIS holds (PM-602-0194). Canada SUV paused June 30, 2026 (OINP O. Reg. 47/26 revoked; LMIF replaced CRS bonus).",
     ["UAE: Confirm free-zone license cost, Iranian-passport bank KYC rules, and visa issuance timelines in writing before paying deposits.",
      "US: Do NOT invest time or fees in direct US applications from Iran unless you hold an exempt non-Iranian dual passport or statutory exception.",
      "Canada: Do NOT apply to federal SUV or OINP Entrepreneur; consider Canada ONLY via funded university PhD (study permit) or direct employer sponsorship."],
     "Clear separation saves months of wasted effort and non-refundable fees. Check official portals regularly in case proclamations or pilot programs change.",
     "u.ae | travel.state.gov | canada.ca"),
]


def tex_esc(s: str) -> str:
    """Safely convert plain UTF-8 text to pure ASCII LaTeX with smart break hints."""
    # Replacements before brace/backslash escaping
    repl_chars = {
        "\\": "BSLASHTOKEN",
        "{": "LBRACETOKEN",
        "}": "RBRACETOKEN",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_\allowbreak ",
        "~": r"$\sim$",
        "^": r"\^{}",
        "§": r"\S",
        "→": r"$\rightarrow$",
        "->": r"$\rightarrow$",
        ">=": r"$\ge$",
        "<=": r"$\le$",
        "×": r"$\times$",
        "ü": r'\"u',
        "ä": r'\"a',
        "ö": r'\"o',
        "Ü": r'\"U',
        "Ä": r'\"A',
        "Ö": r'\"O',
        "ß": r"\ss{}",
        "é": r"\'e",
        "ó": r"\'o",
        "á": r"\'a",
        "í": r"\'i",
        "ú": r"\'u",
        "º": r"\textsuperscript{o}",
        "—": "---",
        "–": "--",
        "--": "--",
        "“": "``",
        "”": "''",
        "‘": "`",
        "’": "'",
    }
    out = s
    for k, v in repl_chars.items():
        out = out.replace(k, v)
    out = out.replace("BSLASHTOKEN", r"\textbackslash{}")
    out = out.replace("LBRACETOKEN", r"\{")
    out = out.replace("RBRACETOKEN", r"\}")
    # Allow clean breaks inside long URLs/emails/filenames/slashes
    out = out.replace("/", r"/\allowbreak ")
    out = out.replace("@", r"@\allowbreak ")
    out = out.replace("!", r"!")
    return out


def build_tex(title: str, subtitle: str, status: str, sections: list, footer_tag: str) -> str:
    body_parts = []
    for sec_title, kind, data in sections:
        body_parts.append(r"\section{" + tex_esc(sec_title) + "}")
        if kind == "para":
            body_parts.append(tex_esc(data))
        elif kind == "bullets":
            body_parts.append(r"\begin{itemize}")
            for item in data:
                body_parts.append(r"  \item " + tex_esc(item))
            body_parts.append(r"\end{itemize}")
        elif kind == "steps":
            body_parts.append(r"\begin{enumerate}")
            for head, desc in data:
                body_parts.append(r"  \item \textbf{" + tex_esc(head) + r":} " + tex_esc(desc))
            body_parts.append(r"\end{enumerate}")
        elif kind == "table":
            col_spec, headers, rows = data
            body_parts.append(r"\noindent\begin{tabular}{" + col_spec + "}")
            body_parts.append(r"\toprule")
            body_parts.append(" & ".join(r"\textbf{" + tex_esc(h) + "}" for h in headers) + r" \\")
            body_parts.append(r"\midrule")
            for row in rows:
                body_parts.append(" & ".join(tex_esc(c) for c in row) + r" \\")
            body_parts.append(r"\bottomrule")
            body_parts.append(r"\end{tabular}")
    body = "\n".join(body_parts)
    return (
        r"\documentclass[10pt,a4paper]{article}" + "\n"
        r"\usepackage[T1]{fontenc}" + "\n"
        r"\usepackage[utf8]{inputenc}" + "\n"
        r"\usepackage{lmodern}" + "\n"
        r"\usepackage[a4paper,margin=1.6cm,top=1.7cm,bottom=1.7cm]{geometry}" + "\n"
        r"\usepackage{microtype}" + "\n"
        r"\usepackage{booktabs}" + "\n"
        r"\usepackage{array}" + "\n"
        r"\usepackage{enumitem}" + "\n"
        r"\usepackage{parskip}" + "\n"
        r"\usepackage{titlesec}" + "\n"
        r"\usepackage{fancyhdr}" + "\n"
        r"\usepackage[hidelinks]{hyperref}" + "\n"
        r"\titleformat{\section}{\large\bfseries}{\thesection.}{0.5em}{}[\titlerule]" + "\n"
        r"\titlespacing*{\section}{0pt}{8pt}{3pt}" + "\n"
        r"\setlist[itemize]{leftmargin=1.35em,itemsep=1.5pt,topsep=1.5pt,parsep=0pt}" + "\n"
        r"\setlist[enumerate]{leftmargin=1.45em,itemsep=2pt,topsep=2pt,parsep=0pt}" + "\n"
        r"\setlength{\parindent}{0pt}" + "\n"
        r"\setlength{\parskip}{3pt plus 1pt minus 0pt}" + "\n"
        r"\setlength{\tabcolsep}{4pt}" + "\n"
        r"\renewcommand{\arraystretch}{1.15}" + "\n"
        r"\emergencystretch=2em" + "\n"
        r"\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}" + "\n"
        r"\pagestyle{fancy}" + "\n"
        r"\fancyhf{}" + "\n"
        r"\fancyhead[L]{\footnotesize\textsc{" + tex_esc(footer_tag) + "}}" + "\n"
        r"\fancyhead[R]{\footnotesize\textsc{Kamran Saberifard}}" + "\n"
        r"\fancyfoot[L]{\footnotesize Blackbox Sentinel / Aryorithm --- Pure B\&W Individual Roadmap (Date-Free)}" + "\n"
        r"\fancyfoot[R]{\footnotesize Page \thepage}" + "\n"
        r"\renewcommand{\headrulewidth}{0.4pt}" + "\n"
        r"\renewcommand{\footrulewidth}{0.4pt}" + "\n"
        r"\begin{document}" + "\n"
        r"\begin{center}" + "\n"
        r"  {\Large\bfseries " + tex_esc(title) + r"}\\[3pt]" + "\n"
        r"  {\normalsize " + tex_esc(subtitle) + r"}\\[4pt]" + "\n"
        r"  \rule{\textwidth}{0.9pt}\\[2pt]" + "\n"
        r"  \footnotesize\textbf{Verdict / Priority:} " + tex_esc(status) + r"\\[2pt]" + "\n"
        r"  \rule{\textwidth}{0.4pt}" + "\n"
        r"\end{center}" + "\n"
        r"\noindent\fbox{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule\relax}{\footnotesize\textbf{Profile Anchor:} "
        + tex_esc(PROFILE_NOTE)
        + r". Strategic planning guide (not legal advice); verify live official portals prior to every filing.}}"
        + "\n"
        + body
        + "\n"
        + r"\end{document}" + "\n"
    )


def compile_pdf(stem: str, tex_text: str, dest_pdf: Path):
    tex_file = BUILD_DIR / f"{stem}.tex"
    tex_file.write_text(tex_text, encoding="utf-8")
    for _ in range(2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{stem}.tex"],
            cwd=BUILD_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if res.returncode != 0:
            raise RuntimeError(f"pdflatex failed on {stem}.tex — inspect {BUILD_DIR / (stem + '.log')}")
    built_pdf = BUILD_DIR / f"{stem}.pdf"
    dest_pdf.write_bytes(built_pdf.read_bytes())
    log_text = (BUILD_DIR / f"{stem}.log").read_text(encoding="utf-8", errors="ignore")
    issues = [ln for ln in log_text.splitlines() if re.search(r"Overfull \\hbox \(([1-9][0-9]|[0-9]\.)|Error|Undefined control|Missing character", ln)]
    severe = [ln for ln in log_text.splitlines() if re.search(r"Overfull \\hbox \([1-9][0-9]+\.|Error|Undefined control|Missing character", ln)]
    return len(issues), len(severe)


def write_md(dest_md: Path, title: str, status: str, sections: list):
    lines = [
        f"# {title}",
        "",
        f"**Verdict / Priority:** {status}  ",
        f"**Profile Anchor:** {PROFILE_NOTE}  ",
        "**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Iran  ",
        "**Notice:** Date-free reusable roadmap (not legal advice); confirm live official portals before every filing.",
        "",
    ]
    for sec_title, kind, data in sections:
        lines.append(f"## {sec_title}")
        lines.append("")
        if kind == "para":
            lines.append(data)
        elif kind == "bullets":
            for item in data:
                lines.append(f"* {item}")
        elif kind == "steps":
            for i, (head, desc) in enumerate(data, 1):
                lines.append(f"{i}. **{head}:** {desc}")
        elif kind == "table":
            _, headers, rows = data
            lines.append("| " + " | ".join(headers) + " |")
            lines.append("| " + " | ".join([":---"] * len(headers)) + " |")
            for row in rows:
                lines.append("| " + " | ".join(row) + " |")
        lines.append("")
    dest_md.write_text("\n".join(lines), encoding="utf-8")


results = []

# 1. Generate 10 Topic Roadmaps
for slug, title, status, snapshot, assets, phases, pitfalls, portals in TOPICS:
    sections = [
        ("Pathway Snapshot", "para", snapshot),
        ("Key Blackbox Sentinel / Aryorithm Assets to Deploy", "para", assets),
        ("Verified Ecosystem Proof Baseline", "para", ECOSYSTEM_HOOK),
        ("Step-by-Step Phase Roadmap (Date-Free)", "steps", phases),
        ("Critical Pitfalls & Compliance Safeguards", "para", pitfalls),
        ("Official Portals & Cross-References", "para", f"{portals} | Canonical startup-committee Q&As: startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.{{md,pdf}}"),
    ]
    write_md(TOPIC_DIR / f"{slug}.md", title, status, sections)
    tex = build_tex(title, "Blackbox Sentinel / Aryorithm Individual Topic Roadmap", status, sections, "Individual Topic Roadmap")
    iss, sev = compile_pdf(slug, tex, TOPIC_DIR / f"{slug}.pdf")
    results.append((f"by_topic/{slug}.pdf", iss, sev))

# 2. Generate 18 Country Roadmaps
for slug, title, status, routes, costs, steps, iran_notes, portals in COUNTRIES:
    step_pairs = [(f"Step {i}", s) for i, s in enumerate(steps, 1)]
    sections = [
        ("Primary Viable Routes", "para", routes),
        ("Verified Cost, Capital & Threshold Overview", "para", costs),
        ("Step-by-Step Execution Checklist (Date-Free)", "steps", step_pairs),
        ("Iran-Specific Compliance, Embassy & Strategy Notes", "para", iran_notes),
        ("Best Ecosystem Positioning", "para", "Lead externally with defensive, civil-reliability modules (ProtoProof #10, BoundAI #12, CalibEdge #13, Track 1 safe patching, Sentinel-50-CPS #9). Reference Toolkit 01/02/03 and outbound_dossier_{en,de}.pdf."),
        ("Official Portals to Confirm on Filing Day", "para", portals),
    ]
    write_md(COUNTRY_DIR / f"{slug}.md", title, status, sections)
    tex = build_tex(title, "Blackbox Sentinel / Aryorithm Individual Country Roadmap", status, sections, "Individual Country Roadmap")
    iss, sev = compile_pdf(slug, tex, COUNTRY_DIR / f"{slug}.pdf")
    results.append((f"by_country/{slug}.pdf", iss, sev))

# 3. Generate Master Index
topic_rows = [[slug, status.split("--")[0].strip(), title.split(": ", 1)[1]] for slug, title, status, *_ in TOPICS]
country_rows = [[slug, status.split("--")[0].strip(), title.split(": ", 1)[1]] for slug, title, status, *_ in COUNTRIES]
idx_sections = [
    ("How to Use This Individual Roadmap Vault", "para", "This vault contains 10 standalone Topic Roadmaps (by_topic/) and 18 standalone Country Roadmaps (by_country/), each generated as both editable Markdown (.md) and pure black-and-white A4 PDF (.pdf). All checklists are strictly phase-based and date-free so they stay reusable regardless of filing cycle. Startup-committee Q&As remain canonically inside ../../startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.{md,pdf}."),
    ("10 Individual Topic Roadmaps (by_topic/)", "table", ("L{5.6cm} L{3.0cm} L{7.6cm}", ["File Stem", "Priority", "Topic Scope"], topic_rows)),
    ("18 Individual Country Roadmaps (by_country/)", "table", ("L{5.6cm} L{3.0cm} L{7.6cm}", ["File Stem", "Priority", "Country / Advisory"], country_rows)),
]
write_md(ROOT / "00_master_index.md", "Master Index: All 28 Individual Topic & Country Roadmaps", "30 Paired .md + .pdf Files (60 Artifacts Total)", idx_sections)
idx_tex = build_tex("Master Index: Individual Topic & Country Roadmaps", "10 Topics + 18 Countries + Master Index", "30 Paired .md + .pdf Files", idx_sections, "Master Roadmaps Index")
iss, sev = compile_pdf("00_master_index", idx_tex, ROOT / "00_master_index.pdf")
results.append(("00_master_index.pdf", iss, sev))

print(f"Generated {len(results)} PDF + {len(results)} MD pairs ({len(results)*2} files total).")
severe_total = sum(s for _, _, s in results)
any_issue = [(f, i, s) for f, i, s in results if i or s]
if not any_issue:
    print("AUDIT: ALL 29 PDFs CLEAN (0 overfull/errors/missing chars).")
else:
    print(f"AUDIT: {len(any_issue)} file(s) with minor/severe notices (severe={severe_total}):")
    for f, i, s in any_issue:
        print(f"  {f}: notices={i}, severe(>10pt/err)={s}")
sys.exit(0)
