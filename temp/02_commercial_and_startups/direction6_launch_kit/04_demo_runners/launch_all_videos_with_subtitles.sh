#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="/home/kami/sentinel-docs/temp/02_commercial_and_startups/direction6_launch_kit/04_demo_runners"
PY_BIN="/opt/sentinel-stack/venv/bin/python3"

echo "========================================================================"
echo " ARYORITHM 5-VIDEO MASTER SUITE (CLEAN 1080p MP4 + SEPARATE .SRT)"
echo "========================================================================"
"${PY_BIN}" "${SCRIPT_DIR}/build_5_master_videos.py"

echo ""
echo "[VERIFICATION] Clean MP4 Durations + Sidecar .srt Pairs:"
for f in "${SCRIPT_DIR}/output"/0*.mp4; do
    dur="$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$f" 2>/dev/null || echo "?")"
    srt="${f%.mp4}.srt"
    printf "  %-48s %6.1fs  %6s  [SRT: %s]\n" "$(basename "$f")" "${dur}" "$(du -h "$f" | cut -f1)" "$(basename "$srt")"
done