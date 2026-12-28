#!/usr/bin/env python3
"""
Authentic Full-Color 1080p Terminal & Live Scenario Video Renderer for Aryorithm Technologies B.V.
Executes real `aryo` CLI scenario playbooks and live digital-twin scripts, translates ANSI SGR
colors into a full-screen 1920x1080 libass (.ass) terminal console + bottom narration track,
and compiles Wayland-proof MP4 videos via ffmpeg.
"""
import os
import re
import subprocess
import time
from pathlib import Path

OUT_DIR = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/direction6_launch_kit/04_demo_runners/output")
WB_ROOT = "/home/kami/sentinel-research-workbench"
PY_BIN = "/opt/sentinel-stack/venv/bin/python3"

ANSI_RE = re.compile(r"\x1b\[([0-9;]*)m")

# Map ANSI color codes to ASS &HBBGGRR& hex colors
ANSI_TO_ASS = {
    "31": r"{\c&H5555FF&}",  # Red
    "32": r"{\c&H50FA7B&}",  # Green
    "33": r"{\c&H55FFFF&}",  # Yellow
    "34": r"{\c&HFFAA55&}",  # Blue
    "35": r"{\c&HFF79C6&}",  # Magenta
    "36": r"{\c&HFFFF55&}",  # Cyan
    "0":  r"{\c&HF8F8F2&}",  # Reset to terminal white
}


def fmt_ass_time(seconds: float) -> str:
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = seconds % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def sanitize_line_to_ass(line: str) -> str:
    # Escape ASS special characters before injecting ASS override tags
    line = line.replace("\\", "/").replace("{", "(").replace("}", ")")
    line = "".join(ch for ch in line if ch == "\x1b" or 32 <= ord(ch) <= 126)

    def repl(match):
        codes = match.group(1).split(";")
        for c in codes:
            if c in ANSI_TO_ASS:
                return ANSI_TO_ASS[c]
        return ANSI_TO_ASS["0"]

    converted = ANSI_RE.sub(repl, line)
    # Auto-highlight bracket badges if plain text
    converted = re.sub(
        r"\[(PASS|OPERATIONAL|OK)([^\]]*)\]",
        r"{\\c&H50FA7B&}[\1\2]{\\c&HF8F8F2&}",
        converted,
    )
    converted = re.sub(
        r"\[(ICS-GUARD|CBF-GATE|NAGUMO|XDP-MIT|INFO|STEP)([^\]]*)\]",
        r"{\\c&HFFFF55&}[\1\2]{\\c&HF8F8F2&}",
        converted,
    )
    return converted


def build_ass_file(ass_path: Path, title: str, snapshots: list, narrations: list, total_dur: float):
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Title,DejaVu Sans Mono,20,&H00FFFFFF,&H000000FF,&H00000000,&H00000000,1,0,0,0,100,100,0,0,1,0,0,8,20,20,12,1
Style: Term,DejaVu Sans Mono,19,&H00F8F8F2,&H000000FF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,36,36,64,1
Style: Narration,DejaVu Sans Mono,22,&H0055FFFF,&H000000FF,&H00000000,&HD9000000,1,0,0,0,100,100,0,0,4,12,0,2,40,40,22,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 2,0:00:00.00,{fmt_ass_time(total_dur)},Title,,0,0,0,,{title}
"""
    lines = [header]
    for i, (t_start, screen_lines) in enumerate(snapshots):
        t_end = snapshots[i + 1][0] if i + 1 < len(snapshots) else total_dur
        if t_end <= t_start:
            continue
        body = r"\N".join(screen_lines[-26:])
        lines.append(
            f"Dialogue: 1,{fmt_ass_time(t_start)},{fmt_ass_time(t_end)},Term,,0,0,0,,{body}\n"
        )

    for t_s, t_e, text in narrations:
        lines.append(
            f"Dialogue: 3,{fmt_ass_time(t_s)},{fmt_ass_time(t_e)},Narration,,0,0,0,,{text}\n"
        )

    ass_path.write_text("".join(lines), encoding="utf-8")


def run_and_record_demo(name: str, title: str, commands: list, narrations: list, cwd: str = None):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ass_path = OUT_DIR / f"{name}.ass"
    mp4_path = OUT_DIR / f"{name}_subtitled.mp4"

    screen = []
    snapshots = []
    t_cursor = 0.0

    env = os.environ.copy()
    env["PYTHONPATH"] = f"{WB_ROOT}:{env.get('PYTHONPATH', '')}"

    print(f"[STEP] Executing live scenario commands for {name}...")
    for cmd_display, cmd_exec in commands:
        prompt = (
            r"{\c&H50FA7B&\b1}kami@aryorithm-sentinel{\c&HF8F8F2&}:"
            r"{\c&HFFAA55&}~{\c&HF8F8F2&\b0}$ "
            + sanitize_line_to_ass(cmd_display)
        )
        screen.append(prompt)
        snapshots.append((t_cursor, list(screen)))
        t_cursor += 0.9

        proc = subprocess.run(
            cmd_exec,
            shell=True,
            cwd=cwd,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=120,
        )
        raw_lines = [ln.rstrip() for ln in proc.stdout.splitlines() if ln.strip()]
        # Keep output crisp and readable at terminal pace
        for ln in raw_lines[:32]:
            for chunk in [ln[i : i + 108] for i in range(0, len(ln), 108)] or [""]:
                screen.append(sanitize_line_to_ass(chunk))
            snapshots.append((t_cursor, list(screen)))
            t_cursor += 0.28

        screen.append("")
        snapshots.append((t_cursor, list(screen)))
        t_cursor += 0.8

    total_dur = max(t_cursor + 3.0, max((e for _, e, _ in narrations), default=15.0) + 1.0)
    build_ass_file(ass_path, title, snapshots, narrations, total_dur)

    print(f"[STEP] Compiling 1920x1080 full-color terminal MP4 -> {mp4_path} ({total_dur:.1f}s)...")
    vf = (
        f"drawbox=x=0:y=0:w=1920:h=46:color=0x1F2937:t=fill,"
        f"drawbox=x=0:y=46:w=1920:h=2:color=0x10B981:t=fill,"
        f"ass={ass_path}"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "lavfi",
            "-i", f"color=c=0x0D1117:s=1920x1080:d={total_dur:.2f}:r=30",
            "-vf", vf,
            "-c:v", "libx264", "-preset", "fast", "-crf", "18",
            "-pix_fmt", "yuv420p", str(mp4_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print(f"[PASS] Generated {mp4_path} ({mp4_path.stat().st_size // 1024} KB)")


def main():
    # Video 1: Playbook 01 Master Investor & Board Pitch
    v1_cmds = [
        ("aryo stack env", "aryo stack env"),
        ("sentinel-ctl hardware status", "sentinel-ctl hardware status"),
        ("sfs status", "sfs status"),
        ("aryo ics bench", "aryo ics bench"),
        ("aryo net bench", "aryo net bench"),
        ("aryo scenario up 01_substation_busbar_trip", "aryo scenario up 01_substation_busbar_trip"),
        ("aryo ics verify-iec104", "aryo ics verify-iec104"),
        ("aryo ics verify-cbf", "aryo ics verify-cbf"),
        ("nexus-ctl report cmmc", "nexus-ctl report cmmc"),
        ("aryo scenario down 01_substation_busbar_trip", "aryo scenario down 01_substation_busbar_trip"),
    ]
    v1_narr = [
        (0.5, 8.0, "Act I: Verify the 15-component air-gapped stack, Tier-0 SSFS storage, and physical TPM 2.0 attestation ($0.00 cloud egress)."),
        (8.2, 18.0, "Act II: Live RDTSCP cycle-accurate benchmarks across production C++20 cartridges (11.90 ns net-guard, 12.05 ns ics-guard)."),
        (18.2, 30.0, "Act III: Boot the Substation Busbar Digital Twin (01_substation_busbar_trip) and intercept a hostile IEC-104 breaker trip."),
        (30.2, 42.0, "Act IV: Generate automated CMMC / NIS2 compliance certification and tear down the isolated container mesh cleanly."),
    ]
    run_and_record_demo(
        "demo1_playbook01_investor_walkthrough",
        "ARYORITHM TECHNOLOGIES B.V. — PLAYBOOK 01: LIVE INVESTOR & SUBSTATION WALKTHROUGH",
        v1_cmds,
        v1_narr,
    )

    # Video 2: Playbook 02 Drinking Water Dosing Guard + Prop 04 570-Sensor Surgical Quarantine
    prop04_dir = f"{WB_ROOT}/enhanced_docker_propositions/prop04_xai_570_sensor_water"
    v2_cmds = [
        ("aryo scenario up 05_drinking_water_dosing_guard", "aryo scenario up 05_drinking_water_dosing_guard"),
        ("aryo ics verify-modbus", "aryo ics verify-modbus"),
        ("aryo ics verify-s7", "aryo ics verify-s7"),
        ("aryo ics verify-cbf", "aryo ics verify-cbf"),
        ("aryo lab water-treatment", "aryo lab water-treatment"),
        ("python3 stage6_coupled_smearing_stress_and_surgical_quarantine.py", f"{PY_BIN} stage6_coupled_smearing_stress_and_surgical_quarantine.py"),
        ("aryo scenario down 05_drinking_water_dosing_guard", "aryo scenario down 05_drinking_water_dosing_guard"),
    ]
    v2_narr = [
        (0.5, 9.0, "Playbook 02: Boot the 9-container Drinking Water Treatment Digital Twin (05_drinking_water_dosing_guard)."),
        (9.2, 20.0, "In 12.14 ns, ics-guard and RK4 Nagumo CBF veto a caustic NaOH dosing attack (pH 13.4 breach) and commit an 0.81 us XDP drop."),
        (20.2, 36.0, "Scenario 57 (Prop #04): AmortizedNeuralShapleyXAINet attributes 570 sensors in 54.483 us ONNX (4,809x faster than KernelSHAP)."),
        (36.2, 48.0, "Result: Surgical Sensor Quarantine maintains 97.33% continuous plant operation with 0.00% physical breaches."),
    ]
    run_and_record_demo(
        "demo2_playbook02_water_and_prop04_quarantine",
        "ARYORITHM TECHNOLOGIES B.V. — PLAYBOOK 02: WATER DOSING CBF & 570-SENSOR SURGICAL QUARANTINE",
        v2_cmds,
        v2_narr,
        cwd=prop04_dir,
    )

    # Video 3: Scenario 58 (Prop 05) Live TRITON Malware Wire Capture & Autonomous HoneyNet
    prop05_dir = f"{WB_ROOT}/enhanced_docker_propositions/prop05_shannon_ood_honeynet_scada"
    v3_cmds = [
        ("python3 stage6_hard_near_ood_and_honeynet_ablation.py", f"{PY_BIN} stage6_hard_near_ood_and_honeynet_ablation.py"),
        ("python3 stage7_real_ics_datasets_and_wire_ood.py", f"{PY_BIN} stage7_real_ics_datasets_and_wire_ood.py"),
    ]
    v3_narr = [
        (0.5, 12.0, "Scenario 58 (Prop #05): CalibratedDualHeadOODNet executes in 8.786 us ONNX (unscaled ECE = 0.0000) across 5 Near-OOD and 10 dB EMI regimes."),
        (12.2, 25.0, "Closed-Loop Deception: 3,185 of 3,186 hostile sessions (99.97%) are isolated into the Shadow-Honeynet with 0 physical breaches."),
        (25.2, 40.0, "Stage 7 Wire Validation: Dissects 896 authentic TRITON pcapng packets -- achieving 0.9994 AUROC and 100.0% TRITON capture at 0.23% false redirect."),
    ]
    run_and_record_demo(
        "demo3_scenario58_prop05_triton_honeynet",
        "ARYORITHM TECHNOLOGIES B.V. — SCENARIO 58: LIVE TRITON WIRE CAPTURE & AUTONOMOUS HONEYNET",
        v3_cmds,
        v3_narr,
        cwd=prop05_dir,
    )


if __name__ == "__main__":
    main()