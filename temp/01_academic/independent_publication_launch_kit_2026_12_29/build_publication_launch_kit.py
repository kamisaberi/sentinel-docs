#!/usr/bin/env python3
"""
Independent Publication Launch Kit Generator (18 Distinct Non-prop17 Papers).
EXPLICITLY EXCLUDES prop17 (journal_prop17 & thesis_prop17 — thesis-bound, awaiting supervisor sign-off).
Strictly read-only over /home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/.
Generates:
  - 00_MASTER_PUBLICATION_ROADMAP_AND_PLAYBOOK.{md,pdf} (Mermaid in MD, TikZ/vector diagram in PDF)
  - papers/01_*.md .. 18_*.md (complete per-paper 7-stage execution packets)
  - briefs/01_*_collab_brief.pdf .. 18_*_collab_brief.pdf (1-page pure B&W PDF attachments)
  - templates/01..05_*.md (reusable Zenodo/SSRN, ethics/co-author, RG/ORCID, zero-APC & independence guides)
"""
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
import os
import re
import subprocess
import sys

ACAD = Path("/home/kami/sentinel-docs/temp/01_academic")
TP = ACAD / "thesis_and_preprints"
OUT = ACAD / "independent_publication_launch_kit_2026_12_29"
PAPERS_DIR = OUT / "papers"
BRIEFS_DIR = OUT / "briefs"
TMPL_DIR = OUT / "templates"
BUILD_DIR = OUT / "_tex_build"

for d in (PAPERS_DIR, BRIEFS_DIR, TMPL_DIR, BUILD_DIR):
    d.mkdir(parents=True, exist_ok=True)

AUTHOR = "Kamran Saberifard"
AFFIL = "Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran"
EMAILS = "kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com"
WEB = "https://www.aryorithm.com"
EXISTING_PREPRINTS = "Zenodo 10.5281/zenodo.23598779 | SSRN 10.2139/ssrn.7753821 | Sentinel-50-CPS v1.0.0 (CC-BY-4.0)"

# 18 DISTINCT NON-prop17 PAPERS (verified verbatim from 00_MAIN_FILES_INDEX.md Dec 29, 2026)
# Fields: (num, slug, wave, tier, title, rel_folder, summary_md, primary_pdf_rel, primary_venue, backup_venue, overlap_note, framing_note, ext_hook, target_roles, keywords)
PAPERS = [
    (
        "01", "track1_spkg_ebpf_wasm3", "Wave 1", "Tier S",
        "Track 1 (Paper A): .spkg Bytecode Hot-Patching (eBPF + Rust Wasm3)",
        "same_machine_spkg_bytecode_hotpatch_papers",
        "same_machine_spkg_bytecode_hotpatch_papers/industrial_dossier/spkg_master_summary.md",
        "same_machine_spkg_bytecode_hotpatch_papers/elsevier/main.pdf",
        "Elsevier Computers & Security (Subscription / USD 0 APC)",
        "IEEE TDSC (Traditional Track) or USENIX Security / ACM CCS (if funded)",
        "Check cross-citation vs. Paper #03 (Project #1 eBPF/XDP) — clearly separate hot-patch supply-chain signing/Wasm3 ABI from synchronous W^X enforcement.",
        "Frame as safe, downtime-free defensive policy updates & NIS2/Cbw resilience (avoid kernel-evasion wording).",
        "Extend with formal Z3 / Lean 4 verifier safety proofs, physical ARM64 / TPM 2.0 attestation benchmarks, or SmartNIC/DPU (BlueField-3) deployment measurements.",
        "eBPF/XDP, WebAssembly sandboxing, OS security, and formal-verification postdocs / assistant professors (DE, AT, NL, FR, SE, FI, UK, AU, JP, KR).",
        "eBPF, WebAssembly, Wasm3, Rust no_std, live patching, runtime verification, CO-RE, Ed25519, software supply chain",
    ),
    (
        "02", "paper_c_v2_libfuzzer_dissectors", "Wave 1", "Tier S",
        "Paper C v2: Sanitized libFuzzer + 10K -O3 Protocol Dissectors",
        "same_machine_libfuzzer_dissectors_papers",
        "same_machine_libfuzzer_dissectors_papers/industrial_dossier/paper_c_master_summary.md",
        "same_machine_libfuzzer_dissectors_papers/elsevier/main.pdf",
        "IEEE TDSC / Elsevier Computers & Security (USD 0 Subscription Track)",
        "ACM TOPS / RAID / ESORICS (or co-located fuzzing workshop for fast review)",
        "Distinct memory-safety & differential-fuzzing focus; explicitly cite Paper #04 (Project #0) and Zenodo/SSRN base preprints.",
        "EXCELLENT defensive civil framing: memory safety, crash elimination, and differential parser testing vs. TShark/Zeek/Suricata.",
        "Extend with multi-hour / multi-core fuzzing campaigns (AFL++/LibAFL), symbolic execution / concolic testing, or additional real-world OSS parsers.",
        "Fuzzing, software testing, program analysis, memory safety, and sanitizer researchers (CISPA, MPI-SP, TU Wien, Inria, Aalto, KTH, ETH, UK, AU).",
        "fuzzing, libFuzzer, AddressSanitizer, UBSan, differential testing, protocol parsing, memory safety, C++20",
    ),
    (
        "03", "project1_kernel_ebpf_xdp", "Wave 1", "Tier S",
        "Project #1: Kernel eBPF/XDP & Synchronous W^X Enforcement",
        "same_machine_kernel_ebpf_benchmark_papers",
        "same_machine_kernel_ebpf_benchmark_papers/industrial_dossier/kernel_master_summary.md",
        "same_machine_kernel_ebpf_benchmark_papers/elsevier/main.pdf",
        "Elsevier Computers & Security / IEEE TDSC (USD 0 Subscription)",
        "USENIX Security / NDSS (if travel funding / remote option confirmed)",
        "Cross-cite Track 1 (#01) clearly: Project #1 covers synchronous kernel-level W^X / XDP enforcement vs. Falco/Tetragon/Suricata.",
        "Frame around defensive runtime containment and elimination of userspace-daemon detection races.",
        "Extend with multi-kernel LTS regression evaluation, physical ARM64 / server-NIC line-rate profiling, or formal state-machine verification.",
        "Linux kernel security, container runtime security, eBPF observability, and OS systems researchers (EU, UK, AU, JP, KR).",
        "eBPF, XDP, BPF-LSM, synchronous enforcement, Linux kernel security, runtime containment, Falco, Tetragon",
    ),
    (
        "04", "project0_ot_cps_wire", "Wave 1", "Tier S",
        "Project #0: Unified OT Wire, Flow/ASDU & HIL CPS Benchmark",
        "same_machine_ot_cps_benchmark_papers",
        None,
        "same_machine_ot_cps_benchmark_papers/elsevier/main.pdf",
        "IEEE TIFS / Elsevier Computers & Security (USD 0 Subscription)",
        "ACM CCS / IEEE S&P / Elsevier RESS",
        "OVERLAP GUARD: Explicitly check overlap against thesis-bound prop17 (excluded from this kit!) BEFORE public preprint posting; cite companion papers clearly.",
        "Frame strictly as civil industrial fault-prevention and IDS blind-spot benchmarking on public datasets (HAI, BATADAL, SKAB).",
        "Extend with physical PLC / hardware-in-the-loop (HIL) testbed validation, IEC-61850/DNP3 field captures, or formal safety-envelope verification.",
        "Industrial OT security, SCADA safety, and cyber-physical systems dependability labs (EU, UK, AU, JP, KR).",
        "OT security, SCADA, cyber-physical systems, IDS benchmarking, IEC-104, HAI, BATADAL, fault prevention",
    ),
    (
        "05", "paper_b_v2_real_l3_onnx", "Wave 2", "Tier A+ / Borderline S",
        "Paper B v2: Real L3 ONNX 100-Pillar Calibrated Edge AI",
        "same_machine_real_l3_onnx_100pillar_papers",
        "same_machine_real_l3_onnx_100pillar_papers/industrial_dossier/paper_b_master_summary.md",
        "same_machine_real_l3_onnx_100pillar_papers/elsevier/main.pdf",
        "Elsevier EAAI / Computers & Security / JISA (USD 0 Subscription)",
        "IEEE TII / IEEE TNNLS (traditional zero-APC track)",
        "Keep honest 31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY disclosure prominently intact; cite Sentinel-50-CPS and base preprints.",
        "Strong trustworthy-AI / calibration framing — low dual-use friction; highlights open public datasets incl. ESA OPSSAT-AD.",
        "Extend with theoretical finite-sample bounds on the Wald sign-consistency guard, additional real industrial datasets, or quantized ARM64/NPU benchmarks.",
        "Trustworthy ML, uncertainty calibration, anomaly detection, and tiny/edge-AI researchers (EU, UK, AU, JP, KR).",
        "edge AI, ONNX Runtime, OpenVINO, uncertainty calibration, ECE, anomaly detection, Wald guard, OPSSAT-AD",
    ),
    (
        "06", "soc_siem_benchmark", "Wave 2", "Tier A",
        "SOC / SIEM Same-Machine Benchmark Suite",
        "same_machine_soc_siem_benchmark_papers",
        "same_machine_soc_siem_benchmark_papers/industrial_dossier/soc_master_summary.md",
        "same_machine_soc_siem_benchmark_papers/elsevier/main.pdf",
        "Elsevier Computers & Security / JISA (USD 0 Subscription)",
        "IEEE TNSM (traditional zero-APC track)",
        "OVERLAP GUARD: Check carefully against #16 (journal_sentinel_sovereign_soc) — merge or clearly differentiate scope before submitting both!",
        "Defensive enterprise SOC observability, alert triage latency, and air-gapped reliability.",
        "Extend with multi-node distributed cluster measurements (beyond single-VM baseline), analyst usability study, or synthetic-vs.-real alert fidelity.",
        "Enterprise SOC, SIEM engineering, network operations, and SecOps systems researchers (EU, UK, AU, JP, KR).",
        "SOC, SIEM, security operations, alert triage, air-gapped observability, benchmarking",
    ),
    (
        "07", "genai_copilot_benchmark", "Wave 2", "Tier A",
        "GenAI Copilot Same-Machine Benchmark Suite",
        "same_machine_genai_copilot_benchmark_papers",
        None,
        "same_machine_genai_copilot_benchmark_papers/elsevier/main.pdf",
        "Elsevier EAAI / Computers & Security (USD 0 Subscription)",
        "IEEE TNSM / ACM Workshop on AI & Security",
        "OVERLAP GUARD: Check scope against #15 (journal_prop26 trism_cbf_copilot) — clearly separate systems SLM latency vs. TRiSM/CBF safety.",
        "Defensive human-in-the-loop analyst assistance, hallucination containment, and local CPU quantized SLM efficiency.",
        "Extend with larger open-weight SLM families, adversarial prompt-injection red-teaming, or GPU/NPU quantization comparisons.",
        "Applied LLM security, trustworthy AI copilots, and efficient local inference labs (EU, UK, AU, JP, KR).",
        "local SLM, GenAI copilot, quantized inference, OpenVINO, trustworthy AI, SecOps assistance",
    ),
    (
        "08", "realtime_xai_benchmark", "Wave 2", "Tier A",
        "Real-Time Explainable AI (XAI) Same-Machine Benchmark",
        "same_machine_realtime_xai_benchmark_papers",
        "same_machine_realtime_xai_benchmark_papers/industrial_dossier/xai_master_summary.md",
        "same_machine_realtime_xai_benchmark_papers/elsevier/main.pdf",
        "Elsevier EAAI / Expert Systems with Applications (USD 0 Subscription)",
        "IEEE TNNLS / Elsevier Information Sciences",
        "OVERLAP GUARD: Check scope against #11 (journal_prop04 xai_water) — differentiate general real-time XAI latency vs. water-domain case study.",
        "Clean civil AI-transparency & EU AI Act explainability framing — zero dual-use sensitivity!",
        "Extend with human-comprehension evaluation, stability-under-drift proofs, or GPU/embedded NPU attribution benchmarks.",
        "Explainable AI (XAI), interpretable ML, EU AI Act compliance, and real-time decision-support labs (EU, UK, AU, JP, KR).",
        "real-time XAI, explainable AI, attribution latency, trustworthy ML, model transparency",
    ),
    (
        "09", "wifi_csi_health", "Wave 2", "Tier A (Fast Civil Win)",
        "WiFi CSI Health Sensing Benchmark Suite",
        "same_machine_wifi_csi_health_papers",
        "same_machine_wifi_csi_health_papers/industrial_dossier/wifi_csi_master_summary.md",
        "same_machine_wifi_csi_health_papers/elsevier/main.pdf",
        "Elsevier Pervasive & Mobile Computing / Biomedical Signal Processing (USD 0)",
        "IEEE JBHI / IEEE IoT Journal (traditional track)",
        "Zero overlap with prop17 or OT/cyber modules — cleanest standalone publication in the entire portfolio!",
        "ZERO dual-use / ATAS / knowledge-security friction! Top priority for fast, clean academic acceptance supporting EU/UK applications.",
        "Extend with real IRB-approved multi-subject hospital/home CSI datasets, cross-room generalization, and differential privacy guarantees.",
        "Ambient assisted living, healthcare IoT, RF/WiFi sensing, and privacy-preserving pervasive computing labs (EU, UK, AU, JP, KR).",
        "WiFi CSI, contactless health sensing, privacy-preserving monitoring, ambient assisted living, edge ML",
    ),
    (
        "10", "project5_aerospace_robotics", "Wave 2", "Tier A",
        "Project #5: Aerospace & Robotics Safety Benchmark Suite",
        "project5_aerospace_robotics_benchmark_papers",
        None,
        "project5_aerospace_robotics_benchmark_papers/elsevier/main.pdf",
        "Elsevier Aerospace Science & Tech / Robotics & Autonomous Systems (USD 0)",
        "IEEE T-RO / IEEE TAES (traditional track)",
        "OVERLAP GUARD: Check overlap against prop17 sub1_robotics_jerk & sub3_aerospace_uav before posting any preprint!",
        "DUAL-USE CAUTION: Emphasize civilian industrial robotics & safety-envelope assurance; avoid leading EU/UK visa screenings with aerospace/UAV telecommand.",
        "Extend with physical cobot/rover testbed measurements, formal CBF reachability proofs (Z3/dReal), or certified ROS2/CAN-FD fault injection.",
        "Civil robotics safety, control barrier functions, and formal CPS verification groups (EU, UK, AU, JP, KR).",
        "robotics safety, autonomous systems, control barrier functions, ROS2, CAN-FD, fault isolation",
    ),
    (
        "11", "journal_prop04_xai_water", "Wave 3", "Tier A",
        "Journal Prop #04: Explainable AI for Water Infrastructure",
        "journal_prop04",
        None,
        "journal_prop04/elsevier/main.pdf",
        "Elsevier (USD 0 Subscription — pick Elsevier OR MDPI, NEVER both!)",
        "Elsevier Engineering Applications of AI / Journal of Water Process Eng.",
        "OVERLAP GUARD: Check vs. #08 (realtime_xai_benchmark); clearly separate domain-specific water-utility evaluation from general XAI latency benchmark.",
        "Clean civilian environmental / water-safety framing — zero military connotation.",
        "Extend with real utility operator feedback, physical sensor-drift validation, or seasonal distribution-shift benchmarks.",
        "Smart water networks, environmental engineering ML, and XAI researchers (EU, UK, AU, JP, KR).",
        "XAI, water infrastructure, anomaly detection, civil reliability, explainable monitoring",
    ),
    (
        "12", "journal_prop05_ood_honeynet", "Wave 3", "Tier A",
        "Journal Prop #05: OOD Detection & Honeynet Telemetry",
        "journal_prop05",
        None,
        "journal_prop05/elsevier/main.pdf",
        "Elsevier Computers & Security / JISA (USD 0 — NOT both Elsevier & MDPI!)",
        "Springer Cybersecurity / IEEE TNSM",
        "Distinct honeynet / OOD topic — clean independent candidate (remember: NEVER submit both elsevier/ and mdpi/ copies!).",
        "Frame as defensive early-warning telemetry and distribution-shift robustness.",
        "Extend with live multi-region open honeypot feeds, concept-drift adaptation bounds, or cross-dataset generalization tests.",
        "Network deception, honeynet research, and out-of-distribution (OOD) detection labs (EU, UK, AU, JP, KR).",
        "OOD detection, honeynet, network telemetry, anomaly detection, distribution shift",
    ),
    (
        "13", "journal_prop21_counterfactual_cbf", "Wave 3", "Tier A",
        "Journal Prop #21: Counterfactual Control Barrier Functions (CBF)",
        "journal_prop21",
        None,
        "journal_prop21/elsevier/main.pdf",
        "Elsevier Automatica / Control Eng. Practice / MSSP (USD 0 — pick 1 venue!)",
        "IEEE TCST / IEEE L-CSS",
        "Distinct control-theory contribution — clean independent candidate (never submit elsevier/ + mdpi/ simultaneously!).",
        "Pure mathematical / civil control-safety framing — excellent academic prestige!",
        "Extend with formal theorem proving (dReal/Lean 4), physical pendulum/arm/mobile-robot validation, or stochastic CBF bounds.",
        "Control theory, safe autonomy, CBF verification, and counterfactual explanation researchers (EU, UK, AU, JP, KR).",
        "control barrier functions, counterfactual reasoning, safe control, invariant sets, formal safety",
    ),
    (
        "14", "journal_prop22_disentangled_bvae", "Wave 3", "Tier A",
        "Journal Prop #22: Disentangled Beta-VAE Representation Safety",
        "journal_prop22",
        None,
        "journal_prop22/elsevier/main.pdf",
        "Elsevier Neural Networks / Pattern Recognition / EAAI (USD 0 — pick 1!)",
        "IEEE TNNLS / Springer Machine Learning",
        "Distinct representation-learning focus — clean independent candidate (pick Elsevier OR MDPI, NEVER both!).",
        "Pure ML / generative modeling framing — zero dual-use sensitivity!",
        "Extend with theoretical identifiability analysis, multi-modality benchmarks, or robustness under adversarial latent perturbations.",
        "Representation learning, VAEs, disentanglement, and robust ML labs (EU, UK, AU, JP, KR).",
        "beta-VAE, disentangled representations, latent safety, anomaly detection, generative models",
    ),
    (
        "15", "journal_prop26_trism_cbf_copilot", "Wave 3", "Tier A",
        "Journal Prop #26: TRiSM & CBF-Bounded AI Copilot",
        "journal_prop26",
        None,
        "journal_prop26/elsevier/main.pdf",
        "Elsevier Computers & Security / EAAI (USD 0 — pick Elsevier OR MDPI!)",
        "IEEE TDSC / ACM Safe-AI Workshop",
        "OVERLAP GUARD: Check vs. #07 (genai_copilot_benchmark) — emphasize TRiSM governance + CBF action-bounding layer distinctly.",
        "Strong EU AI Act / AI-TRiSM governance framing — timely and strictly defensive.",
        "Extend with formal action-barrier proofs for LLM tool calling, multi-agent safety evaluations, or enterprise compliance mapping.",
        "AI governance, AI-TRiSM, LLM safety guardrails, and human-AI teaming labs (EU, UK, AU, JP, KR).",
        "AI TRiSM, control barrier functions, LLM guardrails, safe tool calling, trustworthy AI",
    ),
    (
        "16", "journal_sentinel_sovereign_soc", "Wave 3", "Tier A",
        "Journal: Sentinel Sovereign Air-Gapped SOC",
        "journal_sentinel_sovereign_soc",
        None,
        "journal_sentinel_sovereign_soc/main.pdf",
        "Elsevier Computers & Security / JISA (USD 0 Subscription)",
        "IEEE TNSM / Springer Int. Journal of Information Security",
        "OVERLAP GUARD: Carefully compare vs. #06 (soc_siem_benchmark) — submit only if distinct architecture/contributions, or merge into #06.",
        "Frame around resilient air-gapped civil enterprise operations and reproducible deployment.",
        "Extend with multi-host HA cluster benchmarking, formal zero-trust access proofs, or privacy-preserving audit trails.",
        "Air-gapped infrastructure, enterprise security architecture, and resilient systems researchers (EU, UK, AU, JP, KR).",
        "air-gapped SOC, sovereign telemetry, enterprise security architecture, local inference",
    ),
    (
        "17", "sok_projects0_to_6", "Wave 4", "Tier B (Hold Until Wave 1-2 DOIs)",
        "SoK: Projects #0-#6 & Sovereign CPS Synthesis",
        "sok_projects0_to_6_and_sovereign_cps",
        None,
        "sok_projects0_to_6_and_sovereign_cps/main.pdf",
        "Submit AFTER #01-#10 have preprint DOIs / acceptances (ACM CSUR / IEEE ComST / Elsevier CSR)",
        "Open DOI preprint on Zenodo / SSRN first",
        "Systematization of Knowledge — explicitly cite all companion preprints and clearly label prop17 thesis references.",
        "Broad synthesis mapping defensive architecture layers across civil benchmarks.",
        "Invite 1-2 senior European survey authors to strengthen taxonomy, related-work breadth, and external literature coverage.",
        "SoK / survey editors and systems-security group leaders (EU, UK, AU, JP, KR).",
        "SoK, systematization of knowledge, defensive systems security, CPS reliability, survey",
    ),
    (
        "18", "preprint_industrial_qualification_v2", "Wave 4", "Tier B (Instant DOI Anchor)",
        "Preprint: Industrial Qualification v2 Technical Report (23 pp.)",
        "preprint_industrial_qualification_v2",
        None,
        "preprint_industrial_qualification_v2/main.pdf",
        "Open DOI Preprint (CERN / Zenodo + SSRN) for instant citations",
        "Elsevier SoftwareX / Data in Brief (only if fee-waived / Diamond OA!)",
        "Technical qualification & reproducibility report complementing Sentinel-50-CPS v1.0.0 — check non-overlap with prop17.",
        "Pure engineering reproducibility, SHA-256 sealing, and tamper-detection benchmark report.",
        "Invite external independent reproduction teams to validate cross-platform (ARM64 / bare-metal) qualification runs.",
        "Artifact-evaluation committees, reproducible-research labs, and industrial testing groups (EU, UK, AU, JP, KR).",
        "industrial qualification, reproducible benchmarking, SHA-256 integrity, tamper detection, artifact evaluation",
    ),
]


def has_tikz() -> bool:
    try:
        res = subprocess.run(["kpsewhich", "tikz.sty"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, timeout=3)
        return res.returncode == 0 and bool(res.stdout.strip())
    except Exception:
        return False


def probe_pdf_pages(p: Path) -> str:
    if not p.is_file():
        return "missing"
    try:
        res = subprocess.run(["pdfinfo", str(p)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, timeout=2)
        if res.returncode == 0:
            for ln in res.stdout.splitlines():
                if ln.startswith("Pages:"):
                    return ln.split(":", 1)[1].strip()
    except Exception:
        pass
    return "?"


def read_pdf_first_lines(p: Path, max_chars: int = 550) -> str:
    if not p.is_file():
        return ""
    try:
        res = subprocess.run(["pdftotext", "-f", "1", "-l", "1", str(p), "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, timeout=4)
        if res.returncode == 0:
            txt = re.sub(r"\s+", " ", res.stdout).strip()
            txt = txt.encode("latin-1", errors="ignore").decode("latin-1")
            return txt[:max_chars].rstrip() + ("..." if len(txt) > max_chars else "")
    except Exception:
        pass
    return ""


def read_summary_excerpt(rel_md: str, max_chars: int = 520) -> str:
    if not rel_md:
        return ""
    p = TP / rel_md
    if not p.is_file():
        return ""
    try:
        raw = p.read_text(encoding="utf-8", errors="ignore")
        lines = [ln.strip() for ln in raw.splitlines() if ln.strip() and not ln.strip().startswith("| :---")]
        clean = re.sub(r"\s+", " ", " ".join(lines)).replace("**", "").replace("`", "")
        clean = clean.encode("latin-1", errors="ignore").decode("latin-1")
        return clean[:max_chars].rstrip() + ("..." if len(clean) > max_chars else "")
    except Exception:
        return ""


def find_variants(rel_folder: str):
    base = TP / rel_folder
    out = []
    if not base.is_dir():
        return out
    for pdf in sorted(base.rglob("main.pdf")):
        rel = str(pdf.relative_to(TP))
        low = rel.lower()
        if any(b in low for b in ("backup", ".bak", "archive_v1", "old_")):
            continue
        out.append((rel, probe_pdf_pages(pdf), f"{pdf.stat().st_size / 1024:.1f} KB"))
    return out


def md_link(label: str, target_rel: str) -> str:
    return f"[{label}]({quote(target_rel, safe='/_.-~+@()')})"


def tex_esc(s: str) -> str:
    s = (s or "").encode("latin-1", errors="ignore").decode("latin-1")
    tokens = {
        "\\": "BSLASHTOK", "{": "LBRACETOK", "}": "RBRACETOK",
        "---": "EMDASHTOK", "--": "ENDASHTOK",
        "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
        "_": r"\_\allowbreak ", "~": r"$\sim$", "^": r"\^{}",
        "§": r"\S", "×": r"$\times$", "⊕": r"$\oplus$",
        "ü": r'\"u', "ä": r'\"a', "ö": r'\"o', "Ü": r'\"U', "Ä": r'\"A', "Ö": r'\"O', "ß": r"\ss{}",
        "é": r"\'e", "ó": r"\'o", "á": r"\'a", "í": r"\'i", "ú": r"\'u",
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
    return out


def tex_run(rel_from_build_target: str, display: str) -> str:
    return r"\href{run:" + rel_from_build_target.replace("%", r"\%").replace("#", r"\#") + "}{" + tex_esc(display) + "}"


def compile_tex(stem: str, tex_str: str, dest_pdf: Path):
    tf = BUILD_DIR / f"{stem}.tex"
    tf.write_text(tex_str, encoding="utf-8")
    for _ in range(2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{stem}.tex"],
            cwd=BUILD_DIR,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if res.returncode != 0:
            tail = (BUILD_DIR / f"{stem}.log").read_text(encoding="utf-8", errors="ignore").splitlines()[-30:]
            print("\n".join(tail))
            raise RuntimeError(f"pdflatex failed on {stem}.tex")
    dest_pdf.write_bytes((BUILD_DIR / f"{stem}.pdf").read_bytes())
    log = (BUILD_DIR / f"{stem}.log").read_text(encoding="utf-8", errors="ignore")
    severe = len(re.findall(r"Overfull \\hbox \([1-9][0-9]+\.|Error|Undefined control|Missing character", log))
    minor = len(re.findall(r"Overfull \\hbox \([0-9]+\.", log))
    return minor, severe


USE_TIKZ = has_tikz()
print(f"TikZ detected: {USE_TIKZ} (will render crisp pure B&W {'TikZ' if USE_TIKZ else 'boxed-arrow'} schematic flowchart)")

# --- 1. WRITE 5 REUSABLE TEMPLATES ---
templates = {
    "01_zenodo_ssrn_preprint_upload_checklist.md": r"""# Template 01: Zenodo (CERN) & SSRN Preprint Upload Checklist

Use this checklist for each **strictly independent** non-`prop17` paper (NEVER upload `prop17` without written supervisor approval!).

## Required Metadata Fields (Copy/Paste Cleanly)
* **Upload Type:** Publication -> Preprint
* **Title:** Exact manuscript title matching the PDF front page (zero typos).
* **Author:** `Saberifard, Kamran` | **Affiliation:** `Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran` | **ORCID:** `[Insert ORCID iD]`
* **Access Right:** Open Access | **License:** `CC-BY-4.0` (paper/datasets)
* **Description / Abstract:** Copy the exact abstract verbatim + append 1 concise honesty sentence noting local virtualized hardware and any empirical-vs.-proxy split.
* **Keywords:** Use the paper-specific keywords inside `papers/XX_*.md`.
* **Related Identifiers:** Link `isSupplementedBy` -> `Sentinel-50-CPS v1.0.0` (where applicable), and `references` -> `10.5281/zenodo.23598779` & `10.2139/ssrn.7753821`.
* **Version Discipline:** Reserve DOI before uploading; keep **one** canonical PDF per paper (NOT all 7 venue formats!). Use Zenodo version updates (`v1` -> `v2`) rather than creating duplicate records.

## Double-Blind Warning
If you plan to submit to a strict double-blind conference (USENIX/CCS/NDSS/S&P), check that conference's exact preprint/anonymity policy **before** posting your author name publicly. Non-commercial preprints on Zenodo/SSRN/OSF are widely compatible with Elsevier, Springer, IEEE, and ACM journal submissions.
""",
    "02_ethical_coauthor_rules_and_followups.md": r"""# Template 02: Ethical Co-Author Outreach Rules, Follow-Ups & Contribution Memo

## Non-Negotiable Ethics Rule (COPE / IEEE / ACM / Elsevier / Springer)
* **NEVER** offer co-authorship on an already finished manuscript simply to "publish faster" — that is **gift/guest authorship** and triggers desk rejection, retraction, and reputational damage.
* **DO** invite **assistant professors, postdocs, and senior PhD researchers** (far higher reply rates than famous full professors!) to contribute **substantively to a real next-stage extension** (Z3/Lean 4 proofs, physical ARM64/TPM 2.0/SmartNIC/PLC validation, multi-hour fuzzing, real clinical datasets, or independent reproduction).

## Geographic Focus (Critical Aug 24, 2026 OFAC Update)
On August 24, 2026, U.S. Treasury / OFAC indefinitely suspended Iran General License G, `31 CFR § 560.544` (educational exchanges), and `31 CFR § 560.554` (conference services). Even though written-publishing authorization (`31 CFR § 560.538`) remains, many U.S. universities have broad collaboration freezes. **Prioritize Europe (DE, AT, NL, FR, SE, FI, IT, ES), UK, Australia, Japan, and South Korea.**

## Outreach Discipline
* Send **10–15 hyper-targeted emails per paper** (never blast hundreds of academics!).
* Always cite **one specific recent paper** by the recipient.
* Put the **live Zenodo/SSRN DOI** in line 2 and attach the matching 1-page **`briefs/XX_*_collab_brief.pdf`**.

## Polite 12-Day Follow-Up Email
*Subject:* Re: Collaboration inquiry — `[Short Paper Topic]` (`[DOI]`)
> Dear Dr. `[Lastname]`,
> Brief follow-up in case my note was buried during the semester. No obligation at all—if `[exact extension gap]` aligns with anyone in your group (including a senior PhD student or postdoc), I would be glad to share the reproducible harness and discuss a scoped joint extension.
> Best regards, Kamran Saberifard

## Simple Written Authorship & Extension Agreement Memo (Before Joint Work Starts)
* **Preprint baseline (sole author):** `[Title, Zenodo DOI, Date]`
* **Joint Extension Scope:** `[Exact new experiments / proofs / datasets / writing contributed by each author]`
* **Author Order & Roles (CRediT):** `[First author / corresponding author / co-author roles]`
* **Target Venue (Zero-APC):** `[Primary + Backup subscription/hybrid venue]`
* **Target Timeline:** `[Draft milestone dates]`
* **Withdrawal / Non-Delivery Rule:** If no substantive contribution occurs within `[X]` weeks, authorship reverts cleanly to those who actually contributed (with acknowledgment if appropriate).
""",
    "03_researchgate_orcid_scholar_mirror_guide.md": r"""# Template 03: ResearchGate, ORCID & Google Scholar Mirroring Guide

Use community platforms as **passive verification hubs**—never as spam channels or substitutes for real DOI repositories.

1. **ORCID (`orcid.org` — Do First!):** Verify your real name, `Mehr Astan University` affiliation, and link every Zenodo/SSRN DOI automatically. Paste your ORCID into every journal portal and cold email signature.
2. **Google Scholar Profile:** Create/update your profile with your institutional email (`@stu.mehrastan.ac.ir` if active); add each Zenodo/SSRN preprint so citations and h-index track cleanly.
3. **ResearchGate (Mirror Only, Do NOT Mass-DM):** Create one clean ResearchGate record **per distinct paper** pointing to its Zenodo/SSRN DOI. Never upload seven format copies of the same paper, and never spam strangers requesting co-authorship via DM.
4. **Academic Social Amplification (LinkedIn / Mastodon / Bluesky):** Post **one** crisp benchmark chart + **three verified numbers** + **one honest limitation** + **live Zenodo DOI** + polite invitation for technical critique.
5. **Open Technical Communities:** Share reproducible verification harnesses or parser patches politely with relevant maintainer communities (e.g., CNCF/Cilium/Tetragon/Falco, Suricata, Zeek, Wasm3) — technical critique often evolves naturally into collaborators and independent referees.
""",
    "04_zero_apc_journal_submission_checklist.md": r"""# Template 04: Zero-APC Journal Submission Checklist (USD 0 Track From Iran)

1. **Select Subscription / Hybrid Non-OA Track (USD 0 APC):** Never select Gold Open Access requiring credit-card/wire fees from Iran unless a verified full institutional waiver is confirmed in writing. Best zero-APC families: **Elsevier** (*Computers & Security*, *JISA*, *EAAI*, *RESS*, *MSSP*, *Control Eng. Practice*, *Pervasive & Mobile Computing*), **Springer**, and **IEEE Transactions** (*TDSC*, *TIFS*, *TII*, *T-RO*, *TAES*, *JBHI*, *TNSM*, *TNNLS*).
2. **Strict One-Venue-Per-Paper Rule:** Submit **exactly ONE** formatted PDF per distinct paper (NEVER submit both `elsevier/main.pdf` and `mdpi/main.pdf`, or both IEEE and USENIX simultaneously!).
3. **Mandatory Overlap & Preprint Disclosure in Cover Letter:** Explicitly disclose the Zenodo/SSRN preprint DOI and any companion related benchmark manuscripts (`#04 <-> prop17`, `#06 <-> #16`, `#07 <-> #15`, `#08 <-> #11`, `#10 <-> prop17`).
4. **Honesty & Environment Disclosure:** Confirm hardware/L4 absences honestly (no local TPM 2.0, ARM64, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, zk-STARK) and keep Paper B v2's `31 L3-EMPIRICAL / 69 L3-DOMAIN-PROXY` split intact.
5. **Suggested Reviewers (4–5 Real Experts):** Pick active EU/UK/AU/JP/KR postdocs/faculty who published closely related papers (zero personal conflicts of interest, no fabricated emails!).
6. **Save Every Submission Receipt:** Archive the Editorial Manager / ScholarOne PDF receipt + Manuscript ID + *"Under Review"* screenshot inside `01_academic/` — valuable proof for PhD, scholarship, UK Global Talent, and Australia Subclass 858 applications.
""",
    "05_non_thesis_independence_confirmation.md": r"""# Template 05: Non-Thesis Independence & Authorship Clarity Record

**Purpose:** Keep an unmistakable, honest boundary separating **`prop17` (thesis-bound — EXCLUDED from this launch kit)** from independent papers (`#01`–`#18`) before posting solo preprints or inviting external collaborators.

## Quick Self-Audit Table (Complete Honestly Per Paper Before Posting)
* [ ] Is this paper derived from `thesis_prop17` / `journal_prop17`? (**Must be NO** — keep `prop17` with your supervisor!)
* [ ] Did your supervisor contribute ideas, code, datasets, funding, lab equipment, or written text to this specific paper? (**If YES**, send the 10-Second Sign-Off Email and obtain written consent before submitting or posting!)
* [ ] Does any written Mehr Astan University policy require supervisor co-authorship on non-thesis independent work? (**Verify honestly!**)
* [ ] Are all datasets used strictly public/open (CC-BY-4.0, public Zenodo/NASA/ESA/etc.) with zero confidential institutional data?
* [ ] Is every metric verbatim reproducible on your documented Ubuntu 26.04 host?

## Optional 1-Line Courtesy Email (Only If Uncertain About Overlap)
> Dear Dr. `[Lastname]`,
> To avoid any confusion with my M.Sc. thesis paper (`prop17`, which remains pending your review/approval), I am confirming that my separate independent benchmark manuscript `[Title]` uses only public open datasets and my own standalone implementation with no thesis overlap. Please let me know by `[Date]` if you believe it has any connection to our thesis work; otherwise I will archive it as a solo preprint on Zenodo.
> Respectfully, Kamran Saberifard
""",
}

for fname, body in templates.items():
    (TMPL_DIR / fname).write_text(body.strip() + "\n", encoding="utf-8")

# --- 2. GENERATE 18 INDIVIDUAL PAPER PACKETS (.md) + 18 1-PAGE COLLAB BRIEFS (.pdf) ---
brief_audit = []
matrix_rows_md = []
matrix_rows_tex = []

for rec in PAPERS:
    num, slug, wave, tier, title, rel_folder, sum_md, prim_pdf_rel, prim_venue, backup_venue, overlap_note, framing_note, ext_hook, target_roles, keywords = rec
    variants = find_variants(rel_folder)
    prim_pdf_path = TP / prim_pdf_rel
    prim_pages = probe_pdf_pages(prim_pdf_path)

    # Pull real excerpt from local master summary OR pdf page 1 (zero hallucination!)
    excerpt = read_summary_excerpt(sum_md) if sum_md else ""
    if not excerpt:
        excerpt = read_pdf_first_lines(prim_pdf_path, 480)
    if not excerpt:
        excerpt = "Verified manuscript PDF located inside thesis_and_preprints/" + rel_folder + "/ (open PDF directly for full abstract and tables)."

    # Build individual Markdown packet
    var_lines = [f"| `{v_rel}` | {v_pg} pp. | {v_sz} |" for v_rel, v_pg, v_sz in variants]
    if not var_lines:
        var_lines = [f"| `{prim_pdf_rel}` | {prim_pages} pp. | check live |"]

    pkt_md = [
        f"# Action Packet #{num}: {title}",
        "",
        f"**Wave / Tier:** {wave} | **{tier}**  ",
        f"**Primary Zero-APC Target:** {prim_venue}  ",
        f"**Backup Target:** {backup_venue}  ",
        f"**Primary PDF:** {md_link(prim_pdf_rel, '../../thesis_and_preprints/' + prim_pdf_rel)} ({prim_pages} pp.)  ",
        f"**1-Page Collaboration Brief PDF:** {md_link(f'{num}_{slug}_collab_brief.pdf', f'../briefs/{num}_{slug}_collab_brief.pdf')}  ",
        f"**Exclusion Reminder:** `prop17` (`journal_prop17` / `thesis_prop17`) is strictly **excluded** from this kit.",
        "",
        "## Live Extracted Context / Summary (Read-Only From Host)",
        excerpt,
        "",
        "## Available Formatted Variants (SUBMIT **EXACTLY ONE** ONLY!)",
        "| Relative Path Under `thesis_and_preprints/` | Pages | Size |",
        "| :--- | :---: | ---: |",
        *var_lines,
        "",
        "## Overlap / Ethics / Framing Safeguards",
        f"* **Overlap / Salami-Slicing Guard:** {overlap_note}",
        f"* **Dual-Use / Screening Framing:** {framing_note}",
        f"* **Honest Environment Line:** Disclose local Ubuntu 26.04 virtualized setup (no physical TPM 2.0, ARM64, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover).",
        "",
        "## 7-Stage Execution Checklist (Check Off In Order)",
        "- [ ] **Stage 1 — Independence Check:** Confirm zero supervisor contribution & zero `prop17` thesis conflict (see `templates/05_non_thesis_independence_confirmation.md`).",
        "- [ ] **Stage 2 — Overlap & Proof Check:** Verify figures, claims, and explicit cross-citations to existing Zenodo/SSRN preprints.",
        "- [ ] **Stage 3 — Open Preprint DOI:** Upload **one** canonical PDF to **CERN / Zenodo** (reserve DOI, CC-BY-4.0) or **SSRN** (see `templates/01_zenodo_ssrn_preprint_upload_checklist.md`). Paste live DOI here: `[INSERT NEW DOI]`.",
        "- [ ] **Stage 4 — Mirror Visibility:** Link the new DOI onto **ORCID**, **Google Scholar**, and **ResearchGate** (1 record per paper; see `templates/03_researchgate_orcid_scholar_mirror_guide.md`).",
        "- [ ] **Stage 5 — Targeted Ethical Co-Author Outreach:** Send 10–15 tailored emails to **EU / UK / AU / JP / KR** postdocs & assistant professors (NOT U.S. freezes — see Aug 24, 2026 OFAC note) inviting genuine extension work below + attach `briefs/" + f"{num}_{slug}_collab_brief.pdf`.",
        "- [ ] **Stage 6 — Submit to Zero-APC Venue:** Either proceed **solo** or with your **new contributing co-author** after the extension is done; select **Subscription / Hybrid (USD 0 APC)** — NEVER both Elsevier & MDPI!",
        "- [ ] **Stage 7 — Archive Receipt & Leverage:** Save Editorial Manager / ScholarOne confirmation PDF + Manuscript ID for PhDs, `CYBERSURE` / `SH` / `DAAD` / `MEXT`, UK Global Talent, and Australia 858.",
        "",
        "## Zenodo / SSRN Metadata Copy-Paste Block",
        f"* **Author:** `Saberifard, Kamran` | **Affiliation:** `{AFFIL}` | **ORCID:** `[YOUR ORCID]`",
        "* **License:** `CC-BY-4.0` | **Type:** `Publication / Preprint`",
        f"* **Keywords:** `{keywords}`",
        f"* **Related Identifiers:** `{EXISTING_PREPRINTS}`",
        "",
        "## Ethical Next-Stage Extension Hook (Real Co-Authorship — NOT Gift Authorship!)",
        f"* **Target Collaborators:** {target_roles}",
        f"* **Proposed Joint Extension:** {ext_hook}",
        "",
        "## Ready-to-Send Targeted Collaboration Email (EU / UK / AU / JP / KR)",
        f"**Subject:** Reproducible preprint (`[INSERT DOI]`) & potential joint extension — {title.split(':', 1)[-1].strip()}",
        "",
        f"Dear Dr. `[Lastname]`,",
        "",
        "I read your recent work on **`[EXACT PAPER TITLE & VENUE]`**, particularly `[one genuine technical detail]`. I recently archived an open, reproducible preprint on a closely related topic (**DOI: `[INSERT NEW ZENODO/SSRN DOI]`**; 1-page visual summary attached).",
        "",
        f"My local work covers the initial empirical implementation and automated tests, and I would be genuinely interested in exploring a **joint follow-up extension** where your group's expertise could make a substantive contribution—specifically: **{ext_hook}**",
        "",
        "If this aligns with your group (or a senior PhD student / postdoc), I would be delighted to share the full reproducible artifacts and discuss a scoped collaboration plan and clear author roles. Zero obligation at all—and thank you for your time.",
        "",
        "Best regards,  ",
        f"**{AUTHOR}**  ",
        f"{AFFIL}  ",
        f"{EMAILS} | {WEB}",
        "",
        "## ResearchGate / LinkedIn / Academic Social Mirror Post",
        f"> New open preprint: **{title}** (DOI: `[INSERT NEW DOI]`). Defensive, reproducible benchmark work anchored in open artifacts (`Sentinel-50-CPS` / Zenodo / SSRN). Looking for technical critique and collaborators interested in the next-stage extension ({ext_hook}). Feedback welcome!",
        "",
        "## Zero-APC Journal Submission Cover Letter",
        "Dear Editor-in-Chief,",
        "",
        f"Please consider our manuscript **`[EXACT MANUSCRIPT TITLE]`** for publication in **`{prim_venue}`** (subscription / non-Open-Access track, USD 0 APC).",
        "",
        f"The manuscript presents a reproducible, strictly defensive contribution backed by verified artifacts and honest disclosure of experimental boundaries. {overlap_note} We confirm that this manuscript is not under simultaneous consideration at any other venue, and that all listed authors have reviewed and approved this submission.",
        "",
        "Sincerely,  ",
        f"**{AUTHOR}** (Corresponding Author) | `[Add co-author(s) ONLY if they made substantive contributions and approved in writing]`",
        "",
    ]
    (PAPERS_DIR / f"{num}_{slug}.md").write_text("\n".join(pkt_md), encoding="utf-8")

    # Build 1-page pure B&W PDF Collaboration Brief
    brief_tex = (
        r"\documentclass[10pt,a4paper]{article}" + "\n"
        r"\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{lmodern}" + "\n"
        r"\usepackage[a4paper,margin=1.6cm,top=1.65cm,bottom=1.65cm]{geometry}" + "\n"
        r"\usepackage{microtype}\usepackage{booktabs}\usepackage{array}\usepackage{enumitem}" + "\n"
        r"\usepackage{parskip}\usepackage{titlesec}\usepackage{fancyhdr}\usepackage[hidelinks]{hyperref}" + "\n"
        r"\titleformat{\section}{\normalsize\bfseries\uppercase}{}{0em}{}[\titlerule]" + "\n"
        r"\titlespacing*{\section}{0pt}{7pt}{3pt}" + "\n"
        r"\setlist[itemize]{leftmargin=1.3em,itemsep=1.5pt,topsep=1.5pt,parsep=0pt}" + "\n"
        r"\setlength{\parindent}{0pt}\setlength{\parskip}{3.5pt plus 1pt minus 0pt}" + "\n"
        r"\emergencystretch=2em" + "\n"
        r"\pagestyle{fancy}\fancyhf{}" + "\n"
        r"\fancyhead[L]{\footnotesize\textsc{Collaboration Brief \#" + num + r" --- Preprint Companion (EU/UK/AU/JP/KR)}}" + "\n"
        r"\fancyhead[R]{\footnotesize\textsc{" + tex_esc(tier) + r"}}" + "\n"
        r"\fancyfoot[L]{\footnotesize " + tex_esc(AUTHOR) + r" --- Mehr Astan University, Iran}" + "\n"
        r"\fancyfoot[R]{\footnotesize Page \thepage}" + "\n"
        r"\renewcommand{\headrulewidth}{0.4pt}\renewcommand{\footrulewidth}{0.4pt}" + "\n"
        r"\begin{document}" + "\n"
        r"\begin{center}" + "\n"
        r"{\Large\bfseries " + tex_esc(title) + r"}\\[4pt]" + "\n"
        r"\rule{\textwidth}{0.9pt}\\[3pt]" + "\n"
        r"\small\textbf{Author:} " + tex_esc(AUTHOR) + r" \;|\; " + tex_esc(AFFIL) + r"\\" + "\n"
        r"\texttt{" + tex_esc(EMAILS) + r"} \;|\; \texttt{" + tex_esc(WEB) + r"}\\[2pt]" + "\n"
        r"\textbf{Preprint DOI:} \texttt{[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]} \;|\; \textbf{Target Venue:} " + tex_esc(prim_venue) + r"\\[2pt]" + "\n"
        r"\rule{\textwidth}{0.4pt}\end{center}" + "\n"
        r"\section{Executive Snapshot (Extracted Read-Only From Verified Local Files)}" + "\n"
        + tex_esc(excerpt) + "\n"
        r"\section{Why I Am Reaching Out: Substantive Next-Stage Extension (Ethical Co-Authorship)}" + "\n"
        r"\noindent\fbox{\parbox{\dimexpr\textwidth-2\fboxsep-2\fboxrule\relax}{\small\textbf{Proposed Joint Extension:} "
        + tex_esc(ext_hook) + r"\\[2pt]\textbf{Target Collaborator Profile:} " + tex_esc(target_roles) + r"}}" + "\n"
        r"\section{Provenance, Ethics \& Transparent Limitations}" + "\n"
        r"\begin{itemize}" + "\n"
        r"  \item \textbf{Existing Open Baseline:} " + tex_esc(EXISTING_PREPRINTS) + "\n"
        r"  \item \textbf{Available Canonical PDF:} \texttt{" + tex_esc(prim_pdf_rel) + r"} (" + tex_esc(prim_pages) + r" pp.; one venue submitted at a time)." + "\n"
        r"  \item \textbf{Overlap \& Authorship Integrity:} " + tex_esc(overlap_note) + r" Authorship on any joint extension strictly follows COPE / IEEE / Elsevier intellectual-contribution rules (no gift/guest authorship)." + "\n"
        r"  \item \textbf{Framing \& Hardware Honesty:} " + tex_esc(framing_note) + r" Evaluated on virtualized Ubuntu~26.04 (no physical TPM~2.0, ARM64, BlueField-3, TDX/SEV-SNP, Z3/Lean~4, or zk-STARK prover locally)." + "\n"
        r"\end{itemize}" + "\n"
        r"\section{Suggested Collaboration Steps (Low-Friction)}" + "\n"
        r"\begin{enumerate}" + "\n"
        r"  \item Review the full open preprint PDF via the DOI above (full reproducible artifacts available immediately upon reply)." + "\n"
        r"  \item Hold a brief 20-minute online call to scope the exact next-stage extension and realistic CRediT author roles." + "\n"
        r"  \item Draft a short shared milestone memo and target a zero-APC subscription / hybrid Q1 journal or peer-reviewed workshop." + "\n"
        r"\end{enumerate}" + "\n"
        r"\vspace{4pt}\noindent\textbf{Keywords:} " + tex_esc(keywords) + "\n"
        r"\end{document}" + "\n"
    )
    mn, sv = compile_tex(f"brief_{num}_{slug}", brief_tex, BRIEFS_DIR / f"{num}_{slug}_collab_brief.pdf")
    brief_audit.append((f"{num}_{slug}_collab_brief.pdf", mn, sv))

    # Master table rows
    matrix_rows_md.append(
        f"| **{num}** | {wave} | {tier} | {title} | {md_link('Packet', f'papers/{num}_{slug}.md')} | {md_link('1p Brief', f'briefs/{num}_{slug}_collab_brief.pdf')} | {md_link(f'PDF ({prim_pages}p)', f'../thesis_and_preprints/{prim_pdf_rel}')} | {prim_venue} |"
    )
    matrix_rows_tex.append(
        f"{num} & {tex_esc(wave)} & {tex_esc(tier)} & "
        + tex_run(f"../thesis_and_preprints/{prim_pdf_rel}", title)
        + " & " + tex_run(f"briefs/{num}_{slug}_collab_brief.pdf", "Brief")
        + " & " + tex_esc(prim_venue.replace(" (Subscription / USD 0 APC)", "").replace(" (USD 0 Subscription Track)", "").replace(" (USD 0 Subscription)", ""))
        + r" \\"
    )

# --- 3. MASTER ROADMAP MARKDOWN (WITH SCHEMATIC MERMAID FLOWCHART!) ---
now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
mermaid_block = r"""```mermaid
flowchart TD
    START["All 19 Distinct Papers\n(Verified Dec 29, 2026)"] --> SPLIT{"Thesis-Bound?"}

    SPLIT -- "YES: prop17 ONLY" --> QUAR["QUARANTINE LANE\n(EXCLUDED From This Kit)\n10-Second Supervisor Sign-Off\nProtects M.Sc. Defense"]
    SPLIT -- "NO: 18 Independent Papers" --> S1["STAGE 1: Independence & Ethics Audit\nConfirm zero supervisor input\n(templates/05_non_thesis_independence_confirmation.md)"]

    S1 --> S2["STAGE 2: Overlap & Honesty Check\nPick EXACTLY 1 PDF per paper!\nGuard pairs: #04<->prop17, #06<->#16,\n#07<->#15, #08<->#11, #10<->prop17"]

    S2 --> S3["STAGE 3: Open Preprint DOI First\nUpload 1 canonical PDF to\nCERN / Zenodo (CC-BY-4.0) or SSRN\n(Check double-blind rules first!)"]

    S3 --> S4["STAGE 4: Mirror Visibility\nORCID + Google Scholar +\nResearchGate (passive link hub,\nNO spam DMs!)"]

    S3 --> S5["STAGE 5: Ethical Co-Author Outreach\nSend 10-15 targeted emails/paper\nto EU / UK / AU / JP / KR postdocs\n& Asst. Profs (Avoid U.S. OFAC freezes)\nAttach DOI + 1-page Collab Brief PDF"]

    S5 --> DEC{"Substantive Partner\nJoins Extension?"}
    DEC -- "YES (Real Contribution)" --> EXT["Execute Joint Extension\n(Z3/Lean4, ARM64/TPM2, HIL,\nclinical CSI, multi-hr fuzz)\n+ Signed CRediT Role Memo"]
    DEC -- "NO (Solo Track)" --> SOLO["Proceed Sole Author\n(Kamran Saberifard)"]

    EXT --> S6["STAGE 6: Zero-APC Submission\nElsevier / Springer / IEEE Subscription\nTrack (USD 0 APC — NEVER Gold OA\n& NEVER Elsevier + MDPI together!)"]
    SOLO --> S6

    S6 --> S7["STAGE 7: Receipt & Mobility Leverage\nArchive 'Under Review' Receipt + DOI\n-> EU PhDs, CYBERSURE/SH/MEXT,\nUK Global Talent & AU Subclass 858!"]

    classDef warn fill:#fff,stroke:#000,stroke-width:2px,stroke-dasharray: 5 5;
    class QUAR warn;
```"""

master_md = [
    "# Independent Publication Launch Kit & Schematic Roadmap (All 18 Non-`prop17` Papers)",
    "",
    f"**Generated:** {now_str} | **Author:** {AUTHOR} ({AFFIL})  ",
    "**Strict Exclusion:** `prop17` (`journal_prop17` & `thesis_prop17`) is **quarantined** for thesis/supervisor sign-off and excluded from all 18 packets below.  ",
    "**Reusable Guides:** "
    + " | ".join(md_link(p.stem.replace("_", " ").title(), f"templates/{p.name}") for p in sorted(TMPL_DIR.glob("*.md"))),
    "",
    "## 1. Schematic End-to-End Publication Roadmap (Mermaid)",
    "",
    mermaid_block,
    "",
    "## 2. Recommended Execution Order (Wave 1 -> Wave 4)",
    "* **Start First (Highest Impact + Zero Dual-Use Risk):** `#09 WiFi CSI Health` (zero dual-use!), `#02 Paper C v2` (libFuzzer/memory safety), `#01 Track 1` (`.spkg` eBPF/Wasm3), `#05 Paper B v2` (calibrated edge AI).",
    "* **Check Overlap With `prop17` Before Posting:** `#04 Project #0` and `#10 Project #5`.",
    "* **Check Internal Companion Pairs Before Dual Submitting:** `#06 <-> #16`, `#07 <-> #15`, `#08 <-> #11`.",
    "* **Critical Geographic Rule (Aug 24, 2026 OFAC Update):** Target **Europe (DE/AT/NL/FR/SE/FI/IT/ES), UK, Australia, Japan & South Korea** researchers—NOT U.S. universities affected by GL G / `§ 560.544` / `§ 560.554` suspensions.",
    "",
    "## 3. All 18 Independent Papers — Complete Action Queue",
    "",
    "| # | Wave | Tier | Paper | Action Packet | 1-Page Brief | Canonical PDF | Primary Zero-APC Target |",
    "| :---: | :---: | :---: | :--- | :---: | :---: | :---: | :--- |",
    *matrix_rows_md,
    "",
]
(OUT / "00_MASTER_PUBLICATION_ROADMAP_AND_PLAYBOOK.md").write_text("\n".join(master_md) + "\n", encoding="utf-8")

# --- 4. MASTER ROADMAP PDF (PURE B&W + VECTOR FLOWCHART!) ---
if USE_TIKZ:
    tikz_pkg = r"\usepackage{tikz}\usetikzlibrary{positioning,arrows.meta}"
    diagram_tex = r"""
\begin{center}
\begin{tikzpicture}[
  box/.style={draw=black, line width=0.6pt, rectangle, rounded corners=2pt, align=center, font=\scriptsize, inner sep=4pt, text width=3.9cm, fill=white},
  dash/.style={draw=black, dashed, line width=0.8pt, rectangle, rounded corners=2pt, align=center, font=\scriptsize, inner sep=4pt, text width=3.9cm, fill=white},
  arr/.style={-{Latex[length=2mm,width=1.4mm]}, line width=0.6pt, draw=black}
]
  \node[box] (s0) at (0,0) {\textbf{19 Distinct Papers}\\(Dec~29, 2026 Verified)};
  \node[dash] (quar) at (0,-1.8) {\textbf{prop17 QUARANTINE}\\Thesis-Bound --- EXCLUDED\\10-Sec Supervisor Sign-Off};
  \node[box] (s1) at (4.7,0) {\textbf{Stage 1: Ethics Audit}\\Confirm zero supervisor input\\(\texttt{templates/05\_...})};
  \node[box] (s2) at (9.4,0) {\textbf{Stage 2: Overlap Guard}\\Pick 1 PDF/paper only!\\Check \#04/\#10 vs.\ prop17};
  \node[box] (s3) at (14.1,0) {\textbf{Stage 3: Preprint DOI}\\CERN/Zenodo (CC-BY-4.0)\\or SSRN (check double-blind)};
  \node[box] (s4) at (14.1,-1.8) {\textbf{Stage 4: Mirror Profile}\\ORCID + Scholar +\\ResearchGate (no spam DMs)};
  \node[box] (s5) at (9.4,-1.8) {\textbf{Stage 5: Collab Outreach}\\10--15 EU/UK/AU/JP/KR emails\\(Skip US OFAC freezes!)};
  \node[box] (ext) at (4.7,-1.8) {\textbf{Real Extension (Joint)}\\Z3/Lean~4, ARM64/TPM~2.0,\\HIL, clinical CSI, fuzzing};
  \node[box] (s6) at (4.7,-3.55) {\textbf{Stage 6: Zero-APC Submit}\\Elsevier / Springer / IEEE\\USD~0 Subscription Track};
  \node[box] (s7) at (11.7,-3.55) {\textbf{Stage 7: Mobility Leverage}\\Save ``Under Review'' Receipt + DOI\\$\rightarrow$ PhD / CYBERSURE / GTV / AU~858};

  \draw[arr] (s0) -- node[left,font=\tiny]{prop17} (quar);
  \draw[arr] (s0) -- node[above,font=\tiny]{18 indep.} (s1);
  \draw[arr] (s1) -- (s2);
  \draw[arr] (s2) -- (s3);
  \draw[arr] (s3) -- (s4);
  \draw[arr] (s3) -- (s5);
  \draw[arr] (s5) -- node[above,font=\tiny]{partner} (ext);
  \draw[arr] (ext) -- (s6);
  \draw[arr] (s5) |- node[pos=0.72,below,font=\tiny]{or solo} (s6);
  \draw[arr] (s6) -- (s7);
\end{tikzpicture}
\end{center}
"""
else:
    tikz_pkg = ""
    diagram_tex = r"""
\noindent\begin{tabular}{L{4.9cm} c L{4.9cm} c L{4.9cm} c L{4.9cm}}
\fbox{\parbox{4.6cm}{\centering\scriptsize\textbf{1. Independence Audit}\\18 non-prop17 papers only}} & $\rightarrow$ &
\fbox{\parbox{4.6cm}{\centering\scriptsize\textbf{2. Overlap Guard}\\Pick 1 PDF/paper; cite companions}} & $\rightarrow$ &
\fbox{\parbox{4.6cm}{\centering\scriptsize\textbf{3. Preprint DOI}\\Zenodo / SSRN (CC-BY-4.0)}} & $\rightarrow$ &
\fbox{\parbox{4.6cm}{\centering\scriptsize\textbf{4. Mirror Profiles}\\ORCID + Scholar + RG}} \\
\addlinespace[5pt]
\fbox{\parbox{4.6cm}{\centering\scriptsize\textbf{prop17 QUARANTINED}\\Thesis-bound (supervisor sign-off)}} & &
\fbox{\parbox{4.6cm}{\centering\scriptsize\textbf{7. Mobility Leverage}\\PhD / SH / GTV / AU~858}} & $\leftarrow$ &
\fbox{\parbox{4.6cm}{\centering\scriptsize\textbf{6. Zero-APC Submit}\\Elsevier / Springer / IEEE (USD~0)}} & $\leftarrow$ &
\fbox{\parbox{4.6cm}{\centering\scriptsize\textbf{5. Ethical Outreach}\\EU/UK/AU/JP/KR (no US freeze)}} \\
\end{tabular}
"""

master_tex = (
    r"\documentclass[9pt,a4paper,landscape]{article}" + "\n"
    r"\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{lmodern}" + "\n"
    r"\usepackage[a4paper,landscape,margin=1.2cm,top=1.5cm,bottom=1.4cm]{geometry}" + "\n"
    r"\usepackage{microtype}\usepackage{booktabs}\usepackage{longtable}\usepackage{array}" + "\n"
    r"\usepackage{enumitem}\usepackage{parskip}\usepackage{titlesec}\usepackage{fancyhdr}" + "\n"
    + tikz_pkg + "\n"
    r"\usepackage[colorlinks=false,bookmarksopen=true,pdfborder={0 0 0.5},pdfborderstyle={/S/U/W 0.5},filebordercolor={0.35 0.35 0.35}]{hyperref}" + "\n"
    r"\maxdeadcycles=1000" + "\n"
    r"\hypersetup{pdftitle={Independent Publication Launch Kit Roadmap (18 Non-prop17 Papers)},pdfauthor={Kamran Saberifard}}" + "\n"
    r"\titleformat{\section}{\large\bfseries}{}{0em}{}[\titlerule]" + "\n"
    r"\titlespacing*{\section}{0pt}{7pt}{3pt}" + "\n"
    r"\setlength{\parindent}{0pt}\setlength{\parskip}{2.5pt plus 1pt minus 0pt}" + "\n"
    r"\setlength{\tabcolsep}{3.5pt}\renewcommand{\arraystretch}{1.14}\emergencystretch=2em" + "\n"
    r"\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}" + "\n"
    r"\pagestyle{fancy}\fancyhf{}" + "\n"
    r"\fancyhead[L]{\footnotesize\textsc{Independent Publication Launch Kit --- 18 Non-prop17 Papers}}" + "\n"
    r"\fancyhead[R]{\footnotesize\textsc{Updated: " + tex_esc(now_str) + r"}}" + "\n"
    r"\fancyfoot[L]{\footnotesize " + tex_esc(AUTHOR) + r" --- Mehr Astan University (Pure B\&W Schematic Roadmap)}" + "\n"
    r"\fancyfoot[R]{\footnotesize Page \thepage}" + "\n"
    r"\renewcommand{\headrulewidth}{0.4pt}\renewcommand{\footrulewidth}{0.4pt}" + "\n"
    r"\begin{document}" + "\n"
    r"\begin{center}" + "\n"
    r"{\Large\bfseries Independent Publication Roadmap \& Launch Kit (18 Non-prop17 Papers)}\\[2pt]" + "\n"
    r"\rule{\textwidth}{0.9pt}\\[2pt]" + "\n"
    r"\footnotesize\textbf{Excluded:} \texttt{prop17} (thesis-bound --- supervisor sign-off) \;|\; \textbf{Target Outreach:} EU / UK / AU / JP / KR (avoiding Aug~24, 2026 U.S.\ OFAC GL~G/\S560.544/\S560.554 freezes) \;|\; \textbf{APC Rule:} USD~0 Subscription / Hybrid Only\\[2pt]" + "\n"
    r"\rule{\textwidth}{0.4pt}\end{center}" + "\n"
    r"\section{1. Schematic 7-Stage Publication \& Ethical Collaboration Pipeline}" + "\n"
    + diagram_tex + "\n"
    r"\footnotesize\textbf{Execution Priority Order:} Launch first: \textbf{\#09 WiFi CSI Health} (zero dual-use risk), \textbf{\#02 Paper~C~v2} (libFuzzer), \textbf{\#01 Track~1} (.spkg eBPF/Wasm3), and \textbf{\#05 Paper~B~v2} (calibrated edge AI). Check overlap with \texttt{prop17} on \textbf{\#04} \& \textbf{\#10}, and check internal pairs (\textbf{\#06$\leftrightarrow$\#16}, \textbf{\#07$\leftrightarrow$\#15}, \textbf{\#08$\leftrightarrow$\#11}). All paper titles and ``Brief'' labels below are clickable relative links." + "\n"
    r"\clearpage\section{2. All 18 Independent Papers --- Clickable Action Queue}" + "\n"
    r"\begingroup\setlength{\parskip}{0pt}\scriptsize" + "\n"
    r"\begin{longtable}{L{0.6cm} L{1.2cm} L{2.0cm} L{11.0cm} L{1.2cm} L{8.2cm}}" + "\n"
    r"\toprule" + "\n"
    r"\textbf{\#} & \textbf{Wave} & \textbf{Tier} & \textbf{Paper (Click Title to Open Canonical PDF)} & \textbf{Brief} & \textbf{Primary Zero-APC Target} \\" + "\n"
    r"\midrule\endfirsthead\toprule" + "\n"
    r"\textbf{\#} & \textbf{Wave} & \textbf{Tier} & \textbf{Paper (Click Title to Open Canonical PDF)} & \textbf{Brief} & \textbf{Primary Zero-APC Target} \\" + "\n"
    r"\midrule\endhead" + "\n"
    + "\n".join(matrix_rows_tex) + "\n"
    r"\bottomrule\end{longtable}\endgroup" + "\n"
    r"\section{3. Included Reusable Templates (\texttt{templates/}) \& Key Rules}" + "\n"
    r"\begin{itemize}" + "\n"
    r"  \item \textbf{01 Zenodo / SSRN Checklist:} Reserve DOI, CC-BY-4.0, one PDF per distinct paper, check double-blind conference rules first." + "\n"
    r"  \item \textbf{02 Ethical Co-Author Rules \& Follow-Ups:} COPE/IEEE/Elsevier anti-gift-authorship rule, written CRediT role memo, EU/UK/AU/JP/KR focus, 10--15 targeted emails/paper, 12-day follow-up." + "\n"
    r"  \item \textbf{03 ResearchGate / ORCID / Scholar Guide:} Mirror live DOIs passively; never spam DMs." + "\n"
    r"  \item \textbf{04 Zero-APC Journal Checklist:} USD~0 subscription/hybrid track only; NEVER submit Elsevier + MDPI simultaneously; save every ``Under Review'' receipt." + "\n"
    r"  \item \textbf{05 Non-Thesis Independence Audit:} Keep \texttt{prop17} strictly separate and confirm zero supervisor contribution before solo posting." + "\n"
    r"\end{itemize}" + "\n"
    r"\end{document}" + "\n"
)

mn_m, sv_m = compile_tex("00_master_roadmap", master_tex, OUT / "00_MASTER_PUBLICATION_ROADMAP_AND_PLAYBOOK.pdf")
brief_audit.append(("00_MASTER_PUBLICATION_ROADMAP_AND_PLAYBOOK.pdf", mn_m, sv_m))

severe_total = sum(s for _, _, s in brief_audit)
minor_total = sum(m for _, m, _ in brief_audit)
print(f"\nDONE: Generated 18 paper packets (.md), 18 1-page collab briefs (.pdf), 5 reusable templates (.md), and Master Roadmap (.md + .pdf).")
print(f"PDF AUDIT ({len(brief_audit)} PDFs): severe(>10pt/err/missing)={severe_total}, minor_overfull={minor_total}")
for name, m, s in brief_audit:
    if m or s:
        print(f"  NOTICE {name}: minor={m}, severe={s}")
sys.exit(0)
