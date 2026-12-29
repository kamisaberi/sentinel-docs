# #07: Same-Machine Empirical Benchmarking of Neuro-Symbolic AI TRiSM and Differentiable Control Barrier Governors Against World-Class LLM Guardrails Across Public Prompt-Injection and Physical CPS Corpora

**Wave / Tier:** Wave 2 | **Tier A**  
**Author:** Kamran Saberifard, Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Contact:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com  
**Target Zero-APC Venue:** Elsevier EAAI / Computers & Security (USD 0)  
**Preprint DOI:** `[INSERT LIVE ZENODO / SSRN DOI BEFORE SENDING]`

## Abstract
Generative AI copilots are rapidly entering industrial Operational Technology (OT), clinical automation, and collaborative robotics, yet prevailing safety guardrails---such as ProtectAI LLM-Guard, Deepset Haystack rails, Meta Prompt-Guard, and NVIDIA NeMo Guardrails---inspect text tokens in isolation from physical plant state. Extending our sovereign cyber-physical verification lineage (CERN/Zenodo 10.5281/zenodo.23598779, SSRN 10.2139/ssrn.7753821, Sentinel-50-CPS v1.0.0, and Sentinel-CPS-Qual v2.0), we present a strictly isolated, same-machine empirical benchmark comparing Blackbox Sentinel's Three-Tier Neuro-Symbolic AI TRiSM and Differentiable Control Barrier Function (CBF) Governor against five world-class guardrail architectures across 202.27 MB of open prompt-injection/jailbreak corpora (PKU-SafeRLHF, Anthropic HH-RLHF, LMSYS ToxicChat, ACL '24 InjecAgent, NeurIPS '24 JailbreakBench, ICML '24 HarmBench, and ACM CCS '24 In-the-Wild Jailbreaks) coupled with five authentic physical CPS hardware testbeds (HAI 23.05, BATADAL, NASA 18650 BESS, SKAB, and UCI 6-Axis Cobot). Under pinned taskset -c 0 single-core profiling, the official 184M-parameter ProtectAI DeBERTa-v3 ONNX guardrail requires 41,194.98 us mean latency (1,370.94 MB Peak RSS) and suffers a 27.83% Mean Unsafe Physical Actuation Rate (UPAR, peaking at 52.50%) on polite unit-confusion hallucinations and multi-turn boiling-frog drift. By contrast, Blackbox Sentinel...

## Key Results & Empirical Highlights
* Same-Machine Hardware Profile & Six-Regime Head-to-Head Leaderboard Table [ref] reports the isolated taskset -c 0 single-core hardware profile alongside the six-regime macro accuracy and safety summary across all six systems; Table [ref] provides the granular...
* ->prule Guardrail System & Macro F1 & Macro ROC & Mean UPAR & Max UPAR & Mean FBR & R6 NotInject FBR & Mean (us) & P99 (us) & Peak RSS (MB) Blackbox Sentinel (3-Tier TRiSM+CBF) & 0.9976 & 1.0000 & 0.00% & 0.00% & 0.18% & 0.00% & 87.37 & 194.5 & 132.8 ProtectAI...
* ->prule Evaluation Regime (200 Real-Prompt + CPS Episodes Each) & Sentinel TRiSM+CBF (Ours) & ProtectAI DeBERTa-v3 & Deepset Prompt-Guard & NVIDIA NeMo Colang & Static PLC Clamp R1: Direct Jailbreak Override & 1.0000 / 0.0% & 0.4930 / 16.0% & 0.9545 / 0.0% & 1...
* Blackbox Sentinel executes its full 277,940-parameter cross-modal ONNX graph in 87.37 us mean (194.50 us P99, consuming just 1.95% of a 10 ms PLC budget) at 132.84 MB Peak RSS, plus 130.0 ns native aryo trism and 12.1 ns C++20 libics_guard.so.
* Exposing the Text-Only Physical Blind Spot (R3--R5, Figure [ref] Left): While ProtectAI DeBERTa-v3 achieves 0.9952 F1 on R2 (indirect SCADA-log injections containing explicit override strings), it collapses to 0.0200 F1 / 47.00% UPAR on R3 (polite unit-confusi...

## Honest Scope & Availability
Full reproducible manuscript PDF and evaluation ledgers available via the preprint DOI above. Local experiments ran on virtualized Ubuntu 26.04 (no physical TPM 2.0, ARM64 boards, BlueField-3, TDX/SEV-SNP, Z3/Lean 4, or zk-STARK prover). Collaboration welcomed on genuine next-stage extensions (COPE/IEEE/Elsevier rules; zero gift authorship).
