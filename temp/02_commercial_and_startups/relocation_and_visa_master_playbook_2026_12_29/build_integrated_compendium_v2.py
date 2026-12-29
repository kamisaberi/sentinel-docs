#!/usr/bin/env python3
"""
Expanded V2 Master Integrated Mobility Compendium Builder.
Produces:
  MASTER_INTEGRATED_MOBILITY_COMPENDIUM_V2_EXPANDED_2026_12_29.md
  MASTER_INTEGRATED_MOBILITY_COMPENDIUM_V2_EXPANDED_2026_12_29.pdf
Leaves v1 and all standalone source files completely untouched.
"""
from pathlib import Path
import re
import subprocess
import sys

BASE = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29")
TK = BASE / "reusable_application_toolkit"
MX = BASE / "country_topic_matrix"
MX_TEX = MX / "_tex_build"
BUILD = BASE / "_integrated_v2_build"
BUILD.mkdir(parents=True, exist_ok=True)

OUT_MD = BASE / "MASTER_INTEGRATED_MOBILITY_COMPENDIUM_V2_EXPANDED_2026_12_29.md"
OUT_PDF = BASE / "MASTER_INTEGRATED_MOBILITY_COMPENDIUM_V2_EXPANDED_2026_12_29.pdf"

PART_ITEMS = [
    (
        "Part I -- Core Strategic Playbooks (Volumes 1--4)",
        "Part I: Core Strategic Playbooks",
        [
            ("Volume 1: Master Relocation & Visa Playbook", BASE / "relocation_and_visa_master_playbook_2026_12_29.md", BASE / "main.tex"),
            ("Volume 2: 12 Non-Startup Alternative Pathways", BASE / "alternative_relocation_pathways_vol2_2026_12_29.md", BASE / "vol2_main.tex"),
            ("Volume 3: Personalized DACH Execution Plan", BASE / "dach_execution_plan_vol3_2026_12_29.md", BASE / "vol3_main.tex"),
            ("Volume 4: Verified Targets, Urgent Scholarships & Master Index", BASE / "verified_targets_and_scholarship_kit_vol4_2026_12_29.md", BASE / "vol4_main.tex"),
        ],
    ),
    (
        "Part II -- Standalone 2-Page Defensive Technical Dossiers",
        "Part II: Technical Dossiers",
        [
            ("English Technical Dossier (2 pp.)", BASE / "outbound_dossier_en_2026_12_29.md", BASE / "dossier_en.tex"),
            ("German B2 Technical Dossier (2 pp.)", BASE / "outbound_dossier_de_2026_12_29.md", BASE / "dossier_de.tex"),
        ],
    ),
    (
        "Part III -- Date-Free Reusable Application Vault",
        "Part III: Reusable Application Vault",
        [
            ("Toolkit 01: Jobs, Cover Letters, Outreach & Chancenkarte", TK / "01_job_and_chancenkarte_kit.md", TK / "kit01.tex"),
            ("Toolkit 02: PhD, RSE, Scholarships & Referee Drafts", TK / "02_phd_rse_and_scholarship_kit.md", TK / "kit02.tex"),
            ("Toolkit 03: Co-Founder Brief, Freelance LOI & Audits", TK / "03_cofounder_freelance_and_advisory_kit.md", TK / "kit03.tex"),
        ],
    ),
]

COUNTRY_ORDER = [
    ("germany", "Germany"),
    ("austria", "Austria"),
    ("netherlands", "Netherlands"),
    ("sweden", "Sweden"),
    ("finland", "Finland"),
    ("france", "France"),
    ("estonia", "Estonia"),
    ("united_kingdom", "United Kingdom"),
    ("hungary", "Hungary"),
    ("spain", "Spain"),
    ("italy", "Italy"),
    ("portugal", "Portugal"),
    ("australia", "Australia"),
    ("japan", "Japan"),
    ("south_korea", "South Korea"),
    ("armenia", "Armenia"),
    ("turkiye", "Türkiye"),
    ("uae", "UAE"),
    ("us_canada_advisory", "US & Canada Advisory"),
]

# Country Strategic Briefs: (fit_summary, hubs, sequence, mistakes)
COUNTRY_BRIEFS = {
    "germany": (
        "Germany is your single highest-probability, highest-ROI destination. Your German B2 removes the primary hiring barrier across Mittelstand OT, embedded, automotive, and reliability engineering teams, satisfies the B1 threshold for 21-month Permanent Residency (Niederlassungserlaubnis) after an EU Blue Card, and scores +3 points on the Chancenkarte (§20b). Your USD 30,000 (~EUR 28,098) comfortably covers the EUR 13,092 blocked account while preserving ~EUR 14,700 (~USD 15,700) in liquid reserve.",
        "Munich (Fraunhofer AISEC, Infineon, Siemens, automotive security), Darmstadt (Fraunhofer SIT, TU Darmstadt), Bochum (MPI-SP, Ruhr Univ.), Saarbrücken (CISPA, DFKI), Berlin & Hamburg (cloud-native, observability, startups), Stuttgart & Karlsruhe (Bosch, KIT, embedded systems).",
        "Option A: Chancenkarte (§20a) -> On-site interviews / 2-wk trials -> EU Blue Card (§18g, EUR 48,108.60) -> PR in 21 months. Option B: Direct remote interview -> EU Blue Card or PhD (§18d / TV-L E13) with EUR 0 blocked account.",
        "(1) Wiring EUR 13,092 before verifying Iranian-passport onboarding with the blocked-account provider; (2) Waiting for M.Sc. defense before checking anabin / filing ZAB with your completed B.Sc.; (3) Ignoring Mittelstand German-speaking roles where B2 German cuts competition dramatically.",
    ),
    "austria": (
        "Austria is an exceptional direct-offer companion to Germany because B2 German unlocks nearly every domestic Vienna, Graz, and Linz team. Critically, Austria's Red-White-Red Shortage Occupation Card (55/90 pts) is far easier than its 6-month Job-Seeker Visa (70/100 pts, where ALL languages are capped at 10 pts total). However, Austria's Startup Card requires EUR 30,000 company capital — currently ~EUR 1,900 above your USD 30,000 reserve.",
        "Vienna (TU Wien Security & Privacy, SBA Research, Siemens Austria, TTTech, cloud/OT hubs), Graz (TU Graz, CYBERSURE partner, AVL, Infineon Graz), Linz (JKU, industrial automation).",
        "German/English job offer -> RWR Shortage Occupation (55/90: 30 degree + 15 DE B1 + 10 EN B1) -> RWR Plus -> Long-term EU residency. Parallel: Funded PhD/RSE Researcher permit at TU Wien / SBA / TU Graz.",
        "(1) Paying the EUR 195 Cat. D Job-Seeker fee without verifying the 10-point language cap; (2) Pursuing the EUR 30,000 Startup Card on a USD 30,000 budget with zero living cushion; (3) Omitting employer-signed Arbeitgebererklärung details.",
    ),
    "netherlands": (
        "The Netherlands offers a world-class English-speaking observability, semiconductor, and industrial-cyber market reinforced by the Dutch Cybersecurity Act (Cyberbeveiligingswet, NIS2 transposition, effective Aug 2026). Because you are 35+, avoid the age-30+ HSM cliff (EUR 6,168/mo) by targeting the 2027 EU Blue Card recent-graduate threshold (EUR 4,935/mo, valid within 3 yrs of your M.Sc.). Expect formal research-security screening for sensitive academic roles.",
        "Delft (TU Delft, YES!Delft), Eindhoven (TU/e, NXP, ASML ecosystem, High Tech Campus), Amsterdam (cloud-native, fintech, Antler NL, AI safety), Enschede (Univ. of Twente), Leiden & Utrecht.",
        "Direct offer -> EU Blue Card recent-grad (EUR 4,935/mo) OR Salaried PhD/RSE -> 5-yr PR. Startup alternative requires RVO facilitator + EUR 21,201/yr inside a Dutch bank account (tight solo on USD 30,000).",
        "(1) Confusing US-only DAFT (EUR 4,500) with general ZZP eligibility; (2) Submitting facilitator pitches containing placeholder co-founder names or dummy leases; (3) Underestimating Dutch knowledge-security review lead times for Iranian nationals.",
    ),
    "sweden": (
        "Sweden is your #1 non-German enter-first backup. Its 9-month Advanced-Degree Job-Seeker / Business Exploration Permit requires SEK 117,000 (~EUR 10,416 / USD 11,121 at EUR/SEK 11.23), leaving ~USD 18,880 untouched — while letting you interview in person across Stockholm, Gothenburg, and Lund or explore founding a startup once your M.Sc. is completed.",
        "Stockholm (KTH, CYBERSURE partner, Ericsson, Spotify/cloud ecosystem, Kista), Gothenburg (Chalmers, Volvo/automotive safety), Lund & Linköping (embedded, telecom, security).",
        "Complete & validate M.Sc. -> 9-month Job-Seeker Permit (~150d processing) -> In-person interviews -> Work Permit or Salaried PhD -> Long-term residency.",
        "(1) Working for pay while on the search permit (prohibited); (2) Applying before official degree validation paperwork is ready; (3) Failing to budget the ~150-day Migrationsverket processing lead time.",
    ),
    "finland": (
        "Finland hosts one of Europe's fastest startup permits (~2 weeks typical at Migri after a free Business Finland Eligibility Statement), alongside top English-speaking cyber research at Aalto University. However, solo founders are strictly ineligible — making co-founder matching (Topic 05) mandatory for the startup route.",
        "Helsinki / Espoo (Aalto University, CYBERSURE partner, SSH, WithSecure, Nokia, Maria 01), Tampere (embedded/industrial), Oulu (6G/telecom/wireless security).",
        "Startup route: Recruit co-founder (>=2 founders, >=60% equity) -> Business Finland -> Migri (~2 wks) -> 2-yr permit. Solo route: Funded PhD/RSE or Specialist Work Permit.",
        "(1) Applying solo to Business Finland; (2) Treating informal handshake equity splits as compliant instead of formal vesting docs; (3) Overlooking biometrics mission scheduling.",
    ),
    "france": (
        "France provides one of Europe's strongest multi-year stability permits: the Talent card (formerly Passeport Talent, Decree 2025-539) grants up to 4 years with unrestricted spouse work rights. Talent - Chercheur (Art. L421-14 CESEDA) is exempt from employee salary thresholds, and the Innovative Economic Project incubator route avoids the EUR 30,000 Business Creator capital rule.",
        "Paris / Saclay (Inria, CNRS, Station F, CEA, cyber-defense-adjacent commercial startups), Sophia Antipolis / Nice (EURECOM, telecom/cloud), Toulouse (industrial/embedded systems), Lyon, Rennes & Lorient (UBS, CYBERUS).",
        "Academic route: Signed convention d'accueil (Cerfa 16079*03) -> Talent - Chercheur (4 yrs). Startup route: Recognized incubator endorsement -> Talent - Porteur de Projet. Industry: Talent Employee (EUR 39,582 / EUR 59,373).",
        "(1) Spending time on France Excellence Eiffel if born before its strict age cutoffs (Master's Mar 31, 1997; PhD Mar 31, 1991); (2) Confusing Innovative Project with EUR 30k Business Creator; (3) Assuming CYBERUS waivers include full monthly living stipends.",
    ),
    "estonia": (
        "Estonia delivers rapid digital governance, English-friendly cyber employers, and a free 10-working-day Startup Committee review. Because Estonia maintains no embassy in Tehran, plan accredited-mission travel (Ankara, Abu Dhabi, or Tbilisi) cleanly. The Startup Committee increasingly expects MVP, traction/revenue, and a balanced team.",
        "Tallinn (TalTech, Cybernetica, Guardtime, Bolt/Wise tech ecosystem, Startup Estonia), Tartu (University of Tartu, CYBERSURE partner).",
        "Startup route: MVP + initial ProtoProof pilots + team -> Committee approval -> D-visa/TRP at Ankara/Abu Dhabi/Tbilisi. Direct job: Work in Estonia -> Specialist TRP.",
        "(1) Submitting a pure idea-stage deck without traction or team; (2) Booking travel before verifying accredited embassy jurisdiction; (3) Confusing e-Residency with physical residency or visa rights.",
    ),
    "united_kingdom": (
        "The UK offers Europe's highest-autonomy visa — Global Talent (no sponsor, no job offer, no salary floor, ILR in 3 or 5 years) — as a prime 6-18 month target once peer-reviewed acceptances and external referees mature. Short-term entry via Innovator Founder or PhD carries rigorous AML source-of-funds vetting (INNF 6.3(b)) and mandatory ATAS clearance.",
        "London (Imperial, UCL, Tech Nation ecosystem, observability & AI safety), Cambridge & Oxford (systems/formal methods), Edinburgh & Bristol (cyber/trustworthy AI), Southampton.",
        "Build accepted papers + OSS PRs + 3 independent external referees -> Author Tech Nation / Royal Society endorsement personally (NO AI prose!) -> GTV -> ILR in 3/5 years.",
        "(1) Using AI to draft ANY portion of a Tech Nation application (strict ban); (2) Applying to Innovator Founder without spotless AML source-of-funds documentation; (3) Ignoring ATAS clearance lead times on sensitive PhDs.",
    ),
    "hungary": (
        "Hungary stands out as a fast, zero-tuition, zero-fee European gateway with NO upper age limit on Stipendium Hungaricum (minimum age 18+). Iran's official sending partner is confirmed active (Embassy of Iran in Hungary, bud.consulate@mfa.gov.ir). Keeps your entire USD 30,000 intact while giving you EU presence and academic momentum.",
        "Budapest (BME, ELTE, Bosch/Ericsson/Nokia/SAP/Siemens engineering hubs), Szeged, Debrecen & Györ.",
        "Confirm sending-partner nomination -> Submit SH dossier (EUR 0 fee) -> Study/PhD in Hungary -> Build EU publications & network -> Transition to DACH/EU work permit or PhD.",
        "(1) Ignoring sending-partner nomination rules (missing nomination causes auto-rejection); (2) Skipping verification of second-Master's vs. doctoral degree-level rules; (3) Mistaking White Card DNV for a PR-accruing permit.",
    ),
    "spain": (
        "Spain offers Europe's strongest remote-income pathway: the Digital Nomad Visa under Law 14/2013 / 28/2022 delivers a 3-year in-country UGE-CE permit (20 working days) with optional Beckham Law flat 24% taxation for remote employees once compliant income reaches EUR 3,000.67/month (RD 1013/2026).",
        "Madrid (IMDEA Software/Networks, UPM, enterprise cloud/telecom), Barcelona (UPC, BSC, startup/AI ecosystem), Valencia & Málaga.",
        "Build clean remote income >=EUR 3,000.67/mo (post-bridge if needed) -> Legalized criminal-record + degree/experience docs -> 3-yr DNV -> 5-yr PR.",
        "(1) Attempting to use non-compliant/borrowed payment accounts; (2) Underestimating non-Hague consular legalization lead time from Iran; (3) Ignoring tax-residency planning before enrolling in Beckham Law.",
    ),
    "italy": (
        "Italy combines low-cash public-university entry (regional DSU/EDISU income-based scholarships) with Europe's lowest statutory Digital Nomad Visa floor (~EUR 24,789-28,000/yr, no annual quota under Art. 27-quater). Popular among Iranian graduates who start document legalization early.",
        "Milan (Politecnico di Milano, fintech/cloud/cyber), Turin (Politecnico di Torino, automotive/embedded), Trento (strong formal/security labs), Rome (Sapienza), Bologna & Padova.",
        "Academic route: DSU/PhD -> Legalized docs -> Entry -> Convert to work permit/Blue Card. Remote route: 6+ mo compliant remote contracts -> Art. 27-quater DNV -> 5-yr PR.",
        "(1) Picking quota-bound Lavoro Autonomo instead of quota-free DNV; (2) Missing early family-income translation deadlines for DSU; (3) Underestimating Milan/Rome housing costs vs. stipends.",
    ),
    "portugal": (
        "Approach Portugal selectively: its old general Job-Seeker Visa terminated October 23, 2025 (Lei n.º 61/2025) and replacement Art. 57-A remains unavailable at consulates pending ministerial Portaria. Viable routes are the D8 Digital Nomad Residency Visa (EUR 3,680/mo + ~EUR 11,040 savings), FCT/university PhDs, or Startup Visa (see canonical Dec 28 Q&A).",
        "Lisbon (IST, INESC-ID, Web Summit tech hub), Porto (FEUP), Braga (INESC TEC), Coimbra.",
        "Build clean remote income >=EUR 3,680/mo -> Residency D8 (NOT Temporary-Stay!) -> AIMA card -> 5-yr PR pathway. Canonical Startup Visa details reside in Dec 28 Q&A Section 4.",
        "(1) Waiting around for the closed Job-Seeker Visa; (2) Selecting Temporary-Stay D8 instead of Residency D8 (zero PR credit!); (3) Ignoring current AIMA appointment backlog timelines.",
    ),
    "australia": (
        "Australia's National Innovation Visa (Subclass 858) is a crown-jewel medium-term target at age 35+: it grants DIRECT Permanent Residency with NO age cap, NO points test, NO employer sponsor, and explicit priority for AI, cybersecurity, and critical technologies (3,500 cap, A$6,235). Contrast this with skilled points visas (189/190/491), which carry a strict age ceiling of 45.",
        "Sydney (UNSW, USyd, Macquarie, enterprise cyber), Melbourne (Univ. of Melbourne, Monash, CSIRO/Data61), Canberra (ANU, critical-tech research), Brisbane (QUT).",
        "Publish peer-reviewed papers + accumulate global citations/OSS impact -> Secure Form 1000 nominator -> Submit EOI -> Invitation -> Direct Subclass 858 PR.",
        "(1) Submitting an EOI before achieving verifiable international standing or securing a credible Form 1000 nominator; (2) Ignoring the hard age-45 cutoff on Subclasses 189/190/491.",
    ),
    "japan": (
        "Japan maintains one of the most predictable, historically accessible visa records for Iranian computer engineers — both via the fully funded MEXT Research Student Scholarship (JPY 143k-145k/mo + tuition + flights) and direct IT engineering hiring in Tokyo.",
        "Tokyo (UTokyo, Tokyo Tech / Institute of Science Tokyo, English-first C++/systems/security companies), Osaka, Kyoto, Sendai (Tohoku), Tsukuba.",
        "Academic: MEXT Embassy Recommendation (~Apr-May window) -> Research student -> Master's/PhD -> Work/PR. Direct IT: English-first offer -> CoE -> Engineer visa.",
        "(1) Targeting the discontinued general MEXT university-recommendation track instead of Embassy / special-selection programs; (2) Ignoring Japanese language study (JLPT N3/N2 multiplies offers dramatically).",
    ),
    "south_korea": (
        "South Korea is uniquely valuable because its D-8-4 Technology Startup Visa replaces cash capital minimums with intellectual-property and course points (60/300 pts via patents, utility models, designs, OECD IP, awards, or OASIS courses). Verify Iranian banking KYC carefully before relocating.",
        "Seoul & Pangyo Techno Valley (cloud, cyber, startups), Daejeon (KAIST, ETRI), Pohang (POSTECH), Suwon (automotive/embedded).",
        "Build patent specs / enter K-Startup Grand Challenge -> Enter via D-10-2 or grad study -> Complete in-country OASIS courses -> Accumulate >=60/300 pts -> D-8-4.",
        "(1) Assuming OASIS courses can be completed remotely from Iran (physical legal stay required); (2) Overlooking GKS age limits; (3) Ignoring pre-move bank KYC verification.",
    ),
    "armenia": (
        "Armenia is your #1 low-cost, fast-exit regional bridge hub. Under the amended Law 'On Foreigners' (effective Nov 1, 2026), an LLC (AMD 2M capital) or Individual Entrepreneur (AMD 1M bank / 60-day turnover) unlocks temporary/permanent residency while keeping most of your USD 30,000 intact for subsequent EU blocked accounts.",
        "Yerevan (growing engineering hub, international airport linking to UAE/EU, major banks and tech service ecosystem).",
        "Verify bank KYC for Iranian passports pre-move -> Check portal quotas -> Register LLC/IE -> Obtain TRC/PR card -> Operate compliant invoices & prepare onward EU/UK filings.",
        "(1) Expecting the abolished 10-year special residency status; (2) Relocating without confirming written bank KYC onboarding; (3) Assuming a tourist stay qualifies for third-country EU national-visa submissions.",
    ),
    "turkiye": (
        "Türkiye serves primarily as a major embassy, transit, and regional tech hub (hosting accredited missions for Estonia, NL, DE, FR, UK, and Sweden). Decision No. 11994 (USD 150k/200k non-working residency) far exceeds your USD 30,000 reserve; only leaner LLC/employment or compliant short-term logistics make sense on your current budget.",
        "Istanbul (tech/fintech/cyber hub, consulates), Ankara (Estonia Embassy, defense/embedded/academic hubs), Izmir.",
        "Use short-term stays ONLY where accredited missions permit non-resident biometrics (confirm in writing!), or evaluate compliant LLC + work permit with full DAB FX records.",
        "(1) Misreading Decision 11994 as granting work rights or citizenship; (2) Flying for a long-term national-visa slot without verifying 6-month residency jurisdiction rules; (3) Losing DAB FX-conversion certificates.",
    ),
    "uae": (
        "The UAE offers strong MENA enterprise OT/cyber market demand, rapid transit, and accredited embassy access, but free-zone setup, license renewals, and Dubai/Abu Dhabi living costs consume a large share of USD 30,000 — and banks enforce strict AML/sanctions onboarding for Iranian nationals.",
        "Dubai (Internet City, DMCC, IFZA, DIFC ecosystems), Abu Dhabi (Hub71, critical-infrastructure & telecom sector).",
        "Price full 12-month license + living + visa + return buffer -> Confirm Iranian-passport visa & corporate bank KYC in writing BEFORE wiring deposits -> Target MENA clients/jobs.",
        "(1) Paying non-refundable free-zone deposits before confirming bank KYC and visa issuance; (2) Arriving on a job-seeker visa without a firm living/return cash cushion.",
    ),
    "us_canada_advisory": (
        "This advisory explicitly protects your time and capital by separating closed/suspended North American routes from realistic destinations. Do NOT invest application or attorney fees in direct US visas from Iran (PP 10998) or Canadian founder visas (SUV paused June 30, 2026) until statutes formally change.",
        "US: Monitor travel.state.gov passively (exempt dual nationals/statutory exceptions only). Canada: Funded universities only (Toronto, Waterloo, UBC, McGill, SFU, Alberta) or direct GTS employers.",
        "Redirect 95% of immediate relocation bandwidth to Germany, Austria, Netherlands, Sweden, Finland, France, Hungary (SH), CYBERSURE EMJM, UK GTV (medium-term), Australia 858 (medium-term), and Japan.",
        "(1) Paying intermediaries claiming 'backdoor' US/Canada SUV filings; (2) Relying on outdated pre-2026 immigration blogs citing closed programs.",
    ),
}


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
        "·": r"$\cdot$",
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
    for word in [
        "Sentinel-50-CPS",
        "L3-DOMAIN-PROXY",
        "L3-EMPIRICAL",
        "funding-guide.de",
        "libFuzzer+ASan+UBSan",
        "sentinel-cps-qual-v3",
        "aarch64-linux-gnu-g++",
        "cyclonedx-py",
        "Arbeitgebererklärung",
        "Niederlassungserlaubnis",
    ]:
        if word in out and "-" in word:
            out = out.replace(word, word.replace("-", r"-\allowbreak "))
        elif word in out and "+" in word:
            out = out.replace(word, word.replace("+", r"+\allowbreak "))
    out = out.replace("/", r"/\allowbreak ")
    out = out.replace("@", r"@\allowbreak ")
    return out


def make_operational_addendum(c_label: str, t_lbl: str):
    """Context-specific detailed operational guidance appended beneath each of the 69 playbooks."""
    low = t_lbl.lower()
    if "phd" in low or "research" in low:
        bundle = "Academic CV (Toolkit 02), 2-page defensive Research Exposé (Track A/B/C), outbound_dossier_{en,de}.pdf, B.Sc./M.Sc. transcripts, official language certs, 2-3 signed referee letters, factual defensive ATAS/knowledge-security statement."
        signals = "Faculty match citing one concrete recent paper; reproducible benchmark evidence (134.6M fuzz runs, 92/92 CTests, open preprints); transparent disclosure of hardware/L4 gaps."
        fallback = "If no funded PhD offer arrives in one cycle, enter via Germany Chancenkarte (§20a), Sweden 9-mo Job-Seeker, or paid RSE roles and convert to doctoral sponsorship in person."
        effort = "Medium-High (targeted faculty outreach + screening lead time; EUR 0 blocked account once contracted)."
    elif "job offer" in low or "blue card" in low or "rwr shortage" in low or "specialist" in low or "it visa" in low or "e-7" in low or "skilled worker" in low:
        bundle = "ATS EN CV / German B2 Lebenslauf (Toolkit 01), tailored cover letter / Anschreiben, outbound_dossier_{en,de}.pdf, B.Sc./M.Sc. diplomas + anabin/ZAB proof, signed job contract meeting statutory salary floor, employer declaration."
        signals = "Immediate production C++20/eBPF/Rust/fuzzing capability backed by measured latency/RSS (3.3-6.1 ns/pkt, 13.0 MB RSS); German B2 unlocks DACH Mittelstand roles filtered against English-only applicants."
        fallback = "If remote direct offers stall, enter legally via Germany Chancenkarte or Sweden 9-mo Job-Seeker to conduct in-person interviews and permitted trial shifts."
        effort = "Medium (consistent direct outreach to non-defense hiring managers; EUR 0 blocked account)."
    elif "job-seeker" in low or "chancenkarte" in low:
        if "closed" in low or "trap" in low:
            bundle = "Do NOT compile a filing bundle until official replacement statutes and consular checklists open publicly."
            signals = "Formal publication of implementing ministerial Portaria and live consular appointment slots."
            fallback = "Pivot immediately to Germany Chancenkarte (§20a) or Sweden 9-mo Advanced-Degree Job-Seeker."
            effort = "Zero active spend (passive monitoring only)."
        else:
            bundle = "Valid passport, biometric photos, degree + sworn translation + anabin/ZAB proof, official language certs (DE B2 / EN C1), funded blocked account / bank proof, Schengen incoming health insurance (EUR 30,000+), CV, Motivationsschreiben, initial lodging."
            signals = "Clean, complete documentation; pre-verified Iran-passport blocked-account onboarding; concrete job-search plan targeting shortage engineering roles."
            fallback = "If Tehran appointment queues bottleneck travel, evaluate Armenia bridge residency (confirming minimum residency jurisdiction) or direct remote Blue Card / PhD offers."
            effort = "Low-Medium (structured administrative packet; refundable liquidity proof remains your own money)."
    elif "scholarship" in low or "stipendium" in low or "mext" in low or "gks" in low or "cybersure" in low or "cyberus" in low or "dsu" in low:
        bundle = "Academic CV, tailored Motivation Letter & Study Plan (Toolkit 02), transcripts/diplomas (legalized where required), official English certificate, 2-3 signed referee letters, defensive research-safety summary, sending-partner nomination (for SH)."
        signals = "Sharp curriculum alignment, strong quantitative GPA/systems record, open preprints (Zenodo/SSRN), clear civil-reliability motivation, zero missing signatures or portal documents."
        fallback = "Combine up to 3 EMJM consortia with SH, DAAD, MEXT, Italy DSU, and direct salaried PhDs so no single rejection blocks relocation."
        effort = "Medium (document-intensive; keeps entire USD 30,000 reserve intact when fully funded)."
    elif "startup" in low or "founder" in low or "innovator" in low or "challenge" in low or "d-8-4" in low:
        bundle = "Placeholder-free pitch deck (ProtoProof / BoundAI), clean 2-page offer sheet, realistic financial plan (illustrating honest pre-revenue status), IP/equity table, spotless AML source-of-funds dossier, and co-founder agreement (mandatory for Finland)."
        signals = "Evidence of real buyer discovery / pilot LOIs, balanced technical + commercial founding team, transparent beneficial ownership, and defensible technical moat (92/92 CTests, 134.6M fuzz runs)."
        fallback = "Consult canonical global_startup_committee_qa_and_requirements.{md,pdf}. If solo startup funding is tight, enter via Chancenkarte / Blue Card / PhD first and spin out once revenue & co-founder exist."
        effort = "High (endorsement + banking + AML scrutiny; keep canonical Dec 28 Q&A at hand)."
    elif "nomad" in low or "dnv" in low or "white card" in low or "d8" in low or "freelance" in low or "freiberufler" in low or "zzp" in low or "aut" in low or "lavoro" in low:
        bundle = "Clean remote contracts or client LOIs (Toolkit 03), 6-12 months of compliant corporate/personal bank statements, tax/invoice history, degree/experience proof, health insurance, legalized police clearance, lodging proof."
        signals = "Sustainable, lawful, non-sanctioned income exceeding statutory floors (verify tax residency rules and PR eligibility — e.g., Portugal Residency D8, NOT Temporary-Stay D8)."
        fallback = "Build compliant revenue first via lawful bridge residency (Armenia/UAE) before applying to high-floor EU DNVs."
        effort = "Medium (income-gated; strong autonomy once revenue clears threshold)."
    elif "global talent" in low or "858" in low or "189" in low:
        bundle = "Accepted peer-reviewed papers, open-source adoption/citations, 3 independent international reference letters (or Australian Form 1000 nominator), personally authored narrative (NO AI prose for UK Tech Nation!), and verified identity/background docs."
        signals = "Demonstrated international standing beyond internal preprints: peer-reviewed venues, conference talks, OSS maintainer endorsements, and commercial/research adoption."
        fallback = "Use European PhD, RSE, Blue Card, or Chancenkarte first to accumulate the accepted papers, citations, and international referees needed for GTV / AU 858."
        effort = "High / Multi-Stage (6-18 mo evidence building; yields maximal long-term freedom / direct PR)."
    elif "bridge" in low or "banking" in low or "embassy" in low or "free-zone" in low or "investor" in low or "11994" in low:
        bundle = "Passport, lawful source-of-funds golden folder (bank statements, sale/salary/tax proofs), legalized civil/academic documents, written pre-move bank KYC confirmation, entity registration & tax filings, FX/DAB transfer certificates."
        signals = "100% transparent ownership, clean corporate accounting, confirmed Iranian-passport bank onboarding, and verified embassy residency-jurisdiction rules."
        fallback = "Compare Armenia (lowest cost, preserves USD 30k), Türkiye (major embassies; skip USD 150k/200k Decision 11994), and UAE (higher cost/AML scrutiny) strictly on written pre-checks."
        effort = "Low-Medium (fast operational exit; always verify banking & quota rules first)."
    else:
        bundle = "Check official government advisories directly; do not assemble paid filings for suspended/paused categories."
        signals = "Formal statutory repeal, reopening notice, or verified individual exemption (e.g., unrestricted dual passport)."
        fallback = "Redirect 100% of active effort into Tier 1 Germany, Austria, Netherlands Blue Card, Sweden 9-mo, France PhD, Hungary SH, or CYBERSURE EMJM."
        effort = "Minimal (passive monitoring only)."
    return bundle, signals, fallback, effort


def shift_md_headings(text: str, shift: int = 2) -> str:
    out = []
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if not in_fence:
            m = re.match(r"^(#{1,6})\s+(.*)$", line)
            if m:
                level = min(6, len(m.group(1)) + shift)
                out.append("#" * level + " " + m.group(2))
                continue
        out.append(line)
    return "\n".join(out)


def demote_cmd(src: str, cmd: str, fmt_prefix: str, fmt_suffix: str) -> str:
    pat = re.compile(r"\\" + cmd + r"\*?\{")
    out = []
    pos = 0
    while True:
        m = pat.search(src, pos)
        if not m:
            out.append(src[pos:])
            break
        out.append(src[pos:m.start()])
        i = m.end()
        depth = 1
        while i < len(src) and depth > 0:
            ch = src[i]
            if ch == "\\":
                i += 2
                continue
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            i += 1
        title = src[m.end():i - 1]
        out.append(fmt_prefix + title + fmt_suffix)
        pos = i
    return "".join(out)


def extract_tex_body(tex_path: Path) -> str:
    raw = tex_path.read_text(encoding="utf-8")
    m = re.search(r"\\begin\{document\}(.*?)\\end\{document\}", raw, flags=re.S)
    if not m:
        raise ValueError(f"Could not locate document body in {tex_path}")
    body = m.group(1).strip()
    if tex_path.name == "main.tex":
        body = body.replace(r"\texttt{10.5281/zenodo.23598779}", r"\texttt{10.5281/\allowbreak zenodo.23598779}")
        body = body.replace(
            r"\texttt{aarch64-linux-gnu-g++}, \texttt{qemu-aarch64}, \texttt{syft}, and \texttt{cyclonedx-py}",
            r"\texttt{aarch64-\allowbreak linux-\allowbreak gnu-\allowbreak g++}, \texttt{qemu-\allowbreak aarch64}, \texttt{syft}, and \texttt{cyclonedx-\allowbreak py}",
        )
        body = body.replace(r"Funded PhDs (DE/FR/NL/Nordics/AT)", r"Funded PhDs (DE / FR / NL / Nordics / AT)")
    body = demote_cmd(
        body,
        "section",
        "\n\\par\\medskip\\noindent{\\normalsize\\bfseries ",
        "}\\par\\vspace{1.5pt}\\hrule\\vspace{3pt}\\normalsize\n",
    )
    body = demote_cmd(
        body,
        "subsection",
        "\n\\par\\smallskip\\noindent{\\small\\bfseries ",
        "}\\par\\vspace{1.5pt}\\normalsize\n",
    )
    return body


# --- BUILD PART 0: SIX BRAND-NEW DEEP-DIVE OPERATIONAL CHAPTERS ---
PART0_CHAPTERS = [
    (
        "Chapter 0.1 -- Executive Landscape, Financial Runway & Decision Tree",
        [
            ("p", "This expanded manual consolidates strategy, compliance, financing, document legalization, interview preparation, post-arrival settlement, reusable application templates, and 69 individual country-by-topic action sheets into one authoritative volume. Your personal profile fundamentally shapes the winning path: Age 35+ [CONFIRM: 35 / 36-40 / 41+], German B2, English near-C1, M.Sc. Computer Engineering completing, single, and USD 30,000 (~EUR 28,098 at EUR/USD = 1.0677) in liquid savings outside Iran."),
            ("p", "Three structural shifts define the late-2026 international mobility landscape: (1) Direct North American entry from Iran narrowed sharply under US Presidential Proclamation 10998 (suspending F-1, J-1, H-1B, O-1, and EB-2 NIW issuance for Iranian nationals outside the US alongside USCIS holds under PM-602-0194) and Canada's June 30, 2026 Start-Up Visa pause; (2) European cybersecurity resilience demand accelerated under NIS2 / Dutch Cyberbeveiligingswet (Aug 2026), reinforcing commercial hiring for memory-safe C++20, eBPF/XDP, fuzzing, and trustworthy edge-AI engineers; and (3) research-security screening (NL Loket Kennisveiligheid July 2026 guideline, UK ATAS, DAAD a436 dual-use forms) makes strictly defensive, civil-reliability framing essential."),
            ("t", ("L{3.0cm} L{2.7cm} L{2.6cm} L{2.2cm} L{2.4cm} L{3.1cm}",
                   ["Top Route", "Locked / Outlay", "Buffer Left*", "Work Rights", "PR Horizon", "Plan-B Fallback"],
                   [["DE Chancenkarte", "EUR 13,092 + fees", "~USD 15,700", "20 h/wk + trials", "21 mo post-BC", "Extend / SE / PhD"],
                    ["DE / AT Direct Offer", "EUR 0 blocked", "~USD 28,000+", "Full-time", "21 mo (DE B1+)", "Chancenkarte"],
                    ["DE / FR / AT PhD", "EUR 0 blocked", "~USD 28,000+", "Salaried", "4-5 yrs", "RSE / Blue Card"],
                    ["SE 9-Mo Job-Seeker", "SEK 117k (~EUR 10.4k)", "~USD 18,880", "No paid work", "Via conversion", "DE / PhD"],
                    ["HU SH / CYBERSURE", "EUR 0 tuition/fee", "~USD 30,000", "Limited study", "Post-study EU", "DACH Blue Card"],
                    ["NL Blue Card (Grad)", "EUR 0 blocked", "~USD 28,000+", "Full-time", "5 yrs", "DE / SE"],
                    ["AM Bridge Hub", "AMD 1M-2M basis", "Majority intact", "Own entity", "TRC / PR", "EU embassy filing"]])),
            ("p", "*Illustrative planning estimates based on EUR/USD = 1.0677 and EUR/SEK = 11.23 (Dec 29, 2026); excludes personal flights, initial rent deposit, and discretionary living costs. Confirm live statutory fees and FX rates on filing day."),
            ("b", [
                "IF anabin lists your B.Sc. / M.Sc. as H+ and equivalent -> Germany Chancenkarte §18(3) requires ZERO points and no language cert (only EUR 13,092 blocked account + insurance + passport).",
                "IF anabin is incomplete -> File ZAB Zeugnisbewertung (EUR 208) with your completed B.Sc. immediately AND use §20b points (DE B2 +3, shortage +1, EN C1 +1, age 0-2, exp +2/+3).",
                "IF Tehran national-visa queues exceed 4-6 months -> Maintain parallel direct remote PhD/Blue Card outreach AND evaluate Armenia lawful bridge residency (confirming bank KYC first).",
                "IF you hold zero official German B2 certificate paper -> Book the earliest Goethe/telc/OSD/TestDaF B2 sitting immediately — it is your single highest-leverage credential.",
                "IF you secure a clean EU co-founder -> Unlock Finland Startup Permit (>=2 founders / >=60% equity), Dutch banking access, and French incubator tracks.",
                "IF you need zero-cash preservation of USD 30,000 -> Prioritize CYBERSURE EMJM, Stipendium Hungaricum (bud.consulate@mfa.gov.ir), DAAD, Japan MEXT, and salaried EU PhDs.",
            ]),
        ],
    ),
    (
        "Chapter 0.2 -- Iranian Document Legalization, Non-Apostille Chain & Recognition",
        [
            ("p", "CRITICAL REAL-WORLD FACT: Iran is NOT a contracting party to the 1961 Hague Apostille Convention (130 members listed late 2026; non-members include Iran, UAE, Qatar, Kuwait, Iraq, Jordan, and Lebanon). You CANNOT obtain a Hague Apostille for Iranian documents. Every official Persian certificate used abroad must complete the full consular legalization chain."),
            ("n", [
                "Obtain Intact Persian Originals: B.Sc./M.Sc. diplomas (Daneshnameh) + official transcripts (Riz-Nomre), Shenasnameh, National Card (Kart-e Melli), military-service completion/exemption card if requested, marriage/single-status doc, and police clearance (Soe Pishineh).",
                "Police Clearance Timing Rule (Soe Pishineh): Judiciary-licensed translators and Dadgostari typically accept Soe Pishineh for authentication ONLY within 1 to 3 months of issue. Request it immediately before starting legalization — never months early.",
                "Judiciary-Licensed Translation (Dar-ol-Tarjomeh Rasmi): Iranian ministries do NOT stamp original Persian certificates directly. Instead, a Judiciary-licensed translator binds the official English or German translation to a copy of your Persian original.",
                "Ministry of Justice (Dadgostari) Stamp: Authenticates the Judiciary-licensed translator's signature and seal on the bound package.",
                "Ministry of Foreign Affairs (MOFA / Vezarat-e Kharejeh) Stamp: Authenticates Dadgostari's seal for international use.",
                "Destination Embassy Legalization: The embassy in Tehran (or designated visa center) inspects the intact Persian original alongside the stamped bound translation package. Bring original + two photocopy sets to every visa appointment.",
                "Germany Academic Recognition (anabin & ZAB): Look up both your B.Sc. university and Mehr Astan University on anabin.kmk.org (EUR 0). If missing or H+/-, order a ZAB Statement of Comparability (Zeugnisbewertung, EUR 208) using your completed B.Sc. right away — do NOT wait for M.Sc. completion.",
                "Embassy-Specific Rule Check (APS Notice): Always verify directly on teheran.diplo.de whether any document verification or APS-equivalent step applies to your exact visa subclass (never rely on third-party blog summaries).",
            ]),
        ],
    ),
    (
        "Chapter 0.3 -- Financial Engineering, Blocked Accounts, AML & Source-of-Funds Hygiene",
        [
            ("p", "Moving USD 30,000 (~EUR 28,098) cleanly into European visa ecosystems requires disciplined source-of-funds documentation and zero tolerance for grey-market shortcuts. One questionable transfer or borrowed payment account can trigger permanent refusals under UK INNF 6.3(b) or EU bank KYC reviews."),
            ("t", ("L{4.8cm} L{2.8cm} L{2.4cm} L{6.0cm}",
                   ["Germany Chancenkarte Cost Item", "Amount", "Mandatory?", "Key Practical Note"],
                   [["National D-visa fee", "EUR 75", "Yes", "Paid at mission/cashier; non-refundable on refusal."],
                    ["Blocked account (12 x EUR 1,091)", "EUR 13,092", "Conditional", "NOT a fee — stays your money, paid monthly after entry; refunded minus provider fee on refusal."],
                    ["Blocked-account setup fee", "~EUR 89", "Conditional", "Typical private provider one-off fee; verify Iran onboarding first!"],
                    ["anabin lookup", "EUR 0", "Yes", "Mandatory free pre-check before filing."],
                    ["ZAB Zeugnisbewertung", "EUR 208", "If needed", "Required only if degree absent/incomplete on anabin."],
                    ["Incoming Schengen health ins.", "EUR 30k+ cover", "Yes", "Full 12-month duration valid from intended entry."],
                    ["In-Germany conversion fee", "EUR 56-100", "On switch", "Paid at Ausländerbehörde when switching to Blue Card."]])),
            ("p", "Folge-Chancenkarte Bonus: If you secure qualified employment inside Germany while formal recognition finishes, German law allows up to 2 additional years (Folge-Chancenkarte) subject to Bundesagentur für Arbeit approval."),
            ("b", [
                "Source-of-Funds 'Golden Folder': Keep PDF scans + originals proving how your USD 30,000 was legitimately accumulated — bank statements (6-12 months), employment/salary slips, tax filings, notarized property/asset sale deeds, or documented family gift/inheritance agreements.",
                "Pre-Wire Verification Rule: NEVER wire EUR 13,092 (or SEK 117,000 / EUR 21,201) to a European blocked-account provider or free zone before obtaining written confirmation that they accept Iranian-passport applicants and your exact originating bank corridor.",
                "Zero-Tolerance Forbidden Shortcuts: Never rent or borrow someone else's Stripe/Wise/PayPal account, disguise Iranian residence via VPN, falsify client LOIs, use unlicensed crypto mixers to obscure provenance, or sign nominee/straw co-founder agreements.",
                "Illustrative First-Year Liquidity Check: On Chancenkarte (~EUR 13,392 locked/fees), ~EUR 14,700 remains accessible for flights, initial rental deposit (typically 2-3x cold rent Kaution in Germany), moving setup, and cushion — plus permitted 20 h/wk part-time income (Minijob EUR 633/mo; min wage EUR 14.60/hr).",
            ]),
        ],
    ),
    (
        "Chapter 0.4 -- Research-Security, Dual-Use, Export-Control & ATAS Survival Guide",
        [
            ("p", "Because Blackbox Sentinel spans Linux kernel runtime security, autonomous cyber-physical systems, and post-quantum cryptography, applicants residing in Iran MUST manage dual-use perception proactively and truthfully. Never conceal Iran-based affiliations; instead, emphasize the strictly defensive, civilian, open-benchmark nature of the work."),
            ("t", ("L{4.0cm} L{5.7cm} L{6.3cm}",
                   ["Portfolio Area", "High-Friction Framing (Avoid Leading With)", "Accurate Defensive Civil Framing (Lead With)"],
                   [["Parser Security (Paper C v2)", "Exploit discovery, SCADA attack payloads, offensive bypasses", "Memory-safe protocol parsing, Clang ASan/UBSan crash elimination, differential testing vs. TShark/Zeek/Suricata"],
                    ["Live Patching (Track 1)", "Kernel rootkit/evasion hooks, undetectable runtime injection", "Fault-isolated CO-RE eBPF + #![no_std] Rust Wasm3 safe hot-patching without reboot downtime (NIS2/Cbw resilience)"],
                    ["Edge AI (Paper B v2)", "Autonomous weapon/drone target tracking, classified sensing", "Calibrated anomaly detection on public civil benchmarks (ESA OPSSAT-AD), ECE reduction & Wald guard (31 emp. / 69 proxy)"],
                    ["Space/UAV Modules (#5, #15)", "Leading visa/PhD pitch with ccsds-guard telecommand control", "Keep internal for first-stage screening; focus on general reliability benchmarks (Sentinel-50-CPS, CC-BY-4.0)"],
                    ["PQC (OpenSSL 3.5)", "Sovereign cryptographic weapons / interception", "Standardized NIST FIPS 203/204 interoperability and latency profiling using upstream OpenSSL 3.5"]])),
            ("b", [
                "Dutch Knowledge Security (Loket Kennisveiligheid, July 2026 revised guideline): Keep every date, institution, supervisor name, and publication identical across CV, motivation letter, and HR forms. Flagged discrepancies trigger immediate rejection far more often than transparent defensive research.",
                "UK ATAS Clearance: Required for Iranian nationals entering sensitive engineering/cyber PhDs. Submit a crisp, jargon-free 3-5 sentence civilian technical summary (template inside Toolkit 02 Section 6) well before course start.",
                "German DAAD Form a436 (Dual-Use Host Declaration): Share a clean 1-page defensive summary with prospective German hosts so they can complete the institutional declaration accurately without delays.",
            ]),
        ],
    ),
    (
        "Chapter 0.5 -- Complete 15-Question Interview & Visa-Defense Bank",
        [
            ("p", "Use these concise, metric-verified answers across HR screenings, engineering-manager calls, PhD faculty interviews, embassy visa appointments, and co-founder due diligence:"),
            ("n", [
                "HR: 'Tell me about yourself in 60 seconds.' -> I am a defensive systems engineer completing my M.Sc. in Computer Engineering (German B2, English near-C1). I build deterministic C++20/eBPF/Rust Wasm3 runtime safety modules, sanitizer-verified protocol parsers (134.6M zero-crash libFuzzer runs, 3.3-6.1 ns/pkt), and tiny calibrated edge-AI models (100 opset-17 ONNX models, 3.37x lower ECE), all backed by 92/92 automated CTests.",
                "HR: 'What is your work-authorization status?' -> I am a non-EU candidate qualifying directly for Germany's reduced recent-graduate/IT EU Blue Card (EUR 48,108.60), Chancenkarte (§20a), Austria's RWR Shortage Card (55/90 pts), Netherlands Blue Card recent-grad (EUR 4,935/mo), or Sweden's 9-mo Job-Seeker permit.",
                "Eng. Manager: 'How do you guarantee memory safety in nanosecond C++20 parsers?' -> Strict -Werror/-Wpedantic builds, bounds-checked length parsing, zero heap allocation inside hot paths, dictionary-guided Clang 21 libFuzzer + ASan + UBSan (134.6M runs, 0 crashes/UB), and differential cross-checks against TShark/Zeek/Suricata catching 8/33 naive OOB/length-lie faults.",
                "Principal Eng.: 'Share a real, tricky debugging story.' -> Diagnosing two genuine host issues: (1) Ubuntu 26.04 AppArmor blocking TShark from reading hidden dotfiles directly (fixed cleanly by streaming via stdin -r -), and (2) OpenVINO/TBB-linked .so plugins triggering SIGSEGV RC=139 during dlclose() teardown (fixed with RTLD_NODELETE).",
                "Principal Eng.: 'Why Wasm3 + eBPF instead of kernel modules?' -> Kernel modules carry crash/stability risk and reboot/signing friction; CO-RE eBPF plus panic-elided #![no_std] Rust Wasm3 inside a signed .spkg (Ed25519 + 4-way SHA-256 Merkle) delivers safe hot-patching verified across 2.5M libm3.a runs.",
                "ML / AI Eng.: 'How do you validate tiny edge anomaly models honestly?' -> 100 single-file opset-17 [1,32]->[1,32] ONNX models (9.4 KB ea.) verified across 11 public datasets, max |ORT-OV| <= 1.07e-6, ECE cut 3.37x (0.23909->0.07102), and a Theorem 1 Wald sign-consistency guard recovering 6/6 rare hai_86ch pillars (+0.2305 to +0.5384 AUROC), honestly separating 31 L3-EMPIRICAL from 69 L3-DOMAIN-PROXY pillars.",
                "PhD Prof.: 'What is the biggest gap in your current research?' -> Hardware roots of trust and formal SMT/proof verification: my virtualized Ubuntu host lacks physical TPM 2.0, ARM64 boards, SmartNIC/DPU (BlueField-3), Intel TDX/SEV-SNP, Z3/dReal/Lean 4, and standalone zk-STARK provers — exactly the next layer I want to pursue in a funded lab.",
                "PhD Prof.: 'Have your manuscripts been peer-reviewed?' -> State honestly: Zenodo (10.5281/zenodo.23598779) and SSRN (10.2139/ssrn.7753821) are open preprints; Track 1, Paper B v2, Paper C v2, and earlier suites are prepared manuscript submissions — NEVER call an unaccepted draft 'published in IEEE/Elsevier'.",
                "PhD / Scholarship: 'Why this specific lab/program?' -> Always cite two exact faculty papers or curriculum modules bridging your systems foundation to formal verification, hardware security, or European assurance standards.",
                "Embassy Officer (Chancenkarte): 'How will you support yourself without a job?' -> Through EUR 13,092 held in my blocked account (EUR 1,091/mo), EUR 30,000+ Schengen health insurance, additional personal savings reserve, and permitted 20 h/wk part-time work while interviewing.",
                "Embassy Officer: 'Do you intend to stay unlawfully if you don't find work?' -> No; I follow all legal conversion deadlines strictly, keep sufficient return buffer, and maintain parallel lawful options (PhD, Blue Card, or departure).",
                "Embassy Officer (Research/ATAS): 'Is any of this military or offensive cyber?' -> No — 100% defensive, civilian, open-benchmark software verification and reliability modeling on public datasets.",
                "Co-Founder: 'What do you bring vs. what do you need?' -> I bring a verified pre-revenue engine (92/92 CTests, 134.6M fuzz runs, 100 ONNX models, full B&W docs). I need EU enterprise GTM/sales discovery, design-partner intros, transparent entity/banking execution, and joint Finland/NL/FR startup-visa eligibility.",
                "Co-Founder: 'Any hidden equity, sanctions, or IP surprises?' -> Full day-one transparency: Iranian nationality/residence disclosed openly, pre-revenue status stated honestly, IP licensing drafted cleanly by EU startup counsel, and standard vesting with zero nominee arrangements.",
                "Client (ProtoProof Audit): 'What do I receive for a fixed-scope audit?' -> (1) Reproducible libFuzzer+ASan+UBSan harness and valid/malformed seed corpus; (2) root-cause report on crashes, UB, and length-mismatch defects; (3) patch verification plus -O3 latency/RSS regression check.",
            ]),
        ],
    ),
    (
        "Chapter 0.6 -- First 30 Days in Germany/EU & Quick-Lookup Metric Sheet",
        [
            ("n", [
                "Pre-Departure (Weeks Before Flight): Carry intact Persian originals + bound Dadgostari/MOFA translations + two copy sets, printed blocked-account confirmation, health insurance certificate, 30-60 days temporary lodging confirmation (with Landlord Wohnungsgeberbestätigung if registering Anmeldung immediately!), biometric photos, and backup encrypted USB + offline printouts.",
                "Days 1-7 (Anmeldung & Tax ID): Complete address registration (Anmeldung) at local Bürgeramt using Wohnungsgeberbestätigung — this triggers automatic mailing of your 11-digit Steuer-ID (tax ID), required for payroll and banking.",
                "Days 7-14 (Health Insurance & Bank Account): Activate public Krankenkasse (TK / AOK / Barmer once employed; note incoming policy covers search phase) and open a local Girokonto to receive monthly Sperrkonto payouts and pay rent. Register Rundfunkbeitrag honestly once letter arrives.",
                "Scam Prevention Checklist: NEVER wire rent deposits (Kaution) before viewing a verified apartment or confirming landlord identity; avoid 'too cheap' city-center listings requesting Western Union/crypto before key handover.",
                "Conversion to EU Blue Card & 21-Month PR Clock: Upon signing a contract >=EUR 48,108.60/yr (reduced grad/IT tier), book local Ausländerbehörde appointment (conversion fee EUR 56-100). Track 21 months of pension-fund contributions (Rentenversicherung) while maintaining B1+ German (you already have B2!) to qualify for Niederlassungserlaubnis.",
            ]),
            ("t", ("L{4.2cm} L{4.6cm} L{7.2cm}",
                   ["Metric Category", "Exact Verified Value", "Honest Qualifier / Provenance"],
                   [["Active CTests", "92 / 92 PASS", "84 core + 2 Track 1 + 6 Paper C (local Ubuntu 26.04 host)"],
                    ["Docker Scenarios", "90 / 90 clean", "Isolated ports; host *:50051 untouched"],
                    ["Industrial Qual v3", "50 / 50 [PASS]", "24/24 SHA-256 sealed; 50/50 1-byte .slab tamper caught"],
                    ["Paper C v2 Fuzzing", "134,599,343 runs", "Clang 21 libFuzzer+ASan+UBSan; 0 crashes/UB; +91.0% edge gain"],
                    ["Paper C v2 -O3 Speed", "3.3-6.1 ns/pkt (5M calls)", "163-304 Mpps, 13.0 MB RSS vs. TShark/Zeek/Suricata"],
                    ["Track 1 .spkg", "37/37 payloads; 2.5M runs", "CO-RE eBPF + #![no_std] Rust Wasm3 (libm3.a)"],
                    ["Paper B v2 ONNX", "100/100 opset-17 (9.4 KB)", "11 real datasets; 3.37x lower ECE; 3.4-3.8 us ORT p50"],
                    ["Paper B v2 Split", "31 Empirical / 69 Proxy", "ALWAYS disclose honestly; Wald guard rescued 6/6 hai_86ch"],
                    ["Preprints & Dataset", "Zenodo / SSRN / 47.31 MB", "10.5281/zenodo.23598779; 10.2139/ssrn.7753821; CC-BY-4.0"],
                    ["Local Host Gaps", "TPM 2.0 / ARM64 / Z3 absent", "No physical TPM, ARM64, BlueField-3, TDX/SEV-SNP, Lean 4, zk-STARK"]])),
        ],
    ),
]


def render_ch_md(title, blocks):
    out = [f"## {title}", ""]
    for kind, data in blocks:
        if kind == "p":
            out += [data, ""]
        elif kind == "b":
            out += [f"* {x}" for x in data] + [""]
        elif kind == "n":
            out += [f"{i}. {x}" for i, x in enumerate(data, 1)] + [""]
        elif kind == "t":
            _, hdrs, rows = data
            out.append("| " + " | ".join(hdrs) + " |")
            out.append("| " + " | ".join([":---"] * len(hdrs)) + " |")
            for r in rows:
                out.append("| " + " | ".join(r) + " |")
            out.append("")
    return "\n".join(out)


def render_ch_tex(title, blocks):
    out = [
        r"\phantomsection\addcontentsline{toc}{subsection}{" + tex_esc(title) + "}",
        r"\par\medskip\noindent{\large\bfseries " + tex_esc(title) + r"}\par\vspace{2pt}\hrule\vspace{4pt}\normalsize",
    ]
    for kind, data in blocks:
        if kind == "p":
            out.append(tex_esc(data))
        elif kind == "b":
            out.append(r"\begin{itemize}")
            out.extend(r"  \item " + tex_esc(x) for x in data)
            out.append(r"\end{itemize}")
        elif kind == "n":
            out.append(r"\begin{enumerate}")
            out.extend(r"  \item " + tex_esc(x) for x in data)
            out.append(r"\end{enumerate}")
        elif kind == "t":
            cspec, hdrs, rows = data
            out.append(r"\par\vspace{4pt}\noindent\begin{tabular}{" + cspec + "}")
            out.append(r"\toprule")
            out.append(" & ".join(r"\textbf{" + tex_esc(h) + "}" for h in hdrs) + r" \\")
            out.append(r"\midrule")
            for r in rows:
                out.append(" & ".join(("{" + tex_esc(c) + "}" if c.lstrip().startswith("[") else tex_esc(c)) for c in r) + r" \\")
            out.append(r"\bottomrule")
            out.append(r"\end{tabular}\par\vspace{4pt}")
    out.append(r"\clearpage")
    return "\n".join(out)


# Gather Part IV playbooks
part4_groups = []
total_playbooks = 0
for c_dir, c_label in COUNTRY_ORDER:
    folder = MX / c_dir
    if not folder.is_dir():
        continue
    mds = sorted(folder.glob("*.md"))
    items = []
    for mp in mds:
        slug = mp.stem
        tp = MX_TEX / f"{c_dir}__{slug}.tex"
        if not tp.exists():
            continue
        first_line = mp.read_text(encoding="utf-8").splitlines()[0].lstrip("# ").strip()
        short_title = first_line.split("—", 1)[1].strip() if "—" in first_line else slug.replace("_", " ").title()
        items.append((short_title, mp, tp))
        total_playbooks += 1
    if items:
        part4_groups.append((c_dir, c_label, items))

# Start building MD + TeX
included_count = 0
md_chunks = [
    "# Blackbox Sentinel / Aryorithm: Master Integrated Mobility Compendium (V2 Expanded Edition)",
    "",
    "**Author & Chief Systems Architect:** Kamran Saberifard  ",
    "**Affiliation:** Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  ",
    "**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  ",
    "**Baseline Date:** December 29, 2026 | **Edition:** V2 Expanded Field Manual (v1 preserved intact)  ",
    "**Profile Anchor:** Age 35+ `[CONFIRM: 35 / 36-40 / 41+]` | German B2 `[CONFIRM cert]` | English near-C1 `[CONFIRM cert]` | M.Sc. Computer Engineering `[CONFIRM month]` | Single | Accessible liquid savings outside Iran: **USD 30,000** (`~EUR 28,098`)  ",
    "**Canonical Startup Q&A Bank (Cross-Referenced, Not Duplicated):** `../startup_portfolio_2026_12_28/global_startup_committee_qa_and_requirements.{md,pdf}`  ",
    "",
    "---",
    "",
    "## Table of Contents",
    "",
    "* **Part 0 — Strategic Field Manual & Operational Deep-Dive Chapters (0.1–0.6)**",
]
for ct, _ in PART0_CHAPTERS:
    md_chunks.append(f"  * {ct}")
for pt, _, items in PART_ITEMS:
    md_chunks.append(f"* **{pt}**")
    for lbl, _, _ in items:
        md_chunks.append(f"  * {lbl}")
md_chunks.append(f"* **Part IV — Expanded 2D Country x Topic Matrix (Index + 19 Country Briefs + {total_playbooks} Detailed Playbooks)**")
md_chunks.append("* **Part V — Printable Operational Trackers & Official Portal Directory**")
md_chunks += ["", "---", ""]

tex_parts = []

# --- PART 0 ---
md_chunks += ["# Part 0 -- Strategic Field Manual & Operational Deep-Dive Chapters", "", "---", ""]
tex_parts.append(
    r"\clearpage" + "\n"
    r"\renewcommand{\CurrentPart}{Part 0: Operational Field Manual}" + "\n"
    r"\phantomsection\addcontentsline{toc}{section}{Part 0 -- Strategic Field Manual \& Operational Deep-Dive Chapters}" + "\n"
    r"\vspace*{0.22\textheight}\begin{center}\rule{0.72\textwidth}{1.0pt}\\[10pt]"
    r"{\Large\bfseries Part 0 --- Strategic Field Manual \& Operational Deep-Dive Chapters}\\[6pt]"
    r"{\normalsize Landscape Analysis $\cdot$ Iran Legalization Chain $\cdot$ Banking/AML $\cdot$ Screening Safety $\cdot$ 15 Interview Q\&As $\cdot$ Settlement}\\[10pt]"
    r"\rule{0.72\textwidth}{0.6pt}\end{center}\clearpage" + "\n"
)
for ct, blocks in PART0_CHAPTERS:
    md_chunks += [render_ch_md(ct, blocks), "---", ""]
    tex_parts.append(render_ch_tex(ct, blocks))

# --- PARTS I-III ---
for part_title, header_lbl, items in PART_ITEMS:
    md_chunks += [f"# {part_title}", "", "---", ""]
    tex_parts.append(
        r"\clearpage" + "\n"
        r"\renewcommand{\CurrentPart}{" + tex_esc(header_lbl) + "}" + "\n"
        r"\phantomsection\addcontentsline{toc}{section}{" + tex_esc(part_title) + "}" + "\n"
        r"\vspace*{0.22\textheight}\begin{center}\rule{0.72\textwidth}{1.0pt}\\[10pt]"
        r"{\Large\bfseries " + tex_esc(part_title) + r"}\\[10pt]"
        r"\rule{0.72\textwidth}{0.6pt}\end{center}\clearpage" + "\n"
    )
    for lbl, mp, tp in items:
        md_chunks += [f"## {lbl}", "", shift_md_headings(mp.read_text(encoding="utf-8"), 2), "", "---", ""]
        tex_parts.append(
            r"\phantomsection\addcontentsline{toc}{subsection}{" + tex_esc(lbl) + "}" + "\n"
            + r"\normalsize" + "\n"
            + extract_tex_body(tp) + "\n"
            + r"\clearpage" + "\n"
        )
        included_count += 1

# --- PART IV ---
p4_title = f"Part IV -- Expanded 2D Country x Topic Matrix (19 Briefs + {total_playbooks} Playbooks)"
md_chunks += [f"# {p4_title}", "", "---", ""]
tex_parts.append(
    r"\clearpage" + "\n"
    r"\renewcommand{\CurrentPart}{Part IV: Expanded 2D Country x Topic Matrix}" + "\n"
    r"\phantomsection\addcontentsline{toc}{section}{" + tex_esc(p4_title) + "}" + "\n"
    r"\vspace*{0.22\textheight}\begin{center}\rule{0.72\textwidth}{1.0pt}\\[10pt]"
    r"{\Large\bfseries " + tex_esc(p4_title) + r"}\\[6pt]"
    r"{\normalsize Dedicated Country Strategic Briefs + Operational Addenda on Every Playbook}\\[10pt]"
    r"\rule{0.72\textwidth}{0.6pt}\end{center}\clearpage" + "\n"
)

# Master 2D Index
idx_md = MX / "00_2d_matrix_index.md"
idx_tex = MX_TEX / "00_2d_matrix_index.tex"
md_chunks += ["## Master 2D Matrix Index", "", shift_md_headings(idx_md.read_text(encoding="utf-8"), 2), "", "---", ""]
tex_parts.append(
    r"\phantomsection\addcontentsline{toc}{subsection}{Master 2D Matrix Index}" + "\n"
    + r"\normalsize" + "\n"
    + extract_tex_body(idx_tex) + "\n"
    + r"\clearpage" + "\n"
)
included_count += 1

# 19 Country Briefs + 69 Enriched Playbooks
for c_dir, c_label, items in part4_groups:
    fit_s, hubs_s, seq_s, mist_s = COUNTRY_BRIEFS[c_dir]
    md_chunks += [
        f"## {c_label} — Country Strategic Brief ({len(items)} Playbooks)",
        "",
        f"**Why {c_label} Matters for Your Profile:** {fit_s}",
        "",
        f"**Primary Cities, Tech Hubs & Research Institutions:** {hubs_s}",
        "",
        f"**Realistic Multi-Step Sequence:** {seq_s}",
        "",
        f"**Top Mistakes to Avoid:** {mist_s}",
        "",
        "---",
        "",
    ]
    tex_parts.append(
        r"\phantomsection\addcontentsline{toc}{subsection}{"
        + tex_esc(f"{c_label} -- Brief & {len(items)} Playbooks")
        + "}" + "\n"
        r"\par\medskip\noindent{\large\bfseries " + tex_esc(f"{c_label} --- Country Strategic Brief ({len(items)} Playbooks)")
        + r"}\par\vspace{2pt}\hrule\vspace{5pt}\normalsize" + "\n"
        r"\noindent\fbox{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule\relax}{\small" + "\n"
        r"\textbf{Profile Fit:} " + tex_esc(fit_s) + r"\\[3pt]" + "\n"
        r"\textbf{Key Hubs \& Institutions:} " + tex_esc(hubs_s) + r"\\[3pt]" + "\n"
        r"\textbf{Typical Sequence:} " + tex_esc(seq_s) + r"\\[3pt]" + "\n"
        r"\textbf{Top Mistakes to Avoid:} " + tex_esc(mist_s) + r"}}" + "\n"
        r"\par\medskip\clearpage" + "\n"
    )
    for lbl, mp, tp in items:
        bundle, signals, fallback, effort = make_operational_addendum(c_label, lbl)
        md_chunks += [
            f"### {c_label}: {lbl}",
            "",
            shift_md_headings(mp.read_text(encoding="utf-8"), 3),
            "",
            "#### Detailed Operational Addendum",
            f"* **Required Document Bundle:** {bundle}",
            f"* **Evaluation Focus & Strongest Signals:** {signals}",
            f"* **Plan-B Fallback if Delayed or Refused:** {fallback}",
            f"* **Effort & Resource Profile:** {effort}",
            "",
            "---",
            "",
        ]
        tex_parts.append(
            r"\phantomsection\addcontentsline{toc}{subsubsection}{"
            + tex_esc(f"{c_label}: {lbl}") + "}" + "\n"
            + r"\normalsize" + "\n"
            + extract_tex_body(tp) + "\n"
            + r"\par\medskip\noindent\fbox{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule\relax}{\footnotesize" + "\n"
            + r"\textbf{DETAILED OPERATIONAL ADDENDUM}\\[2pt]" + "\n"
            + r"\textbf{Document Bundle:} " + tex_esc(bundle) + r"\\[2pt]" + "\n"
            + r"\textbf{Evaluation Signals:} " + tex_esc(signals) + r"\\[2pt]" + "\n"
            + r"\textbf{Plan-B Fallback:} " + tex_esc(fallback) + r"\\[2pt]" + "\n"
            + r"\textbf{Effort / Resource Profile:} " + tex_esc(effort) + r"}}" + "\n"
            + r"\clearpage" + "\n"
        )
        included_count += 1

# --- PART V: PRINTABLE OPERATIONAL TRACKERS & PORTAL DIRECTORY ---
doc_rows = [
    ["1", "Valid Passport (18+ mo)", "Original + 2 copies", "[  ]"],
    ["2", "B.Sc. Diploma + Transcripts", "Persian original + bound translation", "[  ]"],
    ["3", "M.Sc. Enrollment / Diploma + Transcripts", "Track expected graduation / final issue", "[  ]"],
    ["4", "Dadgostari + MOFA Stamps", "Iran non-Apostille legalization chain", "[  ]"],
    ["5", "Embassy Legalization", "Check specific mission requirements", "[  ]"],
    ["6", "anabin.kmk.org Printouts", "B.Sc. + Mehr Astan (H+ / equivalence)", "[  ]"],
    ["7", "ZAB Zeugnisbewertung (EUR 208)", "Order with B.Sc. if not on anabin", "[  ]"],
    ["8", "German B2 Certificate", "Goethe / telc / OSD / TestDaF", "[  ]"],
    ["9", "English C1 / B2 Certificate", "IELTS / TOEFL / Cambridge (+1 pt C1)", "[  ]"],
    ["10", "Work-Experience Reference Letters", "Letterhead, dates, duties, signed", "[  ]"],
    ["11", "Soe Pishineh (Police Clearance)", "1-3 mo validity — request LAST", "[  ]"],
    ["12", "2-3 Signed Referee Letters", "Academic + technical letterhead", "[  ]"],
    ["13", "Blocked Account / Bank Proof", "EUR 13,092 / SEK 117k (verify KYC)", "[  ]"],
    ["14", "Source-of-Funds 'Golden Folder'", "6-12 mo statements + tax/sale deeds", "[  ]"],
    ["15", "Incoming Health Insurance", "EUR 30k+ Schengen-wide 12 mo", "[  ]"],
    ["16", "CV + 2-Page Dossier + Zero [BRACKETS]", "EN & DE B2 versions verified clean", "[  ]"],
]
pipe_rows = [["[  ]", "[  ]", "[  ]", "[  ]", "[  ]", "[  ]"] for _ in range(10)]
PART5_BLOCKS = [
    (
        "Printable Document Readiness & Legalization Matrix",
        [
            ("t", ("L{0.7cm} L{5.8cm} L{7.8cm} L{1.5cm}",
                   ["#", "Core Document", "Required Form / Verification Note", "Done"],
                   doc_rows)),
        ],
    ),
    (
        "Printable Outbound Application Pipeline Tracker",
        [
            ("p", "Print or copy this blank grid to log every PhD, job, scholarship, facilitator, co-founder, and visa inquiry systematically:"),
            ("t", ("L{2.8cm} L{2.4cm} L{3.0cm} L{2.5cm} L{2.4cm} L{2.9cm}",
                   ["Target / Org", "Country", "Route / Role", "Contact Sent", "Follow-Up", "Status / Notes"],
                   pipe_rows)),
        ],
    ),
    (
        "Official Primary Portal Directory (Verify Live Rules Before Every Filing)",
        [
            ("b", [
                "Germany: make-it-in-germany.com | anabin.kmk.org | zab.kmk.org | teheran.diplo.de | digital.diplo.de | funding-guide.de",
                "Austria: migration.gv.at | secpriv.wien | sba-research.org | tugraz.at",
                "Netherlands: ind.nl | rvo.nl | academictransfer.com | loketkennisveiligheid.nl",
                "Nordics & Baltics: migrationsverket.se | kth.se | businessfinland.com | migri.fi | aalto.fi | startupestonia.ee | workinestonia.com",
                "France & Iberia: france-visas.gouv.fr | inria.fr | exteriores.gob.es | inclusion.gob.es | vistoportugal.mne.gov.pt | aima.gov.pt",
                "Italy & Hungary: esteri.it | universitaly.it | stipendiumhungaricum.hu | apply.stipendiumhungaricum.hu | oif.gov.hu",
                "EMJM & Pan-EU: cybersure-master.eu | master-cyberus.eu | euraxess.ec.europa.eu",
                "UK / AU / JP / KR: gov.uk/global-talent | gov.uk/innovator-founder-visa | immi.homeaffairs.gov.au | studyinjapan.go.jp | oasis.kotra.or.kr | hikorea.go.kr",
                "Bridge & Advisories: migration.e-gov.am | e-register.am | goc.gov.tr | u.ae | travel.state.gov | canada.ca",
            ]),
        ],
    ),
]

md_chunks += ["# Part V -- Printable Operational Trackers & Official Portal Directory", "", "---", ""]
tex_parts.append(
    r"\clearpage" + "\n"
    r"\renewcommand{\CurrentPart}{Part V: Operational Trackers \& Portals}" + "\n"
    r"\phantomsection\addcontentsline{toc}{section}{Part V -- Printable Operational Trackers \& Official Portal Directory}" + "\n"
    r"\vspace*{0.22\textheight}\begin{center}\rule{0.72\textwidth}{1.0pt}\\[10pt]"
    r"{\Large\bfseries Part V --- Printable Operational Trackers \& Official Portal Directory}\\[10pt]"
    r"\rule{0.72\textwidth}{0.6pt}\end{center}\clearpage" + "\n"
)
for ct, blocks in PART5_BLOCKS:
    md_chunks += [render_ch_md(ct, blocks), "---", ""]
    tex_parts.append(render_ch_tex(ct, blocks))

# Write expanded Markdown
OUT_MD.write_text("\n".join(md_chunks) + "\n", encoding="utf-8")
print(f"Wrote {OUT_MD.name} ({OUT_MD.stat().st_size:,} bytes, {included_count} base docs + 6 deep chapters + 19 country briefs + 69 addenda + Part V)")

# Write expanded LaTeX master wrapper
master_tex = (
    r"\documentclass[10pt,a4paper]{article}" + "\n"
    r"\usepackage[T1]{fontenc}" + "\n"
    r"\usepackage[utf8]{inputenc}" + "\n"
    r"\usepackage{lmodern}" + "\n"
    r"\usepackage[a4paper,margin=1.55cm,top=1.7cm,bottom=1.7cm]{geometry}" + "\n"
    r"\usepackage{microtype}" + "\n"
    r"\usepackage{booktabs}" + "\n"
    r"\usepackage{longtable}" + "\n"
    r"\usepackage{array}" + "\n"
    r"\usepackage{enumitem}" + "\n"
    r"\usepackage{parskip}" + "\n"
    r"\usepackage{titlesec}" + "\n"
    r"\usepackage{fancyhdr}" + "\n"
    r"\usepackage[hidelinks,bookmarksnumbered=false,bookmarksopen=true,bookmarksopenlevel=2]{hyperref}" + "\n"
    r"\hypersetup{pdftitle={Blackbox Sentinel / Aryorithm: Master Integrated Mobility Compendium V2 Expanded},pdfauthor={Kamran Saberifard}}" + "\n"
    r"\setcounter{tocdepth}{3}" + "\n"
    r"\setlist[itemize]{leftmargin=1.35em,itemsep=1.5pt,topsep=1.5pt,parsep=0pt}" + "\n"
    r"\setlist[enumerate]{leftmargin=1.45em,itemsep=1.8pt,topsep=1.5pt,parsep=0pt}" + "\n"
    r"\setlength{\parindent}{0pt}" + "\n"
    r"\setlength{\parskip}{3pt plus 1pt minus 0pt}" + "\n"
    r"\setlength{\tabcolsep}{4pt}" + "\n"
    r"\renewcommand{\arraystretch}{1.14}" + "\n"
    r"\emergencystretch=2em" + "\n"
    r"\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}" + "\n"
    r"\newcommand{\CurrentPart}{V2 Expanded Mobility Compendium}" + "\n"
    r"\pagestyle{fancy}" + "\n"
    r"\fancyhf{}" + "\n"
    r"\fancyhead[L]{\footnotesize\textsc{\CurrentPart}}" + "\n"
    r"\fancyhead[R]{\footnotesize\textsc{Kamran Saberifard}}" + "\n"
    r"\fancyfoot[L]{\footnotesize Blackbox Sentinel / Aryorithm --- Pure B\&W V2 Expanded Edition (Dec 29, 2026)}" + "\n"
    r"\fancyfoot[R]{\footnotesize Page \thepage}" + "\n"
    r"\renewcommand{\headrulewidth}{0.4pt}" + "\n"
    r"\renewcommand{\footrulewidth}{0.4pt}" + "\n"
    r"\begin{document}" + "\n"
    r"\thispagestyle{empty}" + "\n"
    r"\vspace*{0.12\textheight}\begin{center}" + "\n"
    r"\rule{\textwidth}{1.2pt}\\[14pt]" + "\n"
    r"{\LARGE\bfseries Blackbox Sentinel / Aryorithm}\\[8pt]" + "\n"
    r"{\Large\bfseries Master Integrated Mobility, Visa, Job, PhD\\\& Relocation Field Manual}\\[6pt]" + "\n"
    r"{\normalsize\bfseries V2 EXPANDED EDITION}\\[12pt]" + "\n"
    r"\rule{0.6\textwidth}{0.7pt}\\[10pt]" + "\n"
    r"{\small Part~0: 6 Operational Deep-Dive Chapters $\cdot$ Part~I: Volumes 1--4 $\cdot$ Part~II: EN \& DE B2 Dossiers\\"
    r"Part~III: Reusable Vault (01--03) $\cdot$ Part~IV: 19 Country Briefs + 69 Enriched Playbooks $\cdot$ Part~V: Trackers \& Portals}\\[14pt]" + "\n"
    r"\rule{\textwidth}{0.9pt}\\[12pt]" + "\n"
    r"\small\textbf{Author \& Chief Systems Architect:} Kamran Saberifard\\Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\\\texttt{kamran.saberifard@stu.mehrastan.ac.ir} \;|\; \texttt{kamran.saberifard@aryorithm.com} \;|\; \texttt{https://www.aryorithm.com}\\[6pt]" + "\n"
    r"\textbf{Baseline Date:} December 29, 2026 \;|\; \textbf{Format:} Pure Black-and-White Single-Volume Edition (v1 Preserved Intact)\\[12pt]" + "\n"
    r"\end{center}" + "\n"
    r"\noindent\fbox{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule\relax}{\footnotesize" + "\n"
    r"\textbf{Profile Anchor:} Age 35+ [CONFIRM: 35 / 36--40 / 41+] \;|\; German B2 [CONFIRM cert] \;|\; English near-C1 [CONFIRM cert] \;|\; M.Sc.\ Computer Engineering [CONFIRM month] \;|\; Single \;|\; Accessible liquid savings outside Iran: \textbf{USD~30,000} ($\approx$EUR~28,098 at EUR/USD~1.0677).\\[3pt]" + "\n"
    r"\textbf{Canonical Startup Q\&A Cross-Reference (Not Duplicated):} \texttt{../\allowbreak startup\_\allowbreak portfolio\_\allowbreak 2026\_\allowbreak 12\_\allowbreak 28/\allowbreak global\_\allowbreak startup\_\allowbreak committee\_\allowbreak qa\_\allowbreak and\_\allowbreak requirements.\{md,pdf\}} (18 jurisdictions $\times$ 19 titles, 114 Q\&As, 29~pp.).\\[3pt]" + "\n"
    r"\textbf{Disclaimer:} Strategic field manual---not legal, tax, export-control, or sanctions advice. Always verify live official portals prior to filing.}}" + "\n"
    r"\clearpage" + "\n"
    r"\renewcommand{\CurrentPart}{Table of Contents}" + "\n"
    r"\small\tableofcontents\normalsize" + "\n"
    + "\n".join(tex_parts) + "\n"
    r"\end{document}" + "\n"
)

tex_file = BUILD / "integrated_v2_main.tex"
tex_file.write_text(master_tex, encoding="utf-8")
print(f"Wrote {tex_file} ({tex_file.stat().st_size:,} bytes)")

for p in range(1, 4):
    print(f"Running pdflatex pass {p}/3...")
    res = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "integrated_v2_main.tex"],
        cwd=BUILD,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if res.returncode != 0:
        tail = (BUILD / "integrated_v2_main.log").read_text(encoding="utf-8", errors="ignore").splitlines()[-40:]
        print("\n".join(tail))
        raise RuntimeError(f"pdflatex failed on pass {p}")

OUT_PDF.write_bytes((BUILD / "integrated_v2_main.pdf").read_bytes())

log_text = (BUILD / "integrated_v2_main.log").read_text(encoding="utf-8", errors="ignore")
severe = [ln for ln in log_text.splitlines() if re.search(r"Overfull \\hbox \([1-9][0-9]+\.|Error|Undefined control|Missing character", ln)]
minor = [ln for ln in log_text.splitlines() if re.search(r"Overfull \\hbox \([0-9]+\.", ln)]
print(f"\nDONE: {OUT_PDF.name} ({OUT_PDF.stat().st_size:,} bytes)")
print(f"LOG SUMMARY: severe(>10pt/err/missing)={len(severe)}, minor_overfull={len(minor)}")
for ln in (severe + minor)[:20]:
    print("  ", ln)
sys.exit(0)
