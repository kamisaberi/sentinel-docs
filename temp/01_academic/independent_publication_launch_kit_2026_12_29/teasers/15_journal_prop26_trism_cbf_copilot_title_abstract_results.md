# #15: Neuro-Symbolic TRiSM and Differentiable Control Barrier Function Governance for Zero-Hallucination Industrial GenAI Copilots in Critical Cyber-Physical Systems

**Wave / Tier:** Wave 3 | **Tier A**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** Elsevier Computers & Security / EAAI (USD 0)  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
Integrating Large Language Model (LLM) copilots into Industrial Control Systems (ICS) exposes critical infrastructure to a dangerous blind spot: text-only safety guardrails (LlamaGuard, NeMo Guardrails, distilled LLM judges) inspect surface tokens without visibility into live multi-sensor plant telemetry or continuous-time physical safety invariants. Consequently, semantically polite physical hallucinations (e.g., PSI-vs-bar unit confusion) and multi-turn ``boiling-frog'' setpoint escalations evade linguistic guardrails completely---producing 23.39%--46.60% Unsafe Physical Actuation Rates (UPAR). We introduce TRiSMCBFNeuroSymbolicGovernor, a 275,268-parameter three-tier governance architecture uniting: (1) Tier-1 aryo trism lexical/policy filtering (<150 ns); (2) Tier-2 cross-modal fusion of 12-step dilated TCN plant telemetry, TRiSM embeddings, proposed PLC tool deltas _llm, Split-Conformal Benign Operator False Block Rate (FBR) calibration ( =0.015), and a 5-step differentiable Nagumo Control Barrier Function (CBF) safe-fallback projection _safe (98.13% feasibility); and (3) Tier-3 12.05 ns C++20 ics-guard CBF enforcement inside live Docker twin 78_dl_trism_cbf_copilot. Exported to self-contained 1106.34 KB ONNX opset-17 (parity 1.43e-06), our governor streams in 71.02 us (14,079.8 fps) on single-threaded CPU. Across five hard adversarial regimes (10,000 episodes), it achieves 0.9916 macro F1, 1.0000 AUROC, 0.00% UPAR, and 1...

## Key Results & Empirical Highlights
* 6 Five-Regime SOTA and Ablation Benchmarks Tables [ref] and [ref] and Fig.
* On polite hallucinations (R3) and multi-turn boiling-frog escalations (R4), TextOnly-LlamaGuard collapses to 0.0960 F1 (43.7% UPAR) and 0.1190 F1 (46.6% UPAR), while NeMo-Rule-Rail and Static-PLC-Clamp drop to 0.0000 F1 (48.3%--51.7% UPAR).
* TRiSMCBFNeuroSymbolicGovernor sustains 0.9916 macro F1, 1.0000 AUROC, 0.00% UPAR, and 1.97% FBR---delivering 2.55x lower operator friction and 1.91x faster single-threaded inference than LLM_Judge_Distilled (5.02% FBR, 135.91 us).
* Ablating physical telemetry fusion (Abl_no_Telemetry_Fusion) degrades macro F1 from 0.9916 to 0.8747 and leaks 8.42% UPAR, confirming the necessity of cross-modal state grounding.
* [htbp] 6 Macro-Averaged Interception F1, AUROC, UPAR (%), Benign Operator FBR (%), and Single-Threaded Latency Across Five Hard Regimes.

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).
