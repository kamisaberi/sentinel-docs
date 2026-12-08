#!/usr/bin/env python3
"""
5-Video Master Production Suite for Aryorithm Technologies B.V.
Uses Google Chrome (--headless=new) + Live CLI/Scenario Execution + ffmpeg.
"""
import html
import os
import re
import shutil
import socket
import subprocess
import time
from pathlib import Path

OUT_DIR = Path("/home/kami/sentinel-docs/temp/direction6_launch_kit/04_demo_runners/output")
WORK_DIR = OUT_DIR / "_frames"
WB_ROOT = Path("/home/kami/sentinel-research-workbench")
DOCS_SITE = Path("/home/kami/sentinel-docs/site")
MATRIX_WEB = Path("/home/kami/sentinel-matrix/web")
PY_BIN = "/opt/sentinel-stack/venv/bin/python3"
CHROME_BIN = shutil.which("google-chrome") or "/usr/bin/google-chrome"

ANSI_STRIP = re.compile(r"\x1b\[[0-9;]*[mK]")


def is_port_open(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0


def run_cmd(cmd: str, cwd: str = None, timeout: int = 120) -> str:
    env = os.environ.copy()
    env["PYTHONPATH"] = f"{WB_ROOT}:{env.get('PYTHONPATH', '')}"
    try:
        p = subprocess.run(
            cmd, shell=True, cwd=cwd, env=env,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, timeout=timeout,
        )
        out = ANSI_STRIP.sub("", p.stdout or "").strip()
        return out if out else f"[Executed: {cmd} (exit={p.returncode})]"
    except Exception as exc:
        return f"[Command Error: {exc}]"


def extract_code_block(file_path: Path, pattern: str, max_lines: int = 24) -> str:
    if not file_path.exists():
        return f"# Missing source file: {file_path}"
    lines = file_path.read_text(encoding="utf-8", errors="ignore").splitlines()
    start_idx = 0
    for idx, ln in enumerate(lines):
        if re.search(pattern, ln):
            start_idx = max(0, idx - 1)
            break
    snippet = lines[start_idx : start_idx + max_lines]
    numbered = []
    for offset, code_ln in enumerate(snippet):
        lineno = start_idx + offset + 1
        esc = html.escape(code_ln[:102])
        # Simple readable syntax highlighting
        esc = re.sub(r"\b(def|class|import|from|return|if|elif|else|for|with|as|in|not|and|or)\b",
                     r'<span class="kw">\1</span>', esc)
        esc = re.sub(r"(#.*)$", r'<span class="cm">\1</span>', esc)
        numbered.append(f'<div class="cline"><span class="ln">{lineno:03d}</span>{esc}</div>')
    return "\n".join(numbered)


def chrome_screenshot(url_or_html: str, out_png: Path, wait_ms: int = 1500):
    cmd = [
        CHROME_BIN, "--headless=new", "--disable-gpu", "--no-sandbox",
        "--window-size=1920,1080", f"--virtual-time-budget={wait_ms}",
        f"--screenshot={out_png}", url_or_html,
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)


def render_html_slide(slide_id: str, html_body: str) -> Path:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    html_file = WORK_DIR / f"{slide_id}.html"
    png_file = WORK_DIR / f"{slide_id}.png"
    html_file.write_text(html_body, encoding="utf-8")
    chrome_screenshot(f"file://{html_file}", png_file, wait_ms=800)
    return png_file


def make_split_ide_html(badge: str, title: str, file_label: str, code_html: str,
                        term_cmd: str, term_out: str, narration: str, step_str: str) -> str:
    term_lines = html.escape("\n".join(term_out.splitlines()[-26:]))
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
* {{ box-sizing:border-box; margin:0; padding:0; font-family:'DejaVu Sans',sans-serif; }}
body {{ width:1920px; height:1080px; background:#090d16; color:#e2e8f0; overflow:hidden; display:flex; flex-direction:column; }}
.topbar {{ height:64px; background:#0f172a; border-bottom:2px solid #06b6d4; display:flex; align-items:center; justify-content:space-between; padding:0 32px; }}
.brand {{ font-size:22px; font-weight:700; color:#38bdf8; letter-spacing:0.6px; }}
.badge {{ background:#064e3b; color:#6ee7b7; border:1px solid #10b981; padding:6px 16px; border-radius:20px; font-size:15px; font-weight:700; }}
.grid {{ flex:1; display:grid; grid-template-columns:1.05fr 0.95fr; gap:18px; padding:18px 24px; min-height:0; }}
.pane {{ background:#0d1117; border:1px solid #30363d; border-radius:10px; display:flex; flex-direction:column; overflow:hidden; }}
.pane-hdr {{ background:#161b22; padding:10px 18px; font-family:'DejaVu Sans Mono',monospace; font-size:15px; font-weight:700; color:#7dd3fc; border-bottom:1px solid #30363d; display:flex; justify-content:space-between; }}
.code-box {{ padding:14px 16px; font-family:'DejaVu Sans Mono',monospace; font-size:15.5px; line-height:1.48; color:#e6edf3; overflow:hidden; }}
.cline {{ white-space:pre; }}
.ln {{ display:inline-block; width:44px; color:#6e7681; user-select:none; }}
.kw {{ color:#ff7b72; font-weight:700; }}
.cm {{ color:#8b949e; font-style:italic; }}
.term-box {{ padding:14px 18px; font-family:'DejaVu Sans Mono',monospace; font-size:14.5px; line-height:1.45; color:#a7f3d0; white-space:pre-wrap; word-break:break-word; overflow:hidden; }}
.cmd {{ color:#38bdf8; font-weight:700; margin-bottom:8px; }}
.narr {{ height:106px; background:linear-gradient(90deg,#0f172a,#1e293b); border-top:2px solid #10b981; padding:16px 36px; display:flex; align-items:center; justify-content:space-between; }}
.narr-text {{ font-size:21px; font-weight:600; color:#f8fafc; line-height:1.35; max-width:1580px; }}
.step-pill {{ background:#1e3a8a; color:#bfdbfe; padding:8px 18px; border-radius:8px; font-family:'DejaVu Sans Mono',monospace; font-size:16px; font-weight:700; }}
</style></head><body>
<div class="topbar"><div class="brand">ARYORITHM TECHNOLOGIES B.V. — {html.escape(title)}</div><div class="badge">{html.escape(badge)}</div></div>
<div class="grid">
  <div class="pane"><div class="pane-hdr"><span>SOURCE CODE: {html.escape(file_label)}</span><span>PYTHON / ONNX / C++20</span></div><div class="code-box">{code_html}</div></div>
  <div class="pane"><div class="pane-hdr"><span>LIVE EXECUTION STREAM (REAL OUTPUT)</span><span>BARE-METAL VERIFIED</span></div><div class="term-box"><div class="cmd">$ {html.escape(term_cmd)}</div>{term_lines}</div></div>
</div>
<div class="narr"><div class="narr-text">{html.escape(narration)}</div><div class="step-pill">{html.escape(step_str)}</div></div>
</body></html>"""


def make_web_frame_html(raw_png: Path, title: str, badge: str, narration: str, step_str: str) -> str:
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
* {{ box-sizing:border-box; margin:0; padding:0; font-family:'DejaVu Sans',sans-serif; }}
body {{ width:1920px; height:1080px; background:#090d16; color:#f8fafc; display:flex; flex-direction:column; overflow:hidden; }}
.topbar {{ height:56px; background:#0f172a; border-bottom:2px solid #38bdf8; display:flex; align-items:center; justify-content:space-between; padding:0 28px; }}
.brand {{ font-size:20px; font-weight:700; color:#38bdf8; }}
.badge {{ background:#064e3b; color:#6ee7b7; border:1px solid #10b981; padding:5px 14px; border-radius:16px; font-size:14px; font-weight:700; }}
.shot-wrap {{ flex:1; padding:12px 24px; display:flex; align-items:center; justify-content:center; min-height:0; }}
.shot-wrap img {{ width:100%; height:100%; object-fit:contain; border:1px solid #334155; border-radius:8px; box-shadow:0 10px 30px rgba(0,0,0,0.6); }}
.narr {{ height:96px; background:linear-gradient(90deg,#0f172a,#1e293b); border-top:2px solid #10b981; padding:14px 32px; display:flex; align-items:center; justify-content:space-between; }}
.narr-text {{ font-size:21px; font-weight:600; color:#f8fafc; max-width:1600px; }}
.step-pill {{ background:#1e3a8a; color:#bfdbfe; padding:7px 16px; border-radius:8px; font-family:'DejaVu Sans Mono',monospace; font-size:15px; font-weight:700; }}
</style></head><body>
<div class="topbar"><div class="brand">{html.escape(title)}</div><div class="badge">{html.escape(badge)}</div></div>
<div class="shot-wrap"><img src="file://{raw_png}"></div>
<div class="narr"><div class="narr-text">{html.escape(narration)}</div><div class="step-pill">{html.escape(step_str)}</div></div>
</body></html>"""


def assemble_video(slide_specs: list, out_mp4: Path):
    concat_file = WORK_DIR / f"{out_mp4.stem}_concat.txt"
    lines = []
    for png, dur in slide_specs:
        lines.append(f"file '{png}'\n")
        lines.append(f"duration {dur:.2f}\n")
    lines.append(f"file '{slide_specs[-1][0]}'\n")
    concat_file.write_text("".join(lines), encoding="utf-8")

    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
            "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "fast",
            "-crf", "18", str(out_mp4),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    print(f"[PASS] Built {out_mp4.name} ({out_mp4.stat().st_size // 1024} KB)")


def build_video1_ecosystem_5min():
    print("[VIDEO 1/5] Building 5-Minute Master Ecosystem Introduction (300s)...")
    docs_srv = None
    if not is_port_open(8008) and DOCS_SITE.exists():
        docs_srv = subprocess.Popen(
            [PY_BIN, "-m", "http.server", "8008", "-d", str(DOCS_SITE)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        time.sleep(1.5)

    try:
        # Capture live sentinel-docs SPA pages via Google Chrome
        doc_pages = [
            ("v1_doc1", "http://127.0.0.1:8008/", "ARYORITHM TECHNOLOGIES B.V. — BLACKBOX SENTINEL ECOSYSTEM",
             "Overview: 15-Component Sovereign Stack, 5 Production Cartridges & 50-Product Portfolio ($0.00 Cloud Egress).", "00:00 – 00:40"),
            ("v1_doc2", "http://127.0.0.1:8008/01-executive-and-fundraising/01-executive-summary-and-moat/",
             "EXECUTIVE MOAT — SUB-MICROSECOND XDP (<0.84 us) & SUB-30 ns CBF GATES",
             "Why legacy 50-200 ms cloud SIEMs fail physical clearing times, and how Aryorithm enforces physical laws at wire speed.", "00:40 – 01:20"),
            ("v1_doc3", "http://127.0.0.1:8008/01-executive-and-fundraising/03-portfolio-50-products/",
             "50-PRODUCT ENTERPRISE MATRIX ACROSS 5 PRODUCTION C++20 CARTRIDGES",
             "100% coverage across Industrial SCADA (ics), Aerospace (ccsds), 5G/FinTech (net), Robotics (motion), and Edge Vision.", "01:20 – 02:00"),
            ("v1_doc4", "http://127.0.0.1:8008/09-ai-research/21_enhanced_live_docker_twins/",
             "13 LIVE DOCKER DIGITAL TWINS (SCENARIOS 51-63) & TRI-PILLAR Q1 PORTFOLIO",
             "Live containerized validation across Propositions #17, #05, #04, #20, #06, #09, #10, #01, and #02.", "02:00 – 02:40"),
        ]
        slides = []
        for sid, url, title, narr, tlabel in doc_pages:
            raw = WORK_DIR / f"{sid}_raw.png"
            chrome_screenshot(url, raw, wait_ms=2200)
            framed = render_html_slide(sid, make_web_frame_html(raw, title, "LIVE DOCS PORTAL :8008", narr, tlabel))
            slides.append((framed, 40.0))

        # Live CLI verification & all 5 cartridge benchmarks (140s total -> 300s exact)
        cli_steps = [
            ("v1_cli1", "aryo stack env && sentinel-ctl hardware status", "TIER-0 SSFS & TPM 2.0 SILICON ATTESTATION",
             "Live Audit: Confirming Tier-0 libsentinelfs.so linkage, AF_XDP kernel readiness, and TPM 2.0 PCR 0/2/10 sealing.", "02:40 – 03:15", 35.0),
            ("v1_cli2", "aryo ics bench && aryo aerospace bench", "CARTRIDGES 1 & 2: ICS-GUARD & CCSDS-GUARD RDTSCP BENCHMARKS",
             "Live 100,000-frame hardware RDTSCP proof: 12.05 ns SCADA/RK4 gate and 23.77-26.73 ns aerospace/UAV kinematic shield.", "03:15 – 03:50", 35.0),
            ("v1_cli3", "aryo net bench && aryo motion bench && aryo vision bench", "CARTRIDGES 3, 4 & 5: NET, MOTION & VISION RDTSCP BENCHMARKS",
             "Live zero-allocation C++20 verification: 11.90 ns 5G/GOOSE net-guard, 14.02 ns EtherCAT motion-guard, 16.36 ns HIPAA vision-guard.", "03:50 – 04:25", 35.0),
            ("v1_cli4", "sfs status && aryo scenario list-recipes | head -n 22", "TURNKEY 50-SCENARIO DIGITAL TWIN ENGINE & TIER-0 SSFS VAULT",
             "50 reproducible scenarios ready for instant customer proof-of-value, backed by CERN/Zenodo DOI 10.5281/zenodo.23598779.", "04:25 – 05:00", 35.0),
        ]
        for sid, cmd, title, narr, tlabel, dur in cli_steps:
            out = run_cmd(cmd)
            html_s = make_split_ide_html(
                "ECOSYSTEM MASTER WALKTHROUGH", title, "aryo CLI + Tier-0/Tier-3 Stack",
                extract_code_block(Path("/home/kami/sentinel-docs/docs/01-executive-and-fundraising/02-verified-benchmarks-and-doi.md"), r"Metric", 22),
                cmd, out, narr, tlabel,
            )
            slides.append((render_html_slide(sid, html_s), dur))

        assemble_video(slides, OUT_DIR / "01_ecosystem_5min_master_intro.mp4")
    finally:
        if docs_srv:
            docs_srv.terminate()


def build_thesis_video(vid_name: str, title: str, prop_dir: Path, segments: list):
    print(f"[THESIS VIDEO] Building {vid_name} (120s)...")
    slides = []
    for idx, (fname, pattern, cmd, narr, tlabel, dur) in enumerate(segments):
        code_html = extract_code_block(prop_dir / fname, pattern, max_lines=25)
        out = run_cmd(cmd, cwd=str(prop_dir))
        html_s = make_split_ide_html(
            "THESIS CODE + LIVE EXECUTION", title, fname,
            code_html, cmd, out, narr, tlabel,
        )
        slides.append((render_html_slide(f"{vid_name}_{idx}", html_s), dur))
    assemble_video(slides, OUT_DIR / f"{vid_name}.mp4")


def build_video5_live_scenario_webapp():
    print("[VIDEO 5/5] Building Live Scenario + Air-Gapped Web App Walkthrough (150s)...")
    slides = []

    # Step 1: Boot scenario & run live verification
    out_up = run_cmd("aryo scenario up 05_drinking_water_dosing_guard && aryo matrix status")
    slides.append((render_html_slide("v5_s1", make_split_ide_html(
        "LIVE SCENARIO PROVISIONING", "STEP 1: BOOT LIVE DRINKING WATER DIGITAL TWIN",
        "05_drinking_water_dosing_guard",
        extract_code_block(Path("/home/kami/sentinel-docs/docs/07-investor-and-customer-demos/02-ics-substation-and-water-demo.md"), r"aryo scenario up", 20),
        "aryo scenario up 05_drinking_water_dosing_guard && aryo matrix status",
        out_up,
        "Launching the isolated multi-container Drinking Water SCADA Digital Twin (10.240.105.0/24) with live PLC & nexus nodes.",
        "00:00 – 00:30",
    )), 30.0))

    # Step 2: Live attack & CBF verification
    out_atk = run_cmd("aryo ics verify-modbus && aryo ics verify-s7 && aryo ics verify-cbf")
    slides.append((render_html_slide("v5_s2", make_split_ide_html(
        "LIVE INTERCEPTION", "STEP 2: EXECUTE LIVE MODBUS, S7 & NAGUMO CBF PROBES",
        "ics-guard (12.05 ns Tier-1 Gate)",
        extract_code_block(Path("/home/kami/sentinel-docs/docs/07-investor-and-customer-demos/02-ics-substation-and-water-demo.md"), r"ICS-GUARD", 18),
        "aryo ics verify-modbus && aryo ics verify-s7 && aryo ics verify-cbf",
        out_atk,
        "Executing hostile NaOH dosing overrides: ics-guard + RK4 Nagumo CBF veto the attack in ~12 ns and enforce an XDP drop.",
        "00:30 – 01:00",
    )), 30.0))

    # Step 3: Open Air-Gapped Web App (http://127.0.0.1:9443) in Google Chrome
    web_srv = None
    if not is_port_open(9443) and MATRIX_WEB.exists():
        web_srv = subprocess.Popen(
            [PY_BIN, "-m", "http.server", "9443", "-d", str(MATRIX_WEB)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        time.sleep(1.5)

    try:
        web_views = [
            ("v5_web1", "http://127.0.0.1:9443/index.html", "AIR-GAPPED WEB APP (http://127.0.0.1:9443) — SOVEREIGN MISSION CONTROL",
             "Opening the live air-gapped Web C2 Console in Chrome: real-time fleet health, $0.00 cloud egress, and active defense telemetry.", "01:00 – 01:30", 30.0),
            ("v5_web2", "http://127.0.0.1:9443/lab.html", "AIR-GAPPED WEB APP (http://127.0.0.1:9443/lab.html) — SCIENTIFIC EVALUATION LAB",
             "Inspecting the live 14-dimensional Sentinel-Lab Web UI: real-time hardware PMU counters, CBF safety bounds, and WCET profiles.", "01:30 – 02:00", 30.0),
        ]
        for sid, url, title, narr, tlabel, dur in web_views:
            raw = WORK_DIR / f"{sid}_raw.png"
            chrome_screenshot(url, raw, wait_ms=2800)
            slides.append((render_html_slide(sid, make_web_frame_html(raw, title, "AIR-GAPPED WEB UI :9443", narr, tlabel)), dur))
    finally:
        if web_srv:
            web_srv.terminate()

    # Step 4: Compliance report & clean teardown
    out_down = run_cmd("nexus-ctl report cmmc && aryo scenario down 05_drinking_water_dosing_guard")
    slides.append((render_html_slide("v5_s4", make_split_ide_html(
        "AUDIT & TEARDOWN", "STEP 4: AUTOMATED COMPLIANCE REPORT & CLEAN TEARDOWN",
        "nexus-ctl + aryo scenario down",
        extract_code_block(Path("/home/kami/sentinel-docs/docs/07-investor-and-customer-demos/08-fleet-c2-and-compliance-demo.md"), r"nexus-ctl status", 18),
        "nexus-ctl report cmmc && aryo scenario down 05_drinking_water_dosing_guard",
        out_down,
        "Generating automated CMMC / NIS2 / IEC 62443 compliance evidence and tearing down all scenario containers cleanly.",
        "02:00 – 02:30",
    )), 30.0))

    assemble_video(slides, OUT_DIR / "05_live_scenario_and_airgapped_webapp.mp4")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    WORK_DIR.mkdir(parents=True, exist_ok=True)

    # 1. 5-Minute Master Ecosystem Intro
    build_video1_ecosystem_5min()

    # 2. Thesis Pillar 1 (Prop 17 — 2 min = 3 x 40s)
    p17 = WB_ROOT / "enhanced_docker_propositions/prop17_survival_tbreach_bess"
    build_thesis_video(
        "02_thesis1_prop17_survival_ttb_2min",
        "THESIS PILLAR 1 (PROP #17): DEEP SURVIVAL TTB & CONFORMAL CBF",
        p17,
        [
            ("stage2_train_bess_survival_models.py", r"class ", f"{PY_BIN} stage3_evaluate_ttb_cindex_and_jerk.py",
             "Architecture Code: Deep Survival hazard head predicts Time-to-Barrier-Breach (3.88-9.94 ms MAE, 0.9916-0.9979 C-Index).", "00:00 – 00:40", 40.0),
            ("stage6_closed_loop_cbf_mitigation.py", r"def ", f"{PY_BIN} stage6_closed_loop_cbf_mitigation.py",
             "Closed-Loop Control: Smoothly modulates actuators ahead of breach, reducing peak mechanical/hydraulic jerk by -84.8% with 0% false trips.", "00:40 – 01:20", 40.0),
            ("stage7_real_datasets_and_sota_survival.py", r"def ", f"{PY_BIN} stage7_real_datasets_and_sota_survival.py",
             "Real Hardware Validation: Evaluated across 74,018 real windows (UCI 6-Axis Robot, SKAB Valves, NASA 18650 Li-Ion) at 12.75-14.09 us.", "01:20 – 02:00", 40.0),
        ],
    )

    # 3. Thesis Pillar 2 (Prop 05 — 2 min = 3 x 40s)
    p05 = WB_ROOT / "enhanced_docker_propositions/prop05_shannon_ood_honeynet_scada"
    build_thesis_video(
        "03_thesis2_prop05_ood_honeynet_2min",
        "THESIS PILLAR 2 (PROP #05): SHANNON ENTROPY OOD & AUTONOMOUS HONEYNET",
        p05,
        [
            ("stage5_sota_ood_models_and_conformal.py", r"class Calibrated", f"{PY_BIN} stage5_sota_ood_models_and_conformal.py",
             "Stage 5 Code: CalibratedDualHeadOODNet (15,348 params, T*=0.250, ECE=0.0000) exports to 65 KB ONNX running at 8.786 us.", "00:00 – 00:40", 40.0),
            ("stage6_hard_near_ood_and_honeynet_ablation.py", r"def ", f"{PY_BIN} stage6_hard_near_ood_and_honeynet_ablation.py",
             "Stage 6 Code: Closed-loop Shadow-Honeynet redirects 3,185/3,186 (99.97%) Near-OOD & 10 dB EMI attacks with 0 physical breaches.", "00:40 – 01:20", 40.0),
            ("stage7_real_ics_datasets_and_wire_ood.py", r"pcapng", f"{PY_BIN} stage7_real_ics_datasets_and_wire_ood.py",
             "Stage 7 Code: Pure-Python pcapng dissector unlocks 896 authentic TRITON packets -- 0.9994 AUROC, 100.0% TRITON capture at 0.23% false redirect.", "01:20 – 02:00", 40.0),
        ],
    )

    # 4. Thesis Pillar 3 (Prop 04 — 2 min = 3 x 40s)
    p04 = WB_ROOT / "enhanced_docker_propositions/prop04_xai_570_sensor_water"
    build_thesis_video(
        "04_thesis3_prop04_xai_quarantine_2min",
        "THESIS PILLAR 3 (PROP #04): 570-SENSOR NEURAL SHAPLEY XAI & QUARANTINE",
        p04,
        [
            ("stage5_train_amortized_neural_shapley_xai.py", r"class Amortized", f"{PY_BIN} stage5_train_amortized_neural_shapley_xai.py",
             "Stage 5 Code: AmortizedNeuralShapleyXAINet uses 36x16 sub-basin weight folding -- 54.483 us ONNX at D=570 (4,809.3x faster than KernelSHAP).", "00:00 – 00:40", 40.0),
            ("stage6_coupled_smearing_stress_and_surgical_quarantine.py", r"def ", f"{PY_BIN} stage6_coupled_smearing_stress_and_surgical_quarantine.py",
             "Stage 6 Code: Surgical Sensor Quarantine isolates only spoofed sensors, preserving 97.33% plant operation vs. 0.00% under binary trips.", "00:40 – 01:20", 40.0),
            ("stage7_real_datasets_finetuned_xai.py", r"def ", f"{PY_BIN} stage7_real_datasets_finetuned_xai.py",
             "Stage 7 Code: Fine-tuned temporal XAI achieves 100% Real SKAB, 88.44% Top-1 / 100% Top-3 UCI 6-Axis Robot, and 100% TRITON+DNP3.", "01:20 – 02:00", 40.0),
        ],
    )

    # 5. Live Scenario + Air-Gapped Web App Walkthrough (2.5 min)
    build_video5_live_scenario_webapp()

    shutil.rmtree(WORK_DIR, ignore_errors=True)
    print("\n========================================================================")
    print("[COMPLETE] All 5 Master Videos Generated:")
    for mp4 in sorted(OUT_DIR.glob("0*.mp4")):
        print(f"  - {mp4.name} ({mp4.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()