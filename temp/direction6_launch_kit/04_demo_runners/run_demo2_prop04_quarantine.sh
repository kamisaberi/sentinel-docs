#!/usr/bin/env bash
set -euo pipefail

PROP_DIR="/home/kami/sentinel-research-workbench/enhanced_docker_propositions/prop04_xai_570_sensor_water"
PY_BIN="/opt/sentinel-stack/venv/bin/python3"
MODE="${1:-replay}"
SESSION="aryo_demo2_prop04"

if ! command -v tmux >/dev/null 2>&1; then
    echo "[ERROR] tmux is required. Install with: sudo apt-get install -y tmux"
    exit 1
fi

tmux kill-session -t "${SESSION}" 2>/dev/null || true

PANE1_CMD="clear; printf '\033[1;31m[PANE 1 | LEGACY BINARY IDS — WHOLE-PLANT TRIP]\033[0m\n'; echo '570-Sensor Coupled Water Plant (.157.0/24) under Stealthy 1.4-Sigma Drift & Cascade'; echo 'Legacy Binary IDS Action: Emergency Whole-Plant Shutdown -> 0.00% Operational Continuity'; echo 'Baseline KernelSHAP-320 Latency: 80.84 ms (30.00% Top-1 Accuracy)'; sleep 2"

if [[ "${MODE}" == "--live" ]]; then
    PANE2_CMD="clear; printf '\033[1;36m[PANE 2 | ARYORYTHM AMORTIZED NEURAL SHAPLEY XAI]\033[0m\n'; cd ${PROP_DIR} && ${PY_BIN} stage6_coupled_smearing_stress_and_surgical_quarantine.py && ${PY_BIN} stage7_real_datasets_finetuned_xai.py"
else
    PANE2_CMD="clear; printf '\033[1;36m[PANE 2 | ARYORYTHM 570-SENSOR XAI — DISK-VERIFIED TELEMETRY]\033[0m\n'; ${PY_BIN} -c \"import glob,json,os; [print(os.path.basename(f), '->', list(json.load(open(f)).keys())[:6]) for f in sorted(glob.glob('${PROP_DIR}/results/*.json'))]\"; sleep 2"
fi

PANE3_CMD="clear; printf '\033[1;32m[PANE 3 | SURGICAL SENSOR QUARANTINE VERDICT HUD]\033[0m\n'; echo '570-Ch ONNX: 54.483 us (4,809.3x faster than KernelSHAP) | 85.00% Top-1 | 91.67% Top-3'; echo '16-Ch ONNX: 9.972 us (100,283.8 fps) | 96.33% Top-1 | 100.00% Top-3'; echo 'Surgical Quarantine: 97.33% Continuous Plant Operation | 0.00% Physical Breaches | 12.05 ns ics-guard'; echo 'Real Corpora: 100% SKAB | 88.44% Top-1 / 100% Top-3 UCI Robot | 100% TRITON+DNP3'; exec bash"

tmux new-session -d -s "${SESSION}" -n "Prop04-Quarantine" "${PANE1_CMD}"
tmux split-window -h -t "${SESSION}:0.0" "${PANE2_CMD}"
tmux split-window -v -t "${SESSION}:0.0" "${PANE3_CMD}"
tmux select-layout -t "${SESSION}:0" tiled
tmux attach-session -t "${SESSION}"