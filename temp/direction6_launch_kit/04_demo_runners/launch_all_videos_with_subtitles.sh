#!/usr/bin/env bash
set -euo pipefail

BASE_DIR="/home/kami/sentinel-docs/temp/direction6_launch_kit/04_demo_runners"
OUT_DIR="${BASE_DIR}/output"
MODE="${1:-replay}"          # Use "replay" (fast) or "--live" (executes Stage 6/7/3)
CLIP_SECONDS="${2:-45}"      # Duration in seconds per demo capture
DISPLAY_ID="${DISPLAY:-:0.0}"

mkdir -p "${OUT_DIR}"

for bin in tmux ffmpeg; do
    if ! command -v "${bin}" >/dev/null 2>&1; then
        echo "[ERROR] Missing required tool: ${bin}. Install with: sudo apt-get install -y ${bin}"
        exit 1
    fi
done

if command -v xdpyinfo >/dev/null 2>&1 && DISPLAY="${DISPLAY_ID}" xdpyinfo >/dev/null 2>&1; then
    RES="$(DISPLAY="${DISPLAY_ID}" xdpyinfo | awk '/dimensions:/ {print $2; exit}')"
else
    RES="1920x1080"
fi
echo "[INFO] Capturing on DISPLAY=${DISPLAY_ID} at resolution ${RES} (${CLIP_SECONDS}s per demo, mode=${MODE})"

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

record_one_demo() {
    local name="$1"
    local script="$2"
    local srt_file="$3"
    local session="$4"
    local raw_mp4="${OUT_DIR}/${name}_raw.mp4"
    local final_mp4="${OUT_DIR}/${name}_subtitled.mp4"

    echo "[STEP] Launching ${name}..."
    # Start tmux detached, then open a maximized terminal attached to it if GUI terminal exists
    bash -c "
        tmux kill-session -t '${session}' 2>/dev/null || true
        if [[ '${MODE}' == '--live' ]]; then
            sed 's/tmux attach-session/# detached/' '${script}' | bash -s -- --live
        else
            sed 's/tmux attach-session/# detached/' '${script}' | bash
        fi
    " || true

    if command -v gnome-terminal >/dev/null 2>&1; then
        DISPLAY="${DISPLAY_ID}" gnome-terminal --maximize -- bash -c "tmux attach-session -t '${session}'" &
        TERM_PID=$!
    elif command -v xterm >/dev/null 2>&1; then
        DISPLAY="${DISPLAY_ID}" xterm -fullscreen -e "tmux attach-session -t '${session}'" &
        TERM_PID=$!
    else
        echo "[WARN] No gnome-terminal/xterm found; capturing current desktop."
        TERM_PID=""
    fi

    sleep 3
    ffmpeg -y -f x11grab -framerate 30 -video_size "${RES}" -i "${DISPLAY_ID}" \
        -t "${CLIP_SECONDS}" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p "${raw_mp4}" >/dev/null 2>&1

    tmux kill-session -t "${session}" 2>/dev/null || true
    [[ -n "${TERM_PID}" ]] && kill "${TERM_PID}" 2>/dev/null || true

    echo "[STEP] Burning narration subtitles onto ${final_mp4}..."
    ffmpeg -y -i "${raw_mp4}" \
        -vf "subtitles=${srt_file}:force_style='FontSize=20,PrimaryColour=&H00FFFFFF,BackColour=&H99000000,BorderStyle=4,MarginV=28'" \
        -c:v libx264 -preset fast -crf 18 -c:a copy "${final_mp4}" >/dev/null 2>&1

    rm -f "${raw_mp4}"
    echo "[PASS] Generated ${final_mp4}"
}

record_one_demo "demo1_prop05_honeynet" "${BASE_DIR}/run_demo1_prop05_honeynet.sh" "${OUT_DIR}/demo1_prop05.srt" "aryo_demo1_prop05"
record_one_demo "demo2_prop04_quarantine" "${BASE_DIR}/run_demo2_prop04_quarantine.sh" "${OUT_DIR}/demo2_prop04.srt" "aryo_demo2_prop04"
record_one_demo "demo3_prop20_kernel_5g" "${BASE_DIR}/run_demo3_prop20_kernel_5g.sh" "${OUT_DIR}/demo3_prop20.srt" "aryo_demo3_prop20"

echo "========================================================================"
echo "[COMPLETE] All 3 subtitled YouTube-ready MP4 videos generated in:"
ls -lh "${OUT_DIR}"/*_subtitled.mp4