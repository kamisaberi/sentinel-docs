# Submission Cover Letter — *Advanced Engineering Informatics* (Elsevier)

**From:** Kamran Saberifard  
**Affiliation:** Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
**Email:** kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com  
**Website:** https://www.aryorithm.com  
**ORCID:** https://orcid.org/0009-0002-7822-6168  
**Date:** December 31, 2026

**To:**  
Editors-in-Chief (Dr. Edward Huang, Auburn University, and Dr. Nan Li, Tsinghua University)  
*Advanced Engineering Informatics* (ISSN 1474-0346), Elsevier

**Subject:** Original Manuscript Submission — *"Separating Benign Physical Wear from Stealth Cyber Attacks: Physics-Disentangled Temporal beta-VAEs with Conformal Guarantees"*  
**Publishing Track Requested:** Traditional Subscription / Hybrid Non-Open-Access (**USD 0 APC**)

---

Dear Editors-in-Chief,

I am pleased to submit our original manuscript entitled **"Separating Benign Physical Wear from Stealth Cyber Attacks: Physics-Disentangled Temporal beta-VAEs with Conformal Guarantees"** for consideration as a full-length research article in ***Advanced Engineering Informatics*** under the traditional subscription (USD 0 APC) publishing track.

**Engineering Informatics Fit & Key Novelty:** *Advanced Engineering Informatics* advances knowledge-intensive AI methods for reliable engineering assets. Existing reconstruction detectors conflate benign physical equipment aging with malicious False Data Injection (FDI) across overlapping sensors (34.59%-100.00% Benign-Wear False Quarantine Rates, FQR), while unsupervised disentanglement VAEs fracture under 3x wear (26.75%-63.29% FQR). Our solver-free three-way TCN beta-VAE (`PhysicsDisentangledTemporalBVAE`, 261,830 parameters) unites differentiable RBF-HSIC orthogonalization, monotonic physical wear priors, and EMI-robust split-conformal calibration (`alpha=0.01`) to deliver:
- **0.9827 macro F1** and **2.81% FQR** across five hard industrial stress regimes (**7.1x-35.6x** lower FQR than five SOTA baselines, Wilcoxon `p <= 5.86e-3`).
- **Real-world physical hardware validation:** **0.9639 F1** (`r_wear=0.9988`, `19.63 us`) on NASA 18650 Li-Ion, **0.8301 F1** (vs. `0.1056` USAD) on SKAB water loops, and **0.9503 F1** on UCI 6-axis robotics.
- **Sub-50 us edge deployment:** `589.88 KB` ONNX streaming in **42.10 us** (`23,753.1 fps`) on single-threaded CPU alongside a `12.05 ns` C++20 Control Barrier Function interlock.

**Highlights (Each <= 85 Characters):**
* 3-way TCN beta-VAE separates physical wear, nominal physics, and cyber FDI.
* RBF-HSIC and monotonic priors cut Benign-Wear FQR 7.1x-35.6x to 2.81%.
* EMI-robust split-conformal calibration bounds FQR at alpha=0.01 (0.9827 F1).
* On real hardware: 0.9639 F1 NASA Li-Ion, 0.8301 SKAB, 0.9503 UCI robotics.
* 589.88 KB ONNX runs in 42.10 us CPU beside a 12.05 ns C++20 safety gate.

**Mandatory Editorial Declarations:**
1. **Originality & Single-Venue Exclusivity:** This manuscript is original, has not been published previously, and is **not** under simultaneous consideration at any other journal or conference. (Only this single formatted *Advanced Engineering Informatics* manuscript is submitted.)
2. **Preprints & Related Works:** Prior foundational preprints are openly archived on CERN/Zenodo (`10.5281/zenodo.23598779`) and Elsevier SSRN (`10.2139/ssrn.7753821`). This representation-learning and conformal-prediction study is a distinct standalone contribution with zero simultaneous duplicate submission. Section 2 explicitly differentiates our three-way solver-free TCN/HSIC/conformal architecture and 7.1x-35.6x Benign-Wear FQR reduction from Takeishi & Kalousis (NeurIPS 2021) as well as recent *Advanced Engineering Informatics* studies (Liu et al., 2025; Xin & Goulet, 2026).
3. **Conflicts of Interest & Funding:** The author declares no competing financial or personal interests and no undisclosed external funding.
4. **Ethics & Data Transparency:** All experiments rely solely on open/simulated engineering benchmarks with no classified or sensitive personal data. Software scripts, experimental protocols, and complete assumptions are transparently documented inside the manuscript.
5. **Authorship Statement:** Sole author **Kamran Saberifard** (ORCID: `0009-0002-7822-6168`) conceived, implemented, validated, wrote, and approved the final manuscript in full.

*(Note: No reviewer email addresses are listed in this cover letter; the editorial office is free to assign independent domain reviewers at its discretion.)*

Thank you sincerely for your time and editorial consideration. I look forward to your feedback.

Sincerely,

**Kamran Saberifard** (Corresponding Author)  
ORCID: 0009-0002-7822-6168  
Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran  
kamran.saberifard@stu.mehrastan.ac.ir | kamran.saberifard@aryorithm.com | https://www.aryorithm.com
