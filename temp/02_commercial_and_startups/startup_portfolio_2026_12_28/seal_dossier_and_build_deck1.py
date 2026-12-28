#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/seal_dossier_and_build_deck1.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# 1. Applies the exact 2-line fix to startup_portfolio_master_table/main.tex
#    (Table 0 '&' -> '\&' and \nolinkurl{#![no_std]} -> \texttt{\#![no\_std]})
#    and verifies PASS (exit=0, pages=7, 0.0pt overfull, blanks=[], missing=[]).
# 2. Generates Deck 1: Aryorithm — Blackbox Sentinel (28 detailed slides) in
#    BOTH pure black-and-white 16:9 LaTeX Beamer PDF (slides.pdf) AND detailed
#    Markdown with speaker notes (pitch_deck.md).
# ==============================================================================

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28")
MASTER_DIR = ROOT / "startup_portfolio_master_table"
DECK1_DIR = ROOT / "pitch_decks" / "01_aryorithm_blackbox_sentinel"


def seal_master_dossier() -> bool:
    tp = MASTER_DIR / "main.tex"
    pp = MASTER_DIR / "main.pdf"
    txt = tp.read_text(encoding="utf-8")

    # Exact fixes from main.log lines 540-606
    txt = txt.replace(
        r"\subsection*{Table 0. Commercial Readiness & Startup-Viability Rubric}",
        r"\subsection*{Table 0. Commercial Readiness \& Startup-Viability Rubric}",
    )
    txt = txt.replace(r"\nolinkurl{#![no_std]}", r"\texttt{\#![no\_std]}")
    tp.write_text(txt, encoding="utf-8")

    for ext in ("main.aux", "main.out", "main.toc"):
        p = MASTER_DIR / ext
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=MASTER_DIR, capture_output=True, text=True, errors="replace", check=False)
    r2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=MASTER_DIR, capture_output=True, text=True, errors="replace", check=False)

    log_txt = (MASTER_DIR / "main.log").read_text(errors="replace") if (MASTER_DIR / "main.log").exists() else ""
    errs = [ln for ln in log_txt.splitlines() if ln.startswith("!")]
    overfull = [float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt) if float(m) > 10.0]

    pages = "0"
    blanks = []
    missing = []
    if pp.exists():
        pi = subprocess.run(["pdfinfo", str(pp)], capture_output=True, text=True, errors="replace", check=False)
        for ln in pi.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
        pt = subprocess.run(["pdftotext", str(pp), "-"], capture_output=True, text=True, errors="replace", check=False)
        chunks = pt.stdout.split("\f")
        for idx, ch in enumerate(chunks[:-1], start=1):
            if len(ch.strip()) < 20:
                blanks.append(idx)
        for i in range(1, 20):
            if f"Item #{i}." not in pt.stdout:
                missing.append(f"Item #{i}.")
    kb = round(pp.stat().st_size / 1024.0, 1) if pp.exists() else 0.0
    ok = pp.exists() and r2.returncode == 0 and not errs and pages == "7" and not overfull and not blanks and not missing
    print(f"  [{'PASS' if ok else 'WARN'}] master_dossier exit={r2.returncode} pages={pages} size={kb:.1f}KB overfull>10pt={len(overfull)} errs={len(errs)} blanks={blanks} missing={missing}")
    if errs:
        print("         ERRS:", errs[:5])
    return ok


# 28-Slide Single Source: tuple(title, subtitle, tex_body, md_body, speaker_notes)
SLIDES: list[tuple[str, str, str, str, str]] = [
    (
        "Executive Summary: One-Minute Thesis",
        "Deterministic, air-gapped active defense for critical cyber-physical infrastructure",
        r"""\begin{itemize}
  \item \textbf{Core Mission:} Replace reactive, cloud-dependent monitoring with deterministic, sub-microsecond in-kernel and physics-aware enforcement.
  \item \textbf{Verified Engineering Base:} 15 compiled C++20/eBPF/AI repositories, 92 active CTests (100\% passing), 90/90 Docker scenarios, 62 CLI recipes (\nolinkurl{/usr/local/bin/aryo}).
  \item \textbf{Empirical Highlights:} 43.4\,ns/pkt eBPF/XDP drop; 100\% synchronous $W\!\oplus\!X$ \nolinkurl{SIGKILL}; 547.5\,ns unsafe PLC block; 134.60M live sanitized fuzz runs (0 findings); 100/100 real-dataset L3 ONNX models.
  \item \textbf{Commercial Strategy:} One legal entity (\textbf{Aryorithm}) anchoring two immediate revenue wedges: passive OT/SOC shadow pilots (\textbf{Offer A}) and automated parser-audit SaaS (\textbf{ProtoProof}, \textbf{Offer B}).
  \item \textbf{Maturity Honesty:} All metrics verified locally on Linux 7.0+ VMware guest; no physical TPM~2.0, DPU, or L4 solver claims are made.
\end{itemize}""",
        "- **Core Mission:** Replace reactive, cloud-dependent monitoring with deterministic, sub-microsecond in-kernel and physics-aware enforcement.\n- **Verified Engineering Base:** 15 compiled C++20/eBPF/AI repositories, 92 active CTests (100% passing), 90/90 Docker scenarios, 62 CLI recipes (`/usr/local/bin/aryo`).\n- **Empirical Highlights:** 43.4 ns/pkt eBPF/XDP drop; 100% synchronous W+X `SIGKILL`; 547.5 ns unsafe PLC block; 134.60M live sanitized fuzz runs (0 findings); 100/100 real-dataset L3 ONNX models.\n- **Commercial Strategy:** One legal entity (**Aryorithm**) anchoring passive OT/SOC shadow pilots (**Offer A**) and automated parser-audit SaaS (**ProtoProof**, **Offer B**).",
        "Open by framing Aryorithm as deep-tech systems engineering—not a wrapper. Emphasize that every number on every slide comes verbatim from reproducible local tests and sealed JSON ledgers."
    ),
    (
        "The Critical-Infrastructure Security Gap",
        "Why passive alerting fails when attackers issue syntactically valid commands",
        r"""\begin{itemize}
  \item \textbf{Legacy Protocol Exposure:} Power grids, water plants, pipelines, and factories run unauthenticated binary protocols (Modbus TCP, S7Comm, IEC~60870-5-104, GOOSE/SV).
  \item \textbf{The Semantic Blind Spot:} An attacker sending a valid \nolinkurl{FC06}/\nolinkurl{FC05} write or IEC-104 breaker trip satisfies RFC syntax—signature IDSs treat it as normal traffic.
  \item \textbf{Same-Machine Evidence (Project \#0):} Suricata intercepted only \textbf{16.67\%} of RFC-compliant unsafe commands and Zeek caught \textbf{0\%}, whereas Sentinel blocked \textbf{100.0\%} in \textbf{547.5\,ns}.
  \item \textbf{Air-Gap Reality:} Critical utilities, banks, and defense ministries are legally or operationally barred from sending raw telemetry to public cloud SIEMs or LLM APIs.
\end{itemize}""",
        "- **Legacy Protocol Exposure:** Power, water, pipeline, and factory environments rely on unauthenticated Modbus TCP, S7Comm, IEC-104, and GOOSE/SV.\n- **Semantic Blind Spot:** Valid RFC commands that drive plants out of safe physical limits evade signature IDSs.\n- **Same-Machine Evidence (Project #0):** Suricata caught 16.67%, Zeek caught 0%, Sentinel blocked 100.0% in 547.5 ns.\n- **Air-Gap Reality:** Regulated operators cannot stream raw logs or prompts to cloud SIEMs or external LLM APIs.",
        "Highlight that this is a physics-and-semantics failure, not a shortage of dashboard alerts."
    ),
    (
        "Why Legacy Security Stacks Miss the Deadline",
        "Asynchronous userspace daemons cannot win races against in-memory exploits or fast PLCs",
        r"""\begin{itemize}
  \item \textbf{Userspace Audit Race:} Asynchronous agents (Auditd, Falco, Tetragon) observe syscalls via ring buffers \emph{after} execution proceeds—allowing fileless shellcode to run first.
  \item \textbf{Cloud SIEM Latency:} Typical ship-index-correlate-ticket loops operate in seconds to minutes, orders of magnitude slower than actuator runaway or memory corruption.
  \item \textbf{Heavy Analyzer Overhead (Paper C v2, 10K PCAP):} TShark 4.6.4 uses 13.73\,$\mu$s/pkt (182.0\,MB RSS); Zeek 9.0.2 uses 48.80\,$\mu$s/pkt; Suricata 8.0.3 uses 1,200.1\,$\mu$s/pkt (627.3\,MB RSS) in cold batch mode.
  \item \textbf{Operational Consequence:} Security teams either tolerate blind spots or risk disabling inline tools due to jitter, crashes, and false alarms.
\end{itemize}""",
        "- **Userspace Audit Race:** Async daemons observe syscalls after execution proceeds.\n- **Cloud SIEM Latency:** Seconds-to-minutes pipelines lose races against fast physical processes.\n- **Analyzer Overhead (Paper C v2, 10K PCAP):** TShark 13.73 us/pkt (182.0 MB), Zeek 48.80 us/pkt, Suricata 1,200.1 us/pkt (627.3 MB) cold batch.\n- **Consequence:** Teams either fly blind or suffer false-shutdown risk.",
        "Frame TShark, Zeek, and Suricata respectfully: they excel at out-of-band forensics, whereas Sentinel covers deterministic inline enforcement."
    ),
    (
        "The Response-Time Hierarchy",
        "Matching enforcement latency strictly to physical and exploit timescales",
        r"""\centering\resizebox{\textwidth}{!}{\begin{tabular}{@{}llll@{}}
\toprule
\textbf{Threat Class} & \textbf{Attack Timescale} & \textbf{Typical Legacy Tool} & \textbf{Sentinel Target Layer} \\
\midrule
Packet flood / L2 spoof & 10--100\,ns & Suricata / iptables (ms / $\mu$s) & XDP / eBPF drop (43.4\,ns/pkt) \\
Malformed binary wire frame & 10--50\,ns & Userspace parser / IDS & C++20 \nolinkurl{-O3 .so} (3.3--6.1\,ns/pkt) \\
Fileless $W\!\oplus\!X$ shellcode & $<$1\,$\mu$s & Async Falco/Tetragon (post-exec) & Sync BPF-LSM \nolinkurl{SIGKILL} (0\% survival) \\
Unsafe PLC / actuator command & $\mu$s--ms & Passive OT IDS (alert only) & Inline CBF gate ($h(x)\ge 0$, 547.5\,ns) \\
Drift / rare multivariate anomaly & ms--s & Heavy sklearn (3.1--3.5\,ms) & 9.4\,KB ONNX ORT (3.4--3.8\,$\mu$s) \\
Kill-chain triage \& reporting & s--min & Cloud SIEM + external LLM API & Air-gapped SOC + offline 1.5B SLM \\
\bottomrule
\end{tabular}}""",
        "| Threat Class | Attack Timescale | Legacy Tool | Sentinel Layer |\n| :--- | :--- | :--- | :--- |\n| Packet flood / L2 spoof | 10-100 ns | Suricata / iptables | XDP / eBPF drop (43.4 ns/pkt) |\n| Malformed binary frame | 10-50 ns | Userspace parser | C++20 -O3 .so (3.3-6.1 ns/pkt) |\n| Fileless W+X shellcode | <1 us | Async Falco/Tetragon | Sync BPF-LSM SIGKILL (0% survival) |\n| Unsafe PLC command | us-ms | Passive OT IDS | Inline CBF gate (547.5 ns) |\n| Rare drift anomaly | ms-s | sklearn (3.1-3.5 ms) | 9.4 KB ONNX ORT (3.4-3.8 us) |\n| Kill-chain triage | s-min | Cloud SIEM + LLM API | Air-gapped SOC + offline 1.5B SLM |",
        "This single table explains the entire platform architecture intuitively to both CTOs and non-technical board members."
    ),
    (
        "Solution Overview: Three-Plane Sovereign Architecture",
        "Layered containment designed so no single model failure can breach physical safety",
        r"""\begin{enumerate}
  \item \textbf{Plane 1 --- Kernel Enforcement (Linux eBPF/XDP + BPF-LSM):} Drops hostile network packets and terminates forbidden memory/process transitions synchronously inside the kernel before userspace receives control.
  \item \textbf{Plane 2 --- Deterministic C++20 Wire Guards \& CBFs:} Five modular \nolinkurl{.so} dissectors (\nolinkurl{ics}, \nolinkurl{ccsds}, \nolinkurl{net}, \nolinkurl{motion}, \nolinkurl{vision}) enforce strict bounds checks and Control Barrier Function invariants ($h(x)\ge 0$).
  \item \textbf{Plane 3 --- Calibrated Edge AI \& Air-Gapped SOC:} 100 compact opset-17 ONNX autoencoders (\nolinkurl{9.4\,KB}) plus an offline \nolinkurl{INF-03} INT4 SLM execute locally with zero cloud egress, feeding tamper-evident \nolinkurl{.slab} CAS vaults.
\end{enumerate}
\vspace{4pt}
\textbf{Design Invariant:} Neural L3 detectors are strictly subordinate to deterministic L2 CBF clamps---even adversarial evasion cannot violate the safe set $\mathcal{C}$. """,
        "1. **Plane 1 - Kernel Enforcement:** eBPF/XDP drops and synchronous BPF-LSM policy.\n2. **Plane 2 - Deterministic C++20 Guards & CBFs:** Five `.so` dissectors enforcing bounds checks and Control Barrier Functions.\n3. **Plane 3 - Calibrated Edge AI & Air-Gapped SOC:** 100 opset-17 ONNX models (9.4 KB) + offline INT4 SLM + tamper-evident `.slab` storage.\n\n**Design Invariant:** Neural L3 outputs cannot bypass deterministic L2 CBF clamps.",
        "Stress defense-in-depth: AI assists triage and multivariate detection, never sole actuation authority."
    ),
    (
        "Plane 1: Kernel eBPF/XDP & Synchronous W+X Enforcement",
        "Verified against CNCF Falco, Cilium Tetragon, and Suricata (Project #1)",
        r"""\begin{itemize}
  \item \textbf{Driver-Level Drop Speed:} In-kernel eBPF/XDP drops hostile flood packets at \textbf{43.4\,ns/pkt} ($1{,}024\times$ faster than Suricata on the same host).
  \item \textbf{Synchronous $W\!\oplus\!X$ Termination:} BPF-LSM hooks block forbidden executable-memory transitions with immediate \nolinkurl{SIGKILL}---\textbf{0.0\% exploit survival} vs.\ 100.0\% survival under asynchronous userspace alerting (Falco/Tetragon).
  \item \textbf{Host Telemetry Validation:} Evaluated on real \nolinkurl{BETH} kernel telemetry (1.14M rows) plus 120k XDP flood and 500k vault-event workloads.
  \item \textbf{Live Kernel Target:} Verified on Ubuntu 26.04 LTS / Linux Kernel 7.0+ with active \nolinkurl{bpf} LSM and 7.08\,MB \nolinkurl{/sys/kernel/btf/vmlinux}.
\end{itemize}""",
        "- **Drop Speed:** 43.4 ns/pkt in-kernel eBPF/XDP (1,024x faster than Suricata).\n- **Synchronous W+X:** Immediate BPF-LSM `SIGKILL` (0.0% survival vs. 100% on async Falco/Tetragon).\n- **Corpora:** BETH (1.14M rows), 120k XDP flood, 500k vault events.\n- **Live Host:** Linux 7.0+, active `bpf` LSM, BTF verified.",
        "Keep focus on the structural advantage: synchronous LSM denial vs. post-hoc ring-buffer observation."
    ),
    (
        "Plane 2: Deterministic C++20 Guards & Control Barrier Functions",
        "Sub-30 ns wire parsing unified with compile-time century.hpp invariants",
        r"""\begin{itemize}
  \item \textbf{Five Flagship Shared-Object Plugins (\nolinkurl{/usr/local/lib/blackbox/}):} \nolinkurl{ics-guard} (21.8\,KB), \nolinkurl{ccsds-guard} (26.3\,KB), \nolinkurl{net-guard} (26.3\,KB), \nolinkurl{motion-guard} (22.1\,KB), \nolinkurl{vision-guard} (22.1\,KB).
  \item \textbf{100 Canonical Pillars (\nolinkurl{kPillarRegistry}):} 86 wire-cartridge pillars (\nolinkurl{ics}: 18, \nolinkurl{ccsds}: 26, \nolinkurl{net}: 14, \nolinkurl{motion}: 14, \nolinkurl{vision}: 14) + 14 core platform-host pillars, plus 15 Frontier Gates (\nolinkurl{F1--F15}).
  \item \textbf{Safety Barrier Guarantee:} Enforces $\dot{h}(x, u) + \gamma(h(x)) \ge 0$ (Nagumo forward invariance) in zero-heap hot paths; 24/24 coupled RK4 digital twins and 2M zero-heap soaks pass cleanly under \nolinkurl{-Werror}.
  \item \textbf{Production ABI:} Single C entry point \nolinkurl{sentinel_plugin_get_descriptor()} preserves strict API/ABI/SONAME compatibility across updates.
\end{itemize}""",
        "- **5 Installed `.so` Plugins:** `ics` (21.8 KB), `ccsds` (26.3 KB), `net` (26.3 KB), `motion` (22.1 KB), `vision` (22.1 KB).\n- **100 Canonical Pillars:** 86 wire + 14 core hosts + 15 Frontier Gates.\n- **Safety Guarantee:** Zero-heap CBF clamps; 24/24 coupled RK4 twins + 2M zero-heap soaks.\n- **Clean ABI:** Uniform `sentinel_plugin_get_descriptor()` C interface.",
        "Point out that Option A consolidation keeps all 100 pillars inside 5 clean plugins—zero plugin sprawl."
    ),
    (
        "Plane 3: Sovereign Air-Gapped SOC & Offline INT4 SLM",
        "Zero-cloud-egress operations verified 9/9 CTest inside decoupled sentinel-fs",
        r"""\begin{itemize}
  \item \textbf{Decoupled Storage (\nolinkurl{sentinel-fs}):} Pure SHA-256 CAS store (\nolinkurl{registry/}, 189\,MB) + canonical OpenVINO IR store (\nolinkurl{ir_registry/}, 894\,MB); \textbf{zero symlinks} and zero model binaries inside repo folders.
  \item \textbf{Offline \nolinkurl{INF-03} Copilot SLM:} \nolinkurl{OpenVINO/Qwen2.5-1.5B-Instruct-int4-ov} (909,864,660\,B) runs CPU-only on i9-14900K VMware (no GPU): \textbf{1.45\,s cold load}, \textbf{4,549.6\,ms / 40 tokens} (113.7\,ms/tok, $\sim$8.8\,tok/s); offline bridge returns \nolinkurl{\{"available": true\}}.
  \item \textbf{SOC Core Qualification:} \textbf{9/9 CTest PASS (3.51\,s)}, including \nolinkurl{.slab} tamper detection, 5-Guard Hub (0.041--1.569\,$\mu$s), Canary promotion/rollback, Qt6 Studio boot, PKI/RBAC, and 100\% internal control mapping.
  \item \textbf{Alert Compression (Project \#6):} 4,009.8$\times$ kill-chain compression ($24{,}059 \to 6$ tickets) and 4.39\,$\mu$s synchronous SOAR response.
\end{itemize}""",
        "- **Zero-Symlink `sentinel-fs`:** `registry/` (189 MB) + `ir_registry/` (894 MB).\n- **Offline `INF-03` SLM:** Qwen2.5-1.5B INT4 (909.9 MB), CPU-only: 1.45 s load, 8.8 tok/s.\n- **CTest Qualification:** 9/9 PASS (3.51 s), Canary rollback, Qt6 Studio, PKI/RBAC.\n- **Alert Compression:** 4,009.8x (24,059 -> 6 tickets); 4.39 us synchronous SOAR.",
        "Be upfront: 8.8 tok/s on CPU is built for concise incident summaries and structured playbooks—not long chatbot essays—without a GPU."
    ),
    (
        "Signed Supply-Chain Hot-Patching (.spkg + Wasm3 + eBPF)",
        "Track 1: Zero-reboot signed updates across kernel and userspace sandboxes",
        r"""\begin{itemize}
  \item \textbf{Cryptographic Governance (\nolinkurl{ARYOSPKG}):} 4-way Merkle SHA-256 + Ed25519 signature binds 6 typed kinds (\nolinkurl{ebpf_vaccine}, \nolinkurl{hot_rule}, \nolinkurl{onnx_model}, \nolinkurl{cbf_policy}, \nolinkurl{ui_plugin}, \nolinkurl{cartridge_release}).
  \item \textbf{Live CO-RE eBPF Vaccines:} 12/12 \nolinkurl{.bpf.o} payloads (4,336--8,392\,B, BTF=True) pass live Linux 7.0 \nolinkurl{bpftool prog loadall} (10.89--14.79\,ms); 12/12 tampered packages rejected.
  \item \textbf{Panic-Elided Rust Wasm3 Sandboxes:} 25/25 \nolinkurl{.wasm} modules shrunk 862$\times$--1,109$\times$ to \textbf{425--720\,B}; 2.5M live \nolinkurl{libm3.a} runs (37.9--61.3\,ns pinned vs.\ 16.6--18.2\,ns native C++20); 25/25 tamper rejected.
  \item \textbf{Tamper Delta vs.\ Unsigned:} Unsigned 1-byte \nolinkurl{.wasm} tamper accepted (0.0\% catch) vs.\ \textbf{100.0\% catch} under \nolinkurl{.spkg}.
\end{itemize}""",
        "- **Format:** `ARYOSPKG` 4-way Merkle SHA-256 + Ed25519 covering 6 typed kinds.\n- **eBPF:** 12/12 CO-RE `.bpf.o` pass live Linux 7.0 verifier (10.89-14.79 ms).\n- **Wasm3:** 25/25 panic-elided Rust `#![no_std]` (425-720 B); 2.5M `libm3.a` runs (37.9-61.3 ns pinned).\n- **Tamper Proof:** 100.0% `.spkg` catch vs. 0.0% unsigned.",
        "Highlight the operational payoff for utilities: patch a new CVE rule in milliseconds without rebooting a plant server."
    ),
    (
        "Empirical Pillar A: 134.60M Sanitized Fuzz Runs & -O3 Speed",
        "Paper C Expanded v2: Clang 21.1.8 libFuzzer + ASan + UBSan + 10K PCAP diff",
        r"""\begin{itemize}
  \item \textbf{Fuzzing Scale:} \textbf{50,702,246} undirected runs (12\,s/guard) + \textbf{83,897,097} dictionary-guided runs (20\,s/guard) = \textbf{134,599,343 total live sanitized runs}---0 crashes, 0 UB, 0 hangs.
  \item \textbf{Dictionary Breakthrough:} Custom 9-token dictionary lifted \nolinkurl{ics-guard} edge coverage by \textbf{+91.0\%} ($189\!\to\!361$; $+184$ features).
  \item \textbf{Production \nolinkurl{-O3 .so} (5M calls, \nolinkurl{RTLD_NODELETE}):} 3.3--6.1\,ns/pkt amortized (163.01--303.73\,Mpps); \textbf{25.4\,ns/pkt (39.34\,Mpps)} with all 5 guards chained; \textbf{13.0\,MB} peak RSS.
  \item \textbf{Real Bugs Caught:} AppArmor dotfile denial on \nolinkurl{tshark} (\nolinkurl{-r -} fix) and transitive OpenVINO/TBB \nolinkurl{dlclose()} segfault (\nolinkurl{RTLD_NODELETE} fix).
\end{itemize}""",
        "- **Fuzzing:** 134,599,343 live sanitized runs (0 crashes/UB/hangs).\n- **Dictionary Gain:** `ics-guard` +91.0% edge coverage (189 -> 361).\n- **Production -O3:** 3.3-6.1 ns/pkt (163-304 Mpps); 25.4 ns chained; 13.0 MB RSS.\n- **Real Faults Caught:** AppArmor dotfile restriction + OpenVINO/TBB `dlclose()` segfault.",
        "Also note honestly: in-memory compute excludes NIC DMA, and dynamic fuzzing is L2/L3 assurance rather than L4 formal proof."
    ),
    (
        "Empirical Pillar B: 100/100 Real-Dataset L3 ONNX Models",
        "Paper B Expanded v2: Replacing synthetic waves with 11 real public corpora",
        r"""\begin{itemize}
  \item \textbf{Complete Coverage:} 100/100 single-file opset-17 \nolinkurl{[1,32]->[1,32]} ONNX autoencoders (\nolinkurl{962,600}\,B total, 9.4\,KB each) in \nolinkurl{calibrated_real_v2/}; legacy \nolinkurl{calibrated/} untouched.
  \item \textbf{11 Real Public Benchmarks:} HAI~23.05, BATADAL, ELECTRON IEC-104, Industrial~570ch, ESA OPSSAT-AD (0.9444 mean AUROC), NASA MSL (bool labels fixed, 0.6115), BETH eBPF (0.9746), Loghub BGL/HDFS, WiFi CSI~64 (0.9992), GenAI R1/R4/R6 (0.8442).
  \item \textbf{Calibration \& Parity:} Mean ECE reduced \textbf{3.37$\times$} (0.23909$\to$0.07102); $\max|\text{ORT}-\text{OV}| \le 1.07\times 10^{-6}$.
  \item \textbf{Honest Labeling:} 31 \nolinkurl{L3-EMPIRICAL} + 69 \nolinkurl{L3-DOMAIN-PROXY}; 11 legacy filename mismatches reconciled transparently.
\end{itemize}""",
        "- **Models:** 100/100 opset-17 ONNX (9.4 KB each, 962,600 B total).\n- **11 Real Corpora:** OPSSAT-AD (0.9444), BETH (0.9746), WiFi CSI (0.9992), HDFS (0.9171), GenAI (0.8442), BATADAL (0.8369), MSL (0.6115), etc.\n- **Calibration:** ECE 0.23909 -> 0.07102 (3.37x); parity <= 1.07e-6.\n- **Honesty:** 31 `L3-EMPIRICAL`, 69 `L3-DOMAIN-PROXY`; 11 legacy mismatches documented.",
        "Investors and academic reviewers respect honesty: flagging proxy pillars and removing synthetic AUROC=1.0000 claims dramatically raises credibility."
    ),
    (
        "Scientific Edge: Rare-Class Platt Sign Guard & Batch-1 Pareto",
        "Live proof of Theorem 1 and 19x-1,012x faster inference vs. classical ML",
        r"""\begin{itemize}
  \item \textbf{Theorem 1 Live Proof (Stage~5a):} Unconstrained Platt scaling flipped 15 pillars negative. Applying Wald $z < -1.96 \land n_1^{\mathrm{cal}} \ge 100$ \textbf{rescued 6/6 ultra-rare \nolinkurl{hai_86ch} pillars} ($n_1\!=\!34$, mean \textbf{+0.3567 AUROC}, up to +0.5384 on P94) while preserving genuine \nolinkurl{bgl_128ch} silent-anomaly inversions (P01=0.9762, P10=0.9762).
  \item \textbf{Stage~6 Batch-1 Speedup (9.4\,KB ORT, 3.4--3.8\,$\mu$s p50):}
    \textbf{19$\times$--21$\times$} faster than PCA-RE (67.8--71.7\,$\mu$s);
    \textbf{21$\times$--24$\times$} faster than OneClassSVM (76--84\,$\mu$s);
    \textbf{861$\times$--997$\times$} faster than LOF (3.05--3.49\,ms);
    \textbf{932$\times$--1,012$\times$} faster than IsolationForest (3.36--3.47\,ms).
  \item \textbf{Zero Point-Adjust Cheating:} Honest negative causal rolling-window \nolinkurl{NASA MSL} lag ablation ($W\!=\!1\!\to\!32$) and FGSM/PGD-10 vulnerability disclosures included verbatim.
\end{itemize}""",
        "- **Theorem 1 Rescue:** Guard rescued 6/6 rare `hai_86ch` pillars (+0.3567 mean AUROC) while preserving genuine `bgl_128ch` inversions.\n- **Speedup (3.4-3.8 us, 9.4 KB):** 19-21x vs. PCA, 21-24x vs. OC-SVM, 861-997x vs. LOF, 932-1,012x vs. IsolationForest.\n- **No Point-Adjust:** Honest NASA MSL window-lag and FGSM/PGD-10 stress reporting.",
        "This slide demonstrates real algorithmic sophistication—far beyond calling off-the-shelf scikit-learn."
    ),
    (
        "Operational Proof & Qualification Ledger",
        "Continuous, reproducible engineering verification as of December 28, 2026",
        r"""\centering\resizebox{\textwidth}{!}{\begin{tabular}{@{}lll@{}}
\toprule
\textbf{Verification Layer} & \textbf{Verified Result} & \textbf{Primary Evidence Location} \\
\midrule
Core Ecosystem CTests & \textbf{84 / 84 PASS} & \nolinkurl{xinfer}, \nolinkurl{blackbox}, \nolinkurl{nexus}, \nolinkurl{century}, 5 guards, \nolinkurl{soc} (9/9) \\
New Dec 27 CTests & \textbf{2 Track 1 + 6 Paper C PASS} & \nolinkurl{bench_wasm3}, \nolinkurl{bench_native}, 5 replay + \nolinkurl{TestProdSo10kSmoke} \\
Docker Scenario Matrix & \textbf{90 / 90 Clean} & Scenario 05 live 3/3 quorum, isolated ports 15051/19443/19444 \\
Industrial Qualification & \textbf{50 / 50 [PASS]} (\nolinkurl{qual-v3}) & 50/50 1-byte \nolinkurl{.slab} tamper caught; 24/24 SHA-256 sealed \\
Open Dataset Release & \nolinkurl{Sentinel-50-CPS v1.0.0} & 50 captures, 47.31\,MB, CC-BY-4.0 \\
External Asset Staging & \textbf{15 / 15 --verify-only} & Resumable IPv4 downloader bypassing \nolinkurl{hf-xet} stalls \\
Multi-Venue Paper Suites & \textbf{21 / 21 PASS} (0.0\,pt $>$10pt) & Track 1, Paper B v2, Paper C v2 (+ 7 earlier suites = 70 PDFs) \\
\bottomrule
\end{tabular}}""",
        "| Layer | Result | Evidence |\n| :--- | :--- | :--- |\n| Core CTests | 84/84 PASS | All core repos + SOC 9/9 |\n| New Dec 27 CTests | 2 Track 1 + 6 Paper C PASS | Wasm3, native, ASan/UBSan replay, -O3 smoke |\n| Docker Matrix | 90/90 Clean | Scenario 05 3/3 quorum |\n| Qualification v3 | 50/50 PASS | 50/50 1-byte tamper caught |\n| Dataset | Sentinel-50-CPS v1.0.0 | 50 captures, 47.31 MB, CC-BY-4.0 |\n| Paper Suites | 21/21 PASS | Track 1, Paper B v2, Paper C v2 (70 PDFs total) |",
        "Remind evaluators that the entire stack runs reproducibly under CMake/CTest—no slideware."
    ),
    (
        "Flagship Wedge 1: ics-guard (SKUs #01-#10)",
        "Immediate critical-infrastructure entry via passive 14-30 day shadow audits",
        r"""\begin{itemize}
  \item \textbf{Ten Turnkey OT Playbooks:} Substation Busbar Trip, S7 PLC Runaway, Modbus Actuator Interlock, PMU Harmonics, Water Dosing Chemical Guard, Nuclear Cooling, Pipeline SIS Triad, LNG Compressor CBF, Rail Traction Interlock, Smelter Thermal Runaway.
  \item \textbf{Low-Friction Entry:} Deploy read-only via TAP/SPAN port for 14--30 days---zero PLC interruption, zero inline risk during evaluation.
  \item \textbf{Existing Sales Asset:} Compiled \nolinkurl{30day_shadow_pilot_loi.pdf} and rendered demo video (\nolinkurl{demo2_playbook02_water}) ready for utilities and *Waterschappen*.
  \item \textbf{Upgrade Path:} Convert passive findings report into annual inline/hybrid licensing (EUR 3K--15K/site/yr).
\end{itemize}""",
        "- **10 SKUs:** Substation, S7 PLC, Modbus, PMU, Water, Nuclear, Pipeline, LNG, Rail, Smelter.\n- **Zero-Risk Entry:** Read-only TAP/SPAN shadow pilot (14-30 days).\n- **Ready Assets:** `30day_shadow_pilot_loi.pdf` + water demo MP4.\n- **Conversion:** EUR 3K-15K/site/yr license after audit.",
        "Utilities never buy inline blocking on day one; always lead with passive shadow-mode discovery."
    ),
    (
        "Flagship Wedge 2: Sovereign Air-Gapped SOC",
        "Target buyer: defense, central banks, energy, hospitals barred from cloud SIEMs",
        r"""\begin{itemize}
  \item \textbf{Zero Cloud Egress:} Complete detection, \nolinkurl{.slab} evidence vault, triage, Canary rule rollback, Qt6 Studio UI, and offline INT4 SLM run entirely inside customer air-gapped VLANs.
  \item \textbf{Regulatory Alignment:} Directly addresses NIS2, IEC~62443, and sovereign data-residency mandates with automated internal control-mapping reports.
  \item \textbf{Deployment Simplicity:} Clean \nolinkurl{sentinel-fs} directory decoupling and Debian packaging targets (\nolinkurl{/opt/sentinel-soc/models/ir_registry}).
  \item \textbf{Expansion Revenue:} Pair base SOC cluster (EUR 15K--60K/yr) with edge \nolinkurl{ics-guard} nodes and signed \nolinkurl{.spkg} hot-patch feeds.
\end{itemize}""",
        "- **Zero Cloud Egress:** Full stack + `.slab` vault + offline INT4 SLM inside air-gapped VLANs.\n- **Compliance Fit:** NIS2, IEC 62443, data sovereignty.\n- **Packaging:** Clean `sentinel-fs` decoupling + `.deb` targets.\n- **Pricing:** EUR 15K-60K/yr SOC cluster + edge nodes.",
        "Position this against Splunk/QRadar total cost of ownership and cloud-LLM privacy objections."
    ),
    (
        "Full 50-SKU Ecosystem Map (Five Cartridges)",
        "Expanding account value without incorporating separate companies",
        r"""\centering\resizebox{\textwidth}{!}{\begin{tabular}{@{}lcll@{}}
\toprule
\textbf{Cartridge} & \textbf{SKUs} & \textbf{Representative Profiles} & \textbf{Commercial Treatment} \\
\midrule
\nolinkurl{ics-guard} & 10 (\#01--\#10) & Substation, S7, Modbus, Water, LNG, Rail & Core Wave-1 revenue wedge \\
\nolinkurl{ccsds-guard} & 10 (\#11--\#17, \#19--\#20, \#35) & UAV STANAG, CCSDS 133, CubeSat, Rover & Grant / OEM licensing SKU \\
\nolinkurl{net-guard} & 9 (\#21--\#28, \#30) & 5G GTP-U, GOOSE/SV, ITCH, O-RAN, PQC TLS & Carrier / appliance OEM SKU \\
\nolinkurl{motion-guard} & 10 (\#18, \#31--\#34, \#36--\#40) & Cobot, CAN-FD, AMR, Brake-by-Wire, TSN & Robotics OEM / ProtoProof target \\
\nolinkurl{vision-guard} & 11 (\#29, \#41--\#50) & DMS Gaze, RTSP, GigE, HIPAA RAM ToF & Partner SDK / WaveCare seed \\
\bottomrule
\end{tabular}}""",
        "| Cartridge | SKUs | Focus | Treatment |\n| :--- | :--- | :--- | :--- |\n| `ics-guard` | 10 | Power, water, oil/gas, rail | Core Wave-1 wedge |\n| `ccsds-guard` | 10 | UAV, satcom, rover | Grant / OEM SKU |\n| `net-guard` | 9 | 5G, GOOSE/SV, ITCH, PQC | OEM licensing SKU |\n| `motion-guard` | 10 | Cobot, CAN-FD, TSN | OEM / ProtoProof |\n| `vision-guard` | 11 | RTSP, GigE, RAM ToF | Partner / WaveCare |",
        "Crucial discipline slide: 50 SKUs show depth, NOT 50 simultaneous sales pitches."
    ),
    (
        "Competitive Landscape Matrix",
        "Positioning honestly against incumbent OT, eBPF, SIEM, and IDS tools",
        r"""\centering\resizebox{\textwidth}{!}{\begin{tabular}{@{}lcccccc@{}}
\toprule
\textbf{Platform} & \textbf{Inline Block} & \textbf{Physics CBF} & \textbf{Sync W$\oplus$X} & \textbf{Air-Gap SLM} & \textbf{Signed .spkg} & \textbf{Batch RSS} \\
\midrule
Claroty / Nozomi / Dragos & Rare (passive) & No & No & Cloud/N/A & No & High \\
Suricata 8.0.3 & IPS mode & No (16.7\%*) & No & No & No & 627\,MB \\
Zeek 9.0.2 & No (monitor) & No (0\%*) & No & No & No & Container \\
Falco / Tetragon & Alert / async & No & Async (100\% surv.) & No & No & Mod--High \\
Splunk / QRadar & No (SIEM) & No & No & Cloud/Heavy & No & Multi-GB \\
\textbf{Aryorithm Sentinel} & \textbf{Yes (ns)} & \textbf{Yes ($h\ge 0$)} & \textbf{Sync SIGKILL} & \textbf{Yes (1.5B CPU)} & \textbf{Yes (37/37)} & \textbf{13\,MB (.so)} \\
\bottomrule
\multicolumn{7}{l}{\tiny *Same-machine Project \#0 RFC-compliant unsafe command interception rate.}
\end{tabular}}""",
        "| Platform | Inline Block | Physics CBF | Sync W+X | Air-Gap SLM | Signed .spkg | RSS |\n| :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n| Claroty/Nozomi/Dragos | Rare (passive) | No | No | Cloud | No | High |\n| Suricata 8.0.3 | IPS | No (16.7%) | No | No | No | 627 MB |\n| Zeek 9.0.2 | Monitor | No (0%) | No | No | No | Container |\n| Falco / Tetragon | Alert/async | No | Async | No | No | Mod-High |\n| Splunk / QRadar | SIEM | No | No | Cloud/Heavy | No | Multi-GB |\n| **Aryorithm Sentinel** | **Yes (ns)** | **Yes** | **Sync SIGKILL** | **Yes (CPU)** | **Yes** | **13 MB (.so)** |",
        "Acknowledge incumbents' strengths (massive L7 signatures, global sales, existing deployments); Sentinel wins on deterministic inline physics, air-gap sovereignty, and footprint."
    ),
    (
        "Why Now: Regulatory & Market Catalysts (2026-2027)",
        "Compliance deadlines turning security assurance into mandatory budget",
        r"""\begin{itemize}
  \item \textbf{EU Cyber Resilience Act (CRA):} Forces OEMs shipping connected OT/IoT products to prove reproducible vulnerability testing and signed security updates---driving immediate demand for \textbf{ProtoProof} and \nolinkurl{.spkg}.
  \item \textbf{EU NIS2 & IEC 62443:} Mandates active defense, immutable audit evidence, and supply-chain accountability across water, energy, transport, and healthcare.
  \item \textbf{EU AI Act Article 15:} Requires robustness, accuracy, and human-safety guardrails for high-risk AI systems---directly pulling \textbf{BoundAI} and \textbf{Paper B v2} calibration audits.
  \item \textbf{Geopolitical Sovereignty:} European and allied critical-infrastructure buyers actively seek non-US, zero-cloud-egress on-premises security stacks.
\end{itemize}""",
        "- **EU CRA:** Drives demand for reproducible fuzzing (`ProtoProof`) and signed updates (`.spkg`).\n- **NIS2 / IEC 62443:** Mandates immutable evidence and active OT defense.\n- **EU AI Act Art. 15:** Pulls calibrated Edge AI (`Paper B v2`) and agentic guardrails (`BoundAI`).\n- **Sovereignty:** Growing preference for zero-cloud-egress on-prem security.",
        "Tie every product wedge directly to an enforceable statutory or procurement deadline."
    ),
    (
        "Dual-Wedge Go-to-Market Motion",
        "Pairing fast pure-software revenue with larger enterprise shadow pilots",
        r"""\begin{itemize}
  \item \textbf{Wedge A --- Aryorithm Shadow Pilot (EUR 2.5K--5K, 14--30 days):} Passive virtual appliance audit for water, grid, and manufacturing operators using existing \nolinkurl{30day_shadow_pilot_loi.pdf}. Converts to EUR 15K--60K/yr sovereign SOC + OT node contracts.
  \item \textbf{Wedge B --- ProtoProof Parser Audit (EUR 1.5K--3.5K, 5--14 days):} Zero-hardware \nolinkurl{libFuzzer+ASan+UBSan} + differential PCAP audit for PLC/drone/auto OEMs. Fastest path to first VAT invoices and repeat CI retainers (EUR 5K/qtr).
  \item \textbf{Partner Channel:} Regional OT system integrators, university cybersecurity labs (academic LoRs), and defense dual-use accelerators (NATO DIANA, CR14).
  \item \textbf{Proof-Led Outbound:} Attach redacted JSON ledgers, 2-page \nolinkurl{ProtoProof} brief, and rendered demo MP4s rather than generic slide decks.
\end{itemize}""",
        "- **Wedge A (EUR 2.5K-5K):** Passive 14-30 day OT/SOC shadow pilot converting to EUR 15K-60K/yr.\n- **Wedge B (EUR 1.5K-3.5K):** Pure-software `ProtoProof` parser audit converting to EUR 5K/qtr retainers.\n- **Channel:** OT integrators, university labs, NATO DIANA / CR14.\n- **Outbound:** Lead with sealed JSON ledgers and 2-page technical brief.",
        "Investors love a dual wedge: Wedge B proves fast cash velocity while Wedge A builds high-ACV enterprise moat."
    ),
    (
        "Business Model & Indicative Pricing Tiers",
        "Software-first gross margins with modular expansion paths (no custom hardware manufacturing)",
        r"""\centering\resizebox{\textwidth}{!}{\begin{tabular}{@{}llll@{}}
\toprule
\textbf{Offer / Tier} & \textbf{Indicative Price (EUR)} & \textbf{Billing} & \textbf{Target Segment} \\
\midrule
ProtoProof Rapid Audit & 1,500 & Fixed fee (5--7 d) & 1 parser, OEM dev/QA team \\
ProtoProof CRA Multi-Pack & 3,500 & Fixed fee (10--14 d) & Up to 4 parsers + diff.\ PCAP \\
ProtoProof CI Retainer & 5,000 / quarter & Recurring SaaS/svc & Continuous fuzzing + CVE seeds \\
Aryorithm Shadow Pilot & 2,500--5,000 & One-time POC & Water/grid/plant passive audit \\
Edge OT Guard (\nolinkurl{ics-guard}) & 3,000--15,000 / yr & Annual / substation & Utilities, pipelines, factories \\
Sovereign Air-Gapped SOC & 15,000--60,000 / yr & Annual / cluster & Defense, banking, critical infra \\
OEM SDK / NRE Licensing & 20,000--100,000 + royalty & Custom NRE & Space, 5G, robotics integrators \\
\bottomrule
\end{tabular}}""",
        "| Offer | Indicative Price (EUR) | Billing | Segment |\n| :--- | :--- | :--- | :--- |\n| ProtoProof Rapid | 1,500 | Fixed (5-7 d) | 1 parser |\n| ProtoProof CRA Pack | 3,500 | Fixed (10-14 d) | Up to 4 parsers |\n| ProtoProof Retainer | 5,000/qtr | Recurring | Fleet CI |\n| Aryorithm Shadow Pilot | 2,500-5,000 | One-time | Passive OT audit |\n| Edge OT Guard | 3,000-15,000/yr | Annual/site | Utilities |\n| Sovereign SOC | 15,000-60,000/yr | Annual/cluster | Defense/banking |\n| OEM Licensing | 20,000-100,000+ | NRE + royalty | Space/5G/robotics |",
        "All pricing is explicitly indicative—calibrated to clear European SMB/utility procurement thresholds without multi-quarter board sign-off."
    ),
    (
        "Corporate Structure & Spinout Optionality",
        "One disciplined legal entity first; spin out only on validated pull",
        r"""\begin{itemize}
  \item \textbf{Legal Rule --- One Entity Today (\textbf{Aryorithm}):} Consolidate all IP, pilot invoices, academic prestige, and grant applications under one entity (O\"U / Oy / BV / Corp.).
  \item \textbf{Dedicated GTM Brands (Not Separate Companies Yet):}
    \begin{itemize}
      \item \textbf{Aryorithm --- Blackbox Sentinel:} Enterprise OT, Sovereign SOC, \nolinkurl{.spkg} hot-patching.
      \item \textbf{ProtoProof:} Pure-software parser fuzzing & CRA pre-audit wedge (with \nolinkurl{CalibEdge} add-on).
      \item \textbf{BoundAI:} Dedicated AI-safety VC / EU AI Act narrative (when pitching AI funds).
    \end{itemize}
  \item \textbf{Explicitly NOT Startups:} \nolinkurl{Sentinel-50-CPS} (open dataset), \nolinkurl{TwinQual} (grant/consulting unit), SKUs \#01--\#50 (product catalog), Extreme-Physics \nolinkurl{P05--P99} (research IP).
\end{itemize}""",
        "- **One Legal Entity:** Aryorithm holds all IP, grants, and revenue.\n- **Market-Facing Brands:** Blackbox Sentinel (OT/SOC), ProtoProof (fuzzing/CRA), BoundAI (AI safety VC narrative).\n- **Not Standalone Startups:** `Sentinel-50-CPS`, `TwinQual`, 50 SKUs, `P05-P99` research IP.",
        "This slide reassures sophisticated investors that you understand focus and capital discipline."
    ),
    (
        "Scholarly, Dataset & Publication Moat",
        "10 seven-venue suites (70 PDFs), 7 Elsevier triads, 6 theses (576 pp.)",
        r"""\begin{itemize}
  \item \textbf{Published Anchors:} CERN/Zenodo \nolinkurl{10.5281/zenodo.23598779}, SSRN \nolinkurl{10.2139/ssrn.7753821}, \nolinkurl{Sentinel-50-CPS v1.0.0} (CC-BY-4.0).
  \item \textbf{Tier S Ready Suites:} Project \#0 (OT/ASDU), Project \#1 (eBPF $W\!\oplus\!X$), Track 1 (\nolinkurl{.spkg} hot-patching), Paper C v2 (134.60M fuzz + 10K \nolinkurl{-O3}), Project \#2 (GenAI TRiSM+CBF, S/A).
  \item \textbf{Tier A Ready Suites & Triads:} Paper B v2 (100-pillar real L3 ONNX), Triad 2 (Prop \#17 v2, RESS), Triad 5 (Prop \#22, MSSP), Triads 1/3/4/6/7, Projects \#3--\#6.
  \item \textbf{Academic Pipeline:} 6 M.Sc.\ thesis monographs (91--111\,pp.\ each) + 14-slide defense deck supporting university collaborations and LoRs.
\end{itemize}""",
        "- **Preprints & Data:** Zenodo `23598779`, SSRN `7753821`, `Sentinel-50-CPS v1.0.0`.\n- **Tier S Suites:** Project #0, Project #1, Track 1, Paper C v2, Project #2 (S/A).\n- **Tier A & Triads:** Paper B v2, 7 Elsevier submission triads, Projects #3-#6.\n- **Theses:** 6 M.Sc. monographs (576 pp.) + 14-slide deck.",
        "Peer-reviewed depth creates massive trust with European grant committees, labs, and CISOs—impossible for copycats to fake quickly."
    ),
    (
        "Honest Engineering Boundaries & Risk Register",
        "Proactive transparency that strengthens technical due diligence",
        r"""\centering\resizebox{\textwidth}{!}{\begin{tabular}{@{}lll@{}}
\toprule
\textbf{Area / Risk} & \textbf{Verified Reality Today (Dec 2026)} & \textbf{Mitigation Plan} \\
\midrule
Hardware Roots (TPM / DPU / TDX) & No physical TPM~2.0, BlueField-3, or TDX locally & Ed25519 VM-attested today; validate on pilot IPC \\
Formal Solvers (L4) & Z3, dReal, Lean~4, QKD-014 absent locally & Honest L2/L3 claims; academic lab collaboration \\
69/100 ONNX Pillars & Cross-domain real proxies (\nolinkurl{L3-DOMAIN-PROXY}) & Prioritize empirical pilot telemetry onboarding \\
Adversarial ML Fragility & PGD-10 drops hard domains (P31: 0.569$\to$0.306) & Mandatory L2 CBF shield beneath every L3 model \\
Multi-VM HA & Single-host Scenario 05 verified; 4-VM deferred & Execute Directive \#10 prior to enterprise SLA \\
Commercial Traction & Zero audited paid invoices logged yet & Wave-1 ProtoProof + shadow-pilot sprint \\
\bottomrule
\end{tabular}}""",
        "| Risk | Current Reality | Mitigation |\n| :--- | :--- | :--- |\n| Hardware roots | No physical TPM 2.0/DPU/TDX locally | Ed25519 today; pilot IPC validation |\n| L4 solvers | Z3/dReal/Lean 4 absent locally | Honest L2/L3 scope; lab partners |\n| 69/100 proxy models | Domain proxies only | Pilot telemetry onboarding |\n| Adversarial ML | PGD-10 drops P31 to 0.306 | Mandatory L2 CBF shield |\n| Multi-VM HA | 4-VM rollout deferred | Directive #10 |\n| Revenue | Pre-revenue today | Wave-1 audits & shadow pilots |",
        "Never hide gaps in deep-tech diligence. Stating what is missing—and how you mitigate it—wins senior technical reviewers instantly."
    ),
    (
        "Ecosystem Readiness & Accelerator Channels",
        "Assets already prepared in direction6_launch_kit/ and startup_kits/",
        r"""\begin{itemize}
  \item \textbf{Visa \& Incorporation Dossiers:} Drafted guides for Estonia (O\"U), Finland (Oy), Netherlands (BV), and Canada Startup Visa.
  \item \textbf{Silicon \& Dual-Use Programs:} Updated submission drafts for \textbf{Intel Liftoff} (OpenVINO; AVX2/AVX-VNNI local, Xeon AMX requested via Cloud), \textbf{NVIDIA Inception} (TensorRT/Jetson), \textbf{NATO DIANA / CR14}, and \textbf{EU Digital Europe (Jan 14, 2027)}.
  \item \textbf{Sales & Demo Media:} 5 rendered master MP4 demo videos with SRT captions, \nolinkurl{30day_shadow_pilot_loi.pdf}, \nolinkurl{academic_collaboration_letter.pdf}, and 2-page \nolinkurl{ProtoProof} brief.
  \item \textbf{Action Required:} Verify co-founder commitments and legal office address in \nolinkurl{nl_facilitator_pitch_onepager.md} before external filing.
\end{itemize}""",
        "- **Visa Kits:** Estonia, Finland, Netherlands BV, Canada.\n- **Programs:** Intel Liftoff, NVIDIA Inception, NATO DIANA / CR14, EU Digital Europe (Jan 14, 2027).\n- **Media & LOIs:** 5 MP4 demos + SRT, shadow-pilot LOI PDF, ProtoProof 2-pp. brief.\n- **Manual Check:** Confirm real co-founders & office address before filing.",
        "Note the imminent January 14, 2027 EU Digital Europe deadline and confirm all legal entity facts first."
    ),
    (
        "18-Month Roadmap & Execution Milestones",
        "Phased transition from verified TRL 6-7 software to recurring commercial revenue",
        r"""\begin{itemize}
  \item \textbf{Months 1--3 (Launch \& First Invoices):} Incorporate \textbf{Aryorithm}; submit EU Digital Europe / Intel Liftoff / startup-visa pack; land 2--3 \textbf{ProtoProof} audits (EUR 1.5K--3.5K) and 2 academic LoRs; submit Wave-1 papers (Track 1, Paper B v2, Paper C v2, Triad 2).
  \item \textbf{Months 4--6 (Shadow Pilots \& HA):} Complete 2--3 passive 30-day OT/SOC shadow pilots; execute Directive \#10 (4-VM HA SOC cluster) and Directive \#1 (\nolinkurl{HttpServer.cpp} hygiene); validate physical TPM~2.0 on target industrial IPC.
  \item \textbf{Months 7--12 (Recurring ARR \& Certification Prep):} Convert shadow pilots to annual licenses; build self-serve CLI wrapper for \textbf{ProtoProof} CI retainers; expand \nolinkurl{Sentinel-78-CPS} / qual-v4.0; onboard first \textbf{BoundAI} design partner.
  \item \textbf{Months 13--18 (Scale \& Strategic Licensing):} Evaluate standalone spinout of \textbf{BoundAI} if enterprise AI pull justifies separate seed round; initiate 1--2 OEM NRE discussions in robotics/space/5G.
\end{itemize}""",
        "- **Months 1-3:** Incorporate, apply to grants/accelerators, close 2-3 ProtoProof audits, submit Wave-1 papers.\n- **Months 4-6:** 2-3 OT/SOC shadow pilots, 4-VM HA rollout, physical TPM 2.0 on IPC.\n- **Months 7-12:** Annual license conversions, self-serve ProtoProof CI, Sentinel-78-CPS, BoundAI pilot.\n- **Months 13-18:** Evaluate BoundAI spinout; OEM NRE licensing.",
        "Every quarter ties technical milestones directly to commercial revenue or non-dilutive grant validation."
    ),
    (
        "Leadership, Advisors & Governance",
        "Founder-verified team placeholder (no unconfirmed names included)",
        r"""\begin{itemize}
  \item \textbf{Founder \& Chief Systems Architect:} \textbf{Kamran Saberifard} --- Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran. Author of the Blackbox Sentinel / Aryorithm architecture, 15 core repositories, 10 multi-venue suites, and 6 M.Sc.\ monographs.
  \item \textbf{Co-Founders / Executive Hires:} \emph{[TO BE VERIFIED \& INSERTED BY FOUNDER --- confirm signed commitment letters, equity terms, and exact prior affiliations before external distribution.]}
  \item \textbf{Academic & Industry Advisory Board:} \emph{[Insert signed university LoR signers, OT integrator advisors, and pilot sponsors as obtained.]}
  \item \textbf{Key Near-Term Roles (Post-Funding / Post-Pilot):} (1) Enterprise OT Sales Engineer (EU utilities/water); (2) Kernel/Embedded Linux QA Engineer (ARM64/HIL/TPM); (3) Compliance Specialist (CRA / IEC~62443 / NIS2).
\end{itemize}""",
        "- **Founder & Chief Systems Architect:** Kamran Saberifard (Mehr Astan University).\n- **Co-Founders / Advisors:** `[TO BE VERIFIED & INSERTED BY FOUNDER - signed commitments only.]`\n- **Next Key Hires:** EU OT Sales Engineer, Embedded/HIL QA Engineer, CRA/IEC 62443 Compliance Lead.",
        "Intentionally scrubbed of unconfirmed placeholder personas to keep this deck 100% due-diligence safe."
    ),
    (
        "Strategic Use of Funds / Pilot Ask",
        "Capital-efficient path to hardware-in-the-loop proof and European commercial pilots",
        r"""\begin{itemize}
  \item \textbf{Immediate Non-Investor Ask (Customers & Labs):}
    \begin{itemize}
      \item \textbf{OT Operators:} 14--30 day passive shadow-mode pilot (EUR 2.5K--5K).
      \item \textbf{OEM Engineering Teams:} 5--14 day \textbf{ProtoProof} parser audit (EUR 1.5K--3.5K).
      \item \textbf{Universities / Labs:} Technical evaluation letter / joint grant consortium (EU Digital Europe, NATO DIANA).
    \end{itemize}
  \item \textbf{Indicative Pre-Seed Allocation (If Raising EUR 250K--500K):}
    \textbf{45\%} Embedded/HIL hardware lab (physical TPM~2.0, ARM64 boards, PLC/CAN/EtherCAT rigs) & product engineering $\cdot$
    \textbf{30\%} EU pilot delivery, compliance pre-audit & OT sales $\cdot$
    \textbf{15\%} Legal, incorporation, IP/trademark filings & NDA/DPA $\cdot$
    \textbf{10\%} Contingency / cloud Xeon AMX & GPU training credits.
\end{itemize}""",
        "- **Customer Ask:** 14-30 d shadow pilot (EUR 2.5K-5K) or 5-14 d ProtoProof audit (EUR 1.5K-3.5K).\n- **Indicative Pre-Seed Allocation (EUR 250K-500K):** 45% HIL/TPM/ARM64 lab & engineering, 30% EU pilots & OT sales, 15% legal/IP/incorporation, 10% cloud compute & contingency.",
        "Ties investment directly to closing the exact hardware gaps disclosed on Slide 24."
    ),
    (
        "Summary: Why Aryorithm Wins",
        "Three structural moats that compound over time",
        r"""\begin{enumerate}
  \item \textbf{Deterministic Physics + Kernel Speed:} Sub-50\,ns eBPF/XDP drops, synchronous $W\!\oplus\!X$ \nolinkurl{SIGKILL}, and 3.3--6.1\,ns \nolinkurl{-O3} wire dissectors backed by CBF forward invariance.
  \item \textbf{Air-Gapped Sovereignty:} Zero cloud egress, zero-symlink \nolinkurl{sentinel-fs}, tamper-evident \nolinkurl{.slab} vaults, signed \nolinkurl{.spkg} hot-patching, and an offline CPU-capable INT4 SLM.
  \item \textbf{Unmatched Empirical Honesty:} 134.60M sanitized fuzz runs, 100 real-data ONNX models (11 public corpora), 92 active CTests, 21/21 clean multi-venue PDFs, and transparent L2/L3 vs.\ L4 boundaries.
\end{enumerate}""",
        "1. **Deterministic Physics + Kernel Speed:** Sub-50 ns drops, sync W+X `SIGKILL`, 3.3-6.1 ns `-O3` guards, CBF invariance.\n2. **Air-Gapped Sovereignty:** Zero cloud egress, `.slab` vaults, signed `.spkg`, offline CPU INT4 SLM.\n3. **Empirical Honesty:** 134.60M fuzz runs, 100 real-data ONNX models, 92 CTests, transparent L2/L3 vs. L4 boundaries.",
        "Leave the room remembering three crisp pillars: speed/physics, sovereignty, and verified proof."
    ),
    (
        "Appendix: Key File & Evidence Index",
        "Every claim in this deck maps to a reproducible local artifact",
        r"""\begin{itemize}\scriptsize
  \item \textbf{Preprints \& Open Data:} \nolinkurl{ssrn.7753821} $\cdot$ \nolinkurl{zenodo.23598779} $\cdot$ \nolinkurl{Sentinel-50-CPS v1.0.0} (CC-BY-4.0).
  \item \textbf{Track 1 (.spkg Hot-Patch):} \nolinkurl{same_machine_spkg_bytecode_hotpatch_papers/} (7/7 PASS, manifest +0.0\,KB).
  \item \textbf{Paper B v2 (100-Pillar ONNX):} \nolinkurl{same_machine_real_l3_onnx_100pillar_papers/} (7/7 PASS, \nolinkurl{stage0..6}).
  \item \textbf{Paper C v2 (libFuzzer/10K -O3):} \nolinkurl{same_machine_libfuzzer_dissectors_papers/} (7/7 PASS, \nolinkurl{stage0..6}).
  \item \textbf{Portfolio & Commercial PDFs:} \nolinkurl{publication_venue_ranking_and_stratification_v2_2026_12_27/main.pdf} (4\,pp.) $\cdot$ \nolinkurl{startup_portfolio_master_table/main.pdf} (7\,pp.) $\cdot$ \nolinkurl{protoproof_offer_sheet/main.pdf} (2\,pp.).
  \item \textbf{Demo Media & LOIs:} \nolinkurl{direction6_launch_kit/04_demo_runners/output/*.mp4} $\cdot$ \nolinkurl{30day_shadow_pilot_loi.pdf}.
\end{itemize}""",
        "- Preprints/Data: `ssrn.7753821`, `zenodo.23598779`, `Sentinel-50-CPS v1.0.0`.\n- Papers: Track 1, Paper B v2, Paper C v2 (all 7/7 PASS).\n- Reports: Master Papers Table (4 pp.), Master Startup Dossier (7 pp.), ProtoProof Brief (2 pp.).\n- Media/LOIs: 5 MP4 demos + `30day_shadow_pilot_loi.pdf`.",
        "Available instantly during live due-diligence or technical committee interviews."
    ),
    (
        "Contact & Next Step",
        "Request a 20-minute live demo, mutual NDA, or redacted JSON ledger",
        r"""\vspace{10pt}
\textbf{\large Kamran Saberifard}\\
Chief Systems Architect, \textbf{Aryorithm}\\
Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\\[10pt]
\textbf{Email:} \nolinkurl{kamran.saberifard@aryorithm.com} $\cdot$ \nolinkurl{kamran.saberifard@stu.mehrastan.ac.ir}\\
\textbf{Web:} \nolinkurl{https://www.aryorithm.com}\\
\textbf{DOIs:} \nolinkurl{10.5281/zenodo.23598779} $\cdot$ \nolinkurl{10.2139/ssrn.7753821}\\[12pt]
\hrule\vspace{8pt}
{\small\emph{Immediate next step:} Schedule a 20-minute technical walkthrough covering either (a)~a 14--30 day passive OT/SOC shadow pilot (\textbf{Offer A}) or (b)~a 5--14 day \textbf{ProtoProof} protocol-parser audit (\textbf{Offer B}).}""",
        "**Kamran Saberifard** — Chief Systems Architect, **Aryorithm**\nDepartment of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\n- Email: `kamran.saberifard@aryorithm.com` | `kamran.saberifard@stu.mehrastan.ac.ir`\n- Web: `https://www.aryorithm.com`\n- DOIs: `10.5281/zenodo.23598779` | `10.2139/ssrn.7753821`\n\n**Next Step:** Schedule a 20-minute technical walkthrough for Offer A (passive OT/SOC shadow pilot) or Offer B (ProtoProof parser audit).",
        "Close cleanly and invite one concrete action: scoping call, NDA, or demo."
    ),
]


def build_deck1() -> bool:
    DECK1_DIR.mkdir(parents=True, exist_ok=True)
    # 1. Pure black-and-white minimalist 16:9 Beamer LaTeX (zero colored boxes/themes)
    tex_parts = [
        r"""\documentclass[10pt,aspectratio=169]{beamer}
\usetheme{default}
\usecolortheme{default}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,graphicx,url}
\setbeamertemplate{navigation symbols}{}
\setbeamertemplate{itemize item}{\textendash}
\setbeamertemplate{itemize subitem}{$\cdot$}
\setbeamercolor{normal text}{fg=black,bg=white}
\setbeamercolor{structure}{fg=black}
\setbeamercolor{frametitle}{fg=black,bg=white}
\setbeamerfont{frametitle}{series=\bfseries,size=\large}
\setbeamertemplate{frametitle}{%
  \vspace{8pt}%
  \insertframetitle\par\vspace{1pt}%
  {\scriptsize\normalfont\textit{\insertframesubtitle}}\par\vspace{3pt}%
  \hrule height 0.6pt\vspace{2pt}%
}
\setbeamertemplate{footline}{%
  \hspace{16pt}{\tiny Aryorithm --- Blackbox Sentinel $|$ Technical Pitch Deck (December 28, 2026)}%
  \hfill{\tiny\insertframenumber{} / \inserttotalframenumber}\hspace{16pt}\vspace{7pt}%
}
\emergencystretch=3.0em \sloppy

\title{\bfseries Aryorithm --- Blackbox Sentinel}
\subtitle{Sovereign, Sub-Microsecond Active Defense for Critical Cyber-Physical Infrastructure\\{\small Technical \& Commercial Pitch Deck (28 Slides, Verified Dec 28, 2026)}}
\author{Kamran Saberifard\\{\small Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran}\\{\footnotesize\nolinkurl{kamran.saberifard@aryorithm.com} $\cdot$ \nolinkurl{https://www.aryorithm.com}}}
\date{DOIs: \nolinkurl{10.5281/zenodo.23598779} $\cdot$ \nolinkurl{10.2139/ssrn.7753821}}

\begin{document}

\begin{frame}[plain]
\vspace{18pt}
\titlepage
\end{frame}
"""
    ]

    md_parts = [
        "# Aryorithm - Blackbox Sentinel: Technical & Commercial Pitch Deck (28 Slides)",
        "",
        "**Author:** Kamran Saberifard, Chief Systems Architect (Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran)  ",
        "**Date:** December 28, 2026 | **DOIs:** `10.5281/zenodo.23598779` | `10.2139/ssrn.7753821`  ",
        "**Web:** https://www.aryorithm.com | **Email:** `kamran.saberifard@aryorithm.com`",
        "",
        "---",
        "",
        "## Slide 1: Title Slide",
        "**Aryorithm - Blackbox Sentinel**  ",
        "*Sovereign, Sub-Microsecond Active Defense for Critical Cyber-Physical Infrastructure*",
        "",
    ]

    for idx, (title, subtitle, tex_body, md_body, notes) in enumerate(SLIDES, start=2):
        tex_parts.append(
            f"\\begin{{frame}}{{{title}}}{{{subtitle}}}\n"
            f"\\small\n{tex_body}\n"
            f"\\end{{frame}}\n"
        )
        md_parts.extend([
            f"## Slide {idx}: {title}",
            f"*{subtitle}*",
            "",
            md_body,
            "",
            f"> **Speaker Notes:** {notes}",
            "",
            "---",
            "",
        ])

    tex_parts.append(r"\end{document}" + "\n")
    tex_path = DECK1_DIR / "slides.tex"
    pdf_path = DECK1_DIR / "slides.pdf"
    md_path = DECK1_DIR / "pitch_deck.md"

    tex_path.write_text("\n".join(tex_parts), encoding="utf-8")
    md_path.write_text("\n".join(md_parts), encoding="utf-8")

    for ext in ("slides.aux", "slides.out", "slides.nav", "slides.snm", "slides.toc"):
        p = DECK1_DIR / ext
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", "slides.tex"], cwd=DECK1_DIR, capture_output=True, text=True, errors="replace", check=False)
    r2 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "slides.tex"], cwd=DECK1_DIR, capture_output=True, text=True, errors="replace", check=False)

    log_txt = (DECK1_DIR / "slides.log").read_text(errors="replace") if (DECK1_DIR / "slides.log").exists() else ""
    errs = [ln for ln in log_txt.splitlines() if ln.startswith("!")]
    overfull = [float(m) for m in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_txt) if float(m) > 10.0]

    pages = "0"
    blanks = []
    if pdf_path.exists():
        pi = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True, errors="replace", check=False)
        for ln in pi.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
        pt = subprocess.run(["pdftotext", str(pdf_path), "-"], capture_output=True, text=True, errors="replace", check=False)
        chunks = pt.stdout.split("\f")
        for idx, ch in enumerate(chunks[:-1], start=1):
            if len(ch.strip()) < 20:
                blanks.append(idx)
    kb = round(pdf_path.stat().st_size / 1024.0, 1) if pdf_path.exists() else 0.0
    ok = pdf_path.exists() and r2.returncode == 0 and not errs and pages == "28" and not overfull and not blanks
    print(f"  [{'PASS' if ok else 'WARN'}] deck1_aryorithm exit={r2.returncode} slides={pages} size={kb:.1f}KB overfull>10pt={len(overfull)} errs={len(errs)} blanks={blanks}")
    if errs:
        print("         ERRS:", errs[:5])
    print(f"         PDF: {pdf_path}")
    print(f"         MD : {md_path}")
    return ok


def main() -> int:
    print("=== SEALING MASTER STARTUP DOSSIER v2 & BUILDING DECK 1 (28 SLIDES) ===")
    ok_d = seal_master_dossier()
    ok_1 = build_deck1()
    print(f"\n=== BATCH_1_ALL_CLEAN={ok_d and ok_1} ===")
    return 0 if (ok_d and ok_1) else 1


if __name__ == "__main__":
    sys.exit(main())