#!/usr/bin/env python3
"""
Standardized Submission Cover Letter Generator for ALL 19 Distinct Papers:
  - 18 Independent Non-prop17 Cover Letters (.md + pure B&W 1-page .pdf)
  - 00_ALL_18_INDEPENDENT_COVER_LETTERS (.md + bookmarked .pdf)
  - _prop17_supervisor_only/19_journal_prop17_elsevier_v2_COVER_LETTER (.md + .pdf, QUARANTINED)
  - _prop17_supervisor_only/00_10_SECOND_SUPERVISOR_SIGN_OFF_EMAIL (.md + .pdf)
Strictly read-only over thesis_and_preprints/. Zero fabricated reviewers, dates, or DOIs.
"""
from pathlib import Path
import re
import subprocess
import sys

ACAD = Path("/home/kami/sentinel-docs/temp/01_academic")
TP = ACAD / "thesis_and_preprints"
OUT = ACAD / "independent_publication_launch_kit_2026_12_29/cover_letters"
QUAR = OUT / "_prop17_supervisor_only"
BUILD = OUT / "_pdf_build"

for d in (OUT, QUAR, BUILD):
    d.mkdir(parents=True, exist_ok=True)

AUTHOR = "Kamran Saberifard"
AFFIL = "Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran"
EMAILS = "kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com"
WEB = "https://www.aryorithm.com"

# (num, slug, folder_rel_tex, short_lbl, primary_journal, backup_venue, contrib_sentence, overlap_sentence, ethics_note, highlights)
INDEPENDENT = [
    ("01", "track1_spkg_ebpf_wasm3", "same_machine_spkg_bytecode_hotpatch_papers/elsevier/main.tex",
     "Track 1: .spkg eBPF + Rust Wasm3 Hot-Patching",
     "Computers & Security (Elsevier)", "IEEE TDSC",
     "presents a cryptographically signed .spkg packaging and runtime verification framework uniting CO-RE eBPF and panic-elided #![no_std] Rust Wasm3 modules across 37/37 verified payloads and 2.5 million libm3.a invocations, benchmarked directly against Suricata, Zeek, and nftables.",
     "It focuses distinctly on supply-chain signing and Wasm3 live hot-patching, complementing—and explicitly citing—our separate synchronous kernel enforcement study (Project #1).",
     "Strictly defensive runtime reliability; public open benchmarks only.",
     ["Unified .spkg container (Ed25519 + 4-way SHA-256 Merkle) governs hot-patches.",
      "37/37 CO-RE eBPF and #![no_std] Rust Wasm3 payloads verified.",
      "2.5M libm3.a invocations and 1-byte tamper detection validated."]),

    ("02", "paper_c_v2_libfuzzer_dissectors", "same_machine_libfuzzer_dissectors_papers/elsevier/main.tex",
     "Paper C v2: Sanitized libFuzzer + 10K -O3 Dissectors",
     "IEEE Transactions on Dependable and Secure Computing (TDSC) / Computers & Security (Elsevier)", "ACM TOPS",
     "combines 134,599,343 live Clang 21 libFuzzer, AddressSanitizer, and UndefinedBehaviorSanitizer executions (0 crashes/UB/hangs; +91.0% dictionary-guided edge gain on ics-guard) with 5,000,000 installed -O3 .so invocations (3.3-6.1 ns/pkt amortized, 13.0 MB RSS) compared against TShark 4.6.4, Zeek 9.0.2, and Suricata 8.0.3, while documenting real AppArmor and RTLD_NODELETE fixes.",
     "This study covers memory-safe protocol dissection and differential fuzzing distinctly from our prior Zenodo/SSRN preprints.",
     "Strictly defensive memory safety and parser verification on open test corpora.",
     ["134.60M Clang 21 libFuzzer+ASan+UBSan runs with zero crashes or UB.",
      "Dictionary guidance lifts ics-guard edge coverage by +91.0%.",
      "5M -O3 calls reach 3.3-6.1 ns/pkt vs. TShark, Zeek, and Suricata."]),

    ("03", "project1_kernel_ebpf_xdp", "same_machine_kernel_ebpf_benchmark_papers/elsevier/main.tex",
     "Project #1: Kernel eBPF/XDP & Synchronous W^X",
     "Computers & Security (Elsevier)", "IEEE TDSC",
     "evaluates synchronous in-kernel eBPF/XDP packet filtering and W^X containment on the same host against established userspace daemons (Suricata, Falco, Tetragon) using reproducible trace benchmarks.",
     "This paper isolates synchronous kernel enforcement distinctly from our hot-patch supply-chain study (Track 1) and explicitly cross-cites companion preprints.",
     "Defensive runtime containment evaluated strictly on open benchmarks.",
     ["Synchronous kernel enforcement eliminates async daemon detection races.",
      "Same-machine comparison against Suricata, Falco, and Tetragon.",
      "Reproducible Linux eBPF/XDP harness and telemetry logs provided."]),

    ("04", "project0_ot_cps_wire", "same_machine_ot_cps_benchmark_papers/elsevier/main.tex",
     "Project #0: Unified OT Wire, Flow/ASDU & HIL CPS",
     "IEEE Transactions on Information Forensics and Security (TIFS) / Computers & Security (Elsevier)", "Elsevier RESS",
     "benchmarks unified wire-level and flow/ASDU defensive safety gating across open public industrial datasets (HAI, BATADAL, SKAB, IEC-104) against established network IDS baselines on identical hardware.",
     "Companion thesis and cyber-physical benchmark manuscripts are explicitly cross-cited; non-overlap should be re-verified prior to submission.",
     "Civil industrial fault-prevention on strictly public open datasets.",
     ["Exposes semantic IDS blind spots on public OT/CPS datasets.",
      "Evaluates unified wire and flow/ASDU defensive gating.",
      "Same-machine reproducible comparisons against Suricata and Zeek."]),

    ("05", "paper_b_v2_real_l3_onnx", "same_machine_real_l3_onnx_100pillar_papers/elsevier/main.tex",
     "Paper B v2: Real L3 ONNX 100-Pillar Edge AI",
     "Engineering Applications of Artificial Intelligence (Elsevier)", "IEEE TII / Elsevier JISA",
     "evaluates 100/100 single-file opset-17 ONNX models (9.4 KB each, 962,600 B total) across 11 real public datasets (including ESA OPSSAT-AD at 0.9444 mean AUROC), reducing Expected Calibration Error by 3.37x (0.23909 to 0.07102), enforcing max |ORT-OV| <= 1.07e-6, achieving 3.4-3.8 us batch-1 ORT latency, and introducing a live Theorem 1 Wald sign-consistency guard that rescues 6/6 ultra-rare hai_86ch pillars (+0.2305 to +0.5384 AUROC).",
     "We explicitly disclose the honest maturity split of 31 L3-EMPIRICAL and 69 L3-DOMAIN-PROXY pillars within the manuscript and tables.",
     "Open public datasets only; zero proprietary or classified telemetry.",
     ["100 opset-17 ONNX models (9.4 KB ea.) across 11 public datasets.",
      "ECE cut 3.37x; Theorem 1 Wald guard rescues 6/6 rare hai_86ch pillars.",
      "Honest 31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY disclosure retained."]),

    ("06", "soc_siem_benchmark", "same_machine_soc_siem_benchmark_papers/elsevier/main.tex",
     "SOC / SIEM Same-Machine Benchmark",
     "Journal of Information Security and Applications (Elsevier)", "IEEE TNSM",
     "presents a reproducible same-machine benchmark evaluating alert triage, throughput, and resource footprint for defensive enterprise SOC/SIEM deployments.",
     "Relationship to our companion sovereign air-gapped SOC architecture manuscript (#16) is explicitly disclosed and differentiated.",
     "Defensive enterprise observability; synthetic/open telemetry only.",
     ["Reproducible same-machine SOC/SIEM throughput and memory study.",
      "Explicit differentiation from companion architecture manuscript.",
      "Automated container scenarios support independent verification."]),

    ("07", "genai_copilot_benchmark", "same_machine_genai_copilot_benchmark_papers/elsevier/main.tex",
     "GenAI Copilot Same-Machine Benchmark",
     "Engineering Applications of Artificial Intelligence (Elsevier)", "Computers & Security (Elsevier)",
     "measures latency, footprint, and operational reliability of locally executed quantized small language model (SLM) SecOps copilots under reproducible CPU constraints.",
     "Distinct systems-efficiency benchmark; companion TRiSM/CBF governance manuscript (#15) is explicitly cited and differentiated.",
     "Human-in-the-loop defensive analyst support; local open models only.",
     ["CPU-verified quantized local SLM copilot benchmarking.",
      "Latency and memory profiling under air-gapped constraints.",
      "Distinct from companion AI-TRiSM and CBF governance study."]),

    ("08", "realtime_xai_benchmark", "same_machine_realtime_xai_benchmark_papers/elsevier/main.tex",
     "Real-Time XAI Same-Machine Benchmark",
     "Expert Systems with Applications (Elsevier)", "Engineering Applications of AI (Elsevier)",
     "benchmarks attribution latency, resource overhead, and fidelity trade-offs for real-time explainable AI pipelines under strict operational timing budgets.",
     "General cross-domain latency benchmark; domain-specific water-infrastructure study (#11) is explicitly cross-cited and separated.",
     "Civil AI transparency and explainability; zero dual-use risk.",
     ["Same-machine latency and fidelity study for real-time XAI.",
      "Quantifies attribution overhead under operational budgets.",
      "Clearly separated from domain-specific water-network case study."]),

    ("09", "wifi_csi_health", "same_machine_wifi_csi_health_papers/elsevier/main.tex",
     "WiFi CSI Health Sensing Benchmark",
     "Pervasive and Mobile Computing (Elsevier)", "IEEE JBHI / IEEE IoT-J",
     "evaluates contactless, privacy-preserving WiFi Channel State Information (CSI) health-sensing pipelines under constrained edge compute budgets.",
     "Fully standalone civilian ambient-health paper with zero overlap with OT, cybersecurity, or thesis manuscripts.",
     "Strictly public/synthetic benchmark data; no unapproved human-subject trials claimed.",
     ["Contactless WiFi CSI monitoring benchmarked under edge budgets.",
      "Privacy-preserving design without raw optical video capture.",
      "Zero overlap with cybersecurity or thesis-bound manuscripts."]),

    ("10", "project5_aerospace_robotics", "project5_aerospace_robotics_benchmark_papers/elsevier/main.tex",
     "Project #5: Aerospace & Robotics Safety Benchmark",
     "Robotics and Autonomous Systems (Elsevier)", "IEEE T-RO / Elsevier AST",
     "benchmarks deterministic runtime safety envelopes and fault-isolation latencies for robotics and autonomous cyber-physical subsystems.",
     "Related robotics/aerospace thesis sub-monographs are explicitly noted; verify non-overlap with prop17 before submission.",
     "Civil robotics dependability and fault-isolation evaluation on simulated/open traces.",
     ["Deterministic safety-envelope benchmarking for robotic CPS.",
      "Evaluates sub-millisecond fault-isolation behavior.",
      "Transparent simulation-vs.-physical hardware boundaries reported."]),

    ("11", "journal_prop04_xai_water", "journal_prop04/elsevier/main.tex",
     "Journal Prop #04: XAI for Water Infrastructure",
     "Journal of Water Process Engineering / EAAI (Elsevier)", "Computers & Security (Elsevier)",
     "presents an explainable anomaly-monitoring framework tailored specifically to water-infrastructure telemetry and operator interpretability.",
     "Domain-specific water-network study clearly differentiated from our general real-time XAI latency benchmark (#08); submitted exclusively to one venue (never Elsevier + MDPI simultaneously).",
     "Strictly civilian environmental / water-safety monitoring.",
     ["Explainable anomaly monitoring tailored to water utilities.",
      "Bridges interpretable attributions with operational reliability.",
      "Submitted exclusively to a single zero-APC venue."]),

    ("12", "journal_prop05_ood_honeynet", "journal_prop05/elsevier/main.tex",
     "Journal Prop #05: OOD Detection & Honeynet Telemetry",
     "Computers & Security (Elsevier)", "Springer Cybersecurity / IEEE TNSM",
     "proposes a defensive out-of-distribution (OOD) detection architecture leveraging honeynet telemetry to improve early-warning robustness under distribution shift.",
     "Standalone contribution; submitted exclusively to one venue (never Elsevier + MDPI simultaneously).",
     "Defensive early-warning telemetry; no offensive exploitation tooling.",
     ["Couples OOD detection with defensive honeynet telemetry.",
      "Evaluates robustness under realistic distribution shift.",
      "Exclusive single-venue zero-APC submission."]),

    ("13", "journal_prop21_counterfactual_cbf", "journal_prop21/elsevier/main.tex",
     "Journal Prop #21: Counterfactual CBF",
     "Control Engineering Practice (Elsevier)", "Elsevier Automatica / IEEE TCST",
     "develops a counterfactual Control Barrier Function (CBF) formulation linking formal forward-invariance safety filters with interpretable intervention analysis.",
     "Standalone control-theory contribution; submitted exclusively to one venue (never Elsevier + MDPI simultaneously).",
     "Pure mathematical and civilian safe-control methodology.",
     ["Integrates counterfactual reasoning with Control Barrier Functions.",
      "Preserves forward-invariance safety guarantees under constraints.",
      "Transparent assumptions and numerical validation reported."]),

    ("14", "journal_prop22_disentangled_bvae", "journal_prop22/elsevier/main.tex",
     "Journal Prop #22: Disentangled Beta-VAE",
     "Neural Networks (Elsevier)", "Elsevier Pattern Recognition / EAAI",
     "presents a physics-disentangled Beta-VAE architecture coupled with independence regularization and conformal prediction for calibrated industrial anomaly detection.",
     "Standalone representation-learning contribution; submitted exclusively to one venue (never Elsevier + MDPI simultaneously).",
     "Open benchmark methodology; zero dual-use risk.",
     ["Physics-disentangled Beta-VAE with independence regularization.",
      "Conformal prediction provides calibrated uncertainty estimates.",
      "Standalone contribution submitted to one venue exclusively."]),

    ("15", "journal_prop26_trism_cbf_copilot", "journal_prop26/elsevier/main.tex",
     "Journal Prop #26: TRiSM & CBF AI Copilot",
     "Computers & Security (Elsevier)", "Engineering Applications of AI (Elsevier)",
     "formulates an AI-TRiSM governance and CBF-bounded action guardrail layer designed to constrain automated assistant actions within verifiable safety envelopes.",
     "Governance and barrier-bounding contribution distinct from our local SLM systems-latency benchmark (#07); single venue only.",
     "Strictly defensive trustworthy-AI governance and action safety.",
     ["AI-TRiSM governance layer paired with CBF action bounding.",
      "Prevents unsafe automated tool invocations in assistant loops.",
      "Clearly differentiated from companion SLM latency benchmark."]),

    ("16", "journal_sentinel_sovereign_soc", "journal_sentinel_sovereign_soc/elsevier/main.tex",
     "Journal: Sovereign Air-Gapped SOC",
     "Computers & Security (Elsevier)", "Elsevier JISA / IEEE TNSM",
     "details the architecture and reproducible evaluation of an air-gapped, sovereign enterprise SOC pipeline operating without external cloud dependencies.",
     "Architectural complement to—and explicitly differentiated from—our SOC/SIEM benchmark suite (#06).",
     "Defensive enterprise continuity and air-gapped operational resilience.",
     ["Air-gapped enterprise SOC architecture without cloud reliance.",
      "Reproducible evaluation inside isolated local containers.",
      "Explicitly cross-referenced against companion SIEM benchmark."]),

    ("17", "sok_projects0_to_6", "sok_projects0_to_6_and_sovereign_cps/elsevier/main.tex",
     "SoK: Projects #0-#6 & Sovereign CPS",
     "ACM Computing Surveys / Computer Science Review (Elsevier)", "IEEE ComST",
     "provides a Systematization of Knowledge (SoK) synthesizing architectural layers, trade-offs, and empirical maturity levels across Projects #0-#6 and sovereign cyber-physical defense.",
     "HOLD SUBMISSION until core empirical companion papers (#01-#10) carry live Zenodo/SSRN DOIs or acceptances so every reference resolves cleanly.",
     "Comprehensive defensive synthesis with honest L1-L4 maturity labeling.",
     ["Cross-layer SoK synthesizing seven related security projects.",
      "Honest L1-L4 maturity taxonomy across software and hardware.",
      "Designed for submission once companion DOIs are active."]),

    ("18", "preprint_industrial_qualification_v2", "preprint_industrial_qualification_v2/elsevier/main.tex",
     "Industrial Qualification v2 Report",
     "Reliability Engineering & System Safety (Elsevier) / Zenodo Preprint", "SoftwareX (if waived)",
     "documents a six-pillar neuro-symbolic, multi-protocol qualification framework and reproducible SHA-256 sealing methodology for cyber-physical testing.",
     "Verify non-overlap against prop17 thesis prior to formal journal submission; ideal immediate open DOI technical report.",
     "Reproducible qualification engineering and tamper-detection testing.",
     ["Six-pillar reproducible cyber-physical qualification framework.",
      "SHA-256 sealing and tamper-detection verification documented.",
      "Clear hardware/L4 absences reported transparently."]),
]

PROP17_REC = (
    "19", "journal_prop17_elsevier_v2", "journal_prop17/elsevier_v2/main.tex",
    "Prop #17 (THESIS-BOUND — QUARANTINED!)",
    "Elsevier Target Journal (e.g., RESS / MSSP / Computers & Security — USD 0 Subscription)",
    "Verify with supervisor before choosing backup venue",
    "presents the integrated M.Sc. thesis contribution (Prop #17, revised Elsevier v2 manuscript) uniting deterministic runtime verification and cyber-physical safety evaluation.",
    "THESIS-BOUND MANUSCRIPT: Explicitly cite any overlapping companion preprints and DO NOT submit or post publicly until your M.Sc. supervisor provides written approval.",
    "Requires written supervisor sign-off per Mehr Astan University M.Sc. thesis regulations.",
    ["Revised Elsevier v2 manuscript derived from M.Sc. thesis Prop #17.",
     "Explicitly reports experimental scope and honest hardware bounds.",
     "Pending written supervisor consent prior to submission."],
)


def extract_live_title(rel_tex: str, fallback: str) -> str:
    p = TP / rel_tex
    if p.is_file():
        raw = p.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"\\title(?:\[[^\]]*\])?\{", raw)
        if m:
            i, depth = m.end(), 1
            while i < len(raw) and depth > 0:
                if raw[i] == "\\":
                    i += 2; continue
                if raw[i] == "{": depth += 1
                elif raw[i] == "}": depth -= 1
                i += 1
            t = raw[m.end():i - 1]
            t = re.sub(r"\\par\b|\\newline\b|\\noindent\b|\\\\", " ", t)
            t = re.sub(r"\\[a-zA-Z]+\*?", " ", t).replace("{", "").replace("}", "").replace("$", "")
            t = re.sub(r"\s+", " ", t).strip()
            if len(t) > 12:
                return t
    return fallback


def tex_esc(s: str) -> str:
    s = (s or "").encode("latin-1", errors="ignore").decode("latin-1")
    tokens = {
        "\\": "BSLASHTOK", "{": "LBRACETOK", "}": "RBRACETOK",
        "---": "EMDASHTOK", "--": "ENDASHTOK",
        "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
        "_": r"\_\allowbreak ", "~": r"$\sim$", "^": r"\^{}",
        "§": r"\S", "×": r"$\times$",
        "ü": r'\"u', "ä": r'\"a', "ö": r'\"o', "ß": r"\ss{}",
    }
    out = s
    for k, v in tokens.items():
        out = out.replace(k, v)
    out = out.replace("BSLASHTOK", r"\textbackslash{}")
    out = out.replace("LBRACETOK", r"\{")
    out = out.replace("RBRACETOK", r"\}")
    out = out.replace("EMDASHTOK", "---")
    out = out.replace("ENDASHTOK", "--")
    out = out.replace("/", r"/\allowbreak ")
    out = out.replace("@", r"@\allowbreak ")
    out = out.replace("-", r"-\allowbreak ")
    out = out.replace(r"-\allowbreak -\allowbreak -", "---")
    out = out.replace(r"-\allowbreak -", "--")
    return out


def make_letter_md(rec, live_title: str, quarantined: bool = False) -> str:
    num, slug, rel_tex, short_lbl, prim_j, back_j, contrib, overlap, ethics, hls = rec
    warn = "> **QUARANTINE WARNING:** `prop17` is thesis-bound. **DO NOT submit or post publicly without written supervisor approval!**\n\n" if quarantined else ""
    hl_lines = "\n".join(f"* {h}" for h in hls)
    return (
        f"# Cover Letter #{num}: {live_title}\n\n"
        f"{warn}"
        f"**From:** {AUTHOR} | {AFFIL}  \n"
        f"**Email:** {EMAILS} | **Web:** {WEB} | **ORCID:** `[INSERT ORCID]`  \n"
        "**Date:** `[Filing Date]`  \n"
        f"**To:** Editor-in-Chief, **{prim_j}** *(Backup: {back_j})*  \n"
        "**Track Requested:** Traditional Subscription / Non-Open-Access (**USD 0 APC**)\n\n"
        "---\n\n"
        f"**Subject:** Submission of Original Manuscript — *\"{live_title}\"*\n\n"
        "Dear Editor-in-Chief,\n\n"
        f"Please consider our original manuscript entitled **\"{live_title}\"** for publication in **{prim_j}** under the traditional subscription (USD 0 APC) publishing track.\n\n"
        f"**Contribution & Significance:** This manuscript {contrib}\n\n"
        "**Highlights (<= 85 characters each for Elsevier portals):**\n"
        f"{hl_lines}\n\n"
        "**Mandatory Editorial Declarations:**\n"
        "1. **Originality & Exclusivity:** This manuscript is original, has not been published previously, and is **not** under simultaneous consideration at any other journal or conference (only one formatted copy is submitted).\n"
        f"2. **Preprints & Companion Manuscripts:** Prior open baselines are archived on CERN/Zenodo (`10.5281/zenodo.23598779`), Elsevier SSRN (`10.2139/ssrn.7753821`), and `[INSERT NEW DOI IF POSTED]`. {overlap}\n"
        "3. **Funding & APC Track:** No undisclosed external funding supports this submission; we explicitly request the **subscription / non-OA (USD 0 APC)** option.\n"
        f"4. **Conflicts of Interest & Ethics:** The author declares no competing financial or personal interests. {ethics}\n"
        "5. **Hardware & Maturity Honesty:** Experiments were executed on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover locally); limitations are disclosed explicitly in the text.\n"
        "6. **Authorship Approval:** `[Sole author Kamran Saberifard — OR add approved co-author(s) ONLY with written consent and CRediT roles]`.\n\n"
        "**Optional Suggested Reviewers (Fill Real Independent Experts Only):**\n"
        "1. `[Name, Affiliation, Official Institutional Email, Area of Expertise]`\n"
        "2. `[Name, Affiliation, Official Institutional Email, Area of Expertise]`\n"
        "3. `[Name, Affiliation, Official Institutional Email, Area of Expertise]`\n"
        "4. `[Name, Affiliation, Official Institutional Email, Area of Expertise]`\n\n"
        "Thank you sincerely for your time and editorial consideration. All reproducible scripts, benchmark ledgers, and verification summaries are available upon request.\n\n"
        "Sincerely,\n"
        f"**{AUTHOR}** (Corresponding Author)  \n"
        f"{AFFIL} | {EMAILS}\n"
    )


def make_letter_tex_body(rec, live_title: str, quarantined: bool = False) -> str:
    num, slug, rel_tex, short_lbl, prim_j, back_j, contrib, overlap, ethics, hls = rec
    banner = (
        r"\noindent\fbox{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule\relax}{\centering\footnotesize\textbf{QUARANTINE DRAFT --- THESIS-BOUND (prop17): DO NOT SUBMIT WITHOUT WRITTEN SUPERVISOR APPROVAL}}}\par\vspace{4pt}" + "\n"
        if quarantined else ""
    )
    hl_tex = "\n".join(r"  \item " + tex_esc(h) for h in hls)
    return (
        banner
        + r"{\footnotesize\textbf{" + tex_esc(AUTHOR) + r"} $\cdot$ " + tex_esc(AFFIL) + r"\\"
        + r"\texttt{" + tex_esc(EMAILS) + r"} $\cdot$ \texttt{" + tex_esc(WEB) + r"} $\cdot$ ORCID: \texttt{[INSERT ORCID]}}\\[1pt]"
        + r"\rule{\textwidth}{0.6pt}\\[6pt]"
        + r"\begin{minipage}[t]{0.68\textwidth}\small\textbf{To:} Editor-in-Chief, " + tex_esc(prim_j) + r"\\ \textit{Backup venue: " + tex_esc(back_j) + r" --- Track: USD~0 Subscription / Non-OA}\end{minipage}\hfill"
        + r"\begin{minipage}[t]{0.29\textwidth}\raggedleft\small\textbf{Date:} [Filing Date]\\ \textbf{Paper:} \#" + num + r"\end{minipage}\\[8pt]"
        + r"\noindent\textbf{Subject: Submission of Original Manuscript --- ``" + tex_esc(live_title) + r"''}\\[5pt]"
        + r"Dear Editor-in-Chief,\par\vspace{3pt}"
        + r"Please consider our original manuscript entitled \textbf{``" + tex_esc(live_title) + r"''} for publication in \textbf{" + tex_esc(prim_j) + r"} under the traditional subscription (USD~0 APC) publishing track.\par\vspace{3pt}"
        + r"\textbf{Contribution \& Significance:} This manuscript " + tex_esc(contrib) + r"\par\vspace{3pt}"
        + r"\textbf{Highlights:}\begin{itemize}\setlength{\itemsep}{0.8pt}\setlength{\topsep}{1.5pt}" + "\n" + hl_tex + "\n" + r"\end{itemize}\par\vspace{2pt}"
        + r"\textbf{Editorial Declarations:}\begin{enumerate}\setlength{\itemsep}{1.0pt}\setlength{\topsep}{1.5pt}\small" + "\n"
        + r"  \item \textbf{Originality \& Exclusivity:} Original work, not published previously and \textbf{not} under simultaneous review elsewhere (one formatted PDF submitted)." + "\n"
        + r"  \item \textbf{Preprints \& Overlap:} Open baselines archived at Zenodo \texttt{10.5281/zenodo.23598779}, SSRN \texttt{10.2139/ssrn.7753821}, and \texttt{[NEW DOI]}. " + tex_esc(overlap) + "\n"
        + r"  \item \textbf{Funding \& Zero-APC:} No undisclosed external funding; traditional subscription (USD~0 APC) track requested." + "\n"
        + r"  \item \textbf{COI \& Ethics:} No competing interests declared. " + tex_esc(ethics) + "\n"
        + r"  \item \textbf{Hardware Honesty:} Virtualized Ubuntu~26.04 host (no physical TPM~2.0, ARM64, BlueField-3, TDX/SEV-SNP, Z3/Lean~4, or zk-STARK prover locally); limitations stated explicitly." + "\n"
        + r"  \item \textbf{Authorship Approval:} [Sole author Kamran Saberifard --- OR approved contributing co-author(s) with CRediT roles]." + "\n"
        + r"\end{enumerate}\par\vspace{2pt}"
        + r"\small\textbf{Suggested Reviewers (Optional --- Insert Real Independent Experts Only):} "
        + r"(1)~[Name, Institution, Email]; (2)~[Name, Institution, Email]; (3)~[Name, Institution, Email]; (4)~[Name, Institution, Email].\par\vspace{4pt}"
        + r"\normalsize Thank you for your editorial consideration. Reproducible scripts and ledgers are available upon request.\par\vspace{6pt}"
        + r"Sincerely,\\[10pt]\textbf{" + tex_esc(AUTHOR) + r"} (Corresponding Author) --- " + tex_esc(AFFIL) + "\n"
    )


PREAMBLE = (
    r"\documentclass[9.5pt,a4paper]{article}" + "\n"
    r"\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{mathptmx}" + "\n"
    r"\usepackage[a4paper,margin=1.8cm,top=1.55cm,bottom=1.5cm]{geometry}" + "\n"
    r"\usepackage{microtype}\usepackage{enumitem}\usepackage{parskip}\usepackage[hidelinks,bookmarksopen=true]{hyperref}" + "\n"
    r"\pagestyle{empty}\setlength{\parindent}{0pt}\setlength{\parskip}{2.5pt plus 1pt minus 0pt}\emergencystretch=2em" + "\n"
)


def compile_pdf(stem: str, body: str, dest: Path, passes: int = 2):
    tf = BUILD / f"{stem}.tex"
    tf.write_text(PREAMBLE + r"\begin{document}" + "\n" + body + "\n" + r"\end{document}" + "\n", encoding="utf-8")
    for _ in range(passes):
        res = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{stem}.tex"],
                             cwd=BUILD, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if res.returncode != 0:
            tail = (BUILD / f"{stem}.log").read_text(encoding="utf-8", errors="ignore").splitlines()[-25:]
            print("\n".join(tail))
            raise RuntimeError(f"pdflatex failed on {stem}.tex")
    dest.write_bytes((BUILD / f"{stem}.pdf").read_bytes())
    log = (BUILD / f"{stem}.log").read_text(encoding="utf-8", errors="ignore")
    severe = len(re.findall(r"Overfull \\hbox \([1-9][0-9]+\.|Error|Undefined control|Missing character", log))
    minor = len(re.findall(r"Overfull \\hbox \([0-9]+\.", log))
    return minor, severe


audit = []
comb_md = ["# All 18 Independent Non-`prop17` Submission Cover Letters", "",
           f"**Author:** {AUTHOR} ({AFFIL}) | **Note:** `prop17` is quarantined in `_prop17_supervisor_only/`.", "", "---", ""]
comb_tex_parts = [
    r"\vspace*{0.22\textheight}\begin{center}\rule{\textwidth}{1.0pt}\\[10pt]"
    r"{\LARGE\bfseries Journal Submission Cover Letters}\\[6pt]"
    r"{\large All 18 Independent Non-prop17 Manuscripts (Zero-APC Tracks)}\\[10pt]"
    r"\rule{0.6\textwidth}{0.6pt}\\[10pt]"
    r"\small\textbf{Author:} " + tex_esc(AUTHOR) + r"\\" + tex_esc(AFFIL) + r"\\\texttt{" + tex_esc(EMAILS) + r"}\\[8pt]"
    r"\footnotesize\textit{Thesis-bound prop17 is strictly quarantined inside \texttt{\_prop17\_supervisor\_only/}. Fill \texttt{[Filing Date]}, \texttt{[ORCID]}, \texttt{[NEW DOI]}, and optional reviewer slots before submitting.}"
    r"\end{center}\clearpage\tableofcontents\clearpage"
]

# 18 Independent cover letters
for rec in INDEPENDENT:
    num, slug, rel_tex, short_lbl = rec[0], rec[1], rec[2], rec[3]
    live_title = extract_live_title(rel_tex, short_lbl)
    md_str = make_letter_md(rec, live_title, quarantined=False)
    (OUT / f"{num}_{slug}_COVER_LETTER.md").write_text(md_str, encoding="utf-8")
    comb_md += [md_str, "---", ""]
    body_tex = make_letter_tex_body(rec, live_title, quarantined=False)
    mn, sv = compile_pdf(f"cl_{num}_{slug}", body_tex, OUT / f"{num}_{slug}_COVER_LETTER.pdf")
    audit.append((f"{num}_{slug}_COVER_LETTER.pdf", mn, sv))
    comb_tex_parts.append(r"\phantomsection\addcontentsline{toc}{section}{\#" + num + ": " + tex_esc(short_lbl) + "}\n" + body_tex + "\n" + r"\clearpage" + "\n")

# Combined book
(OUT / "00_ALL_18_INDEPENDENT_COVER_LETTERS.md").write_text("\n".join(comb_md), encoding="utf-8")
mn, sv = compile_pdf("cl_00_combined", "\n".join(comb_tex_parts), OUT / "00_ALL_18_INDEPENDENT_COVER_LETTERS.pdf", passes=3)
audit.append(("00_ALL_18_INDEPENDENT_COVER_LETTERS.pdf", mn, sv))

# Quarantined prop17 cover letter
p17_title = extract_live_title(PROP17_REC[2], PROP17_REC[3])
p17_md = make_letter_md(PROP17_REC, p17_title, quarantined=True)
(QUAR / "19_journal_prop17_elsevier_v2_COVER_LETTER.md").write_text(p17_md, encoding="utf-8")
mn, sv = compile_pdf("cl_19_prop17", make_letter_tex_body(PROP17_REC, p17_title, quarantined=True), QUAR / "19_journal_prop17_elsevier_v2_COVER_LETTER.pdf")
audit.append(("_prop17_supervisor_only/19_journal_prop17_elsevier_v2_COVER_LETTER.pdf", mn, sv))

# 10-Second Supervisor Sign-Off Email (EN + Persian transliteration/guide note)
signoff_md = f"""# 10-Second Supervisor Sign-Off Email (`prop17` — Thesis-Bound Manuscript)

**Subject:** Ready for 2-Minute Sign-Off — Final M.Sc. Thesis Manuscript Submission (`journal_prop17/elsevier_v2`)

Dear Dr. `[Supervisor Lastname]`,

I hope you are well. I have finalized the complete submission package for our M.Sc. thesis manuscript **`"{p17_title}"`** (`journal_prop17/elsevier_v2/main.pdf`, 13 pp.) including the formatted PDF, cover letter, highlights, and declarations, so that zero editing or formatting effort is needed from your side.

To stay on schedule for upcoming graduation and doctoral timelines, I would like to submit it to **`[Target Elsevier Journal -- USD 0 Subscription Track]`** by **`[Target Date, e.g., 7 days out]`**.

Could you please reply with one brief confirmation line?
* **Option A:** *"Approved as co-author"* — I will submit immediately and forward the editorial confirmation receipt; **OR**
* **Option B:** *"Please proceed as sole author (with acknowledgment)"* — if your schedule does not allow reviewing at this stage.

If you would like any specific revisions first, please send a short note before **`[Target Date]`**. Thank you sincerely for your time and guidance.

Respectfully,  
**{AUTHOR}**  
{AFFIL} | {EMAILS}
"""
(QUAR / "00_10_SECOND_SUPERVISOR_SIGN_OFF_EMAIL.md").write_text(signoff_md, encoding="utf-8")

signoff_tex = (
    r"\begin{center}{\Large\bfseries 10-Second Supervisor Sign-Off Email (prop17)}\\[4pt]\rule{\textwidth}{0.8pt}\end{center}\vspace{4pt}"
    + r"\textbf{Subject:} Ready for 2-Minute Sign-Off --- Final M.Sc.\ Thesis Manuscript Submission (\texttt{journal\_prop17/elsevier\_v2})\\[6pt]"
    + r"Dear Dr.\ [Supervisor Lastname],\par\vspace{4pt}"
    + r"I hope you are well. I have finalized the complete submission package for our M.Sc.\ thesis manuscript \textbf{``" + tex_esc(p17_title) + r"''} (\texttt{journal\_prop17/elsevier\_v2/main.pdf}, 13~pp.) including the formatted PDF, cover letter, highlights, and declarations, so that zero editing or formatting effort is needed from your side.\par\vspace{4pt}"
    + r"To stay on schedule for upcoming graduation and doctoral timelines, I would like to submit it to \textbf{[Target Elsevier Journal --- USD~0 Subscription Track]} by \textbf{[Target Date]}.\par\vspace{4pt}"
    + r"Could you please reply with one brief confirmation line?\begin{itemize}"
    + r"\item \textbf{Option A:} ``Approved as co-author'' --- I will submit immediately and forward the editorial confirmation receipt; \textbf{OR}"
    + r"\item \textbf{Option B:} ``Please proceed as sole author (with acknowledgment)'' --- if your schedule does not allow reviewing at this stage."
    + r"\end{itemize}\par\vspace{4pt}"
    + r"If you would like any specific revisions first, please send a short note before [Target Date]. Thank you sincerely for your time and guidance.\par\vspace{8pt}"
    + r"Respectfully,\\[10pt]\textbf{" + tex_esc(AUTHOR) + r"} --- " + tex_esc(AFFIL) + r"\\ \texttt{" + tex_esc(EMAILS) + r"}"
)
mn, sv = compile_pdf("cl_00_signoff", signoff_tex, QUAR / "00_10_SECOND_SUPERVISOR_SIGN_OFF_EMAIL.pdf")
audit.append(("_prop17_supervisor_only/00_10_SECOND_SUPERVISOR_SIGN_OFF_EMAIL.pdf", mn, sv))

sev_t = sum(s for _, _, s in audit)
min_t = sum(m for _, m, _ in audit)
print(f"\nDONE: Generated 21 cover-letter/sign-off PDFs + 21 matching MDs (42 files total).")
print(f"PDF AUDIT ({len(audit)} PDFs): severe(>10pt/err/missing)={sev_t}, minor_overfull={min_t}")
for nm, m, s in audit:
    if m or s:
        print(f"  NOTICE {nm}: minor={m}, severe={s}")
sys.exit(0)
