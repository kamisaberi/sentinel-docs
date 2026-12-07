#!/usr/bin/env bash
set -euo pipefail

BASE_DIR="/home/kami/sentinel-docs/temp/direction6_launch_kit/04_demo_runners"
OUT_DIR="${BASE_DIR}/output"
MODE="${1:-replay}"          # "replay" (fast) or "--live" (executes Stage 6/7/3)
CLIP_SECONDS="${2:-45}"      # Duration in seconds per video
FONT_REG="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

mkdir -p "${OUT_DIR}"

for bin in tmux ffmpeg fold; do
    if ! command -v "${bin}" >/dev/null 2>&1; then
        echo "[ERROR] Missing required tool: ${bin}"
        exit 1
    fi
done

# --- 1. Generate Valid SRT Subtitle Files ---
cat > "${OUT_DIR}/demo1_prop05.srt" << 'SRT1'
1
00:00:01,000 --> 00:00:14,000
When TRITON-class malware targets SCADA, cloud SIEMs take 15-60s to alert -- after clearing times fail.

2
00:00:14,500 --> 00:00:29,000
Blackbox Sentinel runs CalibratedDualHeadOODNet in 8.786 us ONNX (ECE=0.0000) + 12.05 ns ics-guard.

3
00:00:29,500 --> 00:00:44,000
Result: 99.97% autonomous Shadow-Honeynet isolation, 100.0% TRITON capture (896 pcapng pkts), 0 breaches.
SRT1

cat > "${OUT_DIR}/demo2_prop04.srt" << 'SRT2'
1
00:00:01,000 --> 00:00:14,000
Legacy binary IDS tools force whole-plant emergency trips, dropping operational continuity to 0.00%.

2
00:00:14,500 --> 00:00:29,000
AmortizedNeuralShapleyXAINet localizes spoofed sensors across 570 channels in 54.483 us (4,809x vs K-SHAP).

3
00:00:29,500 --> 00:00:44,000
Surgical Sensor Quarantine sustains 97.33% continuous plant operation with 0.00% physical breaches.
SRT2

cat > "${OUT_DIR}/demo3_prop20.srt" << 'SRT3'
1
00:00:01,000 --> 00:00:14,000
On 5G URLLC slices, Blackbox Sentinel drops floods in-kernel via eBPF/XDP in 0.84 us at 41.84M EPS.

2
00:00:14,500 --> 00:00:29,000
Sub-30 ns C cartridges (11.90-26.73 ns) pair with Deep Survival TTB (3.88-9.94 ms MAE, 74,018 windows).

3
00:00:29,500 --> 00:00:44,000
Result: -84.8% peak control jerk, $0.00 cloud egress, TPM 2.0 attested, EU NIS2 & IEC 62443 ready.
SRT3

render_one_demo() {
    local name="$1"
    local script="$2"
    local srt_file="$3"
    local session="$4"
    local final_mp4="${OUT_DIR}/${name}_subtitled.mp4"
    local p0="${OUT_DIR}/pane0.txt"
    local p1="${OUT_DIR}/pane1.txt"
    local p2="${OUT_DIR}/pane2.txt"

    echo "[STEP] Starting headless tmux session for ${name} (mode=${MODE})..."
    tmux kill-session -t "${session}" 2>/dev/null || true
    if [[ "${MODE}" == "--live" ]]; then
        sed 's/tmux attach-session/# detached/' "${script}" | bash -s -- --live
    else
        sed 's/tmux attach-session/# detached/' "${script}" | bash
    fi

    sleep 2
    : > "${p0}"; : > "${p1}"; : > "${p2}"

    # Background pane-capture feeder
    (
        for _ in $(seq 1 $((CLIP_SECONDS * 2 + 4))); do
            tmux capture-pane -p -t "${session}:0.0" 2>/dev/null | tr -cd '\11\12\15\40-\176' | fold -s -w 82 | tail -n 18 > "${p0}.tmp" && mv "${p0}.tmp" "${p0}" || true
            tmux capture-pane -p -t "${session}:0.1" 2>/dev/null | tr -cd '\11\12\15\40-\176' | fold -s -w 82 | tail -n 18 > "${p1}.tmp" && mv "${p1}.tmp" "${p1}" || true
            tmux capture-pane -p -t "${session}:0.2" 2>/dev/null | tr -cd '\11\12\15\40-\176' | fold -s -w 165 | tail -n 16 > "${p2}.tmp" && mv "${p2}.tmp" "${p2}" || true
            sleep 0.5
        done
    ) &
    FEEDER_PID=$!

    sleep 1
    echo "[STEP] Rendering 1920x1080 cyber-range HUD + burned-in subtitles -> ${final_mp4}..."
    ffmpeg -y -f lavfi -i "color=c=0x0B1120:s=1920x1080:d=${CLIP_SECONDS}:r=30" \
        -vf "\
drawbox=x=30:y=80:w=915:h=430:color=0x111827@0.95:t=fill,\
drawbox=x=30:y=80:w=915:h=430:color=0xEF4444@0.85:t=2,\
drawbox=x=975:y=80:w=915:h=430:color=0x111827@0.95:t=fill,\
drawbox=x=975:y=80:w=915:h=430:color=0x06B6D4@0.85:t=2,\
drawbox=x=30:y=535:w=1860:h=415:color=0x111827@0.95:t=fill,\
drawbox=x=30:y=535:w=1860:h=415:color=0x10B981@0.85:t=2,\
drawtext=fontfile=${FONT_BOLD}:text='ARYORITHM TECHNOLOGIES B.V.  |  BLACKBOX SENTINEL CYBER-RANGE':x=35:y=26:fontsize=26:fontcolor=0xF8FAFC,\
drawtext=fontfile=${FONT_REG}:textfile=${p0}:reload=1:x=50:y=100:fontsize=16:fontcolor=0xFCA5A5:line_spacing=6,\
drawtext=fontfile=${FONT_REG}:textfile=${p1}:reload=1:x=995:y=100:fontsize=16:fontcolor=0x67E8F9:line_spacing=6,\
drawtext=fontfile=${FONT_REG}:textfile=${p2}:reload=1:x=50:y=555:fontsize=17:fontcolor=0x6EE7B7:line_spacing=7,\
subtitles=${srt_file}:force_style='FontSize=20,PrimaryColour=&H00FFFFFF,BackColour=&HCC000000,BorderStyle=4,MarginV=24'" \
        -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p "${final_mp4}" >/dev/null 2>&1

    kill "${FEEDER_PID}" 2>/dev/null || true
    tmux kill-session -t "${session}" 2>/dev/null || true
    rm -f "${p0}" "${p1}" "${p2}" "${p0}.tmp" "${p1}.tmp" "${p2}.tmp"
    echo "[PASS] Generated ${final_mp4}"
}

render_one_demo "demo1_prop05_honeynet" "${BASE_DIR}/run_demo1_prop05_honeynet.sh" "${OUT_DIR}/demo1_prop05.srt" "aryo_demo1_prop05"
render_one_demo "demo2_prop04_quarantine" "${BASE_DIR}/run_demo2_prop04_quarantine.sh" "${OUT_DIR}/demo2_prop04.srt" "aryo_demo2_prop04"
render_one_demo "demo3_prop20_kernel_5g" "${BASE_DIR}/run_demo3_prop20_kernel_5g.sh" "${OUT_DIR}/demo3_prop20.srt" "aryo_demo3_prop20"

echo "========================================================================"
echo "[COMPLETE] All 3 1080p subtitled MP4 videos generated:"
ls -lh "${OUT_DIR}"/*_subtitled.mp4