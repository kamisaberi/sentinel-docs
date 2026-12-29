#!/usr/bin/env python3
"""
Platform-Specific Upload Pack Builder for all 18 Independent Non-prop17 Papers:
  - ssrn/                : 18 PDFs (elsevier/main.pdf) + 00_SSRN_UPLOAD_GUIDE.{md,pdf}
  - zenodo/              : 18 PDFs (springer/main.pdf, crisp 1-col) + 00_ZENODO_UPLOAD_GUIDE.{md,pdf}
  - researchgate_collab/ : 18 DISTINCT PDFs = 1-page B&W Collaboration Call Cover + industrial_dossier/main.pdf
                           (merged cleanly via pdfunite) + 18 cover MDs + 00_RESEARCHGATE_GUIDE.{md,pdf}
  - 00_PLATFORM_SELECTION_MATRIX.{md,pdf}
EXPLICITLY EXCLUDES prop17. Zero symlinks. Strictly read-only over thesis_and_preprints/.
"""
from datetime import datetime
from pathlib import Path
import re
import shutil
import subprocess
import sys

ACAD = Path("/home/kami/sentinel-docs/temp/01_academic")
TP = ACAD / "thesis_and_preprints"
KIT = ACAD / "independent_publication_launch_kit_2026_12_29"
OUT = KIT / "platform_upload_packs"

SSRN_DIR = OUT / "ssrn"
ZEN_DIR = OUT / "zenodo"
RG_DIR = OUT / "researchgate_collab"
BUILD_DIR = OUT / "_rg_build"

for d in (SSRN_DIR, ZEN_DIR, RG_DIR, BUILD_DIR):
    d.mkdir(parents=True, exist_ok=True)

AUTHOR = "Kamran Saberifard"
AFFIL = "Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran"
EMAILS = "kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com"
WEB = "https://www.aryorithm.com"

# (num, slug, short_label, folder, already_built, extension_call, overlap_note, target_audience)
PAPERS = [
    ("01", "track1_spkg_ebpf_wasm3", "Track 1: .spkg eBPF + Rust Wasm3 Hot-Patch",
     "same_machine_spkg_bytecode_hotpatch_papers",
     "37/37 CO-RE eBPF & #![no_std] Rust Wasm3 .spkg payloads; 2.5M libm3.a runs; Ed25519 + 4-way SHA-256 Merkle signing; compared vs. Suricata/Zeek/nftables.",
     "Formal verifier proofs (Z3 / Lean 4), physical ARM64 / TPM 2.0 attestation benchmarks, or SmartNIC/DPU (BlueField-3) deployment evaluation.",
     "Cross-cites Project #1 (#03) clearly (supply-chain hot-patching vs. synchronous W^X).",
     "eBPF/XDP, Wasm sandboxing, OS security & formal-methods researchers (EU / UK / AU / JP / KR)."),
    ("02", "paper_c_v2_libfuzzer_dissectors", "Paper C v2: libFuzzer + 10K -O3 Dissectors",
     "same_machine_libfuzzer_dissectors_papers",
     "134.60M live Clang 21 libFuzzer+ASan+UBSan runs (0 crashes/UB, +91.0% dict edge gain on ics-guard); 5M -O3 .so calls (3.3-6.1 ns/pkt) vs. TShark/Zeek/Suricata; real AppArmor & RTLD_NODELETE fixes.",
     "Multi-hour / multi-core fuzz campaigns (AFL++/LibAFL), symbolic/concolic execution, or evaluation on additional production OSS parsers.",
     "Distinct memory-safety & differential fuzzing scope; cites Zenodo/SSRN baseline.",
     "Fuzzing, software testing, program analysis & memory-safety labs (EU / UK / AU / JP / KR)."),
    ("03", "project1_kernel_ebpf_xdp", "Project #1: Kernel eBPF/XDP & Sync W^X",
     "same_machine_kernel_ebpf_benchmark_papers",
     "Same-machine kernel eBPF/XDP drop & synchronous enforcement benchmark vs. Suricata/Falco/Tetragon; BETH 1.14M-row trace baseline.",
     "Multi-kernel LTS regression matrix, physical server-NIC line-rate profiling, ARM64 evaluation, or formal state-machine verification.",
     "Cross-cites Track 1 (#01) clearly.",
     "Linux kernel security, container runtime & observability researchers (EU / UK / AU / JP / KR)."),
    ("04", "project0_ot_cps_wire", "Project #0: Unified OT Wire, Flow/ASDU & HIL CPS",
     "same_machine_ot_cps_benchmark_papers",
     "Same-machine OT wire & flow/ASDU safety-gate benchmark on public datasets (HAI, BATADAL, SKAB, IEC-104) vs. Suricata/Zeek.",
     "Physical PLC / hardware-in-the-loop (HIL) testbed validation, IEC-61850/DNP3 field captures, or formal safety-envelope proofs.",
     "Confirm non-overlap with thesis-bound prop17 before public posting!",
     "Industrial OT safety, SCADA reliability & CPS dependability groups (EU / UK / AU / JP / KR)."),
    ("05", "paper_b_v2_real_l3_onnx", "Paper B v2: Real L3 ONNX 100-Pillar Edge AI",
     "same_machine_real_l3_onnx_100pillar_papers",
     "100/100 single-file opset-17 ONNX models (9.4 KB ea.) across 11 public datasets (incl. ESA OPSSAT-AD 0.9444 AUROC); 3.37x lower ECE; Wald guard rescued 6/6 hai_86ch; 31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY disclosed.",
     "Finite-sample theoretical bounds on the Wald sign-consistency guard, additional real-world sensor deployments, or ARM64/NPU quantization benchmarks.",
     "Transparently preserves 31 empirical / 69 proxy split.",
     "Trustworthy ML, calibration, anomaly detection & edge-AI labs (EU / UK / AU / JP / KR)."),
    ("06", "soc_siem_benchmark", "SOC / SIEM Same-Machine Benchmark",
     "same_machine_soc_siem_benchmark_papers",
     "Same-machine SOC/SIEM alert triage, throughput & resource-footprint benchmark.",
     "Multi-node distributed HA cluster profiling (beyond single-VM baseline), analyst usability study, or real-enterprise alert-stream evaluation.",
     "Check distinction vs. #16 (journal_sentinel_sovereign_soc).",
     "Enterprise SOC, SIEM engineering & SecOps researchers (EU / UK / AU / JP / KR)."),
    ("07", "genai_copilot_benchmark", "GenAI Copilot Same-Machine Benchmark",
     "same_machine_genai_copilot_benchmark_papers",
     "Local quantized CPU SLM copilot latency, memory & benchmark evaluation.",
     "Expanded open-weight SLM families, adversarial prompt-injection red-teaming, or GPU/NPU quantization studies.",
     "Check distinction vs. #15 (journal_prop26 TRiSM/CBF).",
     "Applied LLM security, efficient local inference & SecOps AI labs (EU / UK / AU / JP / KR)."),
    ("08", "realtime_xai_benchmark", "Real-Time XAI Same-Machine Benchmark",
     "same_machine_realtime_xai_benchmark_papers",
     "Real-time explainable AI attribution latency & fidelity benchmark (zero dual-use risk).",
     "Human-comprehension user studies, drift-stability proofs, or embedded NPU attribution profiling.",
     "Check distinction vs. #11 (journal_prop04 xai_water).",
     "XAI, interpretable ML & EU AI Act transparency labs (EU / UK / AU / JP / KR)."),
    ("09", "wifi_csi_health", "WiFi CSI Health Sensing Benchmark",
     "same_machine_wifi_csi_health_papers",
     "Contactless WiFi CSI health-monitoring benchmark (ZERO dual-use/ATAS sensitivity — cleanest civil paper!).",
     "IRB-approved multi-subject hospital/home CSI datasets, cross-room generalization, and differential-privacy guarantees.",
     "Zero overlap with prop17 or cyber/OT modules.",
     "Ambient assisted living, healthcare IoT & RF sensing labs (EU / UK / AU / JP / KR)."),
    ("10", "project5_aerospace_robotics", "Project #5: Aerospace & Robotics Safety",
     "project5_aerospace_robotics_benchmark_papers",
     "Same-machine robotics & safety-envelope benchmark suite.",
     "Physical cobot/rover testbed measurements, formal CBF reachability proofs (Z3/dReal), or certified ROS2/CAN-FD fault injection.",
     "Confirm non-overlap with prop17 sub1/sub3 before public posting!",
     "Civil robotics safety, CBF & formal CPS verification groups (EU / UK / AU / JP / KR)."),
    ("11", "journal_prop04_xai_water", "Journal Prop #04: XAI for Water Infrastructure",
     "journal_prop04",
     "Explainable anomaly monitoring framework for water-infrastructure telemetry.",
     "Real utility operator feedback, seasonal sensor-drift validation, or field-deployed interpretability evaluation.",
     "Check distinction vs. #08 (realtime_xai_benchmark).",
     "Smart water networks, civil infrastructure ML & XAI labs (EU / UK / AU / JP / KR)."),
    ("12", "journal_prop05_ood_honeynet", "Journal Prop #05: OOD & Honeynet Telemetry",
     "journal_prop05",
     "Out-of-distribution detection & defensive honeynet telemetry architecture.",
     "Live multi-region open honeypot feeds, concept-drift bounds, or cross-dataset generalization.",
     "Distinct standalone contribution.",
     "Network deception, honeynet & OOD-detection researchers (EU / UK / AU / JP / KR)."),
    ("13", "journal_prop21_counterfactual_cbf", "Journal Prop #21: Counterfactual CBF",
     "journal_prop21",
     "Counterfactual Control Barrier Functions (CBF) formulation & benchmark.",
     "Formal theorem proving (dReal / Lean 4), physical robotic-arm/mobile-robot tests, or stochastic CBF guarantees.",
     "Distinct control-theory contribution.",
     "Control theory, safe autonomy & formal-safety labs (EU / UK / AU / JP / KR)."),
    ("14", "journal_prop22_disentangled_bvae", "Journal Prop #22: Disentangled Beta-VAE",
     "journal_prop22",
     "Physics-disentangled Beta-VAE representation & conformal-prediction framework (zero dual-use risk).",
     "Theoretical identifiability proofs, multi-modality benchmarks, or adversarial latent-perturbation studies.",
     "Distinct ML/representation-learning contribution.",
     "Representation learning, VAEs & conformal-prediction labs (EU / UK / AU / JP / KR)."),
    ("15", "journal_prop26_trism_cbf_copilot", "Journal Prop #26: TRiSM + CBF AI Copilot",
     "journal_prop26",
     "AI-TRiSM governance & CBF-bounded action guardrail architecture for AI copilots.",
     "Formal barrier proofs for LLM tool calling, multi-agent safety testing, or EU AI Act compliance mapping.",
     "Check distinction vs. #07 (genai_copilot_benchmark).",
     "AI governance, TRiSM & LLM-safety researchers (EU / UK / AU / JP / KR)."),
    ("16", "journal_sentinel_sovereign_soc", "Journal: Sovereign Air-Gapped SOC",
     "journal_sentinel_sovereign_soc",
     "Sovereign air-gapped enterprise SOC architecture & local-inference evaluation.",
     "Multi-host HA cluster benchmarking, formal zero-trust access proofs, or privacy-preserving audit logs.",
     "Check distinction vs. #06 (soc_siem_benchmark).",
     "Air-gapped infrastructure & enterprise security architecture groups (EU / UK / AU / JP / KR)."),
    ("17", "sok_projects0_to_6", "SoK: Projects #0-#6 & Sovereign CPS",
     "sok_projects0_to_6_and_sovereign_cps",
     "Cross-layer Systematization of Knowledge (SoK) synthesizing Projects #0-#6.",
     "Invite 1-2 senior European survey authors to expand taxonomy, related-work breadth & comparative baselines.",
     "Cite companion Zenodo/SSRN DOIs cleanly once live.",
     "SoK / survey editors & systems-security group leaders (EU / UK / AU / JP / KR)."),
    ("18", "preprint_industrial_qualification_v2", "Industrial Qualification v2 (Preprint)",
     "preprint_industrial_qualification_v2",
     "Six-pillar cyber-physical qualification & reproducible sealing technical report.",
     "Cross-platform independent reproduction (ARM64 / bare-metal HIL) & external artifact-evaluation validation.",
     "Confirm non-overlap with prop17 thesis before posting.",
     "Reproducible-research, testing & artifact-evaluation committees (EU / UK / AU / JP / KR)."),
]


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


def extract_live_title(pdf_path: Path, fallback: str) -> str:
    if pdf_path.is_file():
        tex_p = pdf_path.with_name("main.tex")
        if tex_p.is_file():
            raw = tex_p.read_text(encoding="utf-8", errors="ignore")
            m = re.search(r"\\(?:title|Title)(?:\[[^\]]*\])?\{", raw)
            if m:
                i, depth = m.end(), 1
                while i < len(raw) and depth > 0:
                    if raw[i] == "\\":
                        i += 2; continue
                    if raw[i] == "{": depth += 1
                    elif raw[i] == "}": depth -= 1
                    i += 1
                t = raw[m.end():i - 1]
                t = re.sub(r"\\[a-zA-Z]+\*?", " ", t).replace("{", "").replace("}", "").replace("$", "")
                t = re.sub(r"\s+", " ", t).strip()
                if len(t) > 12:
                    return t
    return fallback


def compile_simple_pdf(stem: str, tex: str, dest: Path):
    tf = BUILD_DIR / f"{stem}.tex"
    tf.write_text(tex, encoding="utf-8")
    for _ in range(2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{stem}.tex"],
            cwd=BUILD_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        if res.returncode != 0:
            tail = (BUILD_DIR / f"{stem}.log").read_text(encoding="utf-8", errors="ignore").splitlines()[-25:]
            print("\n".join(tail))
            raise RuntimeError(f"pdflatex failed on {stem}.tex")
    dest.write_bytes((BUILD_DIR / f"{stem}.pdf").read_bytes())


def merge_cover_and_paper(cover_pdf: Path, body_pdf: Path, out_pdf: Path):
    res = subprocess.run(["pdfunite", str(cover_pdf), str(body_pdf), str(out_pdf)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"pdfunite failed for {out_pdf.name}: {res.stderr.strip()}")


COVER_PREAMBLE = (
    r"\documentclass[10pt,a4paper]{article}" + "\n"
    r"\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{lmodern}" + "\n"
    r"\usepackage[a4paper,margin=1.65cm,top=1.7cm,bottom=1.7cm]{geometry}" + "\n"
    r"\usepackage{microtype}\usepackage{booktabs}\usepackage{array}\usepackage{enumitem}" + "\n"
    r"\usepackage{parskip}\usepackage{fancyhdr}\usepackage[hidelinks]{hyperref}" + "\n"
    r"\setlength{\parindent}{0pt}\setlength{\parskip}{4pt plus 1pt minus 0pt}\emergencystretch=2em" + "\n"
    r"\pagestyle{fancy}\fancyhf{}" + "\n"
    r"\fancyhead[L]{\footnotesize\textsc{Open Preprint --- ResearchGate Collaboration Edition}}" + "\n"
    r"\fancyhead[R]{\footnotesize\textsc{Seeking Substantive Co-Authors}}" + "\n"
    r"\fancyfoot[L]{\footnotesize Kamran Saberifard --- Mehr Astan University, Iran}" + "\n"
    r"\fancyfoot[R]{\footnotesize Cover Page (Preprint Follows)}" + "\n"
    r"\renewcommand{\headrulewidth}{0.4pt}\renewcommand{\footrulewidth}{0.4pt}" + "\n"
)

ssrn_ok = zen_ok = rg_ok = 0

for num, slug, short_lbl, folder, already_built, ext_call, overlap_note, audience in PAPERS:
    base = TP / folder
    els_pdf = base / "elsevier/main.pdf"
    spr_pdf = base / "springer/main.pdf"
    ind_pdf = base / "industrial_dossier/main.pdf"

    if els_pdf.is_file():
        shutil.copy2(els_pdf, SSRN_DIR / f"{num}_{slug}_SSRN.pdf")
        ssrn_ok += 1
    if spr_pdf.is_file():
        shutil.copy2(spr_pdf, ZEN_DIR / f"{num}_{slug}_ZENODO.pdf")
        zen_ok += 1

    # Distinct ResearchGate Collaboration Edition = 1-page Call Cover + industrial_dossier/main.pdf
    body_src = ind_pdf if ind_pdf.is_file() else (spr_pdf if spr_pdf.is_file() else els_pdf)
    live_title = extract_live_title(els_pdf, short_lbl)

    rg_md = (
        f"# ResearchGate Open Preprint & Collaboration Call (#{num})\n\n"
        f"**Title:** {live_title}  \n"
        f"**Author:** {AUTHOR} ({AFFIL})  \n"
        f"**Contact:** {EMAILS} | {WEB}  \n"
        "**Status:** Open Preprint (NOT yet peer-reviewed; NOT under simultaneous review elsewhere)  \n"
        "**Canonical DOI:** `[INSERT LIVE ZENODO / SSRN DOI]`\n\n"
        "## What Is Already Built & Verified\n"
        f"{already_built}\n\n"
        "## Substantive Next-Stage Extensions (Seeking Co-Authors!)\n"
        f"* **Target Collaborators:** {audience}\n"
        f"* **Proposed Joint Extension:** {ext_call}\n\n"
        "## Ethics, Provenance & Honest Limitations\n"
        f"* **Overlap / Relationship Note:** {overlap_note}\n"
        "* **Authorship Rule:** Strictly follows COPE / IEEE / Elsevier guidelines — co-authorship is earned solely through substantive intellectual contribution to the next-stage extension (zero gift/guest authorship).\n"
        "* **Environment Note:** Baseline experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover locally).\n"
    )
    (RG_DIR / f"{num}_{slug}_RG_COVER.md").write_text(rg_md, encoding="utf-8")

    cover_tex = (
        COVER_PREAMBLE
        + r"\begin{document}" + "\n"
        + r"\begin{center}" + "\n"
        + r"\rule{\textwidth}{1.2pt}\\[6pt]" + "\n"
        + r"{\footnotesize\bfseries OPEN PREPRINT $\cdot$ TECHNICAL CRITIQUE \& COLLABORATION EDITION}\\[6pt]" + "\n"
        + r"{\Large\bfseries " + tex_esc(live_title) + r"}\\[6pt]" + "\n"
        + r"\rule{0.7\textwidth}{0.6pt}\\[6pt]" + "\n"
        + r"\small\textbf{Author:} " + tex_esc(AUTHOR) + r"\\" + tex_esc(AFFIL) + r"\\" + "\n"
        + r"\texttt{" + tex_esc(EMAILS) + r"} \;|\; \texttt{" + tex_esc(WEB) + r"}\\[4pt]" + "\n"
        + r"\textbf{Status:} Open Preprint (Not Yet Peer-Reviewed) \;|\; \textbf{DOI:} \texttt{[ADD ZENODO / SSRN DOI]}\\[4pt]" + "\n"
        + r"\rule{\textwidth}{0.9pt}\end{center}" + "\n"
        + r"\vspace{6pt}" + "\n"
        + r"\noindent\fbox{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule\relax}{\small"
        + r"\textbf{INVITATION FOR SUBSTANTIVE RESEARCH COLLABORATION}\\[3pt]"
        + r"I am actively welcoming technical critique and \textbf{genuine co-authorship collaboration} on the next-stage extension of this work (not gift authorship on the existing draft). Researchers worldwide---especially groups in \textbf{Europe, the UK, Australia, Japan, and South Korea} with access to hardware, datasets, or formal-verification expertise---are warmly invited to reach out for a brief 20-minute scoping call.}}" + "\n"
        + r"\par\medskip\noindent{\normalsize\bfseries 1. What Is Already Built \& Reproducibly Verified}\par\vspace{1.5pt}\hrule\vspace{3pt}" + "\n"
        + tex_esc(already_built) + "\n"
        + r"\par\medskip\noindent{\normalsize\bfseries 2. Open Next-Stage Extension Opportunities (Co-Author Contribution Areas)}\par\vspace{1.5pt}\hrule\vspace{3pt}" + "\n"
        + r"\begin{itemize}" + "\n"
        + r"  \item \textbf{Proposed Extension Scope:} " + tex_esc(ext_call) + "\n"
        + r"  \item \textbf{Ideal Collaborator Profile:} " + tex_esc(audience) + "\n"
        + r"  \item \textbf{Available Upon Reply:} Full source scripts, benchmark harnesses, reproducible JSON ledgers, and CTest logs." + "\n"
        + r"\end{itemize}" + "\n"
        + r"\par\medskip\noindent{\normalsize\bfseries 3. Research Integrity, Overlap \& Environment Transparency}\par\vspace{1.5pt}\hrule\vspace{3pt}" + "\n"
        + r"\begin{itemize}" + "\n"
        + r"  \item \textbf{Authorship Ethics:} Co-authorship strictly follows COPE / IEEE / ACM / Elsevier intellectual-contribution rules with written CRediT role agreements prior to joint work." + "\n"
        + r"  \item \textbf{Companion Relationship:} " + tex_esc(overlap_note) + "\n"
        + r"  \item \textbf{Honest Hardware Disclosure:} Local baseline executed on virtualized Ubuntu~26.04 (no physical TPM~2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean~4, or zk-STARK prover locally)." + "\n"
        + r"  \item \textbf{Target Publication Track:} Zero-APC subscription / hybrid Q1 journal (or peer-reviewed workshop) upon completing the joint extension." + "\n"
        + r"\end{itemize}" + "\n"
        + r"\vfill\rule{\textwidth}{0.4pt}\\[3pt]"
        + r"\footnotesize\textit{The complete technical manuscript follows immediately on the next page. Correspondence: \texttt{" + tex_esc(EMAILS) + r"}.}\end{document}" + "\n"
    )
    cov_pdf = BUILD_DIR / f"rg_cover_{num}_{slug}.pdf"
    compile_simple_pdf(f"rg_cover_{num}_{slug}", cover_tex, cov_pdf)
    if body_src.is_file():
        merge_cover_and_paper(cov_pdf, body_src, RG_DIR / f"{num}_{slug}_RESEARCHGATE_COLLAB.pdf")
        rg_ok += 1

# --- WRITE PLATFORM GUIDES & MASTER SELECTION MATRIX (.md + .pdf) ---
guides = [
    (OUT / "00_PLATFORM_SELECTION_MATRIX", "Platform Selection Matrix: Which of the 7 Formats Goes Where?", [
        ("Elsevier SSRN", "ssrn/*_SSRN.pdf (from elsevier/main.pdf)", "Native Elsevier 2-col layout; clean preprint feel without MDPI volume/issue headers."),
        ("CERN / Zenodo (Canonical DOI)", "zenodo/*_ZENODO.pdf (from springer/main.pdf)", "Crisp 1-column screen reading; mint one CC-BY-4.0 DOI per distinct paper."),
        ("ResearchGate (Co-Author Edition)", "researchgate_collab/*_RESEARCHGATE_COLLAB.pdf", "Distinct 1-page Collaboration Call Cover + industrial_dossier/main.pdf via pdfunite."),
        ("ORCID / Google Scholar", "Link Zenodo + SSRN DOIs", "Consolidates citations cleanly under one profile (avoid duplicate format entries)."),
        ("Primary Zero-APC Journal", "elsevier / ieee / springer / acm (1 only!)", "USD 0 subscription/hybrid track; NEVER submit two venues simultaneously."),
        ("MDPI Backup", "mdpi/main.pdf (ONLY if 100% fee-waived)", "Avoid paid Gold OA from Iran; never post mdpi/main.pdf as a public preprint."),
        ("prop17 (Thesis Paper)", "EXCLUDED / QUARANTINED", "Hold back until supervisor gives written sign-off (protects M.Sc. defense)."),
    ]),
    (SSRN_DIR / "00_SSRN_UPLOAD_GUIDE", "SSRN Upload Guide (18 Non-prop17 Papers)", [
        ("Format Used", "elsevier/main.pdf copied cleanly into ssrn/", "Avoids fake journal-volume headers; matches Elsevier house readability."),
        ("Before Uploading", "Confirm non-overlap on #04 & #10 vs. prop17", "Never upload prop17 without written supervisor consent."),
        ("Upload Rule", "1 canonical PDF per distinct paper", "Never upload all 7 venue formats to SSRN."),
        ("Double-Blind Check", "Check USENIX/CCS/NDSS/S&P rules first", "Only post preprints before conferences whose policy permits non-anonymous preprints."),
    ]),
    (ZEN_DIR / "00_ZENODO_UPLOAD_GUIDE", "CERN / Zenodo Upload Guide (Primary Open DOIs)", [
        ("Format Used", "springer/main.pdf copied cleanly into zenodo/", "Best 1-column readability on laptops, tablets & PDF viewers."),
        ("License & Type", "Publication -> Preprint | CC-BY-4.0", "Reserve DOI before publishing; use versions (v1 -> v2) instead of duplicates."),
        ("Metadata Link", "isSupplementedBy Sentinel-50-CPS v1.0.0", "Cross-link 10.5281/zenodo.23598779 and 10.2139/ssrn.7753821."),
        ("Priority Batch", "Start with #09 WiFi CSI, #02 C v2, #01 Track 1, #05 B v2", "Fastest credibility + lowest dual-use/overlap friction."),
    ]),
    (RG_DIR / "00_RESEARCHGATE_GUIDE", "ResearchGate Collaboration Edition Guide", [
        ("Format Used", "1-page Call Cover + industrial_dossier/main.pdf", "Visually distinct edition built explicitly to attract genuine extension co-authors."),
        ("Before Uploading", "Add live Zenodo/SSRN DOI to cover slot", "Optional: swap placeholder DOI using cover .tex source & rebuild in seconds."),
        ("Golden Rule", "1 ResearchGate record per distinct paper", "Do NOT upload 7 clones or mass-DM strangers (triggers spam blocks)."),
        ("Aug 2026 Compliance", "Prioritize EU / UK / AU / JP / KR outreach", "Avoid U.S. university freezes under Aug 24, 2026 OFAC GL G / §560.544 / §560.554 suspensions."),
    ]),
]

for stem_path, gtitle, rows in guides:
    md_lines = [f"# {gtitle}", "", f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')} | **Author:** {AUTHOR} ({AFFIL})", "",
                "| Item / Platform | File / Action | Rationale / Key Rule |", "| :--- | :--- | :--- |"]
    for a, b, c in rows:
        md_lines.append(f"| **{a}** | `{b}` | {c} |")
    stem_path.with_suffix(".md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    g_tex = (
        r"\documentclass[9.5pt,a4paper,landscape]{article}" + "\n"
        r"\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{lmodern}" + "\n"
        r"\usepackage[a4paper,landscape,margin=1.4cm,top=1.5cm,bottom=1.5cm]{geometry}" + "\n"
        r"\usepackage{microtype}\usepackage{booktabs}\usepackage{array}\usepackage{parskip}\usepackage{fancyhdr}" + "\n"
        r"\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}" + "\n"
        r"\setlength{\parindent}{0pt}\setlength{\tabcolsep}{4pt}\renewcommand{\arraystretch}{1.22}\emergencystretch=2em" + "\n"
        r"\pagestyle{fancy}\fancyhf{}\fancyhead[L]{\footnotesize\textsc{" + tex_esc(gtitle) + r"}}\fancyhead[R]{\footnotesize\textsc{Kamran Saberifard}}" + "\n"
        r"\fancyfoot[L]{\footnotesize Independent Publication Launch Kit --- prop17 Excluded}\fancyfoot[R]{\footnotesize Page \thepage}" + "\n"
        r"\begin{document}\begin{center}{\Large\bfseries " + tex_esc(gtitle) + r"}\\[4pt]\rule{\textwidth}{0.9pt}\end{center}\vspace{6pt}" + "\n"
        r"\noindent\begin{tabular}{L{5.2cm} L{8.6cm} L{12.0cm}}\toprule" + "\n"
        r"\textbf{Item / Platform} & \textbf{File / Action} & \textbf{Rationale / Key Rule} \\ \midrule" + "\n"
        + "\n".join(r"\textbf{" + tex_esc(a) + "} & " + tex_esc(b) + " & " + tex_esc(c) + r" \\" for a, b, c in rows) + "\n"
        + r"\bottomrule\end{tabular}\end{document}" + "\n"
    )
    compile_simple_pdf(stem_path.name, g_tex, stem_path.with_suffix(".pdf"))

print(f"\n=== PLATFORM UPLOAD PACKS SUMMARY ===")
print(f"SSRN PDFs (elsevier/main.pdf)                : {ssrn_ok} / 18")
print(f"Zenodo PDFs (springer/main.pdf, 1-col)       : {zen_ok} / 18")
print(f"ResearchGate Collab PDFs (cover + dossier)   : {rg_ok} / 18")
print(f"ResearchGate Cover MDs                       : {len(list(RG_DIR.glob('*_RG_COVER.md')))} / 18")
print(f"Guides & Selection Matrix (.md + .pdf pairs) : {len(guides)} / {len(guides)}")
sys.exit(0)
