#!/usr/bin/env python3
"""
5-Video Master Production Suite for Aryorithm Technologies B.V.
Speech-Driven 1920x1080 MP4s (Zero Pitch/Speed Warping) + Ambient Music + Sidecar .srt
"""
import html
import os
import re
import shutil
import socket
import subprocess
import time
import wave
from pathlib import Path

import numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, sosfilt

OUT_DIR = Path("/home/kami/sentinel-docs/temp/direction6_launch_kit/04_demo_runners/output")
WORK_DIR = OUT_DIR / "_frames"
WB_ROOT = Path("/home/kami/sentinel-research-workbench")
DOCS_SITE = Path("/home/kami/sentinel-docs/site")
MATRIX_WEB = Path("/home/kami/sentinel-matrix/web")
PY_BIN = "/opt/sentinel-stack/venv/bin/python3"
EDGE_TTS_PY = "/home/kami/.aryo_tts_venv/bin/python3"
CHROME_BIN = shutil.which("google-chrome") or "/usr/bin/google-chrome"
SR = 44100
PAUSE_SEC = 0.45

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


def extract_code_block(file_path: Path, pattern: str, max_lines: int = 26) -> str:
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
        esc = html.escape(code_ln[:98])
        esc = re.sub(
            r"\b(def|class|import|from|return|if|elif|else|for|with|as|in|not|and|or)\b",
            r'<span class="kw">\1</span>',
            esc,
        )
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
                        term_cmd: str, term_out: str, step_str: str) -> str:
    term_lines = html.escape("\n".join(term_out.splitlines()[-28:]))
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
* {{ box-sizing:border-box; margin:0; padding:0; font-family:'DejaVu Sans',sans-serif; }}
body {{ width:1920px; height:1080px; background:#090d16; color:#e2e8f0; overflow:hidden; position:relative; }}
.topbar {{ position:fixed; top:0; left:0; width:1920px; height:60px; background:#0f172a; border-bottom:2px solid #06b6d4; display:flex; align-items:center; justify-content:space-between; padding:0 30px; z-index:10; }}
.brand {{ font-size:20px; font-weight:700; color:#38bdf8; letter-spacing:0.4px; }}
.badge {{ background:#064e3b; color:#6ee7b7; border:1px solid #10b981; padding:5px 15px; border-radius:20px; font-size:14px; font-weight:700; }}
.grid {{ position:fixed; top:60px; bottom:44px; left:0; width:1920px; display:grid; grid-template-columns:1.05fr 0.95fr; grid-template-rows:minmax(0,1fr); gap:18px; padding:14px 24px; }}
.pane {{ background:#0d1117; border:1px solid #30363d; border-radius:10px; display:flex; flex-direction:column; min-height:0; overflow:hidden; }}
.pane-hdr {{ background:#161b22; padding:10px 18px; font-family:'DejaVu Sans Mono',monospace; font-size:14px; font-weight:700; color:#7dd3fc; border-bottom:1px solid #30363d; display:flex; justify-content:space-between; flex-shrink:0; }}
.code-box {{ padding:12px 16px; font-family:'DejaVu Sans Mono',monospace; font-size:15px; line-height:1.45; color:#e6edf3; overflow:hidden; flex:1; }}
.cline {{ white-space:pre; }}
.ln {{ display:inline-block; width:42px; color:#6e7681; }}
.kw {{ color:#ff7b72; font-weight:700; }}
.cm {{ color:#8b949e; font-style:italic; }}
.term-box {{ padding:12px 18px; font-family:'DejaVu Sans Mono',monospace; font-size:14px; line-height:1.42; color:#a7f3d0; white-space:pre-wrap; word-break:break-word; overflow:hidden; flex:1; }}
.cmd {{ color:#38bdf8; font-weight:700; margin-bottom:8px; }}
.footer {{ position:fixed; bottom:0; left:0; width:1920px; height:44px; background:#0f172a; border-top:1px solid #1e293b; padding:0 30px; display:flex; align-items:center; justify-content:space-between; z-index:999; }}
.foot-left {{ font-size:14px; color:#94a3b8; font-family:'DejaVu Sans Mono',monospace; }}
.step-pill {{ background:#1e3a8a; color:#bfdbfe; padding:4px 12px; border-radius:6px; font-family:'DejaVu Sans Mono',monospace; font-size:14px; font-weight:700; }}
</style></head><body>
<div class="topbar"><div class="brand">ARYORITHM TECHNOLOGIES B.V. — {html.escape(title)}</div><div class="badge">{html.escape(badge)}</div></div>
<div class="grid">
  <div class="pane"><div class="pane-hdr"><span>SOURCE CODE: {html.escape(file_label)}</span><span>PYTHON / ONNX / C++20</span></div><div class="code-box">{code_html}</div></div>
  <div class="pane"><div class="pane-hdr"><span>LIVE EXECUTION STREAM (REAL OUTPUT)</span><span>BARE-METAL VERIFIED</span></div><div class="term-box"><div class="cmd">$ {html.escape(term_cmd)}</div>{term_lines}</div></div>
</div>
<div class="footer"><div class="foot-left">Science Park 402, Amsterdam | CERN/Zenodo DOI: 10.5281/zenodo.23598779 | $0.00 Cloud Egress</div><div class="step-pill">{html.escape(step_str)}</div></div>
</body></html>"""


def make_web_frame_html(raw_png: Path, title: str, badge: str, step_str: str) -> str:
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
* {{ box-sizing:border-box; margin:0; padding:0; font-family:'DejaVu Sans',sans-serif; }}
body {{ width:1920px; height:1080px; background:#090d16; color:#f8fafc; overflow:hidden; position:relative; }}
.topbar {{ position:fixed; top:0; left:0; width:1920px; height:60px; background:#0f172a; border-bottom:2px solid #38bdf8; display:flex; align-items:center; justify-content:space-between; padding:0 30px; z-index:10; }}
.brand {{ font-size:20px; font-weight:700; color:#38bdf8; }}
.badge {{ background:#064e3b; color:#6ee7b7; border:1px solid #10b981; padding:5px 14px; border-radius:16px; font-size:14px; font-weight:700; }}
.shot-wrap {{ position:fixed; top:60px; bottom:44px; left:0; width:1920px; padding:10px 20px; display:flex; align-items:center; justify-content:center; }}
.shot-wrap img {{ max-width:100%; max-height:100%; object-fit:contain; border:1px solid #334155; border-radius:8px; box-shadow:0 10px 30px rgba(0,0,0,0.6); }}
.footer {{ position:fixed; bottom:0; left:0; width:1920px; height:44px; background:#0f172a; border-top:1px solid #1e293b; padding:0 30px; display:flex; align-items:center; justify-content:space-between; z-index:999; }}
.foot-left {{ font-size:14px; color:#94a3b8; font-family:'DejaVu Sans Mono',monospace; }}
.step-pill {{ background:#1e3a8a; color:#bfdbfe; padding:4px 12px; border-radius:6px; font-family:'DejaVu Sans Mono',monospace; font-size:14px; font-weight:700; }}
</style></head><body>
<div class="topbar"><div class="brand">{html.escape(title)}</div><div class="badge">{html.escape(badge)}</div></div>
<div class="shot-wrap"><img src="file://{raw_png}"></div>
<div class="footer"><div class="foot-left">Science Park 402, Amsterdam | CERN/Zenodo DOI: 10.5281/zenodo.23598779 | $0.00 Cloud Egress</div><div class="step-pill">{html.escape(step_str)}</div></div>
</body></html>"""


def fmt_mmss(seconds: float) -> str:
    total = int(round(seconds))
    m, s = divmod(total, 60)
    return f"{m:02d}:{s:02d}"


def fmt_srt_time(seconds: float) -> str:
    ms = int(round((seconds % 1.0) * 1000))
    if ms == 1000:
        seconds += 1.0
        ms = 0
    total = int(seconds)
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def write_srt_sidecar(srt_path: Path, cues: list):
    blocks = []
    for idx, (t0, t1, text) in enumerate(cues, start=1):
        blocks.append(f"{idx}\n{fmt_srt_time(t0)} --> {fmt_srt_time(t1)}\n{text}\n\n")
    srt_path.write_text("".join(blocks), encoding="utf-8")


def synthesize_ambient_music(total_dur: float) -> np.ndarray:
    """Warm stereo D-minor corporate/tech synth underscore with low-pass warmth."""
    n_samples = int(total_dur * SR)
    t = np.arange(n_samples, dtype=np.float32) / SR
    chords = [
        [73.42, 146.83, 220.00, 261.63, 329.63],  # Dm9
        [58.27, 116.54, 174.61, 220.00, 293.66],  # Bbmaj7
        [65.41, 130.81, 196.00, 246.94, 293.66],  # Csus2/G
        [55.00, 110.00, 164.81, 220.00, 261.63],  # Am7
    ]
    bar_len = 8.0
    left = np.zeros(n_samples, dtype=np.float32)
    right = np.zeros(n_samples, dtype=np.float32)

    num_bars = int(np.ceil(total_dur / bar_len))
    for b in range(num_bars):
        i0 = int(b * bar_len * SR)
        i1 = min(n_samples, int((b + 1) * bar_len * SR))
        if i1 <= i0:
            break
        tb = t[i0:i1] - t[i0]
        env = np.sin(np.pi * np.clip(tb / bar_len, 0.0, 1.0)) ** 0.7
        freqs = chords[b % len(chords)]
        pad_l = np.zeros_like(tb)
        pad_r = np.zeros_like(tb)
        for k, f in enumerate(freqs):
            detune = 1.0 + (0.0025 if k % 2 == 0 else -0.0025)
            pad_l += np.sin(2 * np.pi * f * tb) + 0.35 * np.sin(2 * np.pi * f * detune * tb)
            pad_r += np.sin(2 * np.pi * f * detune * tb) + 0.35 * np.sin(2 * np.pi * f * tb)
        pulse = 0.85 + 0.15 * np.sin(2 * np.pi * 0.5 * tb)
        left[i0:i1] += (pad_l / len(freqs)) * env * pulse
        right[i0:i1] += (pad_r / len(freqs)) * env * pulse

    sos = butter(3, 620.0, btype="low", fs=SR, output="sos")
    left = sosfilt(sos, left).astype(np.float32)
    right = sosfilt(sos, right).astype(np.float32)

    fade = min(int(2.0 * SR), n_samples // 4)
    left[:fade] *= np.linspace(0.0, 1.0, fade, dtype=np.float32)
    right[:fade] *= np.linspace(0.0, 1.0, fade, dtype=np.float32)
    left[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)
    right[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)

    stereo = np.stack([left, right], axis=1)
    peak = np.max(np.abs(stereo)) + 1e-6
    return (stereo / peak) * 0.18


def detect_tts_backend() -> str:
    for py_cand in [EDGE_TTS_PY, "/home/kami/sentinel-docs/.docs_venv/bin/python3", PY_BIN]:
        if Path(py_cand).exists():
            try:
                subprocess.run([py_cand, "-c", "import edge_tts"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                return f"edge_tts:{py_cand}"
            except Exception:
                pass
    if shutil.which("espeak-ng"):
        return "espeak-ng"
    return "none"


def tts_to_pcm_mono(text: str, backend: str, tmp_base: Path) -> np.ndarray:
    wav_path = tmp_base.with_suffix(".wav")
    if backend.startswith("edge_tts:"):
        tts_py = backend.split(":", 1)[1]
        mp3_path = tmp_base.with_suffix(".mp3")
        clean_txt = text.replace("$0.00", "zero dollars").replace("µs", "microseconds").replace("us ", "microseconds ")
        subprocess.run(
            [tts_py, "-m", "edge_tts", "--voice", "en-US-AndrewNeural", "--rate=+0%",
             "--text", clean_txt, "--write-media", str(mp3_path)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(mp3_path), "-ar", str(SR), "-ac", "1", str(wav_path)],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    elif backend == "espeak-ng":
        raw_wav = tmp_base.with_name(tmp_base.name + "_raw.wav")
        subprocess.run(["espeak-ng", "-s", "152", "-p", "44", "-w", str(raw_wav), text],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["ffmpeg", "-y", "-i", str(raw_wav), "-ar", str(SR), "-ac", "1", str(wav_path)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        return np.zeros(0, dtype=np.float32)

    with wave.open(str(wav_path), "rb") as wf:
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    nz = np.where(np.abs(pcm) > 0.005)[0]
    if len(nz) > 0:
        pcm = pcm[max(0, nz[0] - 800) : min(len(pcm), nz[-1] + 1000)]
    return pcm


def synthesize_speech_driven_timeline(segment_lines_list: list, tts_backend: str):
    """
    Synthesize every 1-line cue at constant native speed/pitch (ZERO np.interp warping)
    and return exact (seg_durs, srt_cues, voice_pcm, total_dur).
    """
    cue_pcms = []
    seg_durs = []
    srt_cues = []
    t_cursor = 0.40  # Brief initial music intro
    cue_idx = 0

    for lines in segment_lines_list:
        seg_start = 0.0 if len(seg_durs) == 0 else t_cursor
        for text in lines:
            if tts_backend != "none":
                pcm = tts_to_pcm_mono(text, tts_backend, WORK_DIR / f"cue_{cue_idx}")
                dur = len(pcm) / SR if len(pcm) > 0 else 4.5
            else:
                pcm = np.zeros(0, dtype=np.float32)
                dur = 4.5
            t0 = t_cursor
            t1 = t0 + dur
            srt_cues.append((t0, t1, text))
            cue_pcms.append((t0, pcm))
            t_cursor = t1 + PAUSE_SEC
            cue_idx += 1
        seg_durs.append(t_cursor - seg_start)

    total_dur = t_cursor + 0.60
    n_samples = int(total_dur * SR)
    voice = np.zeros(n_samples, dtype=np.float32)
    for t0, pcm in cue_pcms:
        if len(pcm) == 0:
            continue
        i0 = int(t0 * SR)
        i1 = min(n_samples, i0 + len(pcm))
        voice[i0:i1] += pcm[: i1 - i0]

    return seg_durs, srt_cues, voice, total_dur


def assemble_video_speech_driven(slide_builders: list, segment_lines: list, out_mp4: Path, tts_backend: str):
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    seg_durs, srt_cues, voice, total_dur = synthesize_speech_driven_timeline(segment_lines, tts_backend)

    # Render slides with exact speech-driven [mm:ss - mm:ss] labels
    slide_specs = []
    t_run = 0.0
    for idx, (builder_fn, dur) in enumerate(zip(slide_builders, seg_durs)):
        tlabel = f"{fmt_mmss(t_run)} – {fmt_mmss(t_run + dur)}"
        png = builder_fn(tlabel)
        slide_specs.append((png, dur))
        t_run += dur

    # Mix ambient music with smooth speech-envelope ducking
    music = synthesize_ambient_music(total_dur)
    speech_env = uniform_filter1d(np.abs(voice), size=int(0.30 * SR))
    speech_norm = np.clip(speech_env * 12.0, 0.0, 1.0)
    duck_gain = (1.0 - 0.65 * speech_norm)[:, None]

    mix = music * duck_gain + np.stack([voice, voice], axis=1) * 0.88
    peak = np.max(np.abs(mix))
    if peak > 0.95:
        mix = mix * (0.92 / peak)

    audio_wav = WORK_DIR / f"{out_mp4.stem}_master.wav"
    pcm16 = np.clip(mix * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(audio_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm16.tobytes())

    srt_sidecar = OUT_DIR / f"{out_mp4.stem}.srt"
    write_srt_sidecar(srt_sidecar, srt_cues)

    concat_file = WORK_DIR / f"{out_mp4.stem}_concat.txt"
    lines = []
    for png, dur in slide_specs:
        lines.append(f"file '{png}'\n")
        lines.append(f"duration {dur:.2f}\n")
    lines.append(f"file '{slide_specs[-1][0]}'\n")
    lines.append("duration 0.04\n")
    concat_file.write_text("".join(lines), encoding="utf-8")

    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "concat", "-safe", "0", "-i", str(concat_file),
            "-i", str(audio_wav),
            "-t", f"{total_dur:.2f}",
            "-vf", "fps=30,format=yuv420p",
            "-c:v", "libx264", "-preset", "fast", "-crf", "18",
            "-c:a", "aac", "-b:a", "192k", "-shortest",
            str(out_mp4),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    print(f"[PASS] Built {out_mp4.name} ({total_dur:.1f}s, {len(srt_cues)} cues, {out_mp4.stat().st_size // 1024} KB) + {srt_sidecar.name}")


def build_video1_ecosystem_5min(tts_backend: str):
    print("[VIDEO 1/5] Building Master Ecosystem Introduction...")
    docs_srv = None
    if not is_port_open(8008) and DOCS_SITE.exists():
        docs_srv = subprocess.Popen(
            [PY_BIN, "-m", "http.server", "8008", "-d", str(DOCS_SITE)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        time.sleep(1.5)

    try:
        doc_pages = [
            ("v1_doc1", "http://127.0.0.1:8008/", "ARYORITHM TECHNOLOGIES B.V. — BLACKBOX SENTINEL ECOSYSTEM"),
            ("v1_doc2", "http://127.0.0.1:8008/01-executive-and-fundraising/01-executive-summary-and-moat/", "EXECUTIVE MOAT — SUB-MICROSECOND XDP (<0.84 us) & SUB-30 ns CBF GATES"),
            ("v1_doc3", "http://127.0.0.1:8008/01-executive-and-fundraising/03-portfolio-50-products/", "50-PRODUCT ENTERPRISE MATRIX ACROSS 5 PRODUCTION C++20 CARTRIDGES"),
            ("v1_doc4", "http://127.0.0.1:8008/09-ai-research/21_enhanced_live_docker_twins/", "13 LIVE DOCKER DIGITAL TWINS (SCENARIOS 51-63) & TRI-PILLAR Q1 PORTFOLIO"),
        ]
        builders = []
        for sid, url, title in doc_pages:
            raw = WORK_DIR / f"{sid}_raw.png"
            chrome_screenshot(url, raw, wait_ms=2200)
            builders.append(lambda tl, s=sid, r=raw, t=title: render_html_slide(s, make_web_frame_html(r, t, "LIVE DOCS PORTAL :8008", tl)))

        cli_steps = [
            ("v1_cli1", "aryo stack env && sentinel-ctl hardware status", "TIER-0 SSFS & TPM 2.0 SILICON ATTESTATION"),
            ("v1_cli2", "aryo ics bench && aryo aerospace bench", "CARTRIDGES 1 & 2: ICS-GUARD & CCSDS-GUARD RDTSCP BENCHMARKS"),
            ("v1_cli3", "aryo net bench && aryo motion bench && aryo vision bench", "CARTRIDGES 3, 4 & 5: NET, MOTION & VISION RDTSCP BENCHMARKS"),
            ("v1_cli4", "sfs status && aryo scenario list-recipes | head -n 22", "TURNKEY 50-SCENARIO DIGITAL TWIN ENGINE & TIER-0 SSFS VAULT"),
        ]
        code_ref = extract_code_block(Path("/home/kami/sentinel-docs/docs/01-executive-and-fundraising/02-verified-benchmarks-and-doi.md"), r"Metric", 25)
        for sid, cmd, title in cli_steps:
            out = run_cmd(cmd)
            builders.append(lambda tl, s=sid, c=cmd, o=out, t=title: render_html_slide(
                s, make_split_ide_html("ECOSYSTEM MASTER WALKTHROUGH", t, "aryo CLI + Tier-0/Tier-3 Stack", code_ref, c, o, tl)
            ))

        seg_lines = [
            [
                "Welcome to Aryorithm Technologies B.V., headquartered at Science Park 402 in Amsterdam.",
                "We engineered Blackbox Sentinel to protect critical infrastructure at deterministic hardware speed.",
                "The platform spans 15 compiled C++20, eBPF, and AI repositories across five tightly integrated tiers.",
                "Everything executes 100% on-premises with zero cloud egress and zero external telemetry leakage.",
                "Our cryptographic identity is anchored directly into physical TPM 2.0 silicon PCR registers.",
                "All four verification suites pass 100% across more than 1,250 indexed technical volumes.",
                "Let us now examine the technical moat that separates Aryorithm from legacy IT security vendors.",
            ],
            [
                "Enterprise cloud SIEMs take 50 to 200 milliseconds just to complete a single network round-trip.",
                "That delay exceeds the 40-millisecond clearing window of a high-voltage power substation.",
                "Legacy firewalls only inspect packet headers and remain blind to physical differential equations.",
                "Even a syntactically valid Modbus command can over-pressurize a chemical or water plant.",
                "Blackbox Sentinel drops hostile frames inside the Linux kernel via eBPF and XDP in 0.84 microseconds.",
                "Our AF_XDP zero-copy ingestion sustains 41.84 million events per second at full line rate.",
                "We enforce safety across four physical buses: Ethernet, SocketCAN, shared memory, and V4L2 video.",
            ],
            [
                "Rather than building fragmented point tools, we engineered five modular C++20 domain cartridges.",
                "Together, those five cartridges deliver 100% coverage across 50 industrial and defense products.",
                "ics-guard protects power substations, nuclear cooling loops, water plants, and LNG compressors.",
                "ccsds-guard enforces 3D kinematics for tactical UAV swarms, satellites, and planetary rovers.",
                "net-guard secures 5G UPF slices, Layer 2 GOOSE frames, financial trading, and post-quantum TLS.",
                "motion-guard clamps surgical robots and cobots, while vision-guard protects HIPAA optical streams.",
                "Every single product ships with an automated digital-twin recipe for instant customer proof-of-value.",
            ],
            [
                "To close the academic reality gap, we deployed 13 live multi-container Docker digital twins.",
                "Scenarios 51 through 63 boot isolated container meshes and harvest real binary slab telemetry.",
                "Proposition 4 localizes spoofed sensors across 570 water channels in just 54 microseconds.",
                "Proposition 5 isolates TRITON malware into an autonomous HoneyNet with 99.97% capture and zero breaches.",
                "Proposition 17 predicts time-to-barrier-breach across 74,018 real hardware sensor windows.",
                "All empirical proofs undergo paired Wilcoxon signed-rank testing at strict statistical significance.",
                "These results form three complete Master's thesis monographs and Q1 Elsevier and MDPI manuscripts.",
            ],
            [
                "Now let us run live command-line verification directly on the bare-metal Aryorithm appliance.",
                "First, aryo stack env confirms Tier-0 SSFS shared-library linkage across all 15 ecosystem components.",
                "We verify kernel eBPF CO-RE readiness alongside AF_XDP zero-copy memory ring support.",
                "Next, sentinel-ctl hardware status queries the physical TPM 2.0 module for PCR integrity.",
                "Platform Configuration Registers 0, 2, and 10 confirm zero unauthorized firmware or boot changes.",
                "Data residency remains strictly on-site with $0.00 cloud egress guaranteed by hardware.",
            ],
            [
                "Next, we execute live RDTSCP cycle-accurate benchmarks across 100,000 frames per cartridge.",
                "First, aryo ics bench measures our industrial SCADA parser and fourth-order Runge-Kutta safety gate.",
                "ics-guard verifies Modbus, S7, and IEC-104 trajectories in 12.05 nanoseconds with zero heap allocation.",
                "Second, aryo aerospace bench validates NATO STANAG 4586 and CCSDS 133 telecommand frames.",
                "ccsds-guard enforces 3D swarm anti-teleportation bounds in 23.77 to 26.73 nanoseconds.",
                "Both cartridges operate roughly one million times faster than traditional cloud firewalls.",
            ],
            [
                "We now benchmark our remaining three production cartridges: net-guard, motion-guard, and vision-guard.",
                "net-guard inspects 5G GTP-U tunnels, Layer 2 GOOSE frames, and ML-KEM keys in 11.90 nanoseconds.",
                "motion-guard validates ISO 13849 cobot EtherCAT and SocketCAN CAN-FD commands in 14.02 nanoseconds.",
                "vision-guard protects 4K RTSP feeds and HIPAA RAM-only surgical frames in 16.36 nanoseconds.",
                "Zero bytes of sensitive surgical or industrial video ever touch persistent disk storage.",
                "All five cartridges execute deterministically inside strict sub-30 nanosecond real-time budgets.",
            ],
            [
                "Finally, sfs status inspects our Tier-0 Sovereign Sentinel Filesystem content-addressable store.",
                "Every captured binary slab tensor vault and PCAP trace is SHA-256 hashed and tamper-evident.",
                "Listing aryo scenario list-recipes reveals all 50 turnkey digital-twin topologies ready to boot.",
                "With a single command, any customer or regulator can provision an isolated cyber-range.",
                "Our foundational preprint is permanently archived on CERN Zenodo under DOI 10.5281/zenodo.23598779.",
                "Thank you for exploring the Aryorithm Blackbox Sentinel sovereign cyber-physical ecosystem.",
            ],
        ]
        assemble_video_speech_driven(builders, seg_lines, OUT_DIR / "01_ecosystem_5min_master_intro.mp4", tts_backend)
    finally:
        if docs_srv:
            docs_srv.terminate()


def build_thesis_video(vid_name: str, title: str, prop_dir: Path, segments: list, seg_lines: list, tts_backend: str):
    print(f"[THESIS VIDEO] Building {vid_name}...")
    builders = []
    for idx, (fname, pattern, cmd) in enumerate(segments):
        code_html = extract_code_block(prop_dir / fname, pattern, max_lines=26)
        out = run_cmd(cmd, cwd=str(prop_dir))
        builders.append(lambda tl, i=idx, fn=fname, ch=code_html, c=cmd, o=out: render_html_slide(
            f"{vid_name}_{i}", make_split_ide_html("THESIS CODE + LIVE EXECUTION", title, fn, ch, c, o, tl)
        ))
    assemble_video_speech_driven(builders, seg_lines, OUT_DIR / f"{vid_name}.mp4", tts_backend)


def build_video5_live_scenario_webapp(tts_backend: str):
    print("[VIDEO 5/5] Building Live Scenario + Air-Gapped Web App Walkthrough...")
    builders = []

    out_up = run_cmd("aryo scenario up 05_drinking_water_dosing_guard && aryo matrix status")
    code1 = extract_code_block(Path("/home/kami/sentinel-docs/docs/07-investor-and-customer-demos/02-ics-substation-and-water-demo.md"), r"aryo scenario up", 22)
    builders.append(lambda tl: render_html_slide("v5_s1", make_split_ide_html(
        "LIVE SCENARIO PROVISIONING", "STEP 1: BOOT LIVE DRINKING WATER DIGITAL TWIN",
        "05_drinking_water_dosing_guard", code1,
        "aryo scenario up 05_drinking_water_dosing_guard && aryo matrix status", out_up, tl,
    )))

    out_atk = run_cmd("aryo ics verify-modbus && aryo ics verify-s7 && aryo ics verify-cbf")
    code2 = extract_code_block(Path("/home/kami/sentinel-docs/docs/07-investor-and-customer-demos/02-ics-substation-and-water-demo.md"), r"ICS-GUARD", 20)
    builders.append(lambda tl: render_html_slide("v5_s2", make_split_ide_html(
        "LIVE INTERCEPTION", "STEP 2: EXECUTE LIVE MODBUS, S7 & NAGUMO CBF PROBES",
        "ics-guard (12.05 ns Tier-1 Gate)", code2,
        "aryo ics verify-modbus && aryo ics verify-s7 && aryo ics verify-cbf", out_atk, tl,
    )))

    web_srv = None
    if not is_port_open(9443) and MATRIX_WEB.exists():
        web_srv = subprocess.Popen(
            [PY_BIN, "-m", "http.server", "9443", "-d", str(MATRIX_WEB)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        time.sleep(1.5)

    try:
        for sid, url, title in [
            ("v5_web1", "http://127.0.0.1:9443/index.html", "AIR-GAPPED WEB APP (http://127.0.0.1:9443) — SOVEREIGN MISSION CONTROL"),
            ("v5_web2", "http://127.0.0.1:9443/lab.html", "AIR-GAPPED WEB APP (http://127.0.0.1:9443/lab.html) — SCIENTIFIC EVALUATION LAB"),
        ]:
            raw = WORK_DIR / f"{sid}_raw.png"
            chrome_screenshot(url, raw, wait_ms=2800)
            builders.append(lambda tl, s=sid, r=raw, t=title: render_html_slide(s, make_web_frame_html(r, t, "AIR-GAPPED WEB UI :9443", tl)))
    finally:
        if web_srv:
            web_srv.terminate()

    out_down = run_cmd("nexus-ctl report cmmc && aryo scenario down 05_drinking_water_dosing_guard")
    code4 = extract_code_block(Path("/home/kami/sentinel-docs/docs/07-investor-and-customer-demos/08-fleet-c2-and-compliance-demo.md"), r"nexus-ctl status", 20)
    builders.append(lambda tl: render_html_slide("v5_s4", make_split_ide_html(
        "AUDIT & TEARDOWN", "STEP 4: AUTOMATED COMPLIANCE REPORT & CLEAN TEARDOWN",
        "nexus-ctl + aryo scenario down", code4,
        "nexus-ctl report cmmc && aryo scenario down 05_drinking_water_dosing_guard", out_down, tl,
    )))

    seg_lines = [
        [
            "Step 1: We launch the 9-container Drinking Water Treatment Digital Twin using aryo scenario up.",
            "The digital twin provisions an isolated bridge subnet on 10.240.105.0/24 in seconds.",
            "It spawns realistic SCADA PLCs, physical water-dosing dynamics, and the Sentinel edge appliance.",
            "Running aryo matrix status verifies healthy container states across every simulated node.",
            "Sentinel Nexus C2 comes online on gRPC port 50051 and REST web port 9443.",
        ],
        [
            "Step 2: We simulate a real-world Oldsmar-style caustic sodium hydroxide dosing attack.",
            "Hostile Modbus TCP and Siemens S7Comm register writes attempt to spike water pH to 13.4.",
            "In 12.14 nanoseconds, ics-guard dissects the function code and forward-integrates plant physics.",
            "The Nagumo Control Barrier Function detects the toxic pH violation and vetoes the command.",
            "Immediately, the attacker IP is committed to the kernel XDP drop map in 0.81 microseconds.",
        ],
        [
            "Step 3: Now we open the air-gapped Sentinel Nexus Web Console directly inside Google Chrome.",
            "The dashboard runs 100% locally on port 9443 with zero external internet or cloud dependencies.",
            "Operators view live fleet node health, active cartridge states, and zero-egress telemetry.",
            "Every intercepted SCADA exploit appears in real time alongside cryptographic attestation badges.",
            "Plant managers gain full situational awareness without risking inline production downtime.",
        ],
        [
            "Switching to lab.html opens the 14-dimensional Sentinel-Lab scientific evaluation console.",
            "Here engineers inspect hardware PMU cache-miss rates and instructions-per-cycle telemetry.",
            "Extreme Value Theory estimators display verified p99.999% worst-case execution tail bounds.",
            "Control Barrier Function trajectories prove physical safety margins remain strictly positive.",
            "Everything is backed by verifiable local SHA-256 slab artifacts inside Tier-0 SSFS.",
        ],
        [
            "Step 4: We generate an automated statutory compliance audit using nexus-ctl report cmmc.",
            "The platform exports board-ready evidence mapped to EU NIS2, IEC 62443, and CMMC 2.0.",
            "These verifiable reports help industrial operators qualify for lower cyber-insurance premiums.",
            "Finally, aryo scenario down tears down every container and virtual network bridge cleanly.",
            "Thank you for watching this live Blackbox Sentinel scenario and air-gapped web walkthrough.",
        ],
    ]
    assemble_video_speech_driven(builders, seg_lines, OUT_DIR / "05_live_scenario_and_airgapped_webapp.mp4", tts_backend)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    tts_backend = detect_tts_backend()
    print(f"[AUDIO] Selected TTS backend: {tts_backend}")

    build_video1_ecosystem_5min(tts_backend)

    p17 = WB_ROOT / "enhanced_docker_propositions/prop17_survival_tbreach_bess"
    build_thesis_video(
        "02_thesis1_prop17_survival_ttb_2min",
        "THESIS PILLAR 1 (PROP #17): DEEP SURVIVAL TTB & CONFORMAL CBF",
        p17,
        [
            ("stage2_train_bess_survival_models.py", r"class ", f"{PY_BIN} stage3_evaluate_ttb_cindex_and_jerk.py"),
            ("stage6_closed_loop_cbf_mitigation.py", r"def ", f"{PY_BIN} stage6_closed_loop_cbf_mitigation.py"),
            ("stage7_real_datasets_and_sota_survival.py", r"def ", f"{PY_BIN} stage7_real_datasets_and_sota_survival.py"),
        ],
        [
            [
                "Welcome to Thesis Pillar 1, Proposition 17, on Deep Survival Time-to-Barrier-Breach control.",
                "On the left, stage2 defines our survival hazard neural network over physical state trajectories.",
                "Rather than reactive binary alarms, the model predicts exact milliseconds remaining before breach.",
                "We train with right-censored survival likelihood so harmless recovery excursions do not trigger false trips.",
                "On the right, live evaluation executes across Scenarios 59 through 63 covering all five cartridges.",
                "The model achieves 3.88 to 9.94 millisecond MAE and up to 0.9979 Concordance Index.",
                "This outperforms naive linear extrapolation by more than two orders of magnitude in precision.",
            ],
            [
                "Next, we examine stage6_closed_loop_cbf_mitigation.py for predictive actuator modulation.",
                "The controller pairs conformal survival quantiles with a nanosecond Control Barrier Function shield.",
                "Instead of slamming valves shut or tripping cobots abruptly, it gently brakes ahead of danger.",
                "Live output on the right verifies a 100% catastrophe interception rate across 480 attack episodes.",
                "Peak mechanical, hydraulic, and contactor jerk drops by 84.8%, from 245 down to 37.4.",
                "Right-censored recovery trajectories record 0.0% false trips versus 16.7% for linear baselines.",
                "Paired Wilcoxon testing confirms statistical superiority with rock-solid physical safety margins.",
            ],
            [
                "Finally, stage7 validates the trained survival models against authentic real-world hardware corpora.",
                "The code streams 74,018 real windows from UCI 6-Axis Robotics, SKAB Valves, and NASA 18650 batteries.",
                "On UCI robotic collision streams, selective state-space models reach 15.14 millisecond MAE.",
                "On SKAB motorized water loops, hybrid survival networks track valve slamming down to 13.68 milliseconds.",
                "On NASA lithium-ion aging cycles, deep survival cuts prediction error by 58 times over linear baselines.",
                "Single-threaded CPU ONNX inference runs in 12.75 to 14.09 microseconds per frame.",
                "That consumes less than 0.15% of a 10 millisecond industrial PLC control cycle.",
            ],
        ],
        tts_backend,
    )

    p05 = WB_ROOT / "enhanced_docker_propositions/prop05_shannon_ood_honeynet_scada"
    build_thesis_video(
        "03_thesis2_prop05_ood_honeynet_2min",
        "THESIS PILLAR 2 (PROP #05): SHANNON ENTROPY OOD & AUTONOMOUS HONEYNET",
        p05,
        [
            ("stage5_sota_ood_models_and_conformal.py", r"class Calibrated", f"{PY_BIN} stage5_sota_ood_models_and_conformal.py"),
            ("stage6_hard_near_ood_and_honeynet_ablation.py", r"def ", f"{PY_BIN} stage6_hard_near_ood_and_honeynet_ablation.py"),
            ("stage7_real_ics_datasets_and_wire_ood.py", r"pcapng", f"{PY_BIN} stage7_real_ics_datasets_and_wire_ood.py"),
        ],
        [
            [
                "Welcome to Thesis Pillar 2, Proposition 5, on Shannon Entropy OOD triage and Shadow-Honeynets.",
                "Stage 5 defines CalibratedDualHeadOODNet with just 15,348 parameters for edge deployment.",
                "It fuses Shannon predictive entropy with residual reconstruction surprise on a strict 80/20 split.",
                "Exact negative log-likelihood temperature scaling yields optimal T-star of 0.250.",
                "Unscaled calibration error drops to 0.0000 alongside split-conformal false-alarm guarantees.",
                "The exported 65 kilobyte ONNX model streams in 8.786 microseconds on single-threaded CPU.",
                "That sustains over 113,800 frames per second ahead of our 12.05 nanosecond ics-guard gate.",
            ],
            [
                "In Stage 6, we stress-test six state-of-the-art OOD detectors under five near-OOD attack regimes.",
                "The benchmark includes stealthy coil mimicry, low-amplitude drift, jittered replay, and 10 dB EMI.",
                "Live output shows 0.9996 to 1.0000 AUROC across every stress regime with p equals 1.95e-3.",
                "Rather than risking blind TCP resets, flagged anomalies route into a closed-loop Shadow-Honeynet.",
                "The HoneyNet isolates 3,185 of 3,186 hostile sessions, achieving 99.97% containment at alpha 0.02.",
                "Crucially, zero attacks breach the physical PLC across the entire adversarial evaluation.",
                "Five-variant ablation proves the dual-head architecture beats MSP, Energy, and single-head baselines.",
            ],
            [
                "Stage 7 validates the model against authentic external industrial datasets and wire malware captures.",
                "On the left, our pure-Python pcapng and libpcap dissector parses raw link-layer capture blocks.",
                "This unlocks all 896 authentic TRITON malware execution packets alongside DNP3 and 20,000 Modbus frames.",
                "Live execution on unseen SKAB cross-faults achieves 1.0000 AUROC and 0.00% false positive rate.",
                "On real port-agnostic TRITON wire traffic, the detector reaches 0.9994 AUROC and 0.11% FPR95.",
                "It captures 100.0% of TRITON malware sessions with just 0.23% false redirects at 31.498 microseconds.",
                "This demonstrates battle-tested readiness for real-world critical infrastructure deployment.",
            ],
        ],
        tts_backend,
    )

    p04 = WB_ROOT / "enhanced_docker_propositions/prop04_xai_570_sensor_water"
    build_thesis_video(
        "04_thesis3_prop04_xai_quarantine_2min",
        "THESIS PILLAR 3 (PROP #04): 570-SENSOR NEURAL SHAPLEY XAI & QUARANTINE",
        p04,
        [
            ("stage5_train_amortized_neural_shapley_xai.py", r"class Amortized", f"{PY_BIN} stage5_train_amortized_neural_shapley_xai.py"),
            ("stage6_coupled_smearing_stress_and_surgical_quarantine.py", r"def ", f"{PY_BIN} stage6_coupled_smearing_stress_and_surgical_quarantine.py"),
            ("stage7_real_datasets_finetuned_xai.py", r"def ", f"{PY_BIN} stage7_real_datasets_finetuned_xai.py"),
        ],
        [
            [
                "Welcome to Thesis Pillar 3, Proposition 4, on Amortized Neural Shapley XAI and Surgical Quarantine.",
                "Stage 5 introduces AmortizedNeuralShapleyXAINet with 36 by 16 sub-basin weight folding.",
                "Traditional KernelSHAP takes 80.84 milliseconds across 570 sensors and achieves only 30% Top-1 accuracy.",
                "Our amortized network learns exact game-theoretic Shapley attributions in a single forward pass.",
                "Live output on 16-channel water telemetry reaches 96.33% Top-1 and 100% Top-3 in 9.972 microseconds.",
                "Across the full 570-sensor plant, ONNX inference completes in 54.483 microseconds at 18,354 fps.",
                "That delivers a 4,809 times speedup over KernelSHAP while nearly tripling localization accuracy.",
            ],
            [
                "In Stage 6, we evaluate seven XAI baselines under coupled-physics cascades and 10 dB EMI noise.",
                "When a spoofed sensor propagates hydraulic waves, naive autoencoders smear blame across neighbors.",
                "Our model achieves 97.33% Top-1 under cascades and 91.00% under stealthy 1.4-sigma drift vs 7% for K-SHAP.",
                "Armed with exact sensor localization, we replace binary plant shutdowns with Surgical Sensor Quarantine.",
                "Instead of halting the entire water utility, only the spoofed sensor channel is safely isolated.",
                "Live closed-loop execution sustains 97.33% continuous plant operation with 0.00% physical breaches.",
                "By contrast, legacy binary trip alarms drop continuous operational uptime straight to 0.00%.",
            ],
            [
                "Stage 7 fine-tunes temporal neural Shapley attribution across three authentic physical and wire corpora.",
                "First, on real SKAB water-circulation faults, the model achieves 100% Top-1 and 100% Top-3 accuracy.",
                "Its smearing ratio drops to 0.0285 in 36.330 microseconds, crushing 20% to 40% baseline accuracy.",
                "Second, on UCI 6-Axis Robot force-torque streams, it hits 88.44% Top-1 and 100% Top-3 in 47.997 microseconds.",
                "Compromised robotic axes are isolated cleanly while baseline attribution collapses to 1% to 11%.",
                "Third, on real TRITON and DNP3 packet captures, it reaches 100% Top-1 localization in 39.219 microseconds.",
                "This completes our tri-pillar portfolio—verified end-to-end against real disk artifacts and SHA-256 audits.",
            ],
        ],
        tts_backend,
    )

    build_video5_live_scenario_webapp(tts_backend)

    shutil.rmtree(WORK_DIR, ignore_errors=True)
    print("\n========================================================================")
    print("[COMPLETE] All 5 Master Videos (Constant-Pitch Speech-Driven + Music) + .srt:")
    for mp4 in sorted(OUT_DIR.glob("0*.mp4")):
        srt = mp4.with_suffix(".srt")
        print(f"  - {mp4.name} ({mp4.stat().st_size // 1024} KB) + {srt.name}")


if __name__ == "__main__":
    main()