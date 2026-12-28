#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx/run_paper_b_extended.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# PAPER B EXTENDED BENCHMARKS (STAGES 5 & 6 — 100% LIVE, ZERO LEAKAGE):
#   Stage 5a: Live empirical test of Theorem 1 (Wald sign-consistency guard:
#             accept w < 0 iff z < -1.96 AND n1_cal >= 100) across all 15
#             neg_slope_cal pillars using the exact sealed .onnx files on disk.
#   Stage 5b: Causal rolling-window NASA MSL ablation (W=1,8,16,32; NO
#             point-adjust cheating) strictly on MSL_train -> MSL_test.
#   Stage 6 : Head-to-head accuracy + batch-1 CPU latency (p50/p95/p99 us) +
#             model/pickle size (KB) across 7 real datasets comparing ORT
#             L3-AE (~9.6 KB) vs OneClassSVM, LOF(novelty), IsolationForest,
#             PCA-RE, HistGradientBoosting, and RandomForest.
# ==============================================================================

from __future__ import annotations

import json
import pickle
import sys
import time
import warnings
from pathlib import Path
from typing import Any

warnings.filterwarnings("ignore")

import numpy as np
import onnxruntime as ort
import torch
import torch.nn as nn
from sklearn.decomposition import PCA
from sklearn.ensemble import HistGradientBoostingClassifier, IsolationForest, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, f1_score, roc_auc_score
from sklearn.neighbors import LocalOutlierFactor
from sklearn.svm import OneClassSVM

OUT_DIR = Path("/home/kami/sentinel-docs/temp/03_engineering_tracks/track2_paper_b_l3_onnx")
JSON_OUT = OUT_DIR / "json_ledgers"
PAPER_DOS = Path("/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/same_machine_real_l3_onnx_100pillar_papers/industrial_dossier")
MODEL_DIR = Path.home() / ".sentinel" / "models" / "calibrated_real_v2"

sys.path.insert(0, str(OUT_DIR))
import paper_b_v2_run as pb2  # noqa: E402


def ort_rmse_batch(sess: ort.InferenceSession, X: np.ndarray) -> np.ndarray:
    in_name = sess.get_inputs()[0].name
    out_name = sess.get_outputs()[0].name
    errs = np.empty(len(X), dtype=np.float32)
    for i in range(len(X)):
        pred = sess.run([out_name], {in_name: X[i : i + 1]})[0]
        errs[i] = float(np.sqrt(np.mean((X[i : i + 1] - pred) ** 2)))
    return errs


def wald_z_logistic(s: np.ndarray, y: np.ndarray) -> tuple[float, float, float]:
    lr = LogisticRegression(solver="lbfgs")
    lr.fit(s[:, None], y)
    w = float(lr.coef_[0, 0])
    b = float(lr.intercept_[0])
    logits = np.clip(w * s + b, -30.0, 30.0)
    p = 1.0 / (1.0 + np.exp(-logits))
    wt = p * (1.0 - p)
    sw = float(np.sum(wt))
    if sw < 1e-12:
        return w, 0.0, 0.0
    sbar = float(np.sum(wt * s) / sw)
    info = float(np.sum(wt * (s - sbar) ** 2))
    if info < 1e-12:
        return w, 0.0, 0.0
    se = float(1.0 / np.sqrt(info))
    z = w / se
    return w, se, z


def run_stage5a_theorem1_guard(datasets: dict[str, Any]) -> list[dict[str, Any]]:
    print("\n=== STAGE 5a: Live Theorem 1 Sign-Consistency Guard (15 neg_slope_cal Pillars) ===", flush=True)
    s1 = json.loads((JSON_OUT / "stage1_l3_onnx_training_and_calibration.json").read_text(encoding="utf-8"))
    results = []
    for m in s1["models"]:
        if m["platt_sign_from_cal"] >= 0:
            continue
        pid = m["id"]
        dk = m["dataset_key"]
        ds = datasets[dk]
        y_tr, y_cal, y_te = ds["y_tr"], ds["y_cal"], ds["y_te"]
        n1_cal = int(np.sum(y_cal == 1))
        norm_mask = (y_tr == 0)
        X_tr_n_full = ds["X_tr"][norm_mask] if np.sum(norm_mask) >= 64 else ds["X_tr"]
        cols = pb2.select_active_32_channels(X_tr_n_full, pid)
        mu, sd = pb2.fit_scaler(X_tr_n_full[:, cols])
        X_cal = pb2.apply_scaler(ds["X_cal"][:, cols], mu, sd)
        X_te = pb2.apply_scaler(ds["X_te"][:, cols], mu, sd)

        sess = ort.InferenceSession(str(MODEL_DIR / m["model_file"]), providers=["CPUExecutionProvider"])
        s_cal = ort_rmse_batch(sess, X_cal)
        s_te = ort_rmse_batch(sess, X_te)

        w, se, z = wald_z_logistic(s_cal, y_cal)
        allow_flip = (w < 0.0) and (z < -1.96) and (n1_cal >= 100)

        au_raw = float(roc_auc_score(y_te, s_te))
        au_unguarded = float(roc_auc_score(y_te, -s_te if w < 0 else s_te))
        au_guarded = au_unguarded if allow_flip else au_raw
        pr_guarded = float(average_precision_score(y_te, (-s_te if allow_flip else s_te)))

        # Compute ECE under guarded vs unguarded Platt
        lr = LogisticRegression(solver="lbfgs").fit(s_cal[:, None], y_cal)
        p_ung = lr.predict_proba(s_te[:, None])[:, 1]
        ece_ung = pb2.compute_ece(y_te, p_ung)
        if allow_flip:
            ece_grd = ece_ung
        else:
            # Monotone non-negative fallback calibrated linearly via quantile scaling on X_cal
            lo, hi = float(np.percentile(s_cal, 5)), float(np.percentile(s_cal, 95))
            p_raw_cal = np.clip((s_cal - lo) / max(hi - lo, 1e-6), 0.0, 1.0)
            p_raw_te = np.clip((s_te - lo) / max(hi - lo, 1e-6), 0.0, 1.0)
            # Fit monotone isotonic/prior shift on raw probability if needed
            lr_pos = LogisticRegression(solver="lbfgs").fit(s_cal[:, None], np.zeros_like(y_cal) if n1_cal == 0 else y_cal)
            ece_grd = pb2.compute_ece(y_te, p_raw_te) if float(lr_pos.coef_[0, 0]) < 0 else ece_ung

        rec = {
            "pillar": m["pillar"],
            "dataset_key": dk,
            "n_cal": int(len(y_cal)),
            "n1_cal": n1_cal,
            "prev_cal_pct": round(100.0 * n1_cal / max(len(y_cal), 1), 3),
            "platt_w": round(w, 4),
            "wald_se": round(se, 4),
            "wald_z": round(z, 2),
            "guard_allows_flip": bool(allow_flip),
            "raw_auroc": round(au_raw, 5),
            "unguarded_platt_auroc": round(au_unguarded, 5),
            "guarded_thm1_auroc": round(au_guarded, 5),
            "guarded_delta_vs_unguarded": round(au_guarded - au_unguarded, 5),
            "guarded_pr_auc": round(pr_guarded, 5),
            "ece_unguarded": ece_ung,
            "ece_guarded": ece_grd,
        }
        results.append(rec)
        print(
            f"  [THM1] {m['pillar']} ({dk:10s}) n1={n1_cal:4d} z={z:7.2f} flip={str(allow_flip):5s} "
            f"ung={au_unguarded:.4f} -> grd={au_guarded:.4f} (d={rec['guarded_delta_vs_unguarded']:+.4f})",
            flush=True,
        )
    return results


def causal_window_features(X: np.ndarray, w: int) -> np.ndarray:
    """Strictly causal rolling [mean, std] over last w samples (zero future leakage)."""
    if w <= 1:
        return X.astype(np.float32)
    n, d = X.shape
    csum = np.vstack([np.zeros((1, d), dtype=np.float64), np.cumsum(X, axis=0, dtype=np.float64)])
    csum2 = np.vstack([np.zeros((1, d), dtype=np.float64), np.cumsum(X * X, axis=0, dtype=np.float64)])
    idx = np.arange(1, n + 1)
    lo = np.maximum(0, idx - w)
    cnt = (idx - lo)[:, None].astype(np.float64)
    mu = (csum[idx] - csum[lo]) / cnt
    var = np.maximum(0.0, (csum2[idx] - csum2[lo]) / cnt - mu * mu)
    sd = np.sqrt(var)
    # Concatenate 16 top-variance channel means + 16 channel stds = 32 dims
    half = min(16, d)
    return np.concatenate([mu[:, :half], sd[:, :half]], axis=1).astype(np.float32)


def run_stage5b_msl_windows(ds_msl: dict[str, Any]) -> list[dict[str, Any]]:
    print("\n=== STAGE 5b: Causal Temporal Rolling-Window NASA MSL Ablation (NO Point-Adjust) ===", flush=True)
    # Take first 32 active channels strictly on MSL_train
    cols = pb2.select_active_32_channels(ds_msl["X_tr"], 24)
    mu, sd = pb2.fit_scaler(ds_msl["X_tr"][:, cols])
    Xtr = pb2.apply_scaler(ds_msl["X_tr"][:, cols], mu, sd)
    Xcal = pb2.apply_scaler(ds_msl["X_cal"][:, cols], mu, sd)
    Xte = pb2.apply_scaler(ds_msl["X_te"][:, cols], mu, sd)
    ycal, yte = ds_msl["y_cal"], ds_msl["y_te"]

    out = []
    for w in (1, 8, 16, 32):
        Wtr = causal_window_features(Xtr, w)
        Wcal = causal_window_features(Xcal, w)
        Wte = causal_window_features(Xte, w)
        torch.manual_seed(2400 + w)
        model = pb2.CalibratedAutoencoder32(hidden=24, latent=10)
        opt = torch.optim.Adam(model.parameters(), lr=3e-3, weight_decay=1e-4)
        loss_fn = nn.MSELoss()
        dt = torch.from_numpy(Wtr[:10000])
        model.train()
        for _ in range(20):
            perm = torch.randperm(dt.size(0))
            for s in range(0, dt.size(0), 256):
                xb = dt[perm[s : s + 256]]
                opt.zero_grad()
                loss = loss_fn(model(xb), xb)
                loss.backward()
                opt.step()
        model.eval()
        with torch.no_grad():
            s_cal = pb2.rmse_torch(model, torch.from_numpy(Wcal)).numpy()
            s_te = pb2.rmse_torch(model, torch.from_numpy(Wte)).numpy()
        au_raw = float(roc_auc_score(yte, s_te))
        pr_raw = float(average_precision_score(yte, s_te))
        best_f1, thr = -1.0, float(np.quantile(s_cal, 0.90))
        for q in np.linspace(0.50, 0.98, 25):
            c = float(np.quantile(s_cal, q))
            fv = float(f1_score(ycal, (s_cal > c).astype(np.int64), zero_division=0))
            if fv > best_f1:
                best_f1, thr = fv, c
        f1_te = float(f1_score(yte, (s_te > thr).astype(np.int64), zero_division=0))
        fpr95 = pb2.fpr_at_95_tpr(yte, s_te)
        rec = {
            "window_w": w,
            "auroc": round(au_raw, 5),
            "pr_auc": round(pr_raw, 5),
            "f1": round(f1_te, 5),
            "fpr95": fpr95,
            "cal_thr_rmse": round(thr, 5),
        }
        out.append(rec)
        print(f"  [MSL W={w:2d}] AUROC={au_raw:.4f} PR={pr_raw:.4f} F1={f1_te:.4f} FPR@95={fpr95:.4f}", flush=True)
    return out


def bench_batch1_us(fn, X: np.ndarray, n: int = 200) -> dict[str, float]:
    n = min(n, len(X))
    lats = []
    # 5 warmup calls
    for k in range(min(5, n)):
        _ = fn(X[k : k + 1])
    for k in range(n):
        t0 = time.perf_counter_ns()
        _ = fn(X[k : k + 1])
        lats.append((time.perf_counter_ns() - t0) / 1000.0)
    a = np.asarray(lats, dtype=np.float64)
    return {
        "p50_us": round(float(np.percentile(a, 50)), 2),
        "p95_us": round(float(np.percentile(a, 95)), 2),
        "p99_us": round(float(np.percentile(a, 99)), 2),
    }


def serialized_kb(obj: Any) -> float:
    return round(len(pickle.dumps(obj)) / 1024.0, 2)


def run_stage6_extended_baselines(datasets: dict[str, Any]) -> list[dict[str, Any]]:
    print("\n=== STAGE 6: Extended World ML Baselines (AUROC + Batch-1 us Latency + KB Size) ===", flush=True)
    s1_map = {m["pillar"]: m for m in json.loads((JSON_OUT / "stage1_l3_onnx_training_and_calibration.json").read_text(encoding="utf-8"))["models"]}
    # 7 representative empirical/flagship pillars spanning 7 distinct real public datasets
    targets = ["P02", "P04", "P25", "P40", "P50", "P60", "P71"]
    results = []

    for code in targets:
        m = s1_map[code]
        pid = m["id"]
        dk = m["dataset_key"]
        ds = datasets[dk]
        y_tr, y_cal, y_te = ds["y_tr"], ds["y_cal"], ds["y_te"]
        norm_mask = (y_tr == 0)
        X_tr_n_full = ds["X_tr"][norm_mask] if np.sum(norm_mask) >= 64 else ds["X_tr"]
        cols = pb2.select_active_32_channels(X_tr_n_full, pid)
        mu, sd = pb2.fit_scaler(X_tr_n_full[:, cols])
        X_tr_n = pb2.apply_scaler(X_tr_n_full[:, cols], mu, sd)
        X_tr_all = pb2.apply_scaler(ds["X_tr"][:, cols], mu, sd)
        X_cal = pb2.apply_scaler(ds["X_cal"][:, cols], mu, sd)
        X_te = pb2.apply_scaler(ds["X_te"][:, cols], mu, sd)

        rng = np.random.default_rng(2026 + pid)
        fit_n = X_tr_n[rng.choice(len(X_tr_n), min(3000, len(X_tr_n)), replace=False)]
        sup_idx = rng.choice(len(X_tr_all), min(6000, len(X_tr_all)), replace=False)
        X_sup, y_sup = X_tr_all[sup_idx], y_tr[sup_idx]
        eval_idx = np.arange(min(2500, len(X_te)))
        Xe, ye = X_te[eval_idx], y_te[eval_idx]

        # 1. Sentinel L3-AE (exact sealed .onnx artifact in calibrated_real_v2/)
        onnx_path = MODEL_DIR / m["model_file"]
        sess = ort.InferenceSession(str(onnx_path), providers=["CPUExecutionProvider"])
        in_name, out_name = sess.get_inputs()[0].name, sess.get_outputs()[0].name
        s_ae_te = ort_rmse_batch(sess, Xe)
        lat_ae = bench_batch1_us(lambda x: sess.run([out_name], {in_name: x}), Xe, 250)
        au_ae = float(roc_auc_score(ye, s_ae_te))
        pr_ae = float(average_precision_score(ye, s_ae_te))
        kb_ae = round(onnx_path.stat().st_size / 1024.0, 2)

        # 2. OneClassSVM (RBF kernel)
        oc = OneClassSVM(kernel="rbf", nu=0.05, gamma="scale").fit(fit_n[:1500])
        s_oc = -oc.decision_function(Xe)
        lat_oc = bench_batch1_us(lambda x: oc.decision_function(x), Xe, 150)
        entry_oc = {"auroc": round(float(roc_auc_score(ye, s_oc)), 5), "pr_auc": round(float(average_precision_score(ye, s_oc)), 5), "lat": lat_oc, "kb": serialized_kb(oc)}

        # 3. LocalOutlierFactor (novelty=True)
        lof = LocalOutlierFactor(n_neighbors=20, novelty=True, n_jobs=4).fit(fit_n[:1500])
        s_lof = -lof.decision_function(Xe)
        lat_lof = bench_batch1_us(lambda x: lof.decision_function(x), Xe, 100)
        entry_lof = {"auroc": round(float(roc_auc_score(ye, s_lof)), 5), "pr_auc": round(float(average_precision_score(ye, s_lof)), 5), "lat": lat_lof, "kb": serialized_kb(lof)}

        # 4. IsolationForest
        ifo = IsolationForest(n_estimators=100, random_state=pid, n_jobs=1).fit(fit_n)
        s_ifo = -ifo.decision_function(Xe)
        lat_ifo = bench_batch1_us(lambda x: ifo.decision_function(x), Xe, 100)
        entry_ifo = {"auroc": round(float(roc_auc_score(ye, s_ifo)), 5), "pr_auc": round(float(average_precision_score(ye, s_ifo)), 5), "lat": lat_ifo, "kb": serialized_kb(ifo)}

        # 5. PCA Reconstruction Error
        pca = PCA(n_components=10, random_state=pid).fit(fit_n)
        s_pca = np.sqrt(np.mean((Xe - pca.inverse_transform(pca.transform(Xe))) ** 2, axis=1))
        lat_pca = bench_batch1_us(lambda x: pca.inverse_transform(pca.transform(x)), Xe, 250)
        entry_pca = {"auroc": round(float(roc_auc_score(ye, s_pca)), 5), "pr_auc": round(float(average_precision_score(ye, s_pca)), 5), "lat": lat_pca, "kb": serialized_kb(pca)}

        # 6. Supervised Ceilings (HGBDT & RF) if both classes exist
        entry_hgb: dict[str, Any] = {"status": "SINGLE_CLASS_TRAIN"}
        entry_rf: dict[str, Any] = {"status": "SINGLE_CLASS_TRAIN"}
        if len(np.unique(y_sup)) > 1:
            hgb = HistGradientBoostingClassifier(max_depth=6, max_iter=120, random_state=pid).fit(X_sup, y_sup)
            p_hgb = hgb.predict_proba(Xe)[:, 1]
            lat_hgb = bench_batch1_us(lambda x: hgb.predict_proba(x), Xe, 150)
            entry_hgb = {"auroc": round(float(roc_auc_score(ye, p_hgb)), 5), "pr_auc": round(float(average_precision_score(ye, p_hgb)), 5), "lat": lat_hgb, "kb": serialized_kb(hgb)}

            rf = RandomForestClassifier(n_estimators=100, max_depth=12, random_state=pid, n_jobs=1).fit(X_sup, y_sup)
            p_rf = rf.predict_proba(Xe)[:, 1]
            lat_rf = bench_batch1_us(lambda x: rf.predict_proba(x), Xe, 100)
            entry_rf = {"auroc": round(float(roc_auc_score(ye, p_rf)), 5), "pr_auc": round(float(average_precision_score(ye, p_rf)), 5), "lat": lat_rf, "kb": serialized_kb(rf)}

        rec = {
            "pillar": code,
            "dataset_key": dk,
            "n_eval": int(len(ye)),
            "l3_ae_ort": {"auroc": round(au_ae, 5), "pr_auc": round(pr_ae, 5), "lat": lat_ae, "kb": kb_ae},
            "one_class_svm": entry_oc,
            "lof_novelty": entry_lof,
            "isolation_forest": entry_ifo,
            "pca_recon": entry_pca,
            "hist_gbdt_sup": entry_hgb,
            "random_forest_sup": entry_rf,
        }
        results.append(rec)
        print(
            f"  [BASE] {code} ({dk:13s}) "
            f"AE={au_ae:.4f}({lat_ae['p50_us']:.1f}us,{kb_ae:.1f}K) | "
            f"OCS={entry_oc['auroc']:.4f}({entry_oc['lat']['p50_us']:.0f}us,{entry_oc['kb']:.0f}K) | "
            f"LOF={entry_lof['auroc']:.4f}({entry_lof['lat']['p50_us']:.0f}us,{entry_lof['kb']:.0f}K) | "
            f"IFo={entry_ifo['auroc']:.4f}({entry_ifo['lat']['p50_us']:.0f}us,{entry_ifo['kb']:.0f}K) | "
            f"PCA={entry_pca['auroc']:.4f}({entry_pca['lat']['p50_us']:.1f}us,{entry_pca['kb']:.1f}K)",
            flush=True,
        )
    return results


def main() -> int:
    print("=== PAPER B EXTENDED BENCHMARKS (STAGES 5 & 6) ===", flush=True)
    datasets, _ = pb2.load_all_datasets()

    thm1 = run_stage5a_theorem1_guard(datasets)
    msl_w = run_stage5b_msl_windows(datasets["nasa_msl"])
    stage5 = {
        "suite": "paper-b-stage5-theorem1-guard-and-msl-windows",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "theorem1_guard_rule": "accept w < 0 iff wald_z < -1.96 AND n1_cal >= 100",
        "theorem1_neg_slope_evals": thm1,
        "msl_causal_window_ablation": msl_w,
    }
    (JSON_OUT / "stage5_monotone_platt_and_window_ablation.json").write_text(json.dumps(stage5, indent=2), encoding="utf-8")

    stage6_list = run_stage6_extended_baselines(datasets)
    stage6 = {
        "suite": "paper-b-stage6-extended-world-ml-baselines-latency-size",
        "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "baselines": stage6_list,
    }
    (JSON_OUT / "stage6_extended_world_ml_baselines.json").write_text(json.dumps(stage6, indent=2), encoding="utf-8")

    PAPER_DOS.mkdir(parents=True, exist_ok=True)
    for fn in ("stage5_monotone_platt_and_window_ablation.json", "stage6_extended_world_ml_baselines.json"):
        (PAPER_DOS / fn).write_text((JSON_OUT / fn).read_text(encoding="utf-8"), encoding="utf-8")

    print(f"\n=== PAPER B EXTENDED BENCHMARKS SEALED IN {JSON_OUT} ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())