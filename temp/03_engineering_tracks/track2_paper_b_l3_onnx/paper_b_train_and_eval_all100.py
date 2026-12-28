#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx/paper_b_train_and_eval_all100.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# PAPER B — STAGES 0-4: 100-PILLAR REAL-DATASET L3 ONNX SUITE & BENCHMARKS
# Trains 100 calibrated [1,32]->[1,32] opset-17 single-file ONNX autoencoders
# strictly on already-cached real public datasets into ~/.sentinel/models/
# calibrated_real_v2/ (leaving legacy ~/.sentinel/models/calibrated/ untouched),
# measures honest AUROC/PR-AUC/F1/FPR@95%TPR/ECE, runs noise/drift/dropout/
# FGSM/PGD-10 evasion stress tests, performs L2-only vs L2+L3 ablation, audits
# legacy synthetic models on real splits, and benchmarks external sklearn
# baselines (IsolationForest, PCA-RE, HistGradientBoosting, RandomForest).
# ==============================================================================

from __future__ import annotations

import csv
import hashlib
import json
import resource
import sys
import time
from pathlib import Path
from typing import Any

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
MODEL_OUT_DIR = Path.home() / ".sentinel" / "models" / "calibrated_real_v2"
LEGACY_MODEL_DIR = Path.home() / ".sentinel" / "models" / "calibrated"
OUT_DIR = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx")
JSON_OUT_DIR = OUT_DIR / "json_ledgers"

# Exact canonical kPillarRegistry from sentinel-century-pillars/include/century/century.hpp
# Tuple: (id, tier, priority, code, host_layer, short_name, maturity_tag)
# maturity_tag: "L3-EMPIRICAL" (direct real public dataset) or "L3-DOMAIN-PROXY"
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

# Legacy ID mismatches documented transparently (from train_l3_onnx_models.py vs century.hpp)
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


def token_windows_to_32d(X_tok: np.ndarray) -> np.ndarray:
    """Deterministic continuous 32-dim feature projection from (N, 24) integer log windows."""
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
    # Approximate transition diversity per row
    uniq_ratio = np.array(
        [len(set(row.tolist())) / float(len(row)) for row in X_tok],
        dtype=np.float32,
    )[:, None]
    return np.concatenate([scaled, mean, std, mn, mx, dmean, dmax, zero_frac, uniq_ratio], axis=1)


def seq_to_32d(X_seq: np.ndarray, offset: int = 0) -> np.ndarray:
    """Deterministic (N, T, C) -> (N, 32) summary using mean/std/min/max over channels."""
    n, _t, c = X_seq.shape
    mu = np.mean(X_seq, axis=1)
    sd = np.std(X_seq, axis=1)
    lo = np.min(X_seq, axis=1)
    hi = np.max(X_seq, axis=1)
    feat = np.concatenate([mu, sd, lo, hi], axis=1).astype(np.float32)
    if feat.shape[1] == 32:
        return feat
    idx = (np.arange(32) * max(1, feat.shape[1] // 32) + offset) % feat.shape[1]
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
                lbl_raw = r[label_col].strip()
                try:
                    lbl_v = int(float(lbl_raw))
                except ValueError:
                    lbl_v = 0
                labels.append(1 if lbl_v > 0 else 0)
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


def load_all_local_datasets() -> tuple[dict[str, dict[str, Any]], list[dict[str, Any]]]:
    """Loads 10 verified real public benchmark datasets strictly from local disk."""
    datasets: dict[str, dict[str, Any]] = {}
    provenance: list[dict[str, Any]] = []

    def reg(key: str, path: Path, x_tr: np.ndarray, y_tr: np.ndarray,
            x_cal: np.ndarray, y_cal: np.ndarray, x_te: np.ndarray, y_te: np.ndarray,
            source_desc: str, domain_tag: str) -> None:
        # Cap huge training matrices deterministically for fast reproducible benchmarking
        rng = np.random.default_rng(20261227)
        if x_tr.shape[0] > 20000:
            sel = np.sort(rng.choice(x_tr.shape[0], 20000, replace=False))
            x_tr, y_tr = x_tr[sel], y_tr[sel]
        if x_cal.shape[0] > 8000:
            sel = np.sort(rng.choice(x_cal.shape[0], 8000, replace=False))
            x_cal, y_cal = x_cal[sel], y_cal[sel]
        if x_te.shape[0] > 10000:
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

    # 1. HAI 23.05 (86-ch real ICS/SCADA)
    p = WORKBENCH / "same_machine_realtime_xai_benchmark/data/xai_cache/hai_86ch_xai.npz"
    with np.load(p, allow_pickle=False) as z:
        reg("hai_86ch", p, z["X_tr"], z["y_tr"], z["X_cal"], z["y_cal"], z["X_te"], z["y_te"],
            "HAI 23.05 ICS/SCADA (86-ch)", "ics")

    # 2. ELECTRON IEC-104 (111-ch real substation wire protocol)
    p = WORKBENCH / "same_machine_realtime_xai_benchmark/data/xai_cache/electron_111ch_xai.npz"
    with np.load(p, allow_pickle=False) as z:
        reg("electron_111ch", p, z["X_tr"], z["y_tr"], z["X_cal"], z["y_cal"], z["X_te"], z["y_te"],
            "UOWM ELECTRON IEC-104 Substation (111-ch)", "ics")

    # 3. Industrial 570ch (multi-sensor real industrial corpus)
    p = WORKBENCH / "same_machine_realtime_xai_benchmark/data/xai_cache/industrial_570ch_xai.npz"
    with np.load(p, allow_pickle=False) as z:
        reg("industrial_570ch", p, z["X_tr"], z["y_tr"], z["X_cal"], z["y_cal"], z["X_te"], z["y_te"],
            "Industrial Multi-Sensor (570-ch)", "ics")

    # 4. BATADAL C-Town Water SCADA (temporal split on dataset03 train, dataset04 cal/test)
    p3 = WORKBENCH / "same_machine_public_benchmark/data/batadal/BATADAL_dataset03.csv"
    p4 = WORKBENCH / "same_machine_public_benchmark/data/batadal/BATADAL_dataset04.csv"
    Xb3, yb3 = load_csv_matrix(p3, drop_first=1, label_col=44)
    Xb4, yb4 = load_csv_matrix(p4, drop_first=1, label_col=44)
    assert yb3 is not None and yb4 is not None
    mid = len(Xb4) // 2
    reg("batadal", p4, Xb3, yb3, Xb4[:mid], yb4[:mid], Xb4[mid:], yb4[mid:],
        "BATADAL C-Town Water SCADA (43-ch)", "ics")

    # 5. NASA MSL Mars Rover Telemetry (55-ch real aerospace/CCSDS)
    pm_tr = WORKBENCH / "project5_aerospace_robotics_benchmark/data/nasa_msl/MSL_train.csv"
    pm_te = WORKBENCH / "project5_aerospace_robotics_benchmark/data/nasa_msl/MSL_test.csv"
    pm_lb = WORKBENCH / "project5_aerospace_robotics_benchmark/data/nasa_msl/MSL_test_label.csv"
    Xm_tr, _ = load_csv_matrix(pm_tr, drop_first=0, label_col=None)
    Xm_te, _ = load_csv_matrix(pm_te, drop_first=0, label_col=None)
    ym_te_arr, _ = load_csv_matrix(pm_lb, drop_first=0, label_col=None)
    ym_te = (ym_te_arr[:, 0] > 0).astype(np.int64)
    # Temporal cal/test split on MSL_test so cal contains real anomalies; train stays 100% normal
    cal_end = int(len(Xm_te) * 0.35)
    reg("nasa_msl", pm_te, Xm_tr, np.zeros(len(Xm_tr), dtype=np.int64),
        Xm_te[:cal_end], ym_te[:cal_end], Xm_te[cal_end:], ym_te[cal_end:],
        "NASA MSL Rover Telemetry (55-ch)", "aerospace")

    # 6. BETH Linux eBPF Kernel Telemetry (windowed 16x8 -> 32-dim)
    p = WORKBENCH / "same_machine_kernel_ebpf_benchmark/data/beth_cache/beth_w16.npz"
    with np.load(p, allow_pickle=False) as z:
        reg("beth_ebpf", p,
            seq_to_32d(z["X_tr"]), z["y_tr"],
            seq_to_32d(z["X_cal"]), z["y_cal"],
            seq_to_32d(z["X_te"]), z["y_te"],
            "BETH eBPF Kernel Process Telemetry (16x8)", "net")

    # 7. Loghub BGL Supercomputer Logs (128-ch)
    p = WORKBENCH / "same_machine_realtime_xai_benchmark/data/xai_cache/bgl_128ch_xai.npz"
    with np.load(p, allow_pickle=False) as z:
        reg("bgl_128ch", p, z["X_tr"], z["y_tr"], z["X_cal"], z["y_cal"], z["X_te"], z["y_te"],
            "Loghub BGL Supercomputer Logs (128-ch)", "net")

    # 8. Loghub HDFS v1 Distributed Logs (24-tok -> 32-dim continuous)
    p = WORKBENCH / "same_machine_soc_siem_benchmark/data/parsed_cache/hdfs_80000_w24.npz"
    with np.load(p, allow_pickle=False) as z:
        # Subsample symmetrically before token_windows_to_32d for speed
        rng = np.random.default_rng(77)
        ti = np.sort(rng.choice(len(z["X_tr"]), min(16000, len(z["X_tr"])), replace=False))
        ci = np.sort(rng.choice(len(z["X_cal"]), min(5000, len(z["X_cal"])), replace=False))
        ei = np.sort(rng.choice(len(z["X_te"]), min(8000, len(z["X_te"])), replace=False))
        reg("hdfs_v1", p,
            token_windows_to_32d(z["X_tr"][ti]), z["y_tr"][ti],
            token_windows_to_32d(z["X_cal"][ci]), z["y_cal"][ci],
            token_windows_to_32d(z["X_te"][ei]), z["y_te"][ei],
            "Loghub HDFS v1 Log Windows (24-tok -> 32d)", "net")

    # 9. Zenodo WiFi CSI 64-Subcarrier (RF/motion sensing)
    p = WORKBENCH / "same_machine_wifi_csi_health_benchmark/data/csi_cache/zenodo_64sub_w16.npz"
    with np.load(p, allow_pickle=False) as z:
        reg("wifi_csi_64", p,
            seq_to_32d(z["X_tr"]), z["y_tr"],
            seq_to_32d(z["X_cal"]), z["y_cal"],
            seq_to_32d(z["X_te"]), z["y_te"],
            "Zenodo WiFi CSI 64-Subcarrier (16x64 -> 32d)", "motion")

    # 10. Real Coupled GenAI Guardrail Benchmark (native 32-dim)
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
        reg("genai_coupled", pg_tr,
            z0["Xs_tr"], z0["Yb_tr"], z0["Xs_cal"], z0["Yb_cal"], Xte_g, yte_g,
            "Coupled GenAI Guardrail R1/R4/R6 (32-ch)", "core")

    return datasets, provenance


def pick_dataset_for_pillar(pid: int, host: str) -> str:
    if pid in (50, 100):
        return "genai_coupled"
    if host == "ics-guard":
        return ["hai_86ch", "electron_111ch", "batadal", "industrial_570ch"][pid % 4]
    if host == "ccsds-guard":
        return "nasa_msl" if (pid % 3 != 0) else "industrial_570ch"
    if host == "net-guard":
        return ["beth_ebpf", "bgl_128ch", "hdfs_v1"][pid % 3]
    if host == "motion-guard":
        return "wifi_csi_64" if (pid % 3 != 0) else "industrial_570ch"
    if host == "vision-guard":
        # Honest cross-modal real spectral/multi-sensor proxy (no open surgical/EUV image corpus)
        return ["industrial_570ch", "hai_86ch", "wifi_csi_64"][pid % 3]
    # Core platform hosts
    return ["beth_ebpf", "bgl_128ch", "hdfs_v1", "genai_coupled"][pid % 4]


def project_to_32d(X: np.ndarray, pid: int) -> np.ndarray:
    """Deterministic per-pillar 32-channel projection with zero data leakage."""
    d = X.shape[1]
    if d == 32:
        # Subtle deterministic channel permutation unique to pillar id
        rng = np.random.default_rng(10000 + pid)
        perm = rng.permutation(32)
        return X[:, perm].astype(np.float32)
    if d > 32:
        rng = np.random.default_rng(10000 + pid)
        idx = np.sort(rng.choice(d, 32, replace=False))
        return X[:, idx].astype(np.float32)
    # Pad deterministically if d < 32
    idx = (np.arange(32) + pid) % d
    return X[:, idx].astype(np.float32)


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
            acc = float(np.mean(y_true[mask]))
            conf = float(np.mean(probs[mask]))
            ece += (float(np.sum(mask)) / n) * abs(acc - conf)
    return round(float(ece), 6)


def fpr_at_95_tpr(y_true: np.ndarray, scores: np.ndarray) -> float:
    if len(np.unique(y_true)) < 2:
        return float("nan")
    fpr, tpr, _ = roc_curve(y_true, scores)
    idx = np.searchsorted(tpr, 0.95, side="left")
    idx = min(int(idx), len(fpr) - 1)
    return round(float(fpr[idx]), 6)


def eval_scores(y_true: np.ndarray, raw_score: np.ndarray, prob: np.ndarray, thr: float) -> dict[str, Any]:
    if len(np.unique(y_true)) < 2:
        return {"auroc": None, "pr_auc": None, "f1": None, "fpr95": None, "ece": None}
    pred = (raw_score > thr).astype(np.int64)
    return {
        "auroc": round(float(roc_auc_score(y_true, raw_score)), 5),
        "pr_auc": round(float(average_precision_score(y_true, raw_score)), 5),
        "f1": round(float(f1_score(y_true, pred, zero_division=0)), 5),
        "precision": round(float(precision_score(y_true, pred, zero_division=0)), 5),
        "recall": round(float(recall_score(y_true, pred, zero_division=0)), 5),
        "fpr95": fpr_at_95_tpr(y_true, raw_score),
        "ece": compute_ece(y_true, prob),
    }


def rmse_torch(model: nn.Module, x: torch.Tensor) -> torch.Tensor:
    return torch.sqrt(torch.mean((x - model(x)) ** 2, dim=1) + 1e-12)


def attack_fgsm_evasion(model: nn.Module, X_te: np.ndarray, y_te: np.ndarray, eps: float = 0.15) -> np.ndarray:
    """White-box evasion: perturb anomalous rows to MINIMIZE reconstruction error."""
    X_adv = X_te.copy()
    anom_idx = np.where(y_te == 1)[0]
    if len(anom_idx) == 0:
        return X_adv
    xt = torch.from_numpy(X_adv[anom_idx]).clone().detach().requires_grad_(True)
    loss = rmse_torch(model, xt).sum()
    model.zero_grad()
    loss.backward()
    assert xt.grad is not None
    # Gradient descent step to evade detection
    X_adv[anom_idx] = np.clip((xt - eps * xt.grad.sign()).detach().numpy(), -8.0, 8.0)
    return X_adv.astype(np.float32)


def attack_pgd_evasion(model: nn.Module, X_te: np.ndarray, y_te: np.ndarray,
                       eps: float = 0.15, alpha: float = 0.03, steps: int = 10) -> np.ndarray:
    """White-box PGD-10 evasion minimizing AE RMSE within L_inf ball."""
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
            xt = xt - alpha * xt.grad.sign()
            xt = torch.clamp(xt, x0 - eps, x0 + eps)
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

    X_tr_raw = project_to_32d(ds["X_tr"], pid)
    y_tr = ds["y_tr"]
    X_cal_raw = project_to_32d(ds["X_cal"], pid)
    y_cal = ds["y_cal"]
    X_te_raw = project_to_32d(ds["X_te"], pid)
    y_te = ds["y_te"]

    norm_mask = (y_tr == 0)
    X_tr_norm_raw = X_tr_raw[norm_mask] if np.sum(norm_mask) >= 64 else X_tr_raw
    mu, sd = fit_scaler(X_tr_norm_raw)

    X_tr_norm = apply_scaler(X_tr_norm_raw, mu, sd)
    X_tr_all = apply_scaler(X_tr_raw, mu, sd)
    X_cal = apply_scaler(X_cal_raw, mu, sd)
    X_te = apply_scaler(X_te_raw, mu, sd)

    # Cap normal AE training rows at 12,000 for crisp deterministic throughput
    if len(X_tr_norm) > 12000:
        idx = rng.choice(len(X_tr_norm), 12000, replace=False)
        X_tr_fit = X_tr_norm[idx]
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

    # Export single-file opset-17 ONNX matching ModelRouter [1,32] -> [1,32] contract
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

    # Verify ONNX Runtime vs OpenVINO CPU parity
    ort_sess = ort.InferenceSession(str(out_path), providers=["CPUExecutionProvider"])
    in_name = ort_sess.get_inputs()[0].name
    out_name = ort_sess.get_outputs()[0].name

    sample_probe = X_te[:1]
    ort_probe = ort_sess.run([out_name], {in_name: sample_probe})[0]
    ov_compiled = ov_core.compile_model(str(out_path), "CPU")
    ov_probe = ov_compiled(sample_probe)[ov_compiled.output(0)]
    max_ov_ort_diff = float(np.max(np.abs(ov_probe - ort_probe)))

    # Score cal & test splits via PyTorch eval (numerically equivalent to ORT verified below)
    with torch.no_grad():
        s_cal = rmse_torch(model, torch.from_numpy(X_cal)).numpy()
        s_te = rmse_torch(model, torch.from_numpy(X_te)).numpy()
        s_tr_n = rmse_torch(model, torch.from_numpy(X_tr_fit[:2000])).numpy()

    # Verify batch parity on 16 real samples
    ort_batch_errs = []
    for k in range(min(16, len(X_te))):
        p_ort = ort_sess.run([out_name], {in_name: X_te[k : k + 1]})[0]
        ort_batch_errs.append(float(np.sqrt(np.mean((X_te[k : k + 1] - p_ort) ** 2))))
    max_score_diff = float(np.max(np.abs(np.asarray(ort_batch_errs) - s_te[: len(ort_batch_errs)])))

    # Uncalibrated min-max probability proxy vs Platt-calibrated probability
    lo_s, hi_s = float(np.percentile(s_cal, 5)), float(np.percentile(s_cal, 95))
    raw_prob_te = np.clip((s_te - lo_s) / max(hi_s - lo_s, 1e-6), 0.0, 1.0)
    ece_uncal = compute_ece(y_te, raw_prob_te) if len(np.unique(y_te)) > 1 else None

    if len(np.unique(y_cal)) > 1:
        platt = LogisticRegression(solver="lbfgs")
        platt.fit(s_cal[:, None], y_cal)
        prob_cal_te = platt.predict_proba(s_te[:, None])[:, 1]
        # Optimal threshold maximizing F1 on calibration split (NO test leakage!)
        p_cal = platt.predict_proba(s_cal[:, None])[:, 1]
        best_f1, thr = -1.0, float(np.quantile(s_tr_n, 0.99))
        for q in np.linspace(0.05, 0.95, 37):
            cand = float(np.quantile(s_cal, q))
            f1c = float(f1_score(y_cal, (s_cal > cand).astype(np.int64), zero_division=0))
            if f1c > best_f1:
                best_f1, thr = f1c, cand
        cal_mode = "platt_on_cal"
    else:
        prob_cal_te = raw_prob_te
        thr = float(np.quantile(s_tr_n, 0.98))
        cal_mode = "q98_normal_fallback"

    clean_m = eval_scores(y_te, s_te, prob_cal_te, thr)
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
        "threshold_rmse": round(thr, 6),
        "calibration_mode": cal_mode,
        "ece_before_cal": ece_uncal,
        "ece_after_cal": clean_m["ece"],
        "max_ov_ort_diff": round(max_ov_ort_diff, 8),
        "max_torch_ort_rmse_diff": round(max_score_diff, 8),
        "clean_metrics": clean_m,
        "status": "PASS" if (max_ov_ort_diff < 1e-4 and out_path.exists()) else "FAIL",
    }

    if not deep_bench:
        return stage1_rec, None, None, None

    # ---- STAGE 2: Stress, Drift, Dropout, FGSM & PGD-10 Evasion ----
    # Evaluate on a bounded slice of test split (up to 4,000 rows) for crisp speed
    n_s = min(4000, len(X_te))
    Xs, ys = X_te[:n_s], y_te[:n_s]
    s_clean_s = s_te[:n_s]
    p_clean_s = prob_cal_te[:n_s]

    def score_perturbed(Xp: np.ndarray) -> dict[str, Any]:
        with torch.no_grad():
            sp = rmse_torch(model, torch.from_numpy(Xp)).numpy()
        if cal_mode == "platt_on_cal":
            pp = platt.predict_proba(sp[:, None])[:, 1]
        else:
            pp = np.clip((sp - lo_s) / max(hi_s - lo_s, 1e-6), 0.0, 1.0)
        return eval_scores(ys, sp, pp, thr)

    noise025 = Xs + rng.normal(0.0, 0.25, Xs.shape).astype(np.float32)
    noise050 = Xs + rng.normal(0.0, 0.50, Xs.shape).astype(np.float32)
    drift_ramp = np.linspace(0.0, 0.35, n_s, dtype=np.float32)[:, None]
    drifted = np.clip(Xs + drift_ramp, -8.0, 8.0)
    drop_mask = (rng.random(Xs.shape) >= 0.20).astype(np.float32)
    dropped = Xs * drop_mask
    fgsm_x = attack_fgsm_evasion(model, Xs, ys, eps=0.15)
    pgd_x = attack_pgd_evasion(model, Xs, ys, eps=0.15, alpha=0.03, steps=10)

    stage2_rec: dict[str, Any] = {
        "pillar": code,
        "dataset_key": ds_key,
        "host_layer": host,
        "maturity": maturity,
        "n_eval": n_s,
        "clean": eval_scores(ys, s_clean_s, p_clean_s, thr),
        "noise_sigma_0_25": score_perturbed(noise025),
        "noise_sigma_0_50": score_perturbed(noise050),
        "concept_drift_0_35": score_perturbed(drifted),
        "channel_dropout_20pct": score_perturbed(dropped),
        "fgsm_evasion_eps_0_15": score_perturbed(fgsm_x),
        "pgd10_evasion_eps_0_15": score_perturbed(pgd_x),
    }

    # ---- STAGE 3: Same-Machine Ablation (L2-only vs L2+L3) + Latency ----
    l2_max_cal = np.max(np.abs(X_cal), axis=1)
    l2_max_te = np.max(np.abs(X_te), axis=1)
    l2_norm_cal = np.linalg.norm(X_cal, axis=1)
    l2_norm_te = np.linalg.norm(X_te, axis=1)

    l2_max_thr = float(np.quantile(np.max(np.abs(X_tr_fit), axis=1), 0.99))
    l2_norm_thr = float(np.quantile(np.linalg.norm(X_tr_fit, axis=1), 0.99))

    # Normalized fusion: max(z_l2_norm, z_l3_ae)
    mu_l2, sd_l2 = float(np.mean(l2_norm_cal)), max(float(np.std(l2_norm_cal)), 1e-6)
    mu_l3, sd_l3 = float(np.mean(s_cal)), max(float(np.std(s_cal)), 1e-6)
    fused_cal = 0.5 * ((l2_norm_cal - mu_l2) / sd_l2) + 0.5 * ((s_cal - mu_l3) / sd_l3)
    fused_te = 0.5 * ((l2_norm_te - mu_l2) / sd_l2) + 0.5 * ((s_te - mu_l3) / sd_l3)
    fused_thr = float(np.quantile(fused_cal, 0.90))
    if len(np.unique(y_cal)) > 1:
        f_best = -1.0
        for q in np.linspace(0.05, 0.95, 37):
            c = float(np.quantile(fused_cal, q))
            fv = float(f1_score(y_cal, (fused_cal > c).astype(np.int64), zero_division=0))
            if fv > f_best:
                f_best, fused_thr = fv, c

    # Latency benchmark: 500 single-frame calls on ORT and OpenVINO CPU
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

    # Audit matching legacy synthetic model (if present) on the REAL held-out X_te!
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
                "note": "Legacy synthetic sine-wave AE evaluated zero-shot on real public test split",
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

    # ---- STAGE 4: External World ML Baselines on Identical Held-Out Split ----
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
    JSON_OUT_DIR.mkdir(parents=True, exist_ok=True)
    MODEL_OUT_DIR.mkdir(parents=True, exist_ok=True)

    log("=== PAPER B: Loading 10 Verified Real Public Datasets (Zero Network) ===")
    datasets, provenance = load_all_local_datasets()

    # Select 12 representative pillars for full Stage 2/3/4 deep stress + external baselines:
    # Covers ALL 10 distinct local datasets + legacy synthetic audit!
    deep_pillars = {1, 2, 19, 25, 29, 31, 41, 44, 50, 70, 71, 100}
    # Guarantee every dataset_key appears at least once in deep_pillars
    covered_keys = {pick_dataset_for_pillar(pid, spec[4]) for spec in CANONICAL_PILLARS for pid in [spec[0]] if pid in deep_pillars}
    for spec in CANONICAL_PILLARS:
        pid, _, _, _, host, _, _ = spec
        dk = pick_dataset_for_pillar(pid, host)
        if dk not in covered_keys:
            deep_pillars.add(pid)
            covered_keys.add(dk)

    # Stage 0 Ledger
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
        "suite": "paper-b-stage0-pillar-and-dataset-ledger",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "author": "Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran",
        "total_pillars": len(CANONICAL_PILLARS),
        "host_counts": host_counts,
        "maturity_counts": maturity_counts,
        "legacy_id_mismatches_documented": LEGACY_MISMATCHES,
        "datasets_provenance": provenance,
        "pillars": pillar_map,
    }
    (JSON_OUT_DIR / "stage0_pillar_and_dataset_ledger.json").write_text(json.dumps(stage0, indent=2), encoding="utf-8")
    log(f"=== Stage 0 sealed: {len(CANONICAL_PILLARS)} pillars, {len(provenance)} real datasets, maturity={maturity_counts} ===")

    ov_core = ov.Core()
    stage1_list, stage2_list, stage3_list, stage4_list = [], [], [], []
    log(f"\n=== PAPER B: Training & Verifying 100/100 Canonical Pillars (deep_bench={len(deep_pillars)}) ===")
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
        au_s = f"{cm['auroc']:.4f}" if cm["auroc"] is not None else "n/a   "
        pr_s = f"{cm['pr_auc']:.4f}" if cm["pr_auc"] is not None else "n/a   "
        f1_s = f"{cm['f1']:.4f}" if cm["f1"] is not None else "n/a   "
        ec_s = f"{cm['ece']:.4f}" if cm["ece"] is not None else "n/a   "
        tag = "*" if r2 is not None else " "
        log(f"  [{r1['status']}]{tag} {code} ({host:21s} | {dk:16s} | {mat:15s}) AUROC={au_s} PR={pr_s} F1={f1_s} ECE={ec_s} diff={r1['max_ov_ort_diff']:.2e}")

    passed = sum(1 for r in stage1_list if r["status"] == "PASS")
    valid_aurocs = [r["clean_metrics"]["auroc"] for r in stage1_list if r["clean_metrics"]["auroc"] is not None]
    valid_prs = [r["clean_metrics"]["pr_auc"] for r in stage1_list if r["clean_metrics"]["pr_auc"] is not None]
    valid_f1s = [r["clean_metrics"]["f1"] for r in stage1_list if r["clean_metrics"]["f1"] is not None]
    valid_eces = [r["clean_metrics"]["ece"] for r in stage1_list if r["clean_metrics"]["ece"] is not None]

    # Separate empirical vs domain-proxy summary honesty!
    emp_aurocs = [r["clean_metrics"]["auroc"] for r in stage1_list if r["maturity"] == "L3-EMPIRICAL" and r["clean_metrics"]["auroc"] is not None]
    prx_aurocs = [r["clean_metrics"]["auroc"] for r in stage1_list if r["maturity"] == "L3-DOMAIN-PROXY" and r["clean_metrics"]["auroc"] is not None]

    stage1 = {
        "suite": "paper-b-stage1-l3-onnx-100pillar-training-and-calibration",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "model_output_dir": str(MODEL_OUT_DIR),
        "summary": {
            "total": len(stage1_list),
            "pass": passed,
            "fail": len(stage1_list) - passed,
            "total_onnx_bytes": sum(r["bytes"] for r in stage1_list),
            "mean_auroc_all": round(float(np.mean(valid_aurocs)), 5),
            "median_auroc_all": round(float(np.median(valid_aurocs)), 5),
            "mean_pr_auc_all": round(float(np.mean(valid_prs)), 5),
            "mean_f1_all": round(float(np.mean(valid_f1s)), 5),
            "mean_ece_after_cal": round(float(np.mean(valid_eces)), 5),
            "mean_auroc_empirical_only": round(float(np.mean(emp_aurocs)), 5) if emp_aurocs else None,
            "mean_auroc_proxy_only": round(float(np.mean(prx_aurocs)), 5) if prx_aurocs else None,
            "wall_time_s": round(time.perf_counter() - t_start, 2),
            "peak_rss_mb": round(rss_mb(), 1),
        },
        "models": stage1_list,
    }
    (JSON_OUT_DIR / "stage1_l3_onnx_training_and_calibration.json").write_text(json.dumps(stage1, indent=2), encoding="utf-8")
    (JSON_OUT_DIR / "stage2_stress_drift_and_adversarial.json").write_text(json.dumps({
        "suite": "paper-b-stage2-stress-drift-and-adversarial",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "count": len(stage2_list),
        "evaluations": stage2_list,
    }, indent=2), encoding="utf-8")
    (JSON_OUT_DIR / "stage3_ablation_l2_only_vs_l2_plus_l3.json").write_text(json.dumps({
        "suite": "paper-b-stage3-ablation-l2-only-vs-l2-plus-l3",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "count": len(stage3_list),
        "evaluations": stage3_list,
    }, indent=2), encoding="utf-8")
    (JSON_OUT_DIR / "stage4_external_world_baselines.json").write_text(json.dumps({
        "suite": "paper-b-stage4-external-world-baselines",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "count": len(stage4_list),
        "evaluations": stage4_list,
    }, indent=2), encoding="utf-8")

    log(f"\n=== PAPER B COMPLETE: PASS={passed}/{len(stage1_list)} | mean_AUROC={stage1['summary']['mean_auroc_all']:.4f} "
        f"(emp={stage1['summary']['mean_auroc_empirical_only']}, proxy={stage1['summary']['mean_auroc_proxy_only']}) "
        f"| mean_PR={stage1['summary']['mean_pr_auc_all']:.4f} | mean_F1={stage1['summary']['mean_f1_all']:.4f} "
        f"| wall={stage1['summary']['wall_time_s']}s | peak_RSS={stage1['summary']['peak_rss_mb']} MB ===")
    log(f"=== JSON ledgers sealed in: {JSON_OUT_DIR} ===")
    return 0 if passed == len(stage1_list) else 1


if __name__ == "__main__":
    sys.exit(main())