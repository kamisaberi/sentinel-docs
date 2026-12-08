#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="/home/kami/sentinel-docs/temp/direction6_launch_kit/04_demo_runners"
PY_BIN="/opt/sentinel-stack/venv/bin/python3"

echo "========================================================================"
echo " ARYORITHM LIVE SCENARIO RECORDER (FULL-COLOR 1080p + NARRATION)"
echo "========================================================================"
"${PY_BIN}" "${SCRIPT_DIR}/render_live_aryo_scenarios.py"

echo ""
echo "[COMPLETE] Ready-to-upload 1080p full-color live scenario videos:"
ls -lh "${SCRIPT_DIR}/output"/*_subtitled.mp4