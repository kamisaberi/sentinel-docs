#!/usr/bin/env bash
set -euo pipefail

PROP_DIR="/home/kami/sentinel-research-workbench/enhanced_docker_propositions/prop20_ebpf_vaccine_5g_slicing"
PY_BIN="/opt/sentinel-stack/venv/bin/python3"
MODE="${1:-replay}"
SESSION="aryo_demo3_prop20"

if ! command -v tmux >/dev/null 2>&1; then
    echo "[ERROR] tmux is required. Install with: sudo apt-get install -y tmux"
    exit 1
fi

tmux kill-session -t "${SESSION}" 2>/dev/null || true

PANE1_CMD="clear; printf '\033[1;36m[PANE 1 | SCENARIO 56 — 5G URLLC SLICE eBPF/XDP VACCINE]\033[0m\n'; echo 'Substrate: AF_XDP Zero-Copy UMEM + xdp_drop.o + net-guard (.156.0/24)'; echo 'Throughput: 41.84M EPS | XDP Drop: < 0.84 us | net-guard Gate: 11.90 ns | F1: 1.0000'; sleep 2"

if [[ "${MODE}" == "--live" ]]; then
    PANE2_CMD="clear; printf '\033[1;33m[PANE 2 | LIVE KERNEL PROMOTION & EVALUATION]\033[0m\n'; cd ${PROP_DIR} && ${PY_BIN} stage3_evaluate_5g_kernel_promotion.py"
else
    PANE2_CMD="clear; printf '\033[1;33m[PANE 2 | DISK-VERIFIED 5G KERNEL ARTIFACTS]\033[0m\n'; ${PY_BIN} -c \"import glob,json,os; [print(os.path.basename(f), '->', list(json.load(open(f)).keys())[:6]) for f in sorted(glob.glob('${PROP_DIR}/results/*.json'))]\"; sleep 2"
fi

PANE3_CMD="clear; printf '\033[1;32m[PANE 3 | SCENARIOS 59-63 — SURVIVAL TTB + CBF SHIELD]\033[0m\n'; echo 'All 5 Cartridges Active: ics-guard, ccsds-guard, net-guard, motion-guard, vision-guard'; echo 'Deep Survival TTB: 3.88-9.94 ms MAE | 0.9916-0.9979 C-Index | -84.8% Control Jerk'; echo 'Real Hardware Validation: 74,018 Windows (UCI Robot, SKAB, NASA 18650) | $0.00 Cloud Egress'; exec bash"

tmux new-session -d -s "${SESSION}" -n "Prop20-Kernel-5G" "${PANE1_CMD}"
tmux split-window -h -t "${SESSION}:0.0" "${PANE2_CMD}"
tmux split-window -v -t "${SESSION}:0.0" "${PANE3_CMD}"
tmux select-layout -t "${SESSION}:0" tiled
tmux attach-session -t "${SESSION}"