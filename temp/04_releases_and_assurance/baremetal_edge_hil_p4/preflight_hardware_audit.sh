#!/usr/bin/env bash
# Blackbox Sentinel — Objective 5 (P4) Strictly Read-Only Bare-Metal & Edge Pre-Flight Auditor
# Author: Kamran Saberifard — Mehr Astan University (kamran.saberifard@stu.mehrastan.ac.ir)
set -euo pipefail

ARCH="$(uname -m)"
KERNEL="$(uname -r)"
VIRT="$(systemd-detect-virt 2>/dev/null || echo unknown)"
IS_BAREMETAL="false"
[[ "${VIRT}" == "none" ]] && IS_BAREMETAL="true"

TPM_DEV="false"
[[ -c /dev/tpmrm0 || -c /dev/tpm0 ]] && TPM_DEV="true"
TPM_TOOLS="false"
command -v tpm2_pcrread >/dev/null 2>&1 && TPM_TOOLS="true"

CFG_FILE="/boot/config-${KERNEL}"
BPF_JIT="unknown"
XDP_SOCK="unknown"
PREEMPT_RT="unknown"
if [[ -r "${CFG_FILE}" ]]; then
    BPF_JIT="$(grep -E '^CONFIG_BPF_JIT=' "${CFG_FILE}" || echo 'unset')"
    XDP_SOCK="$(grep -E '^CONFIG_XDP_SOCKETS=' "${CFG_FILE}" || echo 'unset')"
    PREEMPT_RT="$(grep -E '^CONFIG_PREEMPT_RT=' "${CFG_FILE}" || echo 'unset')"
fi

CMDLINE="$(cat /proc/cmdline 2>/dev/null || echo '')"
ISOLCPUS="false"
[[ "${CMDLINE}" == *"isolcpus="* ]] && ISOLCPUS="true"

XDP_DRV_NICS=()
ALL_NICS=()
for iface_path in /sys/class/net/*; do
    iface="$(basename "${iface_path}")"
    [[ "${iface}" == "lo" ]] && continue
    drv="unknown"
    if [[ -L "${iface_path}/device/driver" ]]; then
        drv="$(basename "$(readlink -f "${iface_path}/device/driver")")"
    fi
    ALL_NICS+=("${iface}:${drv}")
    case "${drv}" in
        mlx5_core|ice|i40e|ixgbe|igc|igb|bnxt_en|sfc)
            XDP_DRV_NICS+=("${iface}:${drv}")
            ;;
    esac
done

POWER_SENSOR="none"
if ls /sys/class/powercap/intel-rapl* >/dev/null 2>&1; then
    POWER_SENSOR="intel-rapl"
elif command -v tegrastats >/dev/null 2>&1; then
    POWER_SENSOR="nvidia-tegrastats"
elif command -v vcgencmd >/dev/null 2>&1; then
    POWER_SENSOR="rpi-vcgencmd"
fi

TRACK_5A="BLOCKED (requires bare-metal XDP-native NIC)"
[[ "${IS_BAREMETAL}" == "true" && "${#XDP_DRV_NICS[@]}" -gt 0 ]] && TRACK_5A="READY"

TRACK_5B="BLOCKED (requires physical /dev/tpmrm0 + tpm2-tools)"
[[ "${IS_BAREMETAL}" == "true" && "${TPM_DEV}" == "true" && "${TPM_TOOLS}" == "true" ]] && TRACK_5B="READY"

TRACK_5C="READY (x86_64 host)"
[[ "${ARCH}" == "aarch64" ]] && TRACK_5C="READY (native ARM64 edge)"

echo "================================================================================"
echo " BLACKBOX SENTINEL — OBJECTIVE 5 (P4) HARDWARE PRE-FLIGHT AUDIT (READ-ONLY)"
echo "================================================================================"
echo "  Architecture        : ${ARCH}"
echo "  Kernel              : ${KERNEL}"
echo "  Virtualization      : ${VIRT} (bare_metal=${IS_BAREMETAL})"
echo "  Kernel BPF JIT      : ${BPF_JIT}"
echo "  Kernel AF_XDP       : ${XDP_SOCK}"
echo "  Kernel PREEMPT_RT   : ${PREEMPT_RT}"
echo "  CPU isolcpus active : ${ISOLCPUS}"
echo "  TPM 2.0 device      : ${TPM_DEV} (tpm2-tools=${TPM_TOOLS})"
echo "  Power telemetry     : ${POWER_SENSOR}"
echo "  Detected NICs       : ${ALL_NICS[*]:-none}"
echo "  XDP_DRV-native NICs : ${XDP_DRV_NICS[*]:-none}"
echo "--------------------------------------------------------------------------------"
echo "  Track 5A (AF_XDP)   : ${TRACK_5A}"
echo "  Track 5B (TPM 2.0)  : ${TRACK_5B}"
echo "  Track 5C (Edge)     : ${TRACK_5C}"
echo "  Track 5D (Phys HIL) : READY WHEN EXTERNAL PLC / CAN-FD / ESP32 ATTACHED"
echo "================================================================================"
