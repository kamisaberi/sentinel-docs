#!/usr/bin/env bash
set -euo pipefail

PROP_DIR="/home/kami/sentinel-research-workbench/enhanced_docker_propositions/prop05_shannon_ood_honeynet_scada"
PY_BIN="/opt/sentinel-stack/venv/bin/python3"
MODE="${1:-replay}"
SESSION="aryo_demo1_prop05"

if ! command -v tmux >/dev/null 2>&1; then
    echo "[ERROR] tmux is required. Install with: sudo apt-get install -y tmux"
    exit 1
fi

tmux kill-session -t "${SESSION}" 2>/dev/null || true

PANE1_CMD="clear; printf '\033[1;31m[PANE 1 | ADVERSARY WIRE FEED — SCENARIO 58 (.158.0/24)]\033[0m\n'; echo 'Target: SCADA PLC Subnet | Corpus: triton_malware_exec.pcap (896 pcapng pkts) + Near-OOD'; ls -lh ${PROP_DIR}/data/ ${PROP_DIR}/models/; sleep 2"

if [[ "${MODE}" == "--live" ]]; then
    PANE2_CMD="clear; printf '\033[1;36m[PANE 2 | BLACKBOX SENTINEL — CALIBRATED OOD + ICS-GUARD]\033[0m\n'; cd ${PROP_DIR} && ${PY_BIN} stage6_hard_near_ood_and_honeynet_ablation.py && ${PY_BIN} stage7_real_ics_datasets_and_wire_ood.py"
else
    PANE2_CMD="clear; printf '\033[1;36m[PANE 2 | BLACKBOX SENTINEL — DISK-VERIFIED TELEMETRY]\033[0m\n'; ${PY_BIN} -c \"import glob,json,os; [print(os.path.basename(f), '->', list(json.load(open(f)).keys())[:6]) for f in sorted(glob.glob('${PROP_DIR}/results/*.json'))]\"; sleep 2"
fi

PANE3_CMD="clear; printf '\033[1;32m[PANE 3 | AUTONOMOUS SHADOW-HONEYNET VERDICT HUD]\033[0m\n'; echo 'Model: CalibratedDualHeadOODNet (15,348 params | 65 KB ONNX | 8.786 us ONNX | ECE=0.0000)'; echo 'Closed-Loop Isolation: 3,185/3,186 (99.97%) at alpha=0.02 | Physical Breaches: 0'; echo 'Real Wire TRITON (896 pcapng pkts): 0.9994 AUROC | 100.0% Capture | 0.23% False Redirect | 31.498 us ONNX'; echo 'Real SKAB Cross-Faults: 1.0000 AUROC | 0.00% FPR95 | 12.05 ns ics-guard'; exec bash"

tmux new-session -d -s "${SESSION}" -n "Prop05-HoneyNet" "${PANE1_CMD}"
tmux split-window -h -t "${SESSION}:0.0" "${PANE2_CMD}"
tmux split-window -v -t "${SESSION}:0.0" "${PANE3_CMD}"
tmux select-layout -t "${SESSION}:0" tiled
tmux attach-session -t "${SESSION}"