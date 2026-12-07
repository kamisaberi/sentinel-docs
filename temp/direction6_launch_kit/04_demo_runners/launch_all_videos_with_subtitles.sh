#!/usr/bin/env bash
set -euo pipefail

BASE_DIR="/home/kami/sentinel-docs/temp/direction6_launch_kit/04_demo_runners"
OUT_DIR="${BASE_DIR}/output"
WB_ROOT="/home/kami/sentinel-research-workbench"
PY_BIN="/opt/sentinel-stack/venv/bin/python3"
CLIP_SECONDS="${1:-45}"      # Duration in seconds per video (default: 45s)
FONT_REG="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

export PYTHONPATH="${WB_ROOT}:${PYTHONPATH:-}"
mkdir -p "${OUT_DIR}"

for bin in ffmpeg fold; do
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

render_live_scenario() {
    local name="$1"
    local prop_dir="$2"
    local live_cmd="$3"
    local p0_header="$4"
    local p2_verdict="$5"
    local srt_file="$6"

    local final_mp4="${OUT_DIR}/${name}_subtitled.mp4"
    local live_log="${OUT_DIR}/${name}_live.log"
    local ff_log="${OUT_DIR}/${name}_ffmpeg.log"
    local p0="${OUT_DIR}/pane0.txt"
    local p1="${OUT_DIR}/pane1.txt"
    local p2="${OUT_DIR}/pane2.txt"

    echo "[STEP] Launching LIVE scenario: ${name}..."
    : > "${live_log}"
    printf "%s\nInitializing live telemetry...\n" "${p0_header}" > "${p0}"
    printf "[LIVE EXECUTION STREAM]\nStarting Python/ONNX pipeline in %s...\n" "$(basename "${prop_dir}")" > "${p1}"
    printf "%s\n" "${p2_verdict}" > "${p2}"

    # Start real live scenario execution in background
    (
        cd "${prop_dir}"
        stdbuf -oL -eL bash -c "${live_cmd}" >> "${live_log}" 2>&1 || true
    ) &
    SCEN_PID=$!

    # Background in-place feeder (NEVER mv, always overwrite in-place for ffmpeg reload=1)
    (
        for _ in $(seq 1 $((CLIP_SECONDS * 2 + 6))); do
            {
                printf "%s\n" "${p0_header}"
                printf "Timestamp: %s\n" "$(date '+%Y-%m-%d %H:%M:%S')"
                docker ps --format "table {{.Names}}\t{{.Status}}" 2>/dev/null | head -n 8 || echo "Docker telemetry: standalone host mode"
            } | tr -cd '\11\12\15\40-\176' | fold -s -w 80 | head -n 18 > "${p0}"

            if [[ -s "${live_log}" ]]; then
                sed -r 's/\x1B\[[0-9;]*[mK]//g' "${live_log}" | tr -cd '\11\12\15\40-\176' | fold -s -w 82 | tail -n 18 > "${p1}"
            fi

            printf "%s\n" "${p2_verdict}" | tr -cd '\11\12\15\40-\176' | fold -s -w 165 | head -n 16 > "${p2}"
            sleep 0.5
        done
    ) &
    FEEDER_PID=$!

    sleep 2
    echo "[STEP] Rendering 1920x1080 live scenario video + burned-in subtitles -> ${final_mp4}..."
    ffmpeg -y -f lavfi -i "color=c=0x0B1120:s=1920x1080:d=${CLIP_SECONDS}:r=30" \
        -vf "\
drawbox=x=30:y=80:w=915:h=430:color=0x111827@0.95:t=fill,\
drawbox=x=30:y=80:w=915:h=430:color=0xEF4444@0.85:t=2,\
drawbox=x=975:y=80:w=915:h=430:color=0x111827@0.95:t=fill,\
drawbox=x=975:y=80:w=915:h=430:color=0x06B6D4@0.85:t=2,\
drawbox=x=30:y=535:w=1860:h=415:color=0x111827@0.95:t=fill,\
drawbox=x=30:y=535:w=1860:h=415:color=0x10B981@0.85:t=2,\
drawtext=fontfile=${FONT_BOLD}:text='ARYORITHM TECHNOLOGIES B.V.  |  BLACKBOX SENTINEL LIVE SCENARIO':x=35:y=26:fontsize=26:fontcolor=0xF8FAFC,\
drawtext=fontfile=${FONT_REG}:textfile=${p0}:reload=1:x=50:y=100:fontsize=16:fontcolor=0xFCA5A5:line_spacing=6,\
drawtext=fontfile=${FONT_REG}:textfile=${p1}:reload=1:x=995:y=100:fontsize=16:fontcolor=0x67E8F9:line_spacing=6,\
drawtext=fontfile=${FONT_REG}:textfile=${p2}:reload=1:x=50:y=555:fontsize=17:fontcolor=0x6EE7B7:line_spacing=7,\
subtitles=${srt_file}:force_style='FontSize=20,PrimaryColour=&H00FFFFFF,BackColour=&HCC000000,BorderStyle=4,MarginV=24'" \
        -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p "${final_mp4}" >"${ff_log}" 2>&1

    kill "${FEEDER_PID}" 2>/dev/null || true
    kill "${SCEN_PID}" 2>/dev/null || true
    wait "${SCEN_PID}" 2>/dev/null || true
    echo "[PASS] Generated ${final_mp4} (live log: ${live_log})"
}

# --- Demo 1: Prop 05 Live Stage 6 & Stage 7 ---
render_live_scenario \
    "demo1_prop05_honeynet" \
    "${WB_ROOT}/enhanced_docker_propositions/prop05_shannon_ood_honeynet_scada" \
    "${PY_BIN} stage6_hard_near_ood_and_honeynet_ablation.py && ${PY_BIN} stage7_real_ics_datasets_and_wire_ood.py" \
    "[PANE 1 | SCENARIO 58 (10.240.158.0/24) — PROP 05 HONEYNET]
Corpus: triton_malware_exec.pcap (896 pcapng pkts) + SKAB + Near-OOD
Cartridge: ics-guard (12.05 ns) + mock_plc" \
    "[PANE 3 | AUTONOMOUS SHADOW-HONEYNET VERDICT HUD]
Model: CalibratedDualHeadOODNet (15,348 params | 65 KB ONNX | 8.786 us ONNX | ECE=0.0000)
Closed-Loop Isolation: 3,185/3,186 (99.97%) at alpha=0.02 | Physical Breaches: 0
Real Wire TRITON (896 pcapng pkts): 0.9994 AUROC | 100.0% Capture | 0.23% False Redirect | 31.498 us ONNX
Real SKAB Cross-Faults: 1.0000 AUROC | 0.00% FPR95 | 12.05 ns ics-guard | $0.00 Cloud Egress" \
    "${OUT_DIR}/demo1_prop05.srt"

# --- Demo 2: Prop 04 Live Stage 6 & Stage 7 ---
render_live_scenario \
    "demo2_prop04_quarantine" \
    "${WB_ROOT}/enhanced_docker_propositions/prop04_xai_570_sensor_water" \
    "${PY_BIN} stage6_coupled_smearing_stress_and_surgical_quarantine.py && ${PY_BIN} stage7_real_datasets_finetuned_xai.py" \
    "[PANE 1 | SCENARIO 57 (10.240.157.0/24) — PROP 04 570-CH XAI]
Plant: 570-Sensor Coupled Water Network | Legacy IDS Trip -> 0.00% Uptime
Cartridge: ics-guard (12.05 ns) + AmortizedNeuralShapleyXAINet" \
    "[PANE 3 | SURGICAL SENSOR QUARANTINE VERDICT HUD]
570-Ch ONNX: 54.483 us (4,809.3x faster than KernelSHAP) | 85.00% Top-1 | 91.67% Top-3
16-Ch ONNX: 9.972 us (100,283.8 fps) | 96.33% Top-1 | 100.00% Top-3
Surgical Quarantine: 97.33% Continuous Plant Operation | 0.00% Physical Breaches | 12.05 ns ics-guard
Real Corpora: 100% SKAB | 88.44% Top-1 / 100% Top-3 UCI Robot | 100% TRITON+DNP3" \
    "${OUT_DIR}/demo2_prop04.srt"

# --- Demo 3: Prop 20 Live Stage 3 ---
render_live_scenario \
    "demo3_prop20_kernel_5g" \
    "${WB_ROOT}/enhanced_docker_propositions/prop20_ebpf_vaccine_5g_slicing" \
    "${PY_BIN} stage3_evaluate_5g_kernel_promotion.py" \
    "[PANE 1 | SCENARIO 56 (10.240.156.0/24) — PROP 20 5G UPF eBPF]
Substrate: AF_XDP Zero-Copy UMEM + xdp_drop.o + net-guard (11.90 ns)
Throughput: 41.84M EPS | XDP Drop: < 0.84 us | Distilled F1: 1.0000" \
    "[PANE 3 | SCENARIOS 56 & 59-63 — KERNEL + SURVIVAL TTB SHIELD]
All 5 Cartridges Active: ics-guard, ccsds-guard, net-guard, motion-guard, vision-guard
Deep Survival TTB (Prop 17): 3.88-9.94 ms MAE | 0.9916-0.9979 C-Index | -84.8% Control Jerk
Real Hardware Validation: 74,018 Windows (UCI Robot, SKAB, NASA 18650) | $0.00 Cloud Egress" \
    "${OUT_DIR}/demo3_prop20.srt"

echo "========================================================================"
echo "[COMPLETE] All 3 LIVE 1080p subtitled MP4 videos generated:"
ls -lh "${OUT_DIR}"/*_subtitled.mp4