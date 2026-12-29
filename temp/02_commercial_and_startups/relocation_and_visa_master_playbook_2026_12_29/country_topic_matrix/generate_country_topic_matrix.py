#!/usr/bin/env python3
"""
Full 2D Country x Topic Relocation Matrix Generator (69 Playbooks + 1 Master Index = 70 MD + 70 PDF).
Owner: Kamran Saberifard, Dept. of Computer Engineering, Mehr Astan University, Iran.
Strictly date-free phase checklists; zero fabricated personal facts/dates/addresses.
"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/country_topic_matrix")
BUILD_DIR = ROOT / "_tex_build"
BUILD_DIR.mkdir(parents=True, exist_ok=True)

PROFILE = (
    "Age 35+ [CONFIRM: 35 / 36-40 / 41+] | German B2 [CONFIRM cert] | "
    "English near-C1 [CONFIRM cert] | M.Sc. Computer Engineering [CONFIRM month] | "
    "Single | Accessible liquid savings outside Iran: USD 30,000 (~EUR 28,098 at EUR/USD 1.0677)"
)

ASSETS_DEF = (
    "Lead with defensive, civil-reliability modules: ProtoProof (#10, 134.6M Clang 21 libFuzzer+ASan+UBSan runs, 0 crashes/UB, "
    "5M -O3 calls at 3.3-6.1 ns/pkt), BoundAI/CalibEdge (#12/#13, 100 opset-17 ONNX models, 3.37x lower ECE, 31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY), "
    "Track 1 (37/37 CO-RE eBPF + #![no_std] Rust Wasm3 .spkg payloads), Sentinel-50-CPS (#9, CC-BY-4.0), "
    "92/92 CTests, 90/90 Docker scenarios, sentinel-cps-qual-v3 50/50 [PASS], Zenodo 10.5281/zenodo.23598779 & SSRN 10.2139/ssrn.7753821."
)

# Tuple: (country_dir, country_label, topic_slug, topic_label, verdict, permit_rule, cost_rule, kit_ref, steps, caution, portal)
MATRIX = [
    # --- GERMANY (6) ---
    ("germany", "Germany", "job_offer_blue_card", "Job Offer (EU Blue Card)", "TIER 1 -- Best Financial ROI",
     "EU Blue Card (§18g AufenthG): standard EUR 53,100/yr or reduced EUR 48,108.60/yr (shortage, IT specialists & graduates <=3 yrs post-M.Sc.). Fast PR in 21 months with B1+ German (you have B2!).",
     "EUR 0 blocked account; ~EUR 75 national visa fee + Visametric service fee.",
     "Toolkit 01 (DE B2 Lebenslauf, Anschreiben, cold email) + outbound_dossier_de.pdf",
     ["Verify B.Sc./Mehr Astan on anabin.kmk.org (or file ZAB Zeugnisbewertung EUR 208).",
      "Target non-defense observability, eBPF, automotive/OT, embedded & Mittelstand teams in German B2.",
      "Highlight ProtoProof (134.6M fuzz runs) & Track 1 (eBPF/Wasm3) in direct hiring-manager outreach.",
      "Confirm signed contract meets EUR 48,108.60+ on decision date + request Arbeitgebererklärung.",
      "File EU Blue Card at German mission; convert to Niederlassungserlaubnis after 21 months (DE B1+)."],
     "Avoid defense contractors requiring security clearances. Confirm embassy queue lengths (Armenia bridge hub fallback).",
     "make-it-in-germany.com | anabin.kmk.org | teheran.diplo.de"),

    ("germany", "Germany", "phd_and_research_18d", "PhD & Research (§18d / TV-L E13)", "TIER 1 -- Lowest Cash Outlay",
     "Salaried doctoral / research engineer contract (TV-L E13 / TVöD-Bund) under §18d AufenthG hosting agreement (Aufnahmevereinbarung).",
     "EUR 0 blocked account when salaried; ~EUR 75 visa fee.",
     "Toolkit 02 (Academic CV, Exposé Track A/B/C, DE/EN email) + outbound_dossier_de.pdf",
     ["Shortlist faculty & teams at MPI-SP (Bochum), CISPA (Saarbrücken), Fraunhofer AISEC/SIT/FKIE & DFKI.",
      "Send personalized German B2 or English email matching one specific recent publication.",
      "Prepare 2-page defensive research Exposé emphasizing memory safety & calibrated edge AI.",
      "Complete screening/dual-use disclosures honestly; obtain signed Aufnahmevereinbarung.",
      "Apply for §18d researcher visa and transition smoothly to employment or PR later."],
     "De-emphasize space/UAV telecommand (ccsds-guard). Never misstate preprints as accepted journal articles.",
     "mpi-sp.org | cispa.de | aisec.fraunhofer.de | sit.fraunhofer.de | fkie.fraunhofer.de | jobs.dfki.de"),

    ("germany", "Germany", "job_seeker_chancenkarte", "Job-Seeker (Chancenkarte §20a/§20b)", "RANK #1 OVERALL EXIT",
     "1-yr in-country job search; up to 20 h/wk part-time (min wage EUR 14.60/hr; Minijob EUR 633/mo) + 2-wk paid trials. Direct §18(3) route (0 pts if recognized) OR §20b points (6/6: DE B2 +3, shortage +1, EN C1 +1, age <=35 +2 / 36-40 +1 / 41+ 0, exp +2/+3).",
     "Blocked account EUR 1,091/mo x 12 = EUR 13,092 (~USD 13,978) + ~EUR 300 fees/ins., leaving ~USD 15,700 reserve!",
     "Toolkit 01 (Motivationsschreiben DE/EN, Lebenslauf) + Vol. 3 checklist",
     ["Verify B.Sc./Mehr Astan on anabin.kmk.org; file ZAB (EUR 208) immediately with B.Sc. if needed.",
      "Ensure valid official German B2 certificate (+ official English C1 if claiming +1 pt).",
      "Confirm blocked-account provider accepts Iranian passports BEFORE wiring EUR 13,092.",
      "Check live teheran.diplo.de / Visametric waitlists & any statutory BAföG blocked-account update.",
      "Pre-book interviews/trial shifts 4-8 wks pre-arrival; convert to EU Blue Card (21-mo PR!) inside Germany."],
     "Do not wire funds until Iran-passport onboarding is confirmed in writing by the blocked-account provider.",
     "make-it-in-germany.com | anabin.kmk.org | zab.kmk.org | teheran.diplo.de"),

    ("germany", "Germany", "freelance_freiberufler", "Freelance (Freiberufler §21(5))", "TIER 2 -- Zero Startup Capital Minimum",
     "Independent scientific/engineering/IT consultant (§21(5) AufenthG, §18(1)(1) EStG). NO statutory capital minimum and NO incubator endorsement required.",
     "~EUR 175 consular fees + sustainable revenue proof (pension test applies only over age 45).",
     "Toolkit 03 (Client LOI DE/EN, ProtoProof audit pitch)",
     ["Establish lawful, non-sanctioned contracting clients (2+ German LOIs carry strongest weight).",
      "Prepare revenue/cost forecast proving living expenses and German health insurance coverage.",
      "File §21(5) explicitly as Freiberufler (not commercial trade §21(1)).",
      "Register with local Finanzamt upon arrival and invoice cleanly."],
     "Never fabricate client LOIs or bill via disguised third-party payment processors.",
     "make-it-in-germany.com"),

    ("germany", "Germany", "scholarship_daad", "Scholarship (DAAD Research / Study)", "TIER 2 -- Keeps USD 30,000 Intact",
     "DAAD Master's (EUR 992/mo) or Doctoral / Short-Term Research Grants (EUR 1,400/mo + EUR 460/yr research allowance + insurance + travel).",
     "EUR 0 tuition; full stipend + insurance.",
     "Toolkit 02 (Motivation Letter, Research Proposal, Referees) + outbound_dossier_de.pdf",
     ["Confirm Iran-specific program track & cutoff on funding-guide.de.",
      "Secure German professor hosting letter + mandatory dual-use declaration (a436_zusatz_betreuungszusage_dual-use.docx).",
      "Assemble transcripts, defensive Exposé, language proof, and academic referee letters."],
     "Ensure dual-use form a436 strictly describes defensive, civil-reliability work.",
     "funding-guide.de | daad.de"),

    ("germany", "Germany", "startup_self_employment_21", "Startup / Self-Employment (§21)", "TIER 3 -- Better After Blue Card / Chancenkarte",
     "Commercial founder permit (§21(1) AufenthG): regional economic interest + viable financing (no dedicated federal startup visa). Easier to enter via §18g/§20a/§18d first, then spin out GmbH/UG.",
     "Typically EUR 30,000-100,000 committed capital (tight/short on USD 30,000 solo).",
     "Dec 28 Q&A Bank Sec. 5 (canonical) + Toolkit 03",
     ["Use Dec 28 global_startup_committee_qa_and_requirements.md Section 5 for full IHK criteria.",
      "Prefer entering Germany via Chancenkarte or Blue Card first before launching a UG/GmbH."],
     "Avoid committing all liquid reserves before validating paying German design partners.",
     "make-it-in-germany.com"),

    # --- AUSTRIA (4) ---
    ("austria", "Austria", "job_offer_rwr_shortage", "Job Offer (RWR Shortage 55/90)", "TIER 1 -- Unfair Edge With DE B2",
     "Red-White-Red Card (Shortage Occupation): 55/90 pts needed. Your MINT degree (30) + DE B1+ (15) + EN B1+ (10) = 55/90 BEFORE age or experience even count!",
     "EUR 0 blocked account; ~EUR 218 permit fee; statutory minimum salary per collective agreement.",
     "Toolkit 01 (DE B2 Lebenslauf, Anschreiben) + outbound_dossier_de.pdf",
     ["Target Vienna/Graz/Linz embedded, OT, automotive & software-security employers in German B2.",
      "Confirm role appears on the active Austrian shortage-occupation list.",
      "Obtain signed Arbeitgebererklärung from employer and submit RWR Shortage file."],
     "Far easier than Austria's 70/100 Job-Seeker Visa (which caps ALL languages at 10 pts total!).",
     "migration.gv.at"),

    ("austria", "Austria", "phd_and_research", "PhD & Research (TU Wien / SBA / TU Graz)", "TIER 1 -- Strong German-Speaking Fit",
     "Salaried doctoral / research engineer contract (Settlement Permit Researcher) with top Austrian security hubs.",
     "EUR 0 blocked account when salaried; permit fee ~EUR 218.",
     "Toolkit 02 + outbound_dossier_de.pdf",
     ["Apply to TU Wien Security & Privacy (secpriv.wien), SBA Research (Vienna), and TU Graz (CYBERSURE partner).",
      "Emphasize formal verification, ML+security, systems safety & reproducible CTest benchmarks.",
      "File Researcher permit once signed hosting agreement / employment contract is issued."],
     "Maintain honest, defensive framing regarding cyber-physical benchmarks.",
     "secpriv.wien | sba-research.org | tugraz.at | migration.gv.at"),

    ("austria", "Austria", "job_seeker_cat_d", "Job-Seeker (Cat. D Very Highly Qualified)", "TIER 3 -- Check Tight 70/100 Math!",
     "6-month visa (70/100 pts). CRITICAL: Language is CAPPED at 10 pts total! MINT 4-yr+ (30) + language cap (10) + age (35-39: 15; 40-44: 10; 45+: 0) = 55/50/40 pts before work experience (max 20) or research/awards (max 20).",
     "EUR 195 fee + living funds, health insurance & accommodation proof.",
     "Toolkit 01 + documented employment & research evidence",
     ["Verify exact age band + half-years of relevant post-degree work + documented research/awards.",
      "If below 70/100, skip this visa and pursue direct RWR Shortage (55/90) instead!"],
     "Do NOT pay consular fees until every single claimed point is backed by certified paperwork.",
     "migration.gv.at"),

    ("austria", "Austria", "startup_rwr", "Startup (RWR Start-up Founders)", "DEFER -- ~EUR 1,900 Short on USD 30k",
     "24-month founder card: >=50/85 pts + consistent business plan + >=EUR 30,000 company capital (>=50% equity; +EUR 50k extra = +10 pts bonus).",
     "EUR 30,000 company capital (~EUR 1,900 above USD 30k = EUR 28,098) + EUR 218 fee + living buffer.",
     "Dec 28 Q&A Bank Sec. 5 (canonical) + Toolkit 03",
     ["Consult global_startup_committee_qa_and_requirements.md Section 5 for AMS scoring.",
      "Defer unless clean accessible capital exceeds EUR 30,000 plus personal living buffer (or raise funding/partner)."],
     "Never borrow unverified capital solely to clear the EUR 30,000 deposit requirement.",
     "migration.gv.at"),

    # --- NETHERLANDS (4) ---
    ("netherlands", "Netherlands", "job_offer_blue_card_recent_grad", "Job Offer (EU Blue Card Recent-Grad)", "TIER 1 -- Beats HSM 30+ Cliff!",
     "2027 EU Blue Card recent-grad tier (<=3 yrs post-M.Sc.): EUR 4,935/mo excl. 8% holiday allowance (saves EUR 1,233/mo vs. EUR 6,168/mo age-30+ HSM!). Requires no IND sponsor list.",
     "EUR 0 blocked account; IND fee EUR 438.",
     "Toolkit 01 (EN CV, Cover Letter) + outbound_dossier_en.pdf",
     ["Target Delft, Eindhoven, Amsterdam & Utrecht observability, OT, NXP/ASML-ecosystem & cloud-native firms.",
      "Explicitly note eligibility for the EUR 4,935/mo recent-grad EU Blue Card upon M.Sc. completion.",
      "Confirm gross salary excl. 8% holiday pay meets threshold and submit EU Blue Card filing."],
     "Do NOT use the age-<30 HSM threshold (EUR 4,523/mo — ineligible at 35+).",
     "ind.nl"),

    ("netherlands", "Netherlands", "phd_and_research", "PhD & Research (Salaried NL Contract)", "TIER 1/2 -- Factor Knowledge-Security Review",
     "4-year salaried doctoral employment contract at Dutch universities (TU Delft, TU/e, Twente, Amsterdam, Leiden, etc.). No tuition fees.",
     "EUR 0 blocked account; IND fee EUR 438 (typically covered by host).",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Apply to open funded PhD/RSE calls (academictransfer.com) matching parsing safety, eBPF & edge AI.",
      "Ensure CV, publications & disclosures are 100% consistent and defensive for knowledge-security vetting."],
     "National Knowledge Security Guideline (revised July 2026) & draft Wet screening kennisveiligheid flag Iran on sensitive tech; expect extra review time.",
     "ind.nl | academictransfer.com | loketkennisveiligheid.nl"),

    ("netherlands", "Netherlands", "startup_visa_rvo", "Startup Visa (RVO Facilitator)", "TIER 3 -- Tight Cash Cushion Solo",
     "1-yr non-extendable startup permit (switches to self-employed). Signed contract with RVO-recognized facilitator (28 listed Dec 2026) + KvK + innovative plan.",
     "Living funds EUR 1,766.77/mo (EUR 21,201.24/yr, H2 2026) in Dutch bank account + IND EUR 438 + facilitator fee (~USD 6.5k left).",
     "Dec 28 Q&A Bank Sec. 4 (canonical) + Toolkit 03",
     ["Scrub EVERY placeholder name/address (incl. Amsterdam Science Park 402) from nl_facilitator_pitch_onepager.md.",
      "Contact RVO-listed facilitators (e.g., Antler) and verify Dutch bank-account onboarding for Iranian founders first.",
      "Prefer partnering with an EU co-founder or raising pre-seed before committing ~75% of savings."],
     "Strict Dutch bank-account requirement for living funds (or approved facilitator/postbus arrangement).",
     "rvo.nl | ind.nl"),

    ("netherlands", "Netherlands", "freelance_zzp", "Freelance / Self-Employed (ZZP Art. 3.30)", "TIER 3 -- Points-Based (NO DAFT!)",
     "Art. 3.30 Vb points test: >=90 pts total, >=30 in each of 3 pillars (Personal Experience, Business Plan, Added Value) OR 45+45 across first two.",
     "No fixed min investment; IND fee EUR 438 + business/living buffer.",
     "Toolkit 03 (Client LOIs, ProtoProof) + Dec 28 Q&A Sec. 4",
     ["Secure genuine Dutch/EU consulting contracts and concrete Added-Value evidence before applying.",
      "Confirm no reliance on the US-only EUR 4,500 DAFT treaty (inapplicable to Iranian citizens)."],
     "DAFT applies strictly to US citizens; Japanese treaty is separate. Neither applies to Iran.",
     "ind.nl | rvo.nl"),

    # --- SWEDEN (4) ---
    ("sweden", "Sweden", "job_seeker_9mo", "Job-Seeker (9-Mo Advanced-Degree)", "RANK #3 OVERALL BACKUP",
     "Up to 9 months to hunt jobs OR explore launching a company inside Sweden (no job offer needed, no paid work allowed during search). Requires validated M.Sc./PhD degree.",
     "SEK 13,000/mo x 9 = SEK 117,000 (~EUR 10,416 / USD 11,121) + return ticket + SEK 2,200 fee (~150 days wait). Leaves ~USD 18,880 buffer!",
     "Toolkit 01 + outbound_dossier_en.pdf",
     ["Obtain completed M.Sc. degree & transcripts ready for digital verification consent.",
      "Purchase comprehensive 9-month health insurance and stage SEK 117,000+ bank statements.",
      "Apply online at migrationsverket.se and plan ~150-day processing lead time.",
      "Use 9 months for in-person interviews across Stockholm/Gothenburg/Lund and convert to work/PhD permit."],
     "Do NOT undertake paid employment while holding the search permit.",
     "migrationsverket.se"),

    ("sweden", "Sweden", "phd_and_research", "PhD & Research (KTH / Chalmers / Linköping)", "TIER 1/2 -- Salaried & High Quality",
     "Salaried doctoral employment contracts (4-5 yrs) or researcher permits at Swedish technical universities.",
     "EUR 0 blocked account; fully salaried.",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Apply directly to KTH, Chalmers, Linköping, Uppsala & Lund open systems/security PhD calls.",
      "Pair Academic CV with outbound_dossier_en.pdf and defensive research Exposé."],
     "English working environment throughout; verify embassy biometrics logistics.",
     "kth.se | chalmers.se | migrationsverket.se"),

    ("sweden", "Sweden", "job_offer_work_permit", "Job Offer (Swedish Work Permit)", "TIER 2 -- Strong Cloud/Embedded Hub",
     "Direct employer-sponsored work permit meeting Swedish salary/collective-agreement floors.",
     "EUR 0 blocked account; permit fee paid per Migrationsverket schedule.",
     "Toolkit 01 + outbound_dossier_en.pdf",
     ["Target Stockholm/Gothenburg cloud-native, telecom, automotive & observability teams.",
      "Highlight C++20, eBPF/XDP, Rust & sanitizer verification benchmarks."],
     "Confirm employer registers compliant Swedish insurance terms from day one.",
     "migrationsverket.se"),

    ("sweden", "Sweden", "scholarship_cybersure_si", "Scholarships (CYBERSURE EMJM / SI)", "TIER 1/2 -- Keeps USD 30k Intact",
     "KTH participates in CYBERSURE EMJM (EUR 16,800/yr + tuition/travel); also review Swedish Institute (SI) country eligibility.",
     "Full funding under CYBERSURE EMJM.",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Submit CYBERSURE application via cybersure-master.eu (check live consortium portal cutoff).",
      "Check si.se directly for current Iranian eligibility list before applying to SI."],
     "EMJM caps applications at 3 consortia per cycle.",
     "cybersure-master.eu | si.se"),

    # --- FINLAND (4) ---
    ("finland", "Finland", "startup_permit_2founders", "Startup Permit (>=2 Founders Required)", "HIGH SPEED WITH CO-FOUNDER",
     "Business Finland Eligibility Statement (free) + Migri permit (~2 wks typical, max 2 mo). STRICT: >=2 founders holding >=60% combined equity (solo founders ineligible!).",
     "EUR 650 online Migri fee; personal funds EUR 1,030-1,210/mo + startup runway.",
     "Toolkit 03 (Co-Founder Brief) + Dec 28 Q&A Sec. 6",
     ["Recruit 1+ complementary EU/international co-founder (Topic 05) holding >=60% combined equity.",
      "Submit clean ProtoProof or BoundAI application to Business Finland.",
      "File Migri immediately upon Eligibility Statement and complete biometrics."],
     "Fastest EU startup permit once paired with a committed co-founder; solo applications are automatically rejected.",
     "businessfinland.com | migri.fi"),

    ("finland", "Finland", "phd_and_research", "PhD & Research (Aalto / Helsinki)", "TIER 1/2 -- Top Cyber Hub",
     "Salaried doctoral/researcher positions (Aalto Secure Systems, University of Helsinki, Oulu, Tampere).",
     "EUR 0 blocked account when salaried.",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Email faculty directly and monitor open positions matching parser safety, eBPF & edge AI.",
      "Submit defensive Exposé + Zenodo/SSRN preprints."],
     "Strong English-speaking academic environment; check biometrics mission access.",
     "aalto.fi | helsinki.fi | migri.fi"),

    ("finland", "Finland", "job_offer_specialist", "Job Offer (Specialist Permit)", "TIER 2 -- Strong Telecom/Cyber Market",
     "Finnish Specialist Residence Permit via direct employer offer meeting statutory specialist salary floor.",
     "EUR 0 blocked account; Migri online fee.",
     "Toolkit 01 + outbound_dossier_en.pdf",
     ["Target Helsinki/Espoo/Oulu cyber, embedded Linux, telecom & observability employers.",
      "Lead with reproducible C++20/eBPF/libFuzzer benchmarks."],
     "Confirm fast-track specialist processing eligibility with employer.",
     "migri.fi"),

    ("finland", "Finland", "scholarship_cybersure", "Scholarship (CYBERSURE EMJM — Aalto)", "TIER 1/2 -- Full EMJM Funding",
     "Aalto University is a core CYBERSURE EMJM partner (EUR 16,800/yr + full tuition + travel).",
     "Full EMJM funding keeps USD 30,000 intact.",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Review track alignment at cybersure-master.eu and prepare defensive motivation letter + referees.",
      "Submit official English test proof by the portal's required cutoff."],
     "Verify exact portal deadlines directly on cybersure-master.eu.",
     "cybersure-master.eu | aalto.fi"),

    # --- FRANCE (4) ---
    ("france", "France", "phd_talent_chercheur", "PhD & Research (Talent - Chercheur)", "TIER 1 -- Strongest Low-Cash FR Route",
     "Talent - Chercheur (Art. L421-14 CESEDA, Decree 2025-539): signed convention d'accueil (Cerfa 16079*03), exempt from employee salary thresholds, up to 4 yrs, EUR 350 tax stamp, spouse full work rights!",
     "EUR 0 blocked account; EUR 350 tax stamp + visa fee.",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Target Inria, CNRS, CEA, EURECOM & CIFRE industry-funded PhDs matching defensive runtime security.",
      "Obtain signed Cerfa 16079*03 convention d'accueil from approved host.",
      "File via france-visas.gouv.fr."],
     "One of Europe's cleanest multi-year research permits; frame strictly as civil/defensive assurance.",
     "france-visas.gouv.fr | inria.fr | cnrs.fr"),

    ("france", "France", "job_offer_talent_employee", "Job Offer (Talent Salaried / Blue Card)", "TIER 2 -- Multi-Year Stability",
     "Talent Qualified Employee (EUR 39,582/yr gross) or EU Blue Card (EUR 59,373/yr); exempt from prior labor-market test; up to 4 yrs.",
     "EUR 0 blocked account; EUR 350 tax stamp.",
     "Toolkit 01 + outbound_dossier_en.pdf",
     ["Target Paris/Toulouse/Lyon/Sophia Antipolis software, observability, embedded & AI-safety firms.",
      "Confirm role meets Talent Qualified Employee or Blue Card threshold before filing."],
     "Verify whether French Master's or innovative-company status applies to the EUR 39,582 tier.",
     "france-visas.gouv.fr"),

    ("france", "France", "startup_talent_porteur", "Startup (Talent - Porteur de Projet)", "TIER 2 -- No EUR 30k on Incubator Route",
     "Innovative Economic Project endorsed by an approved public body / recognized incubator (avoids EUR 30k Business Creator rule + DRIEETS).",
     "No EUR 30k capital floor on Innovative Project sub-route; EUR 350 tax stamp + living funds.",
     "Dec 28 Q&A Bank Sec. 4 (canonical) + Toolkit 03",
     ["Apply to recognized French cyber/deep-tech incubators (Station F ecosystem, Inria Startup Studio).",
      "Obtain official Innovative Project recognition letter before filing Talent - Porteur."],
     "Distinct from Business Creator (which mandates EUR 30,000 + Master's/5 yrs + DRIEETS).",
     "france-visas.gouv.fr | stationf.co"),

    ("france", "France", "scholarships_cyberus_eiffel", "Scholarships (CYBERUS / Eiffel Check)", "CHECK AGE CAP ON EIFFEL!",
     "CYBERUS EMJM (UBS France + Luxembourg + ULB; 5 tuition waivers of EUR 4,500/yr). France Excellence Eiffel: EUR 1,200/mo Master's (born after Mar 31, 1997) / EUR 2,000/mo PhD (born after Mar 31, 1991).",
     "CYBERUS waivers require self-funded living (EUR 700-800/mo); Eiffel is fully funded if age-eligible.",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Skip Eiffel immediately if aged past birth-year cutoffs.",
      "Consider CYBERUS if willing to self-fund living costs from USD 30,000 reserve."],
     "CYBERUS does not include full EU monthly living stipends in its 2027 waiver cohort.",
     "master-cyberus.eu | campusfrance.org"),

    # --- ESTONIA (4) ---
    ("estonia", "Estonia", "startup_visa", "Startup Visa (10-Day Committee)", "TIER 2 -- Needs MVP + Traction + Team",
     "Free Startup Committee review (10 working days) -> D-visa (EUR 120, up to 1 yr) or TRP abroad (EUR 380, up to 5 yrs).",
     "Living funds EUR 880/mo (2026; spouse EUR 704; proj. EUR 924 in 2027). No EUR 65k min capital.",
     "Dec 28 Q&A Bank Sec. 6 (canonical) + Toolkit 03",
     ["Build initial ProtoProof pilots/revenue + balanced team (committee now screens strictly for traction).",
      "Submit online at startupestonia.ee (free).",
      "Complete biometrics at Ankara, Abu Dhabi, or Tbilisi mission."],
     "No Estonian embassy in Tehran — factor travel to Ankara, Abu Dhabi, or Tbilisi.",
     "startupestonia.ee | politsei.ee"),

    ("estonia", "Estonia", "job_offer_work_in_estonia", "Job Offer (Work in Estonia)", "TIER 2 -- English-Friendly Cyber Hub",
     "Direct specialist employment permit via Estonian tech/cyber employers.",
     "EUR 0 blocked account; standard visa/TRP fees.",
     "Toolkit 01 + outbound_dossier_en.pdf",
     ["Apply through workinestonia.com to Tallinn/Tartu cyber, cloud & embedded teams.",
      "Attend biometrics via accredited mission (Ankara/Abu Dhabi/Tbilisi)."],
     "Verify employer meets Estonian ICT salary-exemption or standard wage ratio.",
     "workinestonia.com | politsei.ee"),

    ("estonia", "Estonia", "digital_nomad_visa", "Digital Nomad Visa (DNV)", "TIER 3 -- High Remote Income Floor",
     "Up to 1-year remote-work visa requiring active non-Estonian remote employment/business income.",
     "~EUR 4,500/mo gross income proof (verify live portal floor).",
     "Toolkit 03 (compliant contracting post-bridge)",
     ["Establish clean, non-sanctioned remote income >=EUR 4,500/mo first.",
      "Submit contracts, 6-mo bank history, and apply at accredited mission."],
     "Not suitable prior to generating stable compliant remote revenue.",
     "e-resident.gov.ee | politsei.ee"),

    ("estonia", "Estonia", "scholarships_cybersure_cyberus", "Scholarships (Tartu / TalTech EMJM)", "TIER 2 -- Strong Cyber Universities",
     "University of Tartu (CYBERSURE EMJM partner) & TalTech (CYBERUS winter-school partner).",
     "Full EMJM funding on CYBERSURE; tuition waiver on CYBERUS.",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Review track structures via cybersure-master.eu and master-cyberus.eu.",
      "Plan embassy biometrics in Ankara, Abu Dhabi, or Tbilisi upon admission."],
     "Confirm exact scholarship/waiver terms and deadlines directly on consortium sites.",
     "cybersure-master.eu | master-cyberus.eu | ut.ee | taltech.ee"),

    # --- UNITED KINGDOM (4) ---
    ("united_kingdom", "United Kingdom", "global_talent_visa", "Global Talent Visa (No Sponsor!)", "MEDIUM-TERM CROWN JEWEL",
     "Tech Nation (Digital Tech) or Royal Society (Academia/Research): NO job offer, NO sponsor, NO salary floor! ILR in 3 yrs (Exceptional Talent) or 5 yrs (Exceptional Promise).",
     "GBP 561 endorsement + GBP 205 visa + GBP 1,035/yr IHS (3-yr solo GBP 3,871; 5-yr GBP 5,941).",
     "Peer-reviewed papers + 3 external referees + OSS adoption",
     ["Convert Track 1, Paper B v2 & Paper C v2 into peer-reviewed accepted papers.",
      "Earn 3 independent international reference letters via papers, conferences & OSS PRs.",
      "Author 100% of Tech Nation narratives personally — NO AI-written prose allowed!"],
     "CRITICAL: Tech Nation strictly prohibits using AI to write or generate any portion of an endorsement application.",
     "gov.uk/global-talent"),

    ("united_kingdom", "United Kingdom", "innovator_founder_startup", "Innovator Founder Visa", "TIER 3 -- Very Strict AML Source-of-Funds",
     "3-yr visa (ILR at 3 yrs if 2 growth criteria met). Endorsement by UKES, Innovator Int'l, Envestors, or GEP + B2 English.",
     "GBP 1,000 endorsement (excl. VAT) + GBP 1,357 visa + GBP 3,105 IHS (3 yrs) + 2x GBP 500 check-ins + GBP 1,270 savings.",
     "Dec 28 Q&A Bank Sec. 7 (canonical) + Toolkit 03",
     ["Build undeniable customer traction and spotless AML/sanctions-clean source-of-funds trails (INNF 6.3(b)).",
      "Verify live endorsing-body intake and B2 English test requirements."],
     "Iranian source-of-funds vetting under INNF 6.3(b) is extremely strict; never move unverified funds.",
     "gov.uk/innovator-founder-visa"),

    ("united_kingdom", "United Kingdom", "phd_and_atas", "PhD & Research (ATAS Clearance!)", "TIER 2 -- Factor ATAS Lead Time",
     "Funded UK university doctoral studentship (UCL, Imperial, Edinburgh, Bristol, Southampton, Oxford, Cambridge, etc.).",
     "Check international-tuition stipend gap + IHS; seek fully funded overseas-fee awards.",
     "Toolkit 02 (incl. Defensive ATAS Statement) + outbound_dossier_en.pdf",
     ["Confirm the funding explicitly covers OVERSEAS tuition fees + stipend.",
      "Submit accurate, strictly defensive research summary for mandatory ATAS clearance well ahead of start."],
     "Iranian nationals require ATAS clearance for sensitive cyber/engineering doctoral subjects.",
     "gov.uk/guidance/academic-technology-approval-scheme"),

    ("united_kingdom", "United Kingdom", "skilled_worker_self_sponsor", "Skilled Worker / Self-Sponsorship", "ADVANCED -- Post-Revenue Capital Route",
     "Employer-sponsored Skilled Worker OR Founder UK Ltd obtaining Sponsor Licence. 2026 floor: GBP 41,700 general or going rate (SOC 2134 Software Dev = GBP 49,400) + B2 English.",
     "Substantial UK entity, sponsor-licence, compliance & immigration-skills-charge costs.",
     "Toolkit 01 (for employer-sponsored) / UK legal counsel (for self-sponsor)",
     ["For regular job offers, apply to UK Sponsor-Licence tech employers.",
      "Only attempt self-sponsorship once clean UK capital, director structure & revenue exist."],
     "Home Office actively audits genuine-vacancy tests for founder-owned sponsor licences.",
     "gov.uk/skilled-worker-visa"),

    # --- HUNGARY (4) ---
    ("hungary", "Hungary", "stipendium_hungaricum", "Stipendium Hungaricum (NO AGE CAP!)", "TIER 2 URGENT -- EUR 0 Fee!",
     "Full tuition waiver + monthly stipend + dorm/housing support + medical insurance. Min age 18+, NO upper age cap! Iran sending partner active: Embassy of Iran in Hungary.",
     "EUR 0 application fee; keeps your entire USD 30,000 reserve intact!",
     "Toolkit 02 (Motivation Letter, Study Plan, CV, Referees) + outbound_dossier_en.pdf",
     ["Email bud.consulate@mfa.gov.ir to confirm nomination rules & exact internal cutoff.",
      "Log into apply.stipendiumhungaricum.hu and verify active degree-level eligibility (second-M.Sc. vs. PhD).",
      "Submit clean, defensive cyber/systems motivation letter & study plan before official cutoff."],
     "Always verify sending-partner nomination requirements directly; missing nomination auto-rejects.",
     "stipendiumhungaricum.hu | apply.stipendiumhungaricum.hu"),

    ("hungary", "Hungary", "white_card_dnv", "White Card (Digital Nomad)", "TIER 3 -- Post-Revenue Remote Option",
     "1-yr renewable remote-work residence card (non-PR-accruing) for compliant remote income.",
     "Verify live EUR 3,000+/mo net remote income floor on official portal.",
     "Toolkit 03 (clean contracting)",
     ["Build lawful, non-sanctioned remote employment/contracts first.",
      "Note White Card does not count toward permanent residency."],
     "Confirm active Iranian-passport processing rules before paying legal fees.",
     "oif.gov.hu"),

    ("hungary", "Hungary", "job_offer_work_permit", "Job Offer (Hungarian Work / EU Blue Card)", "TIER 3 -- Backup EU Entry",
     "Employer-sponsored single work permit or EU Blue Card via Budapest software/embedded hubs.",
     "EUR 0 blocked account; employer-initiated filing.",
     "Toolkit 01 + outbound_dossier_en.pdf",
     ["Target Budapest multinational engineering centers (Bosch, Ericsson, Nokia, Siemens, SAP).",
      "Verify salary meets current EU Blue Card or national threshold."],
     "Lower net salaries than DACH/NL, but strong EU stepping-stone.",
     "oif.gov.hu"),

    ("hungary", "Hungary", "guest_investor_rbi", "Guest Investor (RBI Note — Ineligible Budget)", "DEFER -- EUR 250k+ Exceeds USD 30k",
     "EUR 250,000 real-estate fund investment (long-term Golden Visa program).",
     "EUR 250,000+ (far exceeds current USD 30,000 liquid reserve).",
     "Not applicable on current budget",
     ["Monitor only if substantial clean capital becomes available later; check Iranian-nationality restrictions."],
     "Verify active AML/nationality bans before considering any EU RBI program.",
     "oif.gov.hu"),

    # --- SPAIN (4) ---
    ("spain", "Spain", "digital_nomad_visa", "Digital Nomad Visa (DNV + Beckham Law)", "TIER 2 -- Post-Revenue Best EU DNV",
     "Law 14/2013 / 28/2022: EUR 2,849/mo (2026) -> EUR 3,000.67/mo (EUR 36,008/yr, RD 1013/2026). 1-yr consular / 3-yr in-country (20 workdays); optional Beckham Law 24% flat tax for remote employees.",
     "Proof of EUR 3,000.67/mo compliant remote income + insurance + legalization.",
     "Toolkit 03 (post-bridge compliant income)",
     ["Secure stable, non-sanctioned remote employment/contracts above EUR 3,000.67/mo.",
      "Prepare degree/experience proof + apostilled/legalized criminal-record certificate.",
      "Choose 3-yr UGE-CE in-country filing (if legally present) or 1-yr consular route."],
     "Confirm clean international bank rails and Tehran consular appointment queues.",
     "exteriores.gob.es | inclusion.gob.es"),

    ("spain", "Spain", "freelance_autonomo", "Freelance (Autónomo / Cuenta Propia)", "TIER 3 -- Requires Clean Contracts",
     "Self-employed residence authorization via viable consulting business plan & client agreements.",
     "Proof of sustainable income + health insurance + Spanish social security.",
     "Toolkit 03 (Client LOI + ProtoProof)",
     ["Obtain signed non-sanctioned contracts/LOIs and detailed financial forecast.",
      "Verify consular requirements for cuenta propia before translating docs."],
     "Slower than DNV when qualifying remote income already exists.",
     "exteriores.gob.es"),

    ("spain", "Spain", "job_offer_and_ict", "Job Offer / EU ICT Transfer", "TIER 2 -- Strong Madrid/Barcelona Hubs",
     "Highly Qualified Professional (Law 14/2013) permit OR EU ICT Directive (2014/66/EU) internal transfer.",
     "EUR 0 blocked account; employer sponsors.",
     "Toolkit 01 + outbound_dossier_en.pdf",
     ["Apply to Madrid/Barcelona cloud, cyber & embedded hubs OR transfer via multinational (6-12 mo tenure)."],
     "Law 14/2013 permits fast-track UGE-CE approval when employer initiates.",
     "inclusion.gob.es"),

    ("spain", "Spain", "phd_and_research", "PhD & Research (CSIC / IMDEA / UPC)", "TIER 2 -- Strong Systems Labs",
     "Researcher residence permit under Law 14/2013 backed by funded hosting agreement.",
     "EUR 0 blocked account when salaried.",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Target IMDEA Software/Networks, UPC Barcelona, UPM Madrid & CSIC systems-security groups."],
     "Check stipend net-of-tax vs. Madrid/Barcelona living costs.",
     "euraxess.ec.europa.eu"),

    # --- ITALY (4) ---
    ("italy", "Italy", "regional_scholarships_dsu", "Regional Scholarships (DSU / EDISU)", "TIER 2 -- Low-Cash EU Entry",
     "Income-based tuition waiver + living stipend + meals/dorm across public universities (DSU, EDISU, LazioDiSCo, ER.GO).",
     "Low upfront cash; requires legalized family-income & academic docs.",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Select English-taught CS/cybersecurity/AI programs at public universities.",
      "Prepare legalized/translated family-income docs early for ISEE-U parificato.",
      "Convert post-graduation to Italian work permit or EU Blue Card."],
     "Popular Iranian route — embassy interview queues fill early; prepare paperwork well ahead.",
     "universitaly.it | esteri.it"),

    ("italy", "Italy", "digital_nomad_visa", "Digital Nomad Visa (Art. 27-quater)", "TIER 2 -- Lowest EU DNV Floor",
     "Art. 27-quater: ~EUR 24,789-28,000/yr remote income (3x healthcare threshold), NO annual quota, 6+ mo prior remote work, 1-yr renewable -> 5-yr PR.",
     "Clean remote contracts + proof of lodging + health insurance.",
     "Toolkit 03 (compliant income)",
     ["Document 6+ months of compliant, non-sanctioned remote work/contracting.",
      "Compile degree/experience, lodging, insurance & bank statements for consulate."],
     "Always confirm current consular checklist and Iranian-passport appointment slots.",
     "esteri.it"),

    ("italy", "Italy", "phd_and_research", "PhD & Research (PoliMi / PoliTo / Trento)", "TIER 2 -- Strong Security Groups",
     "Funded doctoral fellowships (3 yrs) at Politecnico di Milano, Politecnico di Torino, Sapienza, Trento & Padova.",
     "Tuition-free + monthly stipend (verify live net amount).",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Monitor Italian university bando calls; submit Academic CV, defensive Exposé & transcripts."],
     "Confirm exact scholarship stipend suffices for Milan/Rome rent.",
     "euraxess.ec.europa.eu | universitaly.it"),

    ("italy", "Italy", "freelance_lavoro_autonomo", "Freelance (Lavoro Autonomo)", "TIER 3 -- Subject to Decreto Flussi Quotas",
     "Independent consulting permit (quota-limited under Decreto Flussi, stricter than Art. 27-quater DNV).",
     "Proof of business resources, chamber attestations & lodging.",
     "Toolkit 03",
     ["Prefer Italy DNV (no quota!) over quota-bound Lavoro Autonomo whenever remote income qualifies."],
     "Check annual quota release rules before spending legalization fees.",
     "esteri.it"),

    # --- PORTUGAL (4) ---
    ("portugal", "Portugal", "d8_digital_nomad_residency", "D8 Digital Nomad (Residency ONLY)", "TIER 2/3 -- High Remote Income Floor",
     "EUR 3,680/mo (2026; prop. EUR 3,880 in 2027) + ~EUR 11,040 savings. ALWAYS select Residency D8 (5-yr PR path), NOT Temporary-Stay D8.",
     "EUR 3,680/mo compliant remote income + ~EUR 11,040 savings + NIF/lease.",
     "Toolkit 03 (post-bridge compliant income)",
     ["Verify income exceeds 4x active Portuguese minimum wage.",
      "Obtain NIF, Portuguese bank account, and long-term rental contract.",
      "Tick RESIDENCY D8 (not Temporary Stay) at filing."],
     "Temporary-Stay D8 grants zero permanent-residency credit.",
     "vistoportugal.mne.gov.pt | aima.gov.pt"),

    ("portugal", "Portugal", "startup_visa_crossref", "Startup Visa (Cross-Ref Dec 28 Q&A)", "CANONICAL IN DEC 28 Q&A BANK",
     "IAPMEI incubator-based Startup Visa. Full requirements, costs, AML & 19-title fit reside canonically in global_startup_committee_qa_and_requirements.md Section 4.",
     "See Dec 28 canonical matrix for live incubator & living-means figures.",
     "Dec 28 Q&A Bank Sec. 4 + Toolkit 03",
     ["Review global_startup_committee_qa_and_requirements.md Section 4 before applying.",
      "Scrub all placeholders and verify clean banking rails."],
     "Not duplicated here to keep a single canonical source of truth.",
     "iapmei.pt | vistoportugal.mne.gov.pt"),

    ("portugal", "Portugal", "phd_and_research", "PhD & Research (FCT / IST / INESC)", "TIER 2 -- Solid Backup Hub",
     "Funded FCT / university doctoral positions (IST Lisbon, FEUP Porto, INESC-ID, Braga).",
     "Tuition-free + FCT stipend when awarded.",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Email systems/security faculty directly and monitor FCT/EURAXESS doctoral calls."],
     "Check AIMA residency-appointment backlog timelines honestly.",
     "euraxess.ec.europa.eu | fct.pt"),

    ("portugal", "Portugal", "job_seeker_closed_trap", "Job-Seeker Visa (CLOSED TRAP — AVOID!)", "CLOSED / UNAVAILABLE",
     "Old general Job-Seeker Visa terminated Oct 23, 2025 (Lei n.º 61/2025). Replacement Skilled Job-Seeker (Art. 57-A) STILL unavailable awaiting ministerial Portaria.",
     "Do NOT pay fees or schedule around this route until officially launched.",
     "Use Germany Chancenkarte or Sweden 9-mo instead!",
     ["Monitor vistoportugal.mne.gov.pt passively for formal publication of the Art. 57-A Portaria.",
      "Focus immediate effort on Germany Chancenkarte & Sweden 9-mo instead."],
     "Major active trap — outdated blogs still advertise the terminated visa.",
     "vistoportugal.mne.gov.pt"),

    # --- AUSTRALIA (3) ---
    ("australia", "Australia", "national_innovation_858_pr", "National Innovation Visa (Subclass 858 PR)", "MEDIUM-TERM DIRECT PR CROWN JEWEL",
     "Direct Permanent Residency (replaced GTV Dec 7, 2024): NO employer sponsor, NO points test, NO age limit! Targets AI/cyber/critical tech. 2026-27 cap: 3,500 places; Form 1000 nominator req.",
     "Base charge A$6,235 (July 1, 2026); median processing recently 78d-4 mo.",
     "Accepted peer-reviewed papers + Form 1000 nominator + citations",
     ["Convert Track 1, Paper B v2 & Paper C v2 into peer-reviewed papers and global citations.",
      "Identify an Australian citizen/PR/org with national reputation in cyber/AI willing to sign Form 1000.",
      "Lodge EOI; upon invitation submit full Subclass 858 PR application."],
     "Zero age cap makes this outstanding at 35+ once international recognition is documented.",
     "immi.homeaffairs.gov.au"),

    ("australia", "Australia", "skilled_points_189_190_491", "Skilled Points PR (189 / 190 / 491)", "SECONDARY PR — Check Age Points!",
     "Points-tested software/security PR via ACS skills assessment + English score + state nomination (190/491).",
     "ACS assessment + English test + visa charge (note steep age-point drop after 39/44!).",
     "Toolkit 01 + ACS employment reference docs",
     ["Verify exact age points (35-39: 25 pts; 40-44: 15 pts; 45+: ineligible for 189/190/491).",
      "Prioritize Subclass 858 if age >=45 or if international research profile dominates."],
     "Hard age ceiling of 45 for standard GSM subclasses (189/190/491).",
     "immi.homeaffairs.gov.au | acs.org.au"),

    ("australia", "Australia", "phd_and_research", "PhD & Research (CSIRO / Go8)", "TIER 2 -- Seek Full Tuition + Stipend",
     "Australian university PhD (UNSW, Melbourne, Sydney, ANU, Monash, QUT) paired with RTP / international-fee scholarship.",
     "Must secure full international-tuition waiver + living stipend (RTP).",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Confirm research alignment & overseas-fee scholarship availability before applying.",
      "Prepare clean defensive research Exposé and referee letters."],
     "Factor sensitive-technology screening timelines honestly.",
     "studyaustralia.gov.au"),

    # --- JAPAN (3) ---
    ("japan", "Japan", "mext_scholarship", "MEXT Research Student Scholarship", "TIER 2 -- Historically Accessible to Iran",
     "Embassy Recommendation (opens ~Apr / closes ~May annually) or special-selection English university programs. Full tuition + flights + JPY 143k-145k/mo! (General univ. rec. ended.)",
     "Full funding — keeps USD 30,000 intact!",
     "Toolkit 02 (Research Plan, Academic CV, Referees) + outbound_dossier_en.pdf",
     ["Verify Tehran Embassy MEXT opening window & exact age cap on ir.emb-japan.go.jp.",
      "Contact Japanese professors in systems security/edge AI for Letter of Provisional Acceptance.",
      "Prepare concise research plan (Toolkit 02) & sit embassy exams/interview."],
     "Verify MEXT maximum age requirement for the active cycle directly.",
     "studyinjapan.go.jp | ir.emb-japan.go.jp"),

    ("japan", "Japan", "job_offer_it_engineer", "Job Offer (Engineer / Specialist IT Visa)", "TIER 2 -- Strong Track Record for Iran",
     "Direct IT engineering hiring (Engineer/Specialist in Humanities/International Services). Degree + job offer from compliant Japanese employer.",
     "EUR 0 blocked account; employer sponsors CoE.",
     "Toolkit 01 + outbound_dossier_en.pdf",
     ["Target English-first Tokyo engineering firms (systems, observability, security, embedded).",
      "Learn basic Japanese (JLPT N3/N2 multiplies offers dramatically)."],
     "Relatively predictable visa pathway for Iranian computer engineers.",
     "moj.go.jp"),

    ("japan", "Japan", "phd_and_research", "PhD & Research (UTokyo / TokyoTech / Osaka)", "TIER 2 -- Strong Non-Western Academic Option",
     "English-taught doctoral tracks at major Japanese national universities (seek MEXT/university waivers).",
     "Verify full scholarship coverage before enrolling.",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Identify defensive cyber/reliability professors and inquire about funded RA/MEXT slots."],
     "Combine with MEXT Embassy route for full tuition & living coverage.",
     "studyinjapan.go.jp"),

    # --- SOUTH KOREA (4) ---
    ("south_korea", "South Korea", "startup_ip_d8_4_d10_2", "IP Startup Visa (D-8-4 / D-10-2 OASIS)", "TIER 2/3 -- ZERO Minimum Capital!",
     "D-8-4 Technology Startup Visa: NO minimum capital! Requires degree + >=60/300 pts (patents, utility models, designs, OECD IP, awards, or OASIS courses) + Korean entity.",
     "Zero minimum capital (contrast with D-8-1 investor visa!).",
     "Toolkit 03 + IP/patent filings from Sentinel/ProtoProof",
     ["Prepare patentable technical specs or competition wins before relocating.",
      "Enter legally on D-10-2 Startup Preparation (or graduate study) to attend mandatory in-country OASIS courses.",
      "Accumulate >=60/300 pts, incorporate Korean entity, and convert to D-8-4."],
     "OASIS courses require physical legal stay in Korea; verify banking KYC for Iranian nationals pre-move.",
     "oasis.kotra.or.kr | hikorea.go.kr"),

    ("south_korea", "South Korea", "job_offer_e7", "Job Offer (E-7 Skilled Worker)", "TIER 2/3 -- Active Embedded/Auto Market",
     "Employer-sponsored E-7 specialist visa (software, embedded, automotive, cybersecurity).",
     "EUR 0 blocked account; employer sponsors.",
     "Toolkit 01 + outbound_dossier_en.pdf",
     ["Target Seoul/Pangyo/Suwon English-friendly embedded, cloud & security teams."],
     "Verify Korean banking KYC and company E-7 sponsorship quota upfront.",
     "hikorea.go.kr"),

    ("south_korea", "South Korea", "gks_scholarship_and_phd", "GKS Scholarship & Funded PhD", "TIER 2 -- Full Non-Western Funding",
     "Global Korea Scholarship (GKS) or KAIST/POSTECH/SNU/Yonsei funded lab PhDs.",
     "Full tuition + stipend when awarded.",
     "Toolkit 02 + outbound_dossier_en.pdf",
     ["Check GKS embassy/university track eligibility and age rules directly on studyinkorea.go.kr.",
      "Email KAIST/POSTECH systems-security labs directly for RA-funded PhD openings."],
     "Verify current age cap for GKS graduate track before applying.",
     "studyinkorea.go.kr"),

    ("south_korea", "South Korea", "k_startup_grand_challenge", "K-Startup Grand Challenge (Accelerator)", "HIGH-UPSIDE COMPETITION",
     "Government-backed global startup accelerator offering settlement grants, mentorship & D-8-4 points.",
     "Check live cycle grants & Iranian eligibility rules before applying.",
     "ProtoProof / BoundAI pure B&W pitch decks + Toolkit 03",
     ["Confirm active nationality/sanctions eligibility on k-startupgc.org.",
      "Submit focused ProtoProof or BoundAI application backed by live benchmarks."],
     "Always verify prize-payout banking rules for Iranian founders beforehand.",
     "k-startupgc.org"),

    # --- ARMENIA (2) ---
    ("armenia", "Armenia", "bridge_llc_and_ie_residency", "Bridge Hub (LLC / IE Residency)", "SAFETY VALVE #1 -- Low Cost!",
     "Amended Law 'On Foreigners' (eff. Nov 1, 2026): TRC/PR via LLC (AMD 2,000,000 capital) or Individual Entrepreneur (AMD 1,000,000 bank / 60-day turnover). Unified digital portal + quotas.",
     "TRC fee AMD 150,000 (+5,950 card); PR AMD 250,000 (+5,950 card). Leaves majority of USD 30,000 intact!",
     "Clean passports, entity docs, USD 30k lawful source trail",
     ["Confirm Armenian bank KYC acceptance for Iranian passports BEFORE moving.",
      "Check annual residency quota under the unified electronic portal.",
      "Register LLC or IE, fund capital basis, obtain TRC/PR card, and keep spotless tax books."],
     "10-year special residency status was abolished Nov 1, 2026; verify live quotas before relocating.",
     "migration.e-gov.am | e-register.am"),

    ("armenia", "Armenia", "banking_and_embassy_hub", "Bridge Hub (Banking & Embassy Routing)", "OPERATIONAL ENABLER",
     "Yerevan base providing lawful regional residency, conference travel hub (EU/UAE), and compliant corporate invoicing rails.",
     "Modest living cost; preserves USD 30,000 runway for EU blocked accounts.",
     "Toolkit 03 (compliant ProtoProof consulting)",
     ["Confirm in advance which bank opens accounts for Iranian-citizen TRC holders.",
      "Build 6+ months of clean residency/tax history before attempting third-country EU national-visa filings."],
     "Never assume a short tourist stay qualifies to submit long-term EU national visas in Yerevan.",
     "migration.e-gov.am"),

    # --- TURKIYE (3) ---
    ("turkiye", "Türkiye", "llc_work_and_bridge_hub", "LLC + Work / Tech Bridge Hub", "SAFETY VALVE #2 -- Leaner Than Investor Route",
     "Turkish LLC formation + work/entrepreneur route OR Istanbul/Ankara engineering employment.",
     "Far lower upfront cost than Decision 11994; check mandatory local-hiring ratio rules.",
     "Toolkit 01 / 03",
     ["Evaluate LLC compliance costs (accounting, tax, local-employee ratios) before incorporating.",
      "Retain full DAB FX-conversion records for every capital transfer."],
     "Verify active work-permit quotas and Iranian banking KYC rules in writing.",
     "goc.gov.tr"),

    ("turkiye", "Türkiye", "decision_11994_investor_note", "Decision No. 11994 Investor (INELIGIBLE BUDGET)", "DEFER -- USD 150k/200k Exceeds USD 30k",
     "Presidential Decision No. 11994 (Nov 18, 2026, Gazette 33434): USD 150k (3 yr, hold 18 mo) or USD 200k (5 yr, hold 30 mo) in deposit/debt/REIF-VCIF/BES (excludes real estate).",
     "USD 150k-200k (far exceeds USD 30,000); grants NO work right & NO citizenship!",
     "Informational advisory only",
     ["Skip on a USD 30,000 budget. Separate from USD 400k/500k CBI routes."],
     "Grants neither local work rights nor Turkish citizenship.",
     "goc.gov.tr"),

    ("turkiye", "Türkiye", "embassy_routing_guide", "Embassy Routing Hub (Estonia / EU / UK)", "CRITICAL LOGISTICS NOTE",
     "Ankara & Istanbul host accredited embassies for Estonia (Ankara), Netherlands, Germany, France, UK & Sweden.",
     "Travel/visa-center expenses only (verify residency prerequisites!).",
     "Relevant EU/UK visa packet",
     ["Confirm in writing whether the target embassy requires 6+ months legal Turkish residency before filing national D-visas.",
      "Use tourist access strictly where officially permitted (e.g., specific non-resident biometrics like Estonia)."],
     "Do NOT travel for a national-visa slot without verifying residency-jurisdiction rules first.",
     "goc.gov.tr | startupestonia.ee"),

    # --- UAE (2) ---
    ("uae", "UAE", "freezone_startup_and_golden", "Free-Zone Startup & Golden Visa", "TIER 2/3 -- High Cost / Strong MENA Market",
     "Free-zone tech company formation (residency visa) + Golden Visa for qualifying specialists/founders.",
     "Annual free-zone license & setup costs consume significant share of USD 30,000 — price carefully!",
     "Dec 28 Q&A Bank Sec. 7 + Toolkit 03",
     ["Obtain written confirmation of Iranian-passport visa issuance & corporate bank KYC BEFORE paying deposits.",
      "Assess enterprise OT/cyber customer pipeline in Dubai/Abu Dhabi honestly."],
     "Strict AML/sanctions onboarding for Iranian nationals across UAE banks.",
     "u.ae"),

    ("uae", "UAE", "job_seeker_and_job_offer", "Job-Seeker (60/90/120d) & Direct Job", "REGIONAL HUB OPTION",
     "Short-term Job-Seeker entry (60/90/120 days) or employer-sponsored UAE residency.",
     "Visa fee + Dubai/Abu Dhabi living costs (verify eligibility).",
     "Toolkit 01 + outbound_dossier_en.pdf",
     ["Target MENA enterprise cyber, cloud, telecom & AI-safety roles.",
      "Verify degree attestation & Iranian-passport visa rules pre-flight."],
     "Never arrive without confirmed visa issuance and clear return buffer.",
     "u.ae"),

    # --- US & CANADA ADVISORY (2) ---
    ("us_canada_advisory", "US & Canada Advisory", "us_pp10998_suspended_advisory", "United States (PP 10998 — SUSPENDED)", "DO NOT RELY FROM IRAN",
     "Presidential Proclamation 10998 (effective Jan 1, 2026; 90 FR 59717) fully suspends immigrant & nonimmigrant visa issuance (F-1, J-1, H-1B, O-1, EB-2 NIW) for Iranian nationals outside the US + USCIS holds (PM-602-0194).",
     "Do not spend application/attorney fees from Iran unless exempt.",
     "Redirect effort to DE / AT / NL / SE / UK / AU!",
     ["Verify only whether you qualify under a narrow statutory exception (e.g., unrestricted dual-national passport, LPR, persecuted minority).",
      "Monitor travel.state.gov passively for policy changes."],
     "Saving months of effort and thousands in non-refundable legal fees.",
     "travel.state.gov"),

    ("us_canada_advisory", "US & Canada Advisory", "canada_suv_paused_and_phd_only", "Canada (SUV PAUSED — PhD / Employer Only)", "NO FOUNDER VISAS CURRENTLY",
     "Federal Start-Up Visa (SUV) paused June 30, 2026 (>10-yr backlog); OINP Entrepreneur revoked (O. Reg. 47/26, May 30, 2026); LMIF replaced 50-200 CRS bonus (Nov 3, 2026).",
     "Only funded university PhDs (study permit) or direct employer sponsorship (GTS) remain viable.",
     "Toolkit 02 (PhD only) / Toolkit 01 (direct employer only)",
     ["Do NOT pay fees to SUV incubator intermediaries while paused.",
      "If targeting Canada, apply strictly to fully funded CS/security PhDs or direct employer-sponsored roles."],
     "Check canada.ca periodically in case the proposed High Impact Start-up Pilot formally launches.",
     "canada.ca"),
]


def tex_esc(s: str) -> str:
    tokens = {
        "\\": "BSLASHTOK",
        "{": "LBRACETOK",
        "}": "RBRACETOK",
        "---": "EMDASHTOK",
        "--": "ENDASHTOK",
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
        "“": "``",
        "”": "''",
        "‘": "`",
        "’": "'",
    }
    out = s
    for k, v in tokens.items():
        out = out.replace(k, v)
    out = out.replace("BSLASHTOK", r"\textbackslash{}")
    out = out.replace("LBRACETOK", r"\{")
    out = out.replace("RBRACETOK", r"\}")
    out = out.replace("EMDASHTOK", "---")
    out = out.replace("ENDASHTOK", "--")
    # Safe break points on long technical strings
    for word in [
        "Sentinel-50-CPS",
        "L3-DOMAIN-PROXY",
        "L3-EMPIRICAL",
        "funding-guide.de",
        "startup_portfolio_2026_12_28",
        "global_startup_committee_qa_and_requirements",
        "a436_zusatz_betreuungszusage_dual-use.docx",
        "nl_facilitator_pitch_onepager.md",
        "libFuzzer+ASan+UBSan",
        "sentinel-cps-qual-v3",
    ]:
        if word in out and "-" in word:
            out = out.replace(word, word.replace("-", r"-\allowbreak "))
        elif word in out and "+" in word:
            out = out.replace(word, word.replace("+", r"+\allowbreak "))
    out = out.replace("/", r"/\allowbreak ")
    out = out.replace("@", r"@\allowbreak ")
    return out


PREAMBLE = (
    r"\documentclass[10pt,a4paper]{article}" + "\n"
    r"\usepackage[T1]{fontenc}" + "\n"
    r"\usepackage[utf8]{inputenc}" + "\n"
    r"\usepackage{lmodern}" + "\n"
    r"\usepackage[a4paper,margin=1.6cm,top=1.7cm,bottom=1.7cm]{geometry}" + "\n"
    r"\usepackage{microtype}" + "\n"
    r"\usepackage{booktabs}" + "\n"
    r"\usepackage{longtable}" + "\n"
    r"\usepackage{array}" + "\n"
    r"\usepackage{enumitem}" + "\n"
    r"\usepackage{parskip}" + "\n"
    r"\usepackage{titlesec}" + "\n"
    r"\usepackage{fancyhdr}" + "\n"
    r"\usepackage[hidelinks]{hyperref}" + "\n"
    r"\titleformat{\section}{\normalsize\bfseries\uppercase}{\thesection.}{0.5em}{}[\titlerule]" + "\n"
    r"\titlespacing*{\section}{0pt}{7pt}{3pt}" + "\n"
    r"\setlist[itemize]{leftmargin=1.35em,itemsep=1.5pt,topsep=1.5pt,parsep=0pt}" + "\n"
    r"\setlist[enumerate]{leftmargin=1.45em,itemsep=1.8pt,topsep=1.5pt,parsep=0pt}" + "\n"
    r"\setlength{\parindent}{0pt}" + "\n"
    r"\setlength{\parskip}{3pt plus 1pt minus 0pt}" + "\n"
    r"\setlength{\tabcolsep}{4pt}" + "\n"
    r"\renewcommand{\arraystretch}{1.14}" + "\n"
    r"\emergencystretch=2em" + "\n"
    r"\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}" + "\n"
    r"\pagestyle{fancy}" + "\n"
    r"\fancyhf{}" + "\n"
    r"\fancyfoot[L]{\footnotesize Blackbox Sentinel / Aryorithm --- Pure B\&W 2D Country $\times$ Topic Matrix (Date-Free)}" + "\n"
    r"\fancyfoot[R]{\footnotesize Page \thepage}" + "\n"
    r"\renewcommand{\headrulewidth}{0.4pt}" + "\n"
    r"\renewcommand{\footrulewidth}{0.4pt}" + "\n"
)


def compile_sheet(stem: str, tex: str, dest_pdf: Path):
    tf = BUILD_DIR / f"{stem}.tex"
    tf.write_text(tex, encoding="utf-8")
    for _ in range(2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{stem}.tex"],
            cwd=BUILD_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if res.returncode != 0:
            raise RuntimeError(f"pdflatex failed on {stem}.tex — check {BUILD_DIR / (stem + '.log')}")
    dest_pdf.write_bytes((BUILD_DIR / f"{stem}.pdf").read_bytes())
    log = (BUILD_DIR / f"{stem}.log").read_text(encoding="utf-8", errors="ignore")
    severe = [ln for ln in log.splitlines() if re.search(r"Overfull \\hbox \([1-9][0-9]+\.|Error|Undefined control|Missing character", ln)]
    minor = [ln for ln in log.splitlines() if re.search(r"Overfull \\hbox \([0-9]+\.", ln)]
    return len(minor), len(severe)


audit = []
total = len(MATRIX) + 1

for idx, row in enumerate(MATRIX, 1):
    c_dir, c_lbl, t_slug, t_lbl, verdict, permit_rule, cost_rule, kit_ref, steps, caution, portal = row
    out_folder = ROOT / c_dir
    out_folder.mkdir(parents=True, exist_ok=True)
    stem = f"{c_dir}__{t_slug}"

    md_lines = [
        f"# {c_lbl} — {t_lbl}",
        "",
        f"**Verdict:** {verdict}  ",
        f"**Profile Anchor:** {PROFILE}  ",
        f"**Author:** Kamran Saberifard, Mehr Astan University, Iran  ",
        "",
        "## 1. Permit / Program Rule Summary",
        permit_rule,
        "",
        "## 2. Cost, Capital & Financial Thresholds",
        cost_rule,
        "",
        "## 3. Step-by-Step Action Checklist (Date-Free)",
    ]
    for si, s in enumerate(steps, 1):
        md_lines.append(f"{si}. {s}")
    md_lines += [
        "",
        "## 4. Recommended Ecosystem Assets & Reusable Toolkit",
        f"* **Toolkit / Reference:** {kit_ref}",
        f"* **Defensive Proof Points:** {ASSETS_DEF}",
        "",
        "## 5. Key Caution, Trap & Iran Compliance Note",
        caution,
        "",
        "## 6. Official Portal(s) to Confirm on Filing Day",
        portal,
        "",
    ]
    (out_folder / f"{t_slug}.md").write_text("\n".join(md_lines), encoding="utf-8")

    tex_body = (
        PREAMBLE
        + r"\fancyhead[L]{\footnotesize\textsc{" + tex_esc(f"{c_lbl} -- {t_lbl}") + r"}}" + "\n"
        + r"\fancyhead[R]{\footnotesize\textsc{Kamran Saberifard}}" + "\n"
        + r"\begin{document}" + "\n"
        + r"\begin{center}" + "\n"
        + r"  {\Large\bfseries " + tex_esc(f"{c_lbl}: {t_lbl}") + r"}\\[3pt]" + "\n"
        + r"  \rule{\textwidth}{0.9pt}\\[2pt]" + "\n"
        + r"  \small\textbf{Verdict:} " + tex_esc(verdict) + r"\\[2pt]" + "\n"
        + r"  \rule{\textwidth}{0.4pt}" + "\n"
        + r"\end{center}" + "\n"
        + r"\noindent\fbox{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule\relax}{\footnotesize\textbf{Profile Anchor:} "
        + tex_esc(PROFILE)
        + r". Strategic guide (not legal advice); verify live official portals prior to filing.}}" + "\n"
        + r"\section{Permit / Program Summary}" + "\n" + tex_esc(permit_rule) + "\n"
        + r"\section{Cost, Capital \& Thresholds}" + "\n" + tex_esc(cost_rule) + "\n"
        + r"\section{Step-by-Step Action Checklist (Date-Free)}" + "\n"
        + r"\begin{enumerate}" + "\n"
        + "\n".join(r"  \item " + tex_esc(s) for s in steps) + "\n"
        + r"\end{enumerate}" + "\n"
        + r"\section{Ecosystem Assets \& Reusable Toolkit}" + "\n"
        + r"\begin{itemize}" + "\n"
        + r"  \item \textbf{Toolkit / Reference:} " + tex_esc(kit_ref) + "\n"
        + r"  \item \textbf{Defensive Proof Points:} " + tex_esc(ASSETS_DEF) + "\n"
        + r"\end{itemize}" + "\n"
        + r"\section{Caution, Trap \& Iran Compliance Note}" + "\n" + tex_esc(caution) + "\n"
        + r"\section{Official Portal(s) to Confirm on Filing Day}" + "\n" + tex_esc(portal) + "\n"
        + r"\end{document}" + "\n"
    )
    mn, sv = compile_sheet(stem, tex_body, out_folder / f"{t_slug}.pdf")
    audit.append((f"{c_dir}/{t_slug}.pdf", mn, sv))
    if idx % 10 == 0 or idx == len(MATRIX):
        print(f"  Compiled {idx}/{len(MATRIX)} playbooks...")

# Build Master 2D Matrix Index (longtable cleanly wrapped)
idx_md = [
    "# Master 2D Relocation Matrix Index (69 Country x Topic Playbooks)",
    "",
    f"**Total Artifacts:** {len(MATRIX)} individual `(Country, Topic)` playbooks + this index = **{total} `.md` + {total} `.pdf` ({total*2} files total)**.  ",
    f"**Profile Anchor:** {PROFILE}  ",
    "**Startup Q&A Canonical Source:** `../../startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.{md,pdf}`  ",
    "",
    "| Country | Topic Playbook | Verdict | Relative Path |",
    "| :--- | :--- | :--- | :--- |",
]
idx_rows_tex = []
for c_dir, c_lbl, t_slug, t_lbl, verdict, *_ in MATRIX:
    rel = f"{c_dir}/{t_slug}"
    idx_md.append(f"| **{c_lbl}** | {t_lbl} | {verdict} | `{rel}.{{md,pdf}}` |")
    idx_rows_tex.append(
        tex_esc(c_lbl) + " & " + tex_esc(t_lbl) + " & " + tex_esc(verdict) + " & " + r"\texttt{" + tex_esc(rel) + r"}" + r" \\"
    )

(ROOT / "00_2d_matrix_index.md").write_text("\n".join(idx_md) + "\n", encoding="utf-8")

idx_tex = (
    PREAMBLE
    + r"\fancyhead[L]{\footnotesize\textsc{Master 2D Country $\times$ Topic Relocation Matrix Index}}" + "\n"
    + r"\fancyhead[R]{\footnotesize\textsc{69 Playbooks + Index}}" + "\n"
    + r"\begin{document}" + "\n"
    + r"\begin{center}" + "\n"
    + r"  {\Large\bfseries Master 2D Relocation Matrix Index}\\[2pt]" + "\n"
    + r"  {\small 19 Country / Advisory Folders $\rightarrow$ 69 Individual Playbooks + Index (70 MD + 70 PDF = 140 Files)}\\[3pt]" + "\n"
    + r"  \rule{\textwidth}{0.9pt}\\[2pt]" + "\n"
    + r"  \footnotesize\textbf{Profile Anchor:} " + tex_esc(PROFILE) + r"\\[2pt]" + "\n"
    + r"  \rule{\textwidth}{0.4pt}" + "\n"
    + r"\end{center}" + "\n"
    + r"\begingroup\setlength{\parskip}{0pt}\footnotesize" + "\n"
    + r"\begin{longtable}{L{2.5cm} L{4.2cm} L{3.9cm} L{5.6cm}}" + "\n"
    + r"\toprule" + "\n"
    + r"\textbf{Country} & \textbf{Topic Playbook} & \textbf{Verdict} & \textbf{Relative Stem (.md / .pdf)} \\" + "\n"
    + r"\midrule" + "\n"
    + r"\endfirsthead" + "\n"
    + r"\toprule" + "\n"
    + r"\textbf{Country} & \textbf{Topic Playbook} & \textbf{Verdict} & \textbf{Relative Stem (.md / .pdf)} \\" + "\n"
    + r"\midrule" + "\n"
    + r"\endhead" + "\n"
    + "\n".join(idx_rows_tex) + "\n"
    + r"\bottomrule" + "\n"
    + r"\end{longtable}" + "\n"
    + r"\endgroup" + "\n"
    + r"\end{document}" + "\n"
)
mn, sv = compile_sheet("00_2d_matrix_index", idx_tex, ROOT / "00_2d_matrix_index.pdf")
audit.append(("00_2d_matrix_index.pdf", mn, sv))

sev_total = sum(s for _, _, s in audit)
any_minor = [(p, m, s) for p, m, s in audit if m or s]
print(f"\nDONE: Generated {len(audit)} MD + {len(audit)} PDF ({len(audit)*2} files total).")
if not any_minor:
    print("AUDIT: ALL 70 PDFs 100% CLEAN (0 overfull, 0 errors, 0 missing chars).")
else:
    print(f"AUDIT: {len(any_minor)} PDF(s) with notices (severe>10pt/err={sev_total}):")
    for p, m, s in any_minor[:25]:
        print(f"  {p}: minor={m}, severe={s}")
sys.exit(0)
