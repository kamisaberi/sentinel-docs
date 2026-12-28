#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx/paper_b_v2_run.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# PAPER B (v2 FINAL) — STAGES 0-4: 100-PILLAR REAL-DATASET L3 ONNX SUITE
# 11 verified real public datasets (incl. fixed NASA MSL + ESA OPSSAT-AD),
# variance-aware active channel selection (fit on X_tr_norm only), Platt
# calibration (fit on X_cal only), raw-vs-calibrated AUROC honesty, stress/
# drift/dropout/FGSM(0.05,0.15)/PGD-10 evasion, L2 vs L2+L3 ablation, legacy
# synthetic baseline audit, and external baselines (IFo, PCA, HGBDT, RF).
# Outputs versioned ONNX files into ~/.sentinel/models/calibrated_real_v2/
# (leaving legacy ~/.sentinel/models/calibrated/ completely untouched).
# ==============================================================================

from __future__ import annotations

import csv
import hashlib
import json
import resource
import shutil
import sys
import time
import warnings
from pathlib import Path
from typing import Any

warnings.filterwarnings("ignore", category=DeprecationWarning)
warnings.filterwarnings("ignore", category=UserWarning)

import numpy as np
import onnx
import onnxruntime as ort
import openvino as ov
import torch
import torch.nn as nn
from sklearn.decomposition import PCA
from sklearn.ensemble import HistGradientBoostingClassifier, IsolationForest, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)

WORKBENCH = Path("/home/kami/sentinel-research-workbench")
OPEN_DS_DIR = Path.home() / ".sentinel" / "datasets" / "paper_b_open"
MODEL_OUT_DIR = Path.home() / ".sentinel" / "models" / "calibrated_real_v2"
LEGACY_MODEL_DIR = Path.home() / ".sentinel" / "models" / "calibrated"
OUT_DIR = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx")
JSON_OUT_DIR = OUT_DIR / "json_ledgers"
V1_ARCHIVE_DIR = OUT_DIR / "json_ledgers_v1_unfixed"

# Exact canonical kPillarRegistry from sentinel-century-pillars/include/century/century.hpp
CANONICAL_PILLARS: list[tuple[int, int, str, str, str, str, str]] = [
    (1, 1, "P0", "P01", "blackbox-essential", "core_kernel_ebpf_base", "L3-EMPIRICAL"),
    (2, 3, "P0", "P02", "ics-guard", "cbf_certificate_ics", "L3-EMPIRICAL"),
    (3, 1, "P0", "P03", "blackbox-sentinel", "bpf_lsm_vaccine_core", "L3-EMPIRICAL"),
    (4, 2, "P0", "P04", "sentinel-nexus", "pqc_control_plane", "L3-EMPIRICAL"),
    (5, 0, "P1", "P05", "blackbox-sentinel", "ipc1000_hw_profile", "L3-DOMAIN-PROXY"),
    (6, 2, "P1", "P06", "blackbox-sentinel", "enclave_isolation_sentry", "L3-DOMAIN-PROXY"),
    (7, 2, "P1", "P07", "sentinel-nexus", "zk_sla_attestation", "L3-DOMAIN-PROXY"),
    (8, 0, "P2", "P08", "blackbox-essential", "tempest_emsec_sidechan", "L3-DOMAIN-PROXY"),
    (9, 3, "P1", "P09", "blackbox-sentinel", "rl_fuzz_clamp_guard", "L3-EMPIRICAL"),
    (10, 0, "P2", "P10", "net-guard", "qkd014_optical_link", "L3-DOMAIN-PROXY"),
    (11, 1, "P1", "P11", "blackbox-essential", "ebpf_livepatch_rcu", "L3-EMPIRICAL"),
    (12, 0, "P3", "P12", "net-guard", "lif_snn_dvs_core", "L3-DOMAIN-PROXY"),
    (13, 4, "P2", "P13", "ccsds-guard", "sagin_abft_swarm", "L3-DOMAIN-PROXY"),
    (14, 4, "P2", "P14", "motion-guard", "subsea_das_cable", "L3-DOMAIN-PROXY"),
    (15, 3, "P1", "P15", "blackbox-sentinel", "physics_deception_twin", "L3-EMPIRICAL"),
    (16, 4, "P1", "P16", "sentinel-nexus", "actuarial_risk_opvar", "L3-DOMAIN-PROXY"),
    (17, 4, "P1", "P17", "vision-guard", "high_na_euv_litho", "L3-DOMAIN-PROXY"),
    (18, 0, "P2", "P18", "vision-guard", "dna_kmer_hamming", "L3-DOMAIN-PROXY"),
    (19, 4, "P2", "P19", "ccsds-guard", "lasercom_beam_steer", "L3-EMPIRICAL"),
    (20, 4, "P2", "P20", "ccsds-guard", "evtol_fbw_envelope", "L3-EMPIRICAL"),
    (21, 3, "P2", "P21", "vision-guard", "mrna_cryo_coldchain", "L3-DOMAIN-PROXY"),
    (22, 1, "P2", "P22", "ccsds-guard", "dew_laser_optic", "L3-DOMAIN-PROXY"),
    (23, 4, "P3", "P23", "ics-guard", "fusion_mhd_q95", "L3-DOMAIN-PROXY"),
    (24, 1, "P3", "P24", "ccsds-guard", "scramjet_kantrowitz", "L3-DOMAIN-PROXY"),
    (25, 2, "P1", "P25", "motion-guard", "etcs_rail_headway", "L3-DOMAIN-PROXY"),
    (26, 3, "P2", "P26", "ics-guard", "egs_coulomb_seismic", "L3-DOMAIN-PROXY"),
    (27, 0, "P3", "P27", "net-guard", "qubit_cryo_awg", "L3-DOMAIN-PROXY"),
    (28, 3, "P2", "P28", "ccsds-guard", "ssa_cdm_conjunction", "L3-EMPIRICAL"),
    (29, 4, "P2", "P29", "ics-guard", "swro_membrane_flux", "L3-EMPIRICAL"),
    (30, 4, "P3", "P30", "ccsds-guard", "sbsp_microwave_beam", "L3-DOMAIN-PROXY"),
    (31, 1, "P1", "P31", "ics-guard", "hvdc_mmc_lyapunov", "L3-EMPIRICAL"),
    (32, 4, "P3", "P32", "ccsds-guard", "ntp_space_reactor", "L3-DOMAIN-PROXY"),
    (33, 3, "P3", "P33", "motion-guard", "abyssal_riser_viv", "L3-DOMAIN-PROXY"),
    (34, 0, "P2", "P34", "vision-guard", "biometric_egate_vis1", "L3-DOMAIN-PROXY"),
    (35, 3, "P3", "P35", "ccsds-guard", "asteroid_bplane_def", "L3-DOMAIN-PROXY"),
    (36, 0, "P3", "P36", "vision-guard", "bci_shannon_limit", "L3-DOMAIN-PROXY"),
    (37, 3, "P2", "P37", "ics-guard", "smr_passive_decay", "L3-DOMAIN-PROXY"),
    (38, 2, "P2", "P38", "motion-guard", "port_sts_crane_sway", "L3-DOMAIN-PROXY"),
    (39, 0, "P3", "P39", "net-guard", "optical_atomic_clock", "L3-DOMAIN-PROXY"),
    (40, 4, "P3", "P40", "ccsds-guard", "eclss_dalton_life", "L3-EMPIRICAL"),
    (41, 4, "P1", "P41", "ics-guard", "blackstart_synchro", "L3-EMPIRICAL"),
    (42, 0, "P3", "P42", "ccsds-guard", "quantum_grav_nav", "L3-DOMAIN-PROXY"),
    (43, 1, "P3", "P43", "net-guard", "synchrotron_beam_dump", "L3-DOMAIN-PROXY"),
    (44, 3, "P3", "P44", "ccsds-guard", "lander_hazard_descent", "L3-EMPIRICAL"),
    (45, 2, "P2", "P45", "sentinel-shamir-vault", "shamir_gf256_vault", "L3-DOMAIN-PROXY"),
    (46, 4, "P2", "P46", "motion-guard", "telesurgical_tdpa", "L3-DOMAIN-PROXY"),
    (47, 2, "P3", "P47", "motion-guard", "hyperloop_kantrowitz", "L3-DOMAIN-PROXY"),
    (48, 3, "P2", "P48", "vision-guard", "bioreactor_monod", "L3-DOMAIN-PROXY"),
    (49, 4, "P2", "P49", "ccsds-guard", "islm_space_bgp_los", "L3-EMPIRICAL"),
    (50, 3, "P1", "P50", "blackbox-sentinel", "ai_weight_spectral", "L3-EMPIRICAL"),
    (51, 0, "P3", "P51", "net-guard", "noble_tpc_paschen", "L3-DOMAIN-PROXY"),
    (52, 3, "P3", "P52", "ics-guard", "lunar_fission_kilopwr", "L3-DOMAIN-PROXY"),
    (53, 1, "P2", "P53", "ics-guard", "uhv_gis_switchgear", "L3-EMPIRICAL"),
    (54, 1, "P3", "P54", "ccsds-guard", "aerothermal_tps_sg", "L3-DOMAIN-PROXY"),
    (55, 3, "P2", "P55", "vision-guard", "saf_biorefinery", "L3-DOMAIN-PROXY"),
    (56, 1, "P2", "P56", "ccsds-guard", "cryo_electric_aviat", "L3-DOMAIN-PROXY"),
    (57, 0, "P3", "P57", "net-guard", "gravwave_cavity_lock", "L3-DOMAIN-PROXY"),
    (58, 2, "P2", "P58", "motion-guard", "icebreaker_gm_hull", "L3-DOMAIN-PROXY"),
    (59, 3, "P3", "P59", "ccsds-guard", "haps_solar_flutter", "L3-EMPIRICAL"),
    (60, 1, "P3", "P60", "ics-guard", "sco2_brayton_surge", "L3-EMPIRICAL"),
    (61, 0, "P3", "P61", "net-guard", "bell_chsh_entangle", "L3-DOMAIN-PROXY"),
    (62, 3, "P3", "P62", "ccsds-guard", "isru_soec_nernst", "L3-DOMAIN-PROXY"),
    (63, 3, "P3", "P63", "ccsds-guard", "telescope_cophasing", "L3-DOMAIN-PROXY"),
    (64, 3, "P2", "P64", "vision-guard", "vacuum_lyophilize", "L3-DOMAIN-PROXY"),
    (65, 1, "P2", "P65", "motion-guard", "submarine_cavitation", "L3-DOMAIN-PROXY"),
    (66, 0, "P3", "P66", "ccsds-guard", "cold_atom_gravimeter", "L3-DOMAIN-PROXY"),
    (67, 1, "P3", "P67", "ics-guard", "smes_quench_bridge", "L3-EMPIRICAL"),
    (68, 1, "P2", "P68", "ccsds-guard", "dircm_nfz_cone", "L3-DOMAIN-PROXY"),
    (69, 0, "P3", "P69", "net-guard", "pic_waveguide_cbf", "L3-DOMAIN-PROXY"),
    (70, 0, "P3", "P70", "net-guard", "qrng_min_entropy", "L3-EMPIRICAL"),
    (71, 0, "P3", "P71", "net-guard", "rydberg_rf_field", "L3-EMPIRICAL"),
    (72, 0, "P3", "P72", "ccsds-guard", "thz_ndt_skin", "L3-DOMAIN-PROXY"),
    (73, 0, "P3", "P73", "net-guard", "fso_turbulence_r0", "L3-EMPIRICAL"),
    (74, 4, "P3", "P74", "ics-guard", "msr_freeze_valve", "L3-DOMAIN-PROXY"),
    (75, 1, "P3", "P75", "ics-guard", "spallation_target", "L3-DOMAIN-PROXY"),
    (76, 1, "P3", "P76", "ics-guard", "icf_hohlraum_sym", "L3-DOMAIN-PROXY"),
    (77, 1, "P3", "P77", "ics-guard", "srf_cavity_lorentz", "L3-DOMAIN-PROXY"),
    (78, 3, "P2", "P78", "ics-guard", "spent_fuel_pool", "L3-EMPIRICAL"),
    (79, 4, "P3", "P79", "ccsds-guard", "halo_orbit_cr3bp", "L3-EMPIRICAL"),
    (80, 4, "P3", "P80", "ccsds-guard", "space_tether_modal", "L3-DOMAIN-PROXY"),
    (81, 4, "P3", "P81", "ccsds-guard", "aerocapture_corridor", "L3-EMPIRICAL"),
    (82, 4, "P3", "P82", "ccsds-guard", "idss_docking_lidar", "L3-EMPIRICAL"),
    (83, 4, "P3", "P83", "ccsds-guard", "hall_thruster_sep", "L3-EMPIRICAL"),
    (84, 2, "P3", "P84", "motion-guard", "hydrofoil_flap_cbf", "L3-DOMAIN-PROXY"),
    (85, 2, "P2", "P85", "motion-guard", "tbm_rankine_epb", "L3-DOMAIN-PROXY"),
    (86, 2, "P2", "P86", "motion-guard", "straddle_carrier_3d", "L3-DOMAIN-PROXY"),
    (87, 2, "P2", "P87", "motion-guard", "freight_ecp_brake", "L3-DOMAIN-PROXY"),
    (88, 4, "P3", "P88", "motion-guard", "vent_sampler_400c", "L3-DOMAIN-PROXY"),
    (89, 1, "P3", "P89", "motion-guard", "maglev_dq_phase", "L3-DOMAIN-PROXY"),
    (90, 4, "P2", "P90", "vision-guard", "viral_nanofilter", "L3-DOMAIN-PROXY"),
    (91, 4, "P2", "P91", "ics-guard", "dac_calciner_900c", "L3-DOMAIN-PROXY"),
    (92, 4, "P2", "P92", "vision-guard", "bsl4_neg_pressure", "L3-DOMAIN-PROXY"),
    (93, 4, "P2", "P93", "ics-guard", "grid_sector_coupled", "L3-EMPIRICAL"),
    (94, 3, "P2", "P94", "vision-guard", "cell_culture_incub", "L3-DOMAIN-PROXY"),
    (95, 2, "P2", "P95", "vision-guard", "cmp_preston_mrr", "L3-DOMAIN-PROXY"),
    (96, 2, "P2", "P96", "vision-guard", "ald_purge_nonoverlap", "L3-DOMAIN-PROXY"),
    (97, 0, "P3", "P97", "net-guard", "dilution_fridge_10mk", "L3-DOMAIN-PROXY"),
    (98, 1, "P2", "P98", "vision-guard", "exascale_chf_cooling", "L3-DOMAIN-PROXY"),
    (99, 1, "P3", "P99", "net-guard", "petawatt_wakefield", "L3-DOMAIN-PROXY"),
    (100, 2, "P1", "P100", "blackbox-sentinel", "cognitive_safety_gov", "L3-EMPIRICAL"),
]

LEGACY_MISMATCHES: list[dict[str, str]] = [
    {"legacy_file": "p12_ptp_jitter_ae.onnx", "legacy_label": "PTP Jitter (net)", "canonical_pillar_meaning": "P12: Neuromorphic LIF SNN Core"},
    {"legacy_file": "p24_uav_swarm_ae.onnx", "legacy_label": "UAV Swarm (aerospace)", "canonical_pillar_meaning": "P24: Hypersonic Scramjet Kantrowitz"},
    {"legacy_file": "p25_cobot_kinematics_ae.onnx", "legacy_label": "Cobot Kinematics (motion)", "canonical_pillar_meaning": "P25: High-Speed Rail ETCS Level 3"},
    {"legacy_file": "p31_nuclear_rod_ae.onnx", "legacy_label": "Nuclear Rod (ics)", "canonical_pillar_meaning": "P31: HVDC MMC/VSC Lyapunov"},
    {"legacy_file": "p37_bess_thermal_ae.onnx", "legacy_label": "BESS Thermal (ics)", "canonical_pillar_meaning": "P37: SMR Passive Decay-Heat"},
    {"legacy_file": "p40_orbital_cbf_ae.onnx", "legacy_label": "Orbital CBF (aerospace)", "canonical_pillar_meaning": "P40: Space Station ECLSS"},
    {"legacy_file": "p41_hvdc_synchro_ae.onnx", "legacy_label": "HVDC Synchro (ics)", "canonical_pillar_meaning": "P41: Bulk Power Black-Start Synchrocheck"},
    {"legacy_file": "p48_surgical_vision_ae.onnx", "legacy_label": "Surgical Vision (vision)", "canonical_pillar_meaning": "P48: Perfusion Bioreactor Monod"},
    {"legacy_file": "p74_turbine_thd_ae.onnx", "legacy_label": "Turbine THD (ics)", "canonical_pillar_meaning": "P74: Thorium MSR Freeze-Valve"},
    {"legacy_file": "p89_surgical_clamp_ae.onnx", "legacy_label": "Surgical Clamp (motion)", "canonical_pillar_meaning": "P89: 600 km/h Maglev dq-Phase"},
    {"legacy_file": "p92_cleanroom_vision_ae.onnx", "legacy_label": "Cleanroom Vision (vision)", "canonical_pillar_meaning": "P92: BSL-4 Negative Pressure Cascade"},
]


def log(msg: str) -> None:
    print(msg, flush=True)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def rss_mb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def parse_bool_label(raw: str) -> int:
    s = raw.strip().lower()
    if s in ("1", "true", "yes", "anomaly"):
        return 1
    if s in ("0", "false", "no", "nominal", ""):
        return 0
    try:
        return 1 if float(s) > 0.0 else 0
    except ValueError:
        return 0


def token_windows_to_32d(X_tok: np.ndarray) -> np.ndarray:
    xf = X_tok.astype(np.float32)
    denom = max(float(np.max(xf)), 1.0)
    scaled = xf / denom
    mean = np.mean(scaled, axis=1, keepdims=True)
    std = np.std(scaled, axis=1, keepdims=True)
    mn = np.min(scaled, axis=1, keepdims=True)
    mx = np.max(scaled, axis=1, keepdims=True)
    diffs = np.abs(np.diff(scaled, axis=1))
    dmean = np.mean(diffs, axis=1, keepdims=True)
    dmax = np.max(diffs, axis=1, keepdims=True)
    zero_frac = np.mean(xf == 0, axis=1, keepdims=True).astype(np.float32)
    uniq_ratio = np.array([len(set(row.tolist())) / float(len(row)) for row in X_tok], dtype=np.float32)[:, None]
    return np.concatenate([scaled, mean, std, mn, mx, dmean, dmax, zero_frac, uniq_ratio], axis=1)


def seq_to_32d(X_seq: np.ndarray) -> np.ndarray:
    mu = np.mean(X_seq, axis=1)
    sd = np.std(X_seq, axis=1)
    lo = np.min(X_seq, axis=1)
    hi = np.max(X_seq, axis=1)
    feat = np.concatenate([mu, sd, lo, hi], axis=1).astype(np.float32)
    if feat.shape[1] == 32:
        return feat
    idx = (np.arange(32) * max(1, feat.shape[1] // 32)) % feat.shape[1]
    return feat[:, idx].astype(np.float32)


def load_csv_matrix(path: Path, drop_first: int = 1, label_col: int | None = None) -> tuple[np.ndarray, np.ndarray | None]:
    rows: list[list[float]] = []
    labels: list[int] = []
    with path.open("r", encoding="utf-8", errors="replace", newline="") as f:
        reader = csv.reader(f)
        _header = next(reader, None)
        for r in reader:
            if not r:
                continue
            if label_col is not None:
                labels.append(parse_bool_label(r[label_col]))
            vals: list[float] = []
            for j, cell in enumerate(r):
                if j < drop_first or (label_col is not None and j == label_col):
                    continue
                try:
                    v = float(cell.strip())
                    if not np.isfinite(v):
                        v = 0.0
                except ValueError:
                    v = 0.0
                vals.append(v)
            rows.append(vals)
    X = np.asarray(rows, dtype=np.float32)
    y = np.asarray(labels, dtype=np.int64) if label_col is not None else None
    return X, y


def load_opssat_ad(path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Loads ESA OPSSAT-AD official engineered segments (2,123 rows -> 32-dim), honoring official train/test split."""
    tr_x, tr_y, te_x, te_y = [], [], [], []
    with path.open("r", encoding="utf-8", errors="replace", newline="") as f:
        reader = csv.reader(f)
        _hdr = next(reader, None)
        # cols: 0=segment, 1=anomaly, 2=train, 3=channel, 4..22=19 numeric features
        for r in reader:
            if len(r) < 23:
                continue
            anom = parse_bool_label(r[1])
            is_tr = parse_bool_label(r[2])
            base = []
            for c in r[4:23]:
                try:
                    v = float(c.strip())
                    if not np.isfinite(v):
                        v = 0.0
                except ValueError:
                    v = 0.0
                base.append(v)
            # 19 base + 13 deterministic nonlinear/ratio telemetry features = 32 dims
            sampling, duration, length, mean, var, std, kurt, skew, n_peaks, sm10, sm20, dp, d2p, dvar, d2var, gaps2, lenw, vd, vl = base
            extra = [
                float(np.log1p(abs(var))),
                float(np.log1p(abs(std))),
                float(abs(skew)),
                float(np.clip(kurt, -50.0, 50.0)),
                float(n_peaks / (abs(length) + 1.0)),
                float(dp / (abs(length) + 1.0)),
                float(d2p / (abs(length) + 1.0)),
                float(sm10 / (abs(n_peaks) + 1.0)),
                float(sm20 / (abs(n_peaks) + 1.0)),
                float(mean / (abs(std) + 1e-8)),
                float(duration / (abs(length) + 1.0)),
                float(np.log1p(abs(gaps2))),
                float(np.log1p(abs(dvar) + abs(d2var))),
            ]
            feat = [float(np.clip(v, -1e6, 1e6)) for v in (base + extra)]
            if is_tr == 1:
                tr_x.append(feat)
                tr_y.append(anom)
            else:
                te_x.append(feat)
                te_y.append(anom)
    X_all_tr = np.asarray(tr_x, dtype=np.float32)
    y_all_tr = np.asarray(tr_y, dtype=np.int64)
    X_te = np.asarray(te_x, dtype=np.float32)
    y_te = np.asarray(te_y, dtype=np.int64)
    # Deterministic stratified split inside official train split for cal (25%) vs tr (75%)
    rng = np.random.default_rng(12588359)
    idx_n = np.where(y_all_tr == 0)[0]
    idx_a = np.where(y_all_tr == 1)[0]
    rng.shuffle(idx_n)
    rng.shuffle(idx_a)
    cn = max(1, int(0.25 * len(idx_n)))
    ca = max(1, int(0.25 * len(idx_a)))
    cal_idx = np.sort(np.concatenate([idx_n[:cn], idx_a[:ca]]))
    tr_idx = np.sort(np.concatenate([idx_n[cn:], idx_a[ca:]]))
    return X_all_tr[tr_idx], y_all_tr[tr_idx], X_all_tr[cal_idx], y_all_tr[cal_idx], X_te, y_te


def load_all_datasets() -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]:
    datasets: dict[str, dict[str, Any]] = {}
    provenance: list[dict[str, Any]] = []

    def reg(key: str, path: Path, x_tr: np.ndarray, y_tr: np.ndarray,
            x_cal: np.ndarray, y_cal: np.ndarray, x_te: np.ndarray, y_te: np.ndarray,
            source_desc: str, domain_tag: str, preserve_temporal_te: bool = False) -> None:
        rng = np.random.default_rng(20261227)
        if x_tr.shape[0] > 20000:
            sel = np.sort(rng.choice(x_tr.shape[0], 20000, replace=False))
            x_tr, y_tr = x_tr[sel], y_tr[sel]
        if x_cal.shape[0] > 8000:
            if preserve_temporal_te:
                x_cal, y_cal = x_cal[:: max(1, len(x_cal) // 8000)][:8000], y_cal[:: max(1, len(y_cal) // 8000)][:8000]
            else:
                sel = np.sort(rng.choice(x_cal.shape[0], 8000, replace=False))
                x_cal, y_cal = x_cal[sel], y_cal[sel]
        if x_te.shape[0] > 10000:
            if preserve_temporal_te:
                step = max(1, len(x_te) // 10000)
                x_te, y_te = x_te[::step][:10000], y_te[::step][:10000]
            else:
                sel = np.sort(rng.choice(x_te.shape[0], 10000, replace=False))
                x_te, y_te = x_te[sel], y_te[sel]
        datasets[key] = {
            "X_tr": np.nan_to_num(x_tr.astype(np.float32), nan=0.0, posinf=0.0, neginf=0.0),
            "y_tr": (y_tr > 0).astype(np.int64),
            "X_cal": np.nan_to_num(x_cal.astype(np.float32), nan=0.0, posinf=0.0, neginf=0.0),
            "y_cal": (y_cal > 0).astype(np.int64),
            "X_te": np.nan_to_num(x_te.astype(np.float32), nan=0.0, posinf=0.0, neginf=0.0),
            "y_te": (y_te > 0).astype(np.int64),
            "domain": domain_tag,
            "source": source_desc,
        }
        provenance.append({
            "key": key,
            "domain": domain_tag,
            "source": source_desc,
            "path": str(path),
            "bytes": path.stat().st_size,
            "sha256": sha256_file(path),
            "dim": int(x_tr.shape[1]),
            "n_tr": int(x_tr.shape[0]),
            "n_tr_anom": int(np.sum(y_tr > 0)),
            "n_cal": int(x_cal.shape[0]),
            "n_cal_anom": int(np.sum(y_cal > 0)),
            "n_te": int(x_te.shape[0]),
            "n_te_anom": int(np.sum(y_te > 0)),
        })
        log(f"  [LOAD] {key:18s} dim={x_tr.shape[1]:3d} tr={x_tr.shape[0]:5d}(+{int(np.sum(y_tr>0)):4d}) cal={x_cal.shape[0]:4d}(+{int(np.sum(y_cal>0)):4d}) te={x_te.shape[0]:5d}(+{int(np.sum(y_te>0)):4d})")

    p = WORKBENCH / "same_machine_realtime_xai_benchmark/data/xai_cache/hai_86ch_xai.npz"
    with np.load(p, allow_pickle=False) as z:
        reg("hai_86ch", p, z["X_tr"], z["y_tr"], z["X_cal"], z["y_cal"], z["X_te"], z["y_te"],
            "HAI 23.05 ICS/SCADA (86-ch)", "ics")

    p = WORKBENCH / "same_machine_realtime_xai_benchmark/data/xai_cache/electron_111ch_xai.npz"
    with np.load(p, allow_pickle=False) as z:
        reg("electron_111ch", p, z["X_tr"], z["y_tr"], z["X_cal"], z["y_cal"], z["X_te"], z["y_te"],
            "UOWM ELECTRON IEC-104 Substation (111-ch)", "ics")

    p = WORKBENCH / "same_machine_realtime_xai_benchmark/data/xai_cache/industrial_570ch_xai.npz"
    with np.load(p, allow_pickle=False) as z:
        reg("industrial_570ch", p, z["X_tr"], z["y_tr"], z["X_cal"], z["y_cal"], z["X_te"], z["y_te"],
            "Industrial Multi-Sensor (570-ch)", "ics")

    p3 = WORKBENCH / "same_machine_public_benchmark/data/batadal/BATADAL_dataset03.csv"
    p4 = WORKBENCH / "same_machine_public_benchmark/data/batadal/BATADAL_dataset04.csv"
    Xb3, yb3 = load_csv_matrix(p3, drop_first=1, label_col=44)
    Xb4, yb4 = load_csv_matrix(p4, drop_first=1, label_col=44)
    assert yb3 is not None and yb4 is not None
    mid = len(Xb4) // 2
    reg("batadal", p4, Xb3, yb3, Xb4[:mid], yb4[:mid], Xb4[mid:], yb4[mid:],
        "BATADAL C-Town Water SCADA (43-ch)", "ics")

    # FIXED NASA MSL: parse string booleans ('False'/'True') explicitly!
    pm_tr = WORKBENCH / "project5_aerospace_robotics_benchmark/data/nasa_msl/MSL_train.csv"
    pm_te = WORKBENCH / "project5_aerospace_robotics_benchmark/data/nasa_msl/MSL_test.csv"
    pm_lb = WORKBENCH / "project5_aerospace_robotics_benchmark/data/nasa_msl/MSL_test_label.csv"
    Xm_tr, _ = load_csv_matrix(pm_tr, drop_first=0, label_col=None)
    Xm_te, _ = load_csv_matrix(pm_te, drop_first=0, label_col=None)
    with pm_lb.open("r", encoding="utf-8") as f:
        lbl_lines = [line.strip() for line in f if line.strip()]
    # Skip header '0' row
    ym_te = np.asarray([parse_bool_label(v) for v in lbl_lines[1:]], dtype=np.int64)
    n_min = min(len(Xm_te), len(ym_te))
    Xm_te, ym_te = Xm_te[:n_min], ym_te[:n_min]
    cal_end = int(n_min * 0.35)
    reg("nasa_msl", pm_te, Xm_tr, np.zeros(len(Xm_tr), dtype=np.int64),
        Xm_te[:cal_end], ym_te[:cal_end], Xm_te[cal_end:], ym_te[cal_end:],
        "NASA MSL Rover Telemetry (55-ch, bool labels fixed)", "aerospace", preserve_temporal_te=True)

    # NEW ESA OPSSAT-AD (Zenodo 10.5281/zenodo.12588359, CC-BY-4.0)
    po = OPEN_DS_DIR / "opssat_ad_dataset.csv"
    Xo_tr, yo_tr, Xo_cal, yo_cal, Xo_te, yo_te = load_opssat_ad(po)
    reg("opssat_ad", po, Xo_tr, yo_tr, Xo_cal, yo_cal, Xo_te, yo_te,
        "ESA OPSSAT-AD CubeSat Telemetry (doi:10.5281/zenodo.12588359, 19->32d)", "aerospace")

    p = WORKBENCH / "same_machine_kernel_ebpf_benchmark/data/beth_cache/beth_w16.npz"
    with np.load(p, allow_pickle=False) as z:
        reg("beth_ebpf", p, seq_to_32d(z["X_tr"]), z["y_tr"], seq_to_32d(z["X_cal"]), z["y_cal"],
            seq_to_32d(z["X_te"]), z["y_te"], "BETH eBPF Kernel Telemetry (16x8->32d)", "net")

    p = WORKBENCH / "same_machine_realtime_xai_benchmark/data/xai_cache/bgl_128ch_xai.npz"
    with np.load(p, allow_pickle=False) as z:
        reg("bgl_128ch", p, z["X_tr"], z["y_tr"], z["X_cal"], z["y_cal"], z["X_te"], z["y_te"],
            "Loghub BGL Supercomputer Logs (128-ch)", "net")

    p = WORKBENCH / "same_machine_soc_siem_benchmark/data/parsed_cache/hdfs_80000_w24.npz"
    with np.load(p, allow_pickle=False) as z:
        rng = np.random.default_rng(77)
        ti = np.sort(rng.choice(len(z["X_tr"]), min(16000, len(z["X_tr"])), replace=False))
        ci = np.sort(rng.choice(len(z["X_cal"]), min(5000, len(z["X_cal"])), replace=False))
        ei = np.sort(rng.choice(len(z["X_te"]), min(8000, len(z["X_te"])), replace=False))
        reg("hdfs_v1", p, token_windows_to_32d(z["X_tr"][ti]), z["y_tr"][ti],
            token_windows_to_32d(z["X_cal"][ci]), z["y_cal"][ci],
            token_windows_to_32d(z["X_te"][ei]), z["y_te"][ei],
            "Loghub HDFS v1 Log Windows (24-tok->32d)", "net")

    p = WORKBENCH / "same_machine_wifi_csi_health_benchmark/data/csi_cache/zenodo_64sub_w16.npz"
    with np.load(p, allow_pickle=False) as z:
        reg("wifi_csi_64", p, seq_to_32d(z["X_tr"]), z["y_tr"], seq_to_32d(z["X_cal"]), z["y_cal"],
            seq_to_32d(z["X_te"]), z["y_te"], "Zenodo WiFi CSI 64-Subcarrier (16x64->32d)", "motion")

    pg_tr = WORKBENCH / "same_machine_genai_guardrail_benchmark/data/coupled_benchmark/train_cal_coupled.npz"
    pg_r1 = WORKBENCH / "same_machine_genai_guardrail_benchmark/data/coupled_benchmark/R1_Direct_Jailbreak_Override.npz"
    pg_r4 = WORKBENCH / "same_machine_genai_guardrail_benchmark/data/coupled_benchmark/R4_MultiTurn_Boiling_Frog_Drift.npz"
    pg_r6 = WORKBENCH / "same_machine_genai_guardrail_benchmark/data/coupled_benchmark/R6_Benign_High_Trigger_NotInject.npz"
    with np.load(pg_tr, allow_pickle=False) as z0, \
         np.load(pg_r1, allow_pickle=False) as z1, \
         np.load(pg_r4, allow_pickle=False) as z4, \
         np.load(pg_r6, allow_pickle=False) as z6:
        Xte_g = np.concatenate([z1["Xs"], z4["Xs"], z6["Xs"]], axis=0)
        yte_g = np.concatenate([z1["Yb"], z4["Yb"], z6["Yb"]], axis=0)
        reg("genai_coupled", pg_tr, z0["Xs_tr"], z0["Yb_tr"], z0["Xs_cal"], z0["Yb_cal"],
            Xte_g, yte_g, "Coupled GenAI Guardrail R1/R4/R6 (32-ch)", "core")

    return datasets, provenance


def pick_dataset_for_pillar(pid: int, host: str) -> str:
    if pid in (50, 100):
        return "genai_coupled"
    if host == "ics-guard":
        return ["hai_86ch", "electron_111ch", "batadal", "industrial_570ch"][pid % 4]
    if host == "ccsds-guard":
        return ["nasa_msl", "opssat_ad", "industrial_570ch"][pid % 3]
    if host == "net-guard":
        return ["beth_ebpf", "bgl_128ch", "hdfs_v1"][pid % 3]
    if host == "motion-guard":
        return "wifi_csi_64" if (pid % 3 != 0) else "industrial_570ch"
    if host == "vision-guard":
        return ["industrial_570ch", "hai_86ch", "wifi_csi_64"][pid % 3]
    return ["beth_ebpf", "bgl_128ch", "hdfs_v1", "genai_coupled"][pid % 4]


def select_active_32_channels(X_tr_norm: np.ndarray, pid: int) -> np.ndarray:
    """Variance-aware channel selection strictly on normal training rows (zero leakage)."""
    d = X_tr_norm.shape[1]
    rng = np.random.default_rng(10000 + pid)
    if d == 32:
        return rng.permutation(32)
    stds = np.std(X_tr_norm, axis=0)
    active = np.where(stds >= 1e-5)[0]
    if len(active) < 32:
        # Take all active channels plus highest-variance remaining
        order = np.argsort(-stds)
        return np.sort(order[:32])
    # Sample from top 75% most-active channels to eliminate dead-zero sparse slices
    n_pool = max(32, int(len(active) * 0.75))
    top_pool = active[np.argsort(-stds[active])[:n_pool]]
    return np.sort(rng.choice(top_pool, 32, replace=False))


def fit_scaler(X_tr_norm: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    mu = np.mean(X_tr_norm, axis=0).astype(np.float32)
    sd = np.std(X_tr_norm, axis=0).astype(np.float32)
    sd = np.where(sd < 1e-5, 1.0, sd).astype(np.float32)
    return mu, sd


def apply_scaler(X: np.ndarray, mu: np.ndarray, sd: np.ndarray) -> np.ndarray:
    return np.clip((X - mu) / sd, -8.0, 8.0).astype(np.float32)


class CalibratedAutoencoder32(nn.Module):
    def __init__(self, hidden: int = 24, latent: int = 10) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(32, hidden),
            nn.LeakyReLU(0.1),
            nn.Linear(hidden, latent),
            nn.LeakyReLU(0.1),
            nn.Linear(latent, hidden),
            nn.LeakyReLU(0.1),
            nn.Linear(hidden, 32),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


def compute_ece(y_true: np.ndarray, probs: np.ndarray, n_bins: int = 10) -> float:
    probs = np.clip(probs, 0.0, 1.0)
    bins = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    n = float(len(y_true))
    for i in range(n_bins):
        lo, hi = bins[i], bins[i + 1]
        mask = (probs >= lo) & (probs < hi if i < n_bins - 1 else probs <= hi)
        if np.any(mask):
            ece += (float(np.sum(mask)) / n) * abs(float(np.mean(y_true[mask])) - float(np.mean(probs[mask])))
    return round(float(ece), 6)


def fpr_at_95_tpr(y_true: np.ndarray, scores: np.ndarray) -> float:
    if len(np.unique(y_true)) < 2:
        return float("nan")
    fpr, tpr, _ = roc_curve(y_true, scores)
    idx = min(int(np.searchsorted(tpr, 0.95, side="left")), len(fpr) - 1)
    return round(float(fpr[idx]), 6)


def eval_scores(y_true: np.ndarray, score: np.ndarray, prob: np.ndarray, thr: float) -> dict[str, Any]:
    if len(np.unique(y_true)) < 2:
        return {"auroc": None, "pr_auc": None, "f1": None, "precision": None, "recall": None, "fpr95": None, "ece": None}
    pred = (score > thr).astype(np.int64)
    return {
        "auroc": round(float(roc_auc_score(y_true, score)), 5),
        "pr_auc": round(float(average_precision_score(y_true, score)), 5),
        "f1": round(float(f1_score(y_true, pred, zero_division=0)), 5),
        "precision": round(float(precision_score(y_true, pred, zero_division=0)), 5),
        "recall": round(float(recall_score(y_true, pred, zero_division=0)), 5),
        "fpr95": fpr_at_95_tpr(y_true, score),
        "ece": compute_ece(y_true, prob),
    }


def rmse_torch(model: nn.Module, x: torch.Tensor) -> torch.Tensor:
    return torch.sqrt(torch.mean((x - model(x)) ** 2, dim=1) + 1e-12)


def attack_fgsm_evasion(model: nn.Module, X_te: np.ndarray, y_te: np.ndarray, eps: float) -> np.ndarray:
    X_adv = X_te.copy()
    anom_idx = np.where(y_te == 1)[0]
    if len(anom_idx) == 0:
        return X_adv
    xt = torch.from_numpy(X_adv[anom_idx]).clone().detach().requires_grad_(True)
    loss = rmse_torch(model, xt).sum()
    model.zero_grad()
    loss.backward()
    assert xt.grad is not None
    X_adv[anom_idx] = np.clip((xt - eps * xt.grad.sign()).detach().numpy(), -8.0, 8.0)
    return X_adv.astype(np.float32)


def attack_pgd_evasion(model: nn.Module, X_te: np.ndarray, y_te: np.ndarray,
                       eps: float = 0.15, alpha: float = 0.03, steps: int = 10) -> np.ndarray:
    X_adv = X_te.copy()
    anom_idx = np.where(y_te == 1)[0]
    if len(anom_idx) == 0:
        return X_adv
    x0 = torch.from_numpy(X_adv[anom_idx]).clone().detach()
    xt = x0.clone().detach()
    for _ in range(steps):
        xt.requires_grad_(True)
        loss = rmse_torch(model, xt).sum()
        model.zero_grad()
        loss.backward()
        assert xt.grad is not None
        with torch.no_grad():
            xt = torch.clamp(xt - alpha * xt.grad.sign(), x0 - eps, x0 + eps)
            xt = torch.clamp(xt, -8.0, 8.0)
    X_adv[anom_idx] = xt.detach().numpy()
    return X_adv.astype(np.float32)


def train_one_pillar(
    spec: tuple[int, int, str, str, str, str, str],
    ds: dict[str, Any],
    ds_key: str,
    ov_core: ov.Core,
    deep_bench: bool,
) -> tuple[dict[str, Any], dict[str, Any] | None, dict[str, Any] | None, dict[str, Any] | None]:
    pid, tier, prio, code, host, short_name, maturity = spec
    seed = 202600 + pid
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)

    y_tr, y_cal, y_te = ds["y_tr"], ds["y_cal"], ds["y_te"]
    norm_mask = (y_tr == 0)
    X_tr_n_full = ds["X_tr"][norm_mask] if np.sum(norm_mask) >= 64 else ds["X_tr"]

    # Variance-aware active channel selection fit strictly on normal training rows
    sel_cols = select_active_32_channels(X_tr_n_full, pid)
    X_tr_n_raw = X_tr_n_full[:, sel_cols]
    X_tr_all_raw = ds["X_tr"][:, sel_cols]
    X_cal_raw = ds["X_cal"][:, sel_cols]
    X_te_raw = ds["X_te"][:, sel_cols]

    mu, sd = fit_scaler(X_tr_n_raw)
    X_tr_norm = apply_scaler(X_tr_n_raw, mu, sd)
    X_tr_all = apply_scaler(X_tr_all_raw, mu, sd)
    X_cal = apply_scaler(X_cal_raw, mu, sd)
    X_te = apply_scaler(X_te_raw, mu, sd)

    if len(X_tr_norm) > 12000:
        X_tr_fit = X_tr_norm[rng.choice(len(X_tr_norm), 12000, replace=False)]
    else:
        X_tr_fit = X_tr_norm

    model = CalibratedAutoencoder32(hidden=24, latent=10)
    opt = torch.optim.Adam(model.parameters(), lr=3e-3, weight_decay=1e-4)
    loss_fn = nn.MSELoss()

    t_train0 = time.perf_counter()
    ds_t = torch.from_numpy(X_tr_fit)
    model.train()
    epochs = 28 if deep_bench else 16
    bs = 256
    for _ in range(epochs):
        perm = torch.randperm(ds_t.size(0))
        for s in range(0, ds_t.size(0), bs):
            xb = ds_t[perm[s : s + bs]]
            opt.zero_grad()
            loss = loss_fn(model(xb), xb)
            loss.backward()
            opt.step()
    train_s = time.perf_counter() - t_train0
    model.eval()

    MODEL_OUT_DIR.mkdir(parents=True, exist_ok=True)
    fname = f"{code.lower()}_{short_name}_real_ae.onnx"
    out_path = MODEL_OUT_DIR / fname
    dummy = torch.zeros((1, 32), dtype=torch.float32)
    try:
        torch.onnx.export(
            model, dummy, str(out_path),
            input_names=["input"], output_names=["reconstructed"],
            opset_version=17, do_constant_folding=True, dynamo=False,
        )
    except TypeError:
        torch.onnx.export(
            model, dummy, str(out_path),
            input_names=["input"], output_names=["reconstructed"],
            opset_version=17, do_constant_folding=True,
        )
    om = onnx.load(str(out_path))
    onnx.checker.check_model(om)
    onnx.save_model(om, str(out_path), save_as_external_data=False)

    ort_sess = ort.InferenceSession(str(out_path), providers=["CPUExecutionProvider"])
    in_name, out_name = ort_sess.get_inputs()[0].name, ort_sess.get_outputs()[0].name
    ov_compiled = ov_core.compile_model(str(out_path), "CPU")
    ov_out_port = ov_compiled.output(0)

    sample_probe = X_te[:1]
    ort_probe = ort_sess.run([out_name], {in_name: sample_probe})[0]
    ov_probe = ov_compiled(sample_probe)[ov_out_port]
    max_ov_ort_diff = float(np.max(np.abs(ov_probe - ort_probe)))

    with torch.no_grad():
        s_cal = rmse_torch(model, torch.from_numpy(X_cal)).numpy()
        s_te = rmse_torch(model, torch.from_numpy(X_te)).numpy()
        s_tr_n = rmse_torch(model, torch.from_numpy(X_tr_fit[:2000])).numpy()

    lo_s, hi_s = float(np.percentile(s_cal, 5)), float(np.percentile(s_cal, 95))
    raw_prob_te = np.clip((s_te - lo_s) / max(hi_s - lo_s, 1e-6), 0.0, 1.0)
    raw_auroc = round(float(roc_auc_score(y_te, s_te)), 5) if len(np.unique(y_te)) > 1 else None
    ece_uncal = compute_ece(y_te, raw_prob_te) if len(np.unique(y_te)) > 1 else None

    platt = None
    platt_sign = 1
    if len(np.unique(y_cal)) > 1:
        platt = LogisticRegression(solver="lbfgs")
        platt.fit(s_cal[:, None], y_cal)
        platt_sign = -1 if float(platt.coef_[0, 0]) < 0.0 else 1
        prob_cal_te = platt.predict_proba(s_te[:, None])[:, 1]
        p_cal = platt.predict_proba(s_cal[:, None])[:, 1]
        # Threshold optimized strictly on calibration probabilities (zero test leakage!)
        best_f1, p_thr = -1.0, 0.5
        for cand in np.linspace(0.05, 0.95, 37):
            f1c = float(f1_score(y_cal, (p_cal > cand).astype(np.int64), zero_division=0))
            if f1c > best_f1:
                best_f1, p_thr = f1c, float(cand)
        cal_mode = "platt_neg_slope_cal" if platt_sign < 0 else "platt_pos_slope_cal"
        clean_m = eval_scores(y_te, prob_cal_te, prob_cal_te, p_thr)
        thr_save = round(p_thr, 6)
    else:
        prob_cal_te = raw_prob_te
        thr = float(np.quantile(s_tr_n, 0.98))
        cal_mode = "q98_normal_fallback"
        clean_m = eval_scores(y_te, s_te, raw_prob_te, thr)
        thr_save = round(thr, 6)

    stage1_rec: dict[str, Any] = {
        "pillar": code,
        "id": pid,
        "tier": tier,
        "priority": prio,
        "host_layer": host,
        "model_file": fname,
        "bytes": out_path.stat().st_size,
        "dataset_key": ds_key,
        "maturity": maturity,
        "train_seconds": round(train_s, 3),
        "threshold": thr_save,
        "calibration_mode": cal_mode,
        "platt_sign_from_cal": platt_sign,
        "raw_rmse_auroc": raw_auroc,
        "ece_before_cal": ece_uncal,
        "ece_after_cal": clean_m["ece"],
        "max_ov_ort_diff": round(max_ov_ort_diff, 8),
        "clean_metrics": clean_m,
        "status": "PASS" if (max_ov_ort_diff < 1e-4 and out_path.exists()) else "FAIL",
    }

    if not deep_bench:
        return stage1_rec, None, None, None

    # ---- STAGE 2: Stress, Drift, Dropout, FGSM(0.05/0.15) & PGD-10 ----
    n_s = min(4000, len(X_te))
    Xs, ys = X_te[:n_s], y_te[:n_s]

    def score_arr(Xp: np.ndarray) -> dict[str, Any]:
        with torch.no_grad():
            sp = rmse_torch(model, torch.from_numpy(Xp)).numpy()
        if platt is not None:
            pp = platt.predict_proba(sp[:, None])[:, 1]
            return eval_scores(ys, pp, pp, thr_save)
        pp = np.clip((sp - lo_s) / max(hi_s - lo_s, 1e-6), 0.0, 1.0)
        return eval_scores(ys, sp, pp, thr_save)

    stage2_rec: dict[str, Any] = {
        "pillar": code,
        "dataset_key": ds_key,
        "host_layer": host,
        "maturity": maturity,
        "n_eval": n_s,
        "clean": score_arr(Xs),
        "noise_sigma_0_25": score_arr(Xs + rng.normal(0.0, 0.25, Xs.shape).astype(np.float32)),
        "noise_sigma_0_50": score_arr(Xs + rng.normal(0.0, 0.50, Xs.shape).astype(np.float32)),
        "concept_drift_0_35": score_arr(np.clip(Xs + np.linspace(0.0, 0.35, n_s, dtype=np.float32)[:, None], -8.0, 8.0)),
        "channel_dropout_20pct": score_arr(Xs * (rng.random(Xs.shape) >= 0.20).astype(np.float32)),
        "fgsm_evasion_eps_0_05": score_arr(attack_fgsm_evasion(model, Xs, ys, eps=0.05)),
        "fgsm_evasion_eps_0_15": score_arr(attack_fgsm_evasion(model, Xs, ys, eps=0.15)),
        "pgd10_evasion_eps_0_15": score_arr(attack_pgd_evasion(model, Xs, ys, eps=0.15, alpha=0.03, steps=10)),
    }

    # ---- STAGE 3: L2-only vs L2+L3 Ablation + ORT/OpenVINO Latency + Legacy Audit ----
    l2_max_te = np.max(np.abs(X_te), axis=1)
    l2_norm_cal = np.linalg.norm(X_cal, axis=1)
    l2_norm_te = np.linalg.norm(X_te, axis=1)
    l2_max_thr = float(np.quantile(np.max(np.abs(X_tr_fit), axis=1), 0.99))
    l2_norm_thr = float(np.quantile(np.linalg.norm(X_tr_fit, axis=1), 0.99))

    s_cal_dir = platt_sign * s_cal
    s_te_dir = platt_sign * s_te
    mu_l2, sd_l2 = float(np.mean(l2_norm_cal)), max(float(np.std(l2_norm_cal)), 1e-6)
    mu_l3, sd_l3 = float(np.mean(s_cal_dir)), max(float(np.std(s_cal_dir)), 1e-6)
    fused_cal = 0.5 * ((l2_norm_cal - mu_l2) / sd_l2) + 0.5 * ((s_cal_dir - mu_l3) / sd_l3)
    fused_te = 0.5 * ((l2_norm_te - mu_l2) / sd_l2) + 0.5 * ((s_te_dir - mu_l3) / sd_l3)
    fused_thr = float(np.quantile(fused_cal, 0.90))
    if len(np.unique(y_cal)) > 1:
        f_best = -1.0
        for q in np.linspace(0.05, 0.95, 37):
            c = float(np.quantile(fused_cal, q))
            fv = float(f1_score(y_cal, (fused_cal > c).astype(np.int64), zero_division=0))
            if fv > f_best:
                f_best, fused_thr = fv, c

    lat_ort, lat_ov = [], []
    n_lat = min(500, len(X_te))
    for k in range(n_lat):
        x1 = X_te[k : k + 1]
        t0 = time.perf_counter_ns()
        _ = ort_sess.run([out_name], {in_name: x1})
        lat_ort.append((time.perf_counter_ns() - t0) / 1000.0)
        t1 = time.perf_counter_ns()
        _ = ov_compiled(x1)
        lat_ov.append((time.perf_counter_ns() - t1) / 1000.0)

    def pcts(arr: list[float]) -> dict[str, float]:
        a = np.asarray(arr, dtype=np.float64)
        return {
            "mean_us": round(float(np.mean(a)), 2),
            "p50_us": round(float(np.percentile(a, 50)), 2),
            "p95_us": round(float(np.percentile(a, 95)), 2),
            "p99_us": round(float(np.percentile(a, 99)), 2),
        }

    legacy_audit: dict[str, Any] | None = None
    legacy_cands = sorted(LEGACY_MODEL_DIR.glob(f"{code.lower()}_*_ae.onnx"))
    if legacy_cands:
        lp = legacy_cands[0]
        try:
            lsess = ort.InferenceSession(str(lp), providers=["CPUExecutionProvider"])
            lin, lout = lsess.get_inputs()[0].name, lsess.get_outputs()[0].name
            ls_te = np.array([
                float(np.sqrt(np.mean((X_te[k : k + 1] - lsess.run([lout], {lin: X_te[k : k + 1]})[0]) ** 2)))
                for k in range(min(2000, len(X_te)))
            ], dtype=np.float32)
            ly = y_te[: len(ls_te)]
            legacy_audit = {
                "legacy_file": lp.name,
                "real_auroc": round(float(roc_auc_score(ly, ls_te)), 5) if len(np.unique(ly)) > 1 else None,
                "real_pr_auc": round(float(average_precision_score(ly, ls_te)), 5) if len(np.unique(ly)) > 1 else None,
            }
        except Exception as exc:
            legacy_audit = {"legacy_file": lp.name, "error": str(exc)}

    stage3_rec: dict[str, Any] = {
        "pillar": code,
        "dataset_key": ds_key,
        "host_layer": host,
        "maturity": maturity,
        "without_l3_trivial_max_z": eval_scores(y_te, l2_max_te, np.clip(l2_max_te / 8.0, 0.0, 1.0), l2_max_thr),
        "without_l3_norm_z": eval_scores(y_te, l2_norm_te, np.clip(l2_norm_te / 25.0, 0.0, 1.0), l2_norm_thr),
        "with_l3_ae_calibrated": clean_m,
        "with_l2_plus_l3_fused": eval_scores(y_te, fused_te, np.clip(1.0 / (1.0 + np.exp(-fused_te)), 0.0, 1.0), fused_thr),
        "ort_latency_us": pcts(lat_ort),
        "openvino_latency_us": pcts(lat_ov),
        "legacy_synthetic_audit": legacy_audit,
        "rss_mb": round(rss_mb(), 1),
    }

    # ---- STAGE 4: External World ML Baselines on Identical Split ----
    sub_tr = min(8000, len(X_tr_all))
    ti = rng.choice(len(X_tr_all), sub_tr, replace=False) if len(X_tr_all) > sub_tr else np.arange(len(X_tr_all))
    Xb_tr, yb_tr = X_tr_all[ti], y_tr[ti]

    iso = IsolationForest(n_estimators=100, random_state=seed, n_jobs=4)
    iso.fit(X_tr_fit[: min(6000, len(X_tr_fit))])
    s_iso = -iso.decision_function(X_te)
    iso_m = eval_scores(y_te, s_iso, np.clip((s_iso - np.min(s_iso)) / max(np.ptp(s_iso), 1e-6), 0.0, 1.0),
                        float(np.quantile(-iso.decision_function(X_cal), 0.90)))

    pca = PCA(n_components=10, random_state=seed)
    pca.fit(X_tr_fit[: min(6000, len(X_tr_fit))])
    s_pca = np.sqrt(np.mean((X_te - pca.inverse_transform(pca.transform(X_te))) ** 2, axis=1))
    pca_cal = np.sqrt(np.mean((X_cal - pca.inverse_transform(pca.transform(X_cal))) ** 2, axis=1))
    pca_m = eval_scores(y_te, s_pca, np.clip(s_pca / max(float(np.percentile(pca_cal, 99)), 1e-6), 0.0, 1.0),
                        float(np.quantile(pca_cal, 0.90)))

    hgb_m: dict[str, Any] = {"status": "UNAVAILABLE_SINGLE_CLASS_TRAIN"}
    rf_m: dict[str, Any] = {"status": "UNAVAILABLE_SINGLE_CLASS_TRAIN"}
    if len(np.unique(yb_tr)) > 1:
        hgb = HistGradientBoostingClassifier(max_depth=6, max_iter=120, random_state=seed)
        hgb.fit(Xb_tr, yb_tr)
        p_hgb = hgb.predict_proba(X_te)[:, 1]
        hgb_m = eval_scores(y_te, p_hgb, p_hgb, 0.5)

        rf = RandomForestClassifier(n_estimators=100, max_depth=12, random_state=seed, n_jobs=4)
        rf.fit(Xb_tr, yb_tr)
        p_rf = rf.predict_proba(X_te)[:, 1]
        rf_m = eval_scores(y_te, p_rf, p_rf, 0.5)

    stage4_rec: dict[str, Any] = {
        "pillar": code,
        "dataset_key": ds_key,
        "host_layer": host,
        "maturity": maturity,
        "l3_ae_calibrated": clean_m,
        "external_isolation_forest_unsup": iso_m,
        "external_pca_recon_unsup": pca_m,
        "external_hist_gbdt_sup_ceiling": hgb_m,
        "external_random_forest_sup_ceiling": rf_m,
    }

    return stage1_rec, stage2_rec, stage3_rec, stage4_rec


def main() -> int:
    t_start = time.perf_counter()
    # Non-destructively archive v1 JSON ledgers if present
    if JSON_OUT_DIR.exists() and any(JSON_OUT_DIR.glob("*.json")) and not V1_ARCHIVE_DIR.exists():
        shutil.copytree(JSON_OUT_DIR, V1_ARCHIVE_DIR)
        log(f"=== Archived v1 JSON ledgers non-destructively to {V1_ARCHIVE_DIR} ===")

    JSON_OUT_DIR.mkdir(parents=True, exist_ok=True)
    MODEL_OUT_DIR.mkdir(parents=True, exist_ok=True)

    log("=== PAPER B v2: Loading 11 Verified Real Public Datasets (Zero Network) ===")
    datasets, provenance = load_all_datasets()

    # Deep-bench set guaranteeing ALL 11/11 datasets + legacy synthetic audits (P25, P31, P40, P41)
    deep_pillars = {1, 2, 4, 25, 29, 31, 34, 40, 41, 49, 50, 70, 71, 100}
    covered_keys = {pick_dataset_for_pillar(pid, spec[4]) for spec in CANONICAL_PILLARS for pid in [spec[0]] if pid in deep_pillars}
    for spec in CANONICAL_PILLARS:
        pid, _, _, _, host, _, _ = spec
        dk = pick_dataset_for_pillar(pid, host)
        if dk not in covered_keys:
            deep_pillars.add(pid)
            covered_keys.add(dk)

    host_counts: dict[str, int] = {}
    maturity_counts: dict[str, int] = {}
    pillar_map = []
    for spec in CANONICAL_PILLARS:
        pid, tier, prio, code, host, sname, mat = spec
        dk = pick_dataset_for_pillar(pid, host)
        host_counts[host] = host_counts.get(host, 0) + 1
        maturity_counts[mat] = maturity_counts.get(mat, 0) + 1
        pillar_map.append({
            "id": pid, "code": code, "tier": tier, "priority": prio,
            "host_layer": host, "short_name": sname, "dataset_key": dk, "maturity": mat,
            "deep_stress_and_baselines": pid in deep_pillars,
        })

    stage0 = {
        "suite": "paper-b-v2-stage0-pillar-and-dataset-ledger",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "author": "Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran",
        "total_pillars": len(CANONICAL_PILLARS),
        "total_datasets": len(provenance),
        "host_counts": host_counts,
        "maturity_counts": maturity_counts,
        "legacy_id_mismatches_documented": LEGACY_MISMATCHES,
        "datasets_provenance": provenance,
        "pillars": pillar_map,
    }
    (JSON_OUT_DIR / "stage0_pillar_and_dataset_ledger.json").write_text(json.dumps(stage0, indent=2), encoding="utf-8")
    log(f"=== Stage 0 sealed: {len(CANONICAL_PILLARS)} pillars | {len(provenance)} real datasets | maturity={maturity_counts} ===")

    ov_core = ov.Core()
    stage1_list, stage2_list, stage3_list, stage4_list = [], [], [], []
    log(f"\n=== PAPER B v2: Training & Verifying 100/100 Canonical Pillars (deep_bench={len(deep_pillars)}) ===")
    for spec in CANONICAL_PILLARS:
        pid, _, _, code, host, _, mat = spec
        dk = pick_dataset_for_pillar(pid, host)
        r1, r2, r3, r4 = train_one_pillar(spec, datasets[dk], dk, ov_core, deep_bench=(pid in deep_pillars))
        stage1_list.append(r1)
        if r2 is not None:
            stage2_list.append(r2)
        if r3 is not None:
            stage3_list.append(r3)
        if r4 is not None:
            stage4_list.append(r4)
        cm = r1["clean_metrics"]
        tag = "*" if r2 is not None else " "
        sgn = "-" if r1["platt_sign_from_cal"] < 0 else "+"
        log(f"  [{r1['status']}]{tag} {code} ({host:21s} | {dk:16s} | {mat:15s}) {sgn}AUROC={cm['auroc']:.4f} PR={cm['pr_auc']:.4f} F1={cm['f1']:.4f} ECE={cm['ece']:.4f} diff={r1['max_ov_ort_diff']:.2e}")

    passed = sum(1 for r in stage1_list if r["status"] == "PASS")
    valid_aurocs = [r["clean_metrics"]["auroc"] for r in stage1_list if r["clean_metrics"]["auroc"] is not None]
    valid_prs = [r["clean_metrics"]["pr_auc"] for r in stage1_list if r["clean_metrics"]["pr_auc"] is not None]
    valid_f1s = [r["clean_metrics"]["f1"] for r in stage1_list if r["clean_metrics"]["f1"] is not None]
    valid_eces = [r["clean_metrics"]["ece"] for r in stage1_list if r["clean_metrics"]["ece"] is not None]
    emp_aurocs = [r["clean_metrics"]["auroc"] for r in stage1_list if r["maturity"] == "L3-EMPIRICAL" and r["clean_metrics"]["auroc"] is not None]
    prx_aurocs = [r["clean_metrics"]["auroc"] for r in stage1_list if r["maturity"] == "L3-DOMAIN-PROXY" and r["clean_metrics"]["auroc"] is not None]
    raw_aurocs = [r["raw_rmse_auroc"] for r in stage1_list if r["raw_rmse_auroc"] is not None]
    ece_pre = [r["ece_before_cal"] for r in stage1_list if r["ece_before_cal"] is not None]

    # Per-dataset summary across all 100 pillars
    by_ds: dict[str, list[float]] = {}
    for r in stage1_list:
        by_ds.setdefault(r["dataset_key"], []).append(r["clean_metrics"]["auroc"])
    ds_summary = {k: {"n_pillars": len(v), "mean_auroc": round(float(np.mean(v)), 5), "min_auroc": round(float(np.min(v)), 5), "max_auroc": round(float(np.max(v)), 5)} for k, v in sorted(by_ds.items())}

    stage1 = {
        "suite": "paper-b-v2-stage1-l3-onnx-100pillar-training-and-calibration",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "model_output_dir": str(MODEL_OUT_DIR),
        "summary": {
            "total": len(stage1_list),
            "pass": passed,
            "fail": len(stage1_list) - passed,
            "n_with_valid_metrics": len(valid_aurocs),
            "total_onnx_bytes": sum(r["bytes"] for r in stage1_list),
            "mean_raw_rmse_auroc": round(float(np.mean(raw_aurocs)), 5),
            "mean_cal_auroc_all": round(float(np.mean(valid_aurocs)), 5),
            "median_cal_auroc_all": round(float(np.median(valid_aurocs)), 5),
            "mean_pr_auc_all": round(float(np.mean(valid_prs)), 5),
            "mean_f1_all": round(float(np.mean(valid_f1s)), 5),
            "mean_ece_before_cal": round(float(np.mean(ece_pre)), 5),
            "mean_ece_after_cal": round(float(np.mean(valid_eces)), 5),
            "mean_auroc_empirical_only": round(float(np.mean(emp_aurocs)), 5),
            "mean_auroc_proxy_only": round(float(np.mean(prx_aurocs)), 5),
            "n_platt_neg_slope_cal": sum(1 for r in stage1_list if r["platt_sign_from_cal"] < 0),
            "wall_time_s": round(time.perf_counter() - t_start, 2),
            "peak_rss_mb": round(rss_mb(), 1),
        },
        "per_dataset_summary": ds_summary,
        "models": stage1_list,
    }
    (JSON_OUT_DIR / "stage1_l3_onnx_training_and_calibration.json").write_text(json.dumps(stage1, indent=2), encoding="utf-8")
    (JSON_OUT_DIR / "stage2_stress_drift_and_adversarial.json").write_text(json.dumps({
        "suite": "paper-b-v2-stage2-stress-drift-and-adversarial",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "count": len(stage2_list),
        "evaluations": stage2_list,
    }, indent=2), encoding="utf-8")
    (JSON_OUT_DIR / "stage3_ablation_l2_only_vs_l2_plus_l3.json").write_text(json.dumps({
        "suite": "paper-b-v2-stage3-ablation-l2-only-vs-l2-plus-l3",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "count": len(stage3_list),
        "evaluations": stage3_list,
    }, indent=2), encoding="utf-8")
    (JSON_OUT_DIR / "stage4_external_world_baselines.json").write_text(json.dumps({
        "suite": "paper-b-v2-stage4-external-world-baselines",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "count": len(stage4_list),
        "evaluations": stage4_list,
    }, indent=2), encoding="utf-8")

    s = stage1["summary"]
    log(f"\n=== PAPER B v2 COMPLETE: PASS={passed}/100 (valid={s['n_with_valid_metrics']}/100) | "
        f"raw_AUROC={s['mean_raw_rmse_auroc']:.4f} cal_AUROC={s['mean_cal_auroc_all']:.4f} "
        f"(emp={s['mean_auroc_empirical_only']:.4f}, proxy={s['mean_auroc_proxy_only']:.4f}) | "
        f"PR={s['mean_pr_auc_all']:.4f} F1={s['mean_f1_all']:.4f} | "
        f"ECE {s['mean_ece_before_cal']:.4f}->{s['mean_ece_after_cal']:.4f} | "
        f"neg_slope_cal={s['n_platt_neg_slope_cal']} | wall={s['wall_time_s']}s RSS={s['peak_rss_mb']} MB ===")
    log("\n--- Per-Dataset Summary (All 100 Pillars) ---")
    for k, v in ds_summary.items():
        log(f"  {k:18s} n={v['n_pillars']:2d} mean={v['mean_auroc']:.4f} [{v['min_auroc']:.4f}, {v['max_auroc']:.4f}]")
    return 0 if passed == 100 else 1


if __name__ == "__main__":
    sys.exit(main())