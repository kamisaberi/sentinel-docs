# #08: Real-Time Edge Explainability and Safe Counterfactual Recourse for Cyber-Physical AI: Same-Machine Benchmarking of Amortized Neural Shapley ONNX and Control-Barrier Recourse Against Captum, LIME, Wachter, DiCE, and CEM

**Wave / Tier:** Wave 2 | **Tier A**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** Elsevier EAAI / ESWA (USD 0)  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
Article 13 of the European Union AI Act mandates real-time transparency and human-interpretable root-cause diagnostics for high-risk Cyber-Physical Systems (CPS), while Articles 14--15 require safe fail-safe recourse. Yet mainstream post-hoc explainers (KernelSHAP, LIME, Integrated Gradients) and iterative counterfactual solvers (Wachter, DiCE, CEM) execute in 1.7--46.7 ms per sample while consuming >727--901 MB of RAM---violating 10 ms Programmable Logic Controller (PLC) scan budgets and producing physically infeasible setpoints. Extending our Blackbox Sentinel verification lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, Sentinel-CPS-Qual v2.0, and Projects #0/#6), we benchmark Amortized Neural Shapley ONNX (with an in-graph Exact Efficiency-Axiom Projection Layer) and Amortized Nagumo Control-Barrier Counterfactual ONNX against official Captum 0.9.0, LIME 0.2.0.1, Wachter, DiCE, and CEM on identical pinned single-core hardware (taskset -c 0) across four >=100 MB high-dimensional corpora (HAI 23.05 86ch, ELECTRON ASDU 111ch, Loghub BGL 128ch, and 570-sensor coupled telemetry). Sentinel Neural Shapley achieves #1 Faithfulness Margin across every corpus (0.9163 on HAI, 0.5378 on ELECTRON, 0.9000 on BGL, 0.7822 on 570ch) with exact 0.00e+00 Efficiency-Axiom error in 20.6--50.9 us (649x--2,215x faster than KernelSHAP; 140x--238x faster than LIME) and 60.0--62.2 MB RSS (12.1x--14.4x...

## Key Results & Empirical Highlights
* | Explainer | Del AUC | Ins AUC | Margin | Eff-Axiom Err | Cosine | Mean (us) | P99 (us) | Speedup | RSS (MB) |
* | Captum_KernelShap | 0.4318 | 0.4096 | -0.0223 | 5.00e-06 | 0.6618 | 45680.8 | 66636.5 | 2215.4x | 727.4 |
* | LIME_Tabular | 0.1580 | 0.7087 | 0.5507 | 6.39e-01 | 0.0910 | 3047.2 | 5018.7 | 147.8x | 727.4 |
* | Captum_IntegratedGrad | 0.2480 | 0.7197 | 0.4718 | 3.20e-05 | 0.8103 | 1732.8 | 2780.9 | 84.0x | 727.4 |
* | Captum_DeepLift | 0.3407 | 0.6703 | 0.3296 | 7.37e-01 | 0.7620 | 606.5 | 4521.3 | 29.4x | 727.4 |
* | Captum_GradientShap | 0.3017 | 0.3919 | 0.0902 | 1.84e-01 | 0.7333 | 783.1 | 1525.4 | 38.0x | 727.4 |

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).
