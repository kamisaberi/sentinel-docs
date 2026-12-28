#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/build_clean_expert_pdfs.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# Produces pure black-and-white, box-free, color-free, paper-grade PDFs:
#   1. startup_portfolio_master_table/main.pdf (fixes 17.2pt overflow -> 0.0pt)
#   2. protoproof_offer_sheet/main.pdf         (2-page two-column academic
#      technical audit brief for engineers, auditors, and CISOs)
# ==============================================================================

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28")
MASTER_DIR = ROOT / "startup_portfolio_master_table"
OFFER_DIR = ROOT / "protoproof_offer_sheet"

PROTOPROOF_PAPER_TEX = r"""\documentclass[9.5pt,letterpaper,twocolumn]{article}
\usepackage[top=0.58in,bottom=0.55in,left=0.56in,right=0.56in,columnsep=0.26in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,booktabs,array,graphicx,url}
\usepackage[hidelinks]{hyperref}

\setlength{\parindent}{10pt}
\setlength{\parskip}{2pt}
\renewcommand{\arraystretch}{1.12}
\emergencystretch=3.0em \sloppy

\title{\Large\bfseries ProtoProof: Automated Sanitized Fuzzing and Differential PCAP Assurance for Cyber-Physical Protocol Parsers\\\vspace{2pt}\normalsize\normalfont Technical Audit Specification \& Commercial Engagement Brief --- Aryorithm}
\author{Kamran Saberifard\\Department of Computer Engineering, Mehr Astan University, Astaneh-ye Ashrafiyeh, Iran\\\nolinkurl{kamran.saberifard@aryorithm.com} $\cdot$ \nolinkurl{https://www.aryorithm.com}}
\date{December 28, 2026 \quad|\quad Lineage: \nolinkurl{ssrn.7753821} $\cdot$ \nolinkurl{zenodo.23598779}}

\begin{document}
\maketitle

\begin{abstract}
\noindent Binary C/C++ protocol dissectors in industrial control, aerospace, automotive, medical, and telecom equipment execute directly on untrusted wire bytes inside latency-critical paths. This technical brief specifies \textbf{ProtoProof} (a software-only assurance service operated by Aryorithm), which wraps customer-supplied parsers in isolated, CMake/CTest-managed \nolinkurl{Clang libFuzzer + ASan + UBSan} harnesses augmented with protocol-specific framing dictionaries and differential PCAP benchmarking against reference analyzers (\nolinkurl{TShark 4.6.4}, \nolinkurl{Zeek 9.0.2}, and \nolinkurl{Suricata 8.0.3}). On our own five flagship C++20 dissectors (21 wire protocols plus \nolinkurl{CART 0xCA00U}), the pipeline executed \textbf{134,599,343 live sanitized runs} with zero crashes, zero undefined behavior, a \textbf{+91.0\%} dictionary-driven edge-coverage gain on \nolinkurl{ics-guard}, two real integration faults diagnosed (\nolinkurl{AppArmor} dotfile confinement and transitive \nolinkurl{dlclose()} teardown), and \textbf{3.3--6.1\,ns/pkt} amortized production \nolinkurl{-O3} throughput. Deliverables provide reproducible L2/L3 dynamic pre-audit evidence aligned with EU Cyber Resilience Act (CRA), IEC~62443-4-1, and ISO/SAE~21434 engineering reviews.
\end{abstract}

\section{Problem Statement and Threat Model}
Wire-speed decoders for Modbus TCP, S7Comm/COTP, IEC~60870-5-104, STANAG~4586, CCSDS~132/133, GOOSE/SV, GTP-U, EtherCAT, CAN-FD, GigE Vision, and RTSP parse variable-length frames, nested TLVs, and declared-length fields directly from network, bus, or shared-memory buffers. Under adversarial traffic, three defect classes dominate:
\begin{enumerate}
  \item \textbf{Spatial Memory and Length-Lie Faults:} Truncated headers, bogus IPv4 IHL or TCP data-offset fields, and oversized declared lengths causing out-of-bounds reads or unsigned integer wrap-around.
  \item \textbf{Framing-Gate Blind Spots:} Undirected random mutators stall behind multi-byte magic constants (\nolinkurl{TPKT 0x0300}, \nolinkurl{IEC-104 0x68}, \nolinkurl{CART}, \nolinkurl{RTSP/1.0}), creating false confidence despite shallow edge coverage.
  \item \textbf{Runtime Integration and Teardown Faults:} Dynamic-loading crashes (\nolinkurl{dlclose()} unloading transitive C++ thread-pool/runtime globals) and host confinement denials surfaced only during end-to-end execution.
\end{enumerate}
ProtoProof assumes an adversary with full control over packet bytes, framing selectors, and field lengths delivered across the parser boundary, while leaving the customer's production repository completely unmodified.

\section{Methodology and Isolation Architecture}
Each audit constructs a standalone, self-contained CMake/CTest project compiled with \nolinkurl{Clang} (\nolinkurl{-std=c++20 -O1 -g -fno-omit-frame-pointer -fsanitize=fuzzer,address,undefined}):
\begin{enumerate}
  \item \textbf{Direct Source Instrumentation:} Target parser \nolinkurl{.cpp}/\nolinkurl{.c} files compile directly against a thin selector-steered \nolinkurl{LLVMFuzzerTestOneInput} driver (avoiding \nolinkurl{dlopen} coverage blind spots). Byte~0 steers transport/bus metadata; bytes~$1..N$ supply the untrusted wire frame.
  \item \textbf{Token-Dictionary Ablation:} Each protocol receives a compact framing-token dictionary (magic bytes, opcodes, traversal/null sequences, boundary lengths). Coverage is measured both undirected and dictionary-guided to quantify branch unlock explicitly.
  \item \textbf{Differential PCAP Replay:} Identical valid and malformed wire frames are bundled into \nolinkurl{.pcap} fixtures and replayed through a naive unguarded cast model and reference production C analyzers (\nolinkurl{TShark}, \nolinkurl{Zeek}, \nolinkurl{Suricata}), logging expert errors, malformed flags, alerts, CPU time, and peak RSS.
  \item \textbf{CI/CD Regression Lock:} A companion \nolinkurl{replay_fuzz_*} target (ASan/UBSan, no fuzzing loop) executes inside \nolinkurl{ctest} over all golden seeds and discovered reproducers, converting every audit into a permanent regression gate.
  \item \textbf{Production \nolinkurl{-O3} Profiling (Optional Tier):} Installed shared objects are loaded via \nolinkurl{dlopen(..., RTLD_NOW | RTLD_LOCAL | RTLD_NODELETE)} and benchmarked over $10^6$ invocations to measure amortized mean ns/pkt, single-call p50/p95/p99 latency, Mpps, and \nolinkurl{ru_maxrss}.
\end{enumerate}

\section{Verified Reference Baseline (December 27, 2026)}
All figures in Tables~\ref{tab:fuzz}--\ref{tab:pcap} come verbatim from our sealed \nolinkurl{Paper C Expanded v2} JSON ledgers (\nolinkurl{stage0}--\nolinkurl{stage6}), executed on Ubuntu~26.04 LTS (Linux~7.0+, Intel Core i9-14900K VMware guest, 16 vCPUs, 60\,GiB RAM, Clang~21.1.8, GNU~15.2.0).

\begin{table}[h]
\centering
\caption{Sanitized \nolinkurl{libFuzzer} Reference Campaigns (Stage~1 Undirected 12\,s + Stage~6 Dictionary 20\,s; 0 Crashes / 0 UB Across All Guards).}
\label{tab:fuzz}
\resizebox{\columnwidth}{!}{%
\begin{tabular}{@{}lrrrrrrr@{}}
\toprule
\textbf{Guard} & \textbf{S1 Runs} & \textbf{S1 Cov} & \textbf{Dict Cov} & \textbf{$\Delta$Cov} & \textbf{Dict Runs} & \textbf{Exec/s} & \textbf{Find.} \\
\midrule
\nolinkurl{ics-guard} & 13,230,701 & 164$\to$189 & 361 & +172 & 17,380,339 & 827.6k & 0 \\
\nolinkurl{ccsds-guard} & 7,730,270 & 129$\to$442 & 442 & +0 & 15,414,244 & 734.0k & 0 \\
\nolinkurl{net-guard} & 9,036,807 & 160$\to$381 & 400 & +19 & 16,257,528 & 774.2k & 0 \\
\nolinkurl{motion-guard} & 11,461,700 & 83$\to$246 & 246 & +0 & 19,184,998 & 913.6k & 0 \\
\nolinkurl{vision-guard} & 9,242,768 & 128$\to$333 & 338 & +5 & 15,659,988 & 745.7k & 0 \\
\midrule
\textbf{Total} & \textbf{50,702,246} & \textbf{1,391} & \textbf{1,587} & \textbf{+196} & \textbf{83,897,097} & \textbf{---} & \textbf{0} \\
\bottomrule
\end{tabular}}
\end{table}

\noindent Combined total: \textbf{134,599,343} live sanitized executions. On \nolinkurl{ics-guard}, a 9-token dictionary increased edge coverage by \textbf{+91.0\%} ($189\!\to\!361$; features $195\!\to\!379$, $+184$). All five golden-corpus CTest replay binaries passed in \SI{0.10}{\second} total (62 structured seeds; sanitized p50 latency 225--296\,ns, p99 1,104--2,440\,ns).

\begin{table}[h]
\centering
\caption{10,000-Packet Mixed Valid/Malformed PCAP Comparison (Same Host).}
\label{tab:pcap}
\resizebox{\columnwidth}{!}{%
\begin{tabular}{@{}lrrrrl@{}}
\toprule
\textbf{Engine / Pipeline} & \textbf{Wall (ms)} & \textbf{Cost / Pkt} & \textbf{Rate (pkt/s)} & \textbf{RSS (MB)} & \textbf{Findings / Logs} \\
\midrule
\nolinkurl{ics-guard} (\nolinkurl{-O3 .so}) & 4.84$^*$ & 4.8\,ns & 206.7M & 12.9 & 242,500 drops/1M \\
\nolinkurl{ccsds-guard} (\nolinkurl{-O3 .so}) & 5.93$^*$ & 5.9\,ns & 168.6M & 13.0 & 333,300 drops/1M \\
\nolinkurl{net-guard} (\nolinkurl{-O3 .so}) & 6.13$^*$ & 6.1\,ns & 163.0M & 13.0 & 272,700 drops/1M \\
\nolinkurl{motion-guard} (\nolinkurl{-O3 .so}) & 3.29$^*$ & 3.3\,ns & 303.7M & 13.0 & 60,600 drops/1M \\
\nolinkurl{vision-guard} (\nolinkurl{-O3 .so}) & 5.23$^*$ & 5.2\,ns & 191.2M & 13.0 & 181,800 drops/1M \\
\textbf{5-Guard Chained} & \textbf{0.254} & \textbf{25.4\,ns} & \textbf{39.3M} & \textbf{13.0} & \textbf{0 crashes} \\
\midrule
TShark 4.6.4 (\nolinkurl{-r -}) & 137.28 & 13.73\,$\mu$s & 72.8k & 182.0 & 1,820 malformed \\
Zeek 9.0.2 (Docker) & 487.97 & 48.80\,$\mu$s & 20.5k & cont. & 5 logs (\nolinkurl{weird}, ...) \\
Suricata 8.0.3 & 12,000.99 & 1,200.1\,$\mu$s & 833.3 & 627.3 & 15,152 alerts \\
\bottomrule
\multicolumn{6}{l}{\tiny $^*$Wall time over 100$\times$10,000 = 1,000,000 in-memory invocations per guard (excl.\ NIC DMA).} \\
\multicolumn{6}{l}{\tiny External analyzers reflect cold CLI startup plus stateful L7 parsing and rule initialization.}
\end{tabular}}
\end{table}

\noindent\textbf{Representative Faults Surfaced During Qualification.} Beyond synthetic benchmarks, the harness identified two concrete operational bugs: (i)~Ubuntu~26.04 AppArmor blocks \nolinkurl{tshark} from opening dotfiles under \nolinkurl{~/.sentinel/} (\nolinkurl{rc=3}; mitigated via \nolinkurl{stdin} \nolinkurl{-r -}, yielding 33/33 packets, 8 malformed, and 13 expert error/warning frames on the 33-packet fixture); and (ii)~\nolinkurl{dlclose()} on plugins transitively linked to \nolinkurl{libopenvino.so.2400} and \nolinkurl{libtbb.so.12} triggered \nolinkurl{SIGSEGV} (\nolinkurl{RC=139}) during static teardown (resolved cleanly via \nolinkurl{RTLD_NODELETE}; \nolinkurl{TestProdSo10kSmoke} passes in 0.01\,s). On the 33-packet differential fixture, a naive unguarded offset parser triggered \textbf{8/33} OOB/length-lie faults versus \textbf{0} crashes in Sentinel.

\section{Pre-Built Protocol Coverage and Optional Extensions}
Ready-made seed corpora, framing dictionaries, and differential PCAP templates cover 21+ binary formats across five verticals (Table~\ref{tab:proto}). Custom proprietary binary, protobuf, ASN.1/BER, or serial framing formats are supported via specification-driven harness authoring.

\begin{table}[h]
\centering
\caption{Pre-Built Protocol Corpora and Framing Dictionaries.}
\label{tab:proto}
\resizebox{\columnwidth}{!}{%
\begin{tabular}{@{}ll@{}}
\toprule
\textbf{Vertical} & \textbf{Protocols and Framing Vectors} \\
\midrule
ICS / SCADA & Modbus TCP (:502), S7Comm/COTP (:102), IEC~60870-5-104 (:2404), C37.118, \nolinkurl{CART/HVDC/SYNC} \\
Aerospace & NATO STANAG~4586 DLI + IEEE-754 3D waypoints, CCSDS~132/133 TC security (:50050) \\
5G / Grid L2 & IEC~61850 GOOSE (\nolinkurl{0x88B8}), SV (\nolinkurl{0x88BA}), GTP-U/PFCP (:2152), O-RAN E2, ITCH, PQC TLS \\
Motion / Auto & EtherCAT (\nolinkurl{0x88A4}), SocketCAN/CAN-FD, Surgical TSN (\nolinkurl{SURG}), ShmRing (\nolinkurl{MOT1}) \\
Vision / Edge & V4L2/MIPI-CSI2, \nolinkurl{VIS1}/\nolinkurl{DMS1} ShmRing, GigE GVCP (:3956), RTSP/ONVIF traversal/polyglots \\
\bottomrule
\end{tabular}}
\end{table}

\section{Fixed-Fee Engagement Specifications}
Engagements are delivered 100\% remotely under mutual NDA with zero hardware shipping and zero lock-in. Table~\ref{tab:eng} defines the three standard fixed-fee tiers.

\begin{table}[h]
\centering
\caption{ProtoProof Standard Engagement Tiers (Zero Hardware Required).}
\label{tab:eng}
\resizebox{\columnwidth}{!}{%
\begin{tabular}{@{}lrrp{4.3cm}@{}}
\toprule
\textbf{Package} & \textbf{Fee (EUR)} & \textbf{Schedule} & \textbf{Concrete Engineering Deliverables} \\
\midrule
1. Rapid Parser Audit & 1,500 & 5--7 days & 1 parser; isolated \nolinkurl{CMake/Clang} fuzz target; token dictionary; golden+malformed seeds; \nolinkurl{CTest} replay; 4--6\,pp.\ PDF + raw JSON ledgers. \\
2. Multi-Protocol CRA Pack & 3,500 & 10--14 days & Up to 4 parsers; dict.\ vs.\ undirected ablation; differential PCAP vs.\ TShark/Zeek/Suricata; ABI-safe patch guidance; executive pre-audit dossier. \\
3. Enterprise CI Retainer & 5,000/qtr & Ongoing & Quarterly multi-hour persistent campaigns; CVE/polyglot seed refreshes; \nolinkurl{-O3} latency/RSS profiling; 2 engineering review calls/quarter. \\
\bottomrule
\end{tabular}}
\end{table}

\noindent\textbf{Customer Inputs Required.} (i)~Target parser library, source files, or API header (C/C++/Rust); (ii)~existing build configuration (CMake, Make, or Meson); and (iii)~optional sample valid captures or wire specification. All artifacts remain strictly confidential under mutual NDA and are purged upon written request after handoff.

\section{Assurance Boundaries and Limitations}
To maintain rigorous technical integrity during regulatory and customer review, the following scope boundaries apply explicitly:
\begin{itemize}
  \item \textbf{Dynamic Assurance ($\ne$ L4 Formal Proof):} Sanitized fuzzing (\nolinkurl{libFuzzer}, \nolinkurl{ASan}, \nolinkurl{UBSan}, differential replay) provides strong L2/L3 empirical assurance over tested budgets, \emph{not} exhaustive mathematical proof over all $2^{8n}$ inputs (e.g., Z3, Lean~4, Coq, or EverParse synthesis).
  \item \textbf{Pre-Audit Evidence ($\ne$ Accredited Certification):} Reports supply reproducible engineering artifacts to accelerate internal QA and external Notified Body reviews under EU CRA, IEC~62443-4-1, and ISO/SAE~21434; ProtoProof is not an accredited certification body.
  \item \textbf{In-Memory vs.\ Full Network Stack:} Optional \nolinkurl{-O3} hot-path timings isolate CPU parsing compute (note $\sim$14--16\,ns \nolinkurl{steady_clock::now()} vDSO overhead in per-call p50/p99 measurements) and exclude NIC DMA or disk I/O.
  \item \textbf{Platform Assumptions:} Default benchmarks run on x86\_64 Linux (Clang~21.1.8); ARM64 or bare-metal MCU targets require customer-supplied cross-toolchains or HIL access.
\end{itemize}

\section{Initiating a Technical Scoping Call}
To initiate a 5--7 day Rapid Parser Audit or request a redacted sample JSON ledger and mutual NDA, contact \nolinkurl{kamran.saberifard@aryorithm.com} specifying your target protocol(s), implementation language, and build system. A 20-minute engineering scoping call confirms feasibility, dictionary structure, and delivery schedule within one business day.

\begin{thebibliography}{9}\scriptsize
\bibitem{serebryany2016libfuzzer} K.~Serebryany, ``Continuous Fuzzing with libFuzzer and AddressSanitizer,'' \emph{IEEE SecDev}, 2016.
\bibitem{serebryany2012asan} K.~Serebryany et al., ``AddressSanitizer: A Fast Address Sanity Checker,'' \emph{USENIX ATC}, 2012.
\bibitem{dietz2012ubsan} W.~Dietz et al., ``Understanding Integer Overflow in C/C++,'' \emph{ICSE}, 2012.
\bibitem{petsios2017nezha} T.~Petsios et al., ``NEZHA: Efficient Domain-Independent Differential Testing,'' \emph{IEEE S\&P}, 2017.
\bibitem{saberifard2026sentinel} K.~Saberifard, ``Blackbox Sentinel: Sub-Microsecond BPF-LSM, Control Barrier Functions, and Sovereign Edge Cyber-Physical Defense,'' SSRN \nolinkurl{10.2139/ssrn.7753821} / Zenodo \nolinkurl{10.5281/zenodo.23598779}, 2026.
\end{thebibliography}

\end{document}
"""


def compile_and_check(tdir: Path, tex_src: str | None = None, exact_pages: int | None = None, markers: list[str] | None = None) -> bool:
    tdir.mkdir(parents=True, exist_ok=True)
    tp = tdir / "main.tex"
    pp = tdir / "main.pdf"
    if tex_src is not None:
        if tp.exists() and not (tdir / "main_v2_boxed.tex").exists():
            shutil.copy2(tp, tdir / "main_v2_boxed.tex")
        tp.write_text(tex_src.lstrip(), encoding="utf-8")

    for ext in ("main.aux", "main.out", "main.toc"):
        p = tdir / ext
        if p.exists():
            p.unlink()

    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=tdir, capture_output=True, text=True, errors="replace", check=False)
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=tdir, capture_output=True, text=True, errors="replace", check=False)
    r3 = subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=tdir, capture_output=True, text=True, errors="replace", check=False)

    log_txt = (tdir / "main.log").read_text(errors="replace") if (tdir / "main.log").exists() else ""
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
        for mk in (markers or []):
            if mk not in pt.stdout:
                missing.append(mk)

    kb = round(pp.stat().st_size / 1024.0, 1) if pp.exists() else 0.0
    pg_ok = (exact_pages is None) or (pages == str(exact_pages))
    ok = pp.exists() and r3.returncode == 0 and len(overfull) == 0 and len(blanks) == 0 and len(missing) == 0 and pg_ok
    print(
        f"  [{'PASS' if ok else 'WARN'}] {tdir.name:32s} exit={r3.returncode} pages={pages} size={kb:6.1f} KB "
        f"overfull>10pt={len(overfull)} (max={max(overfull) if overfull else 0.0:.1f}pt) "
        f"blanks={blanks} missing={missing}"
    )
    print(f"         PDF: {pp}")
    return ok


def patch_master_exact() -> None:
    tp = MASTER_DIR / "main.tex"
    txt = tp.read_text(encoding="utf-8")
    # Exact fix for 17.15762pt overfull on sentinel-soc-enterprise in Table 1 col 2
    txt = txt.replace(
        r"Sovereign Air-Gapped SOC (\nolinkurl{sentinel-soc-enterprise})",
        r"Sovereign Air-Gapped SOC\newline {\scriptsize\nolinkurl{sentinel-soc-enterprise}}",
    )
    txt = txt.replace(
        r"L{0.5cm} L{3.1cm} L{1.3cm} L{2.7cm} L{2.1cm} L{5.7cm} L{6.7cm}",
        r"L{0.5cm} L{3.6cm} L{1.2cm} L{2.6cm} L{2.1cm} L{5.7cm} L{6.5cm}",
    )
    txt = txt.replace(
        r"L{0.5cm} L{3.1cm} L{1.3cm} L{2.7cm} L{2.1cm} L{5.9cm} L{6.8cm}",
        r"L{0.5cm} L{3.6cm} L{1.2cm} L{2.6cm} L{2.1cm} L{5.7cm} L{6.5cm}",
    )
    tp.write_text(txt, encoding="utf-8")


def main() -> int:
    print("=== BUILDING CLEAN PAPER-GRADE BLACK-AND-WHITE EXPERT PDFS ===")
    patch_master_exact()
    ok1 = compile_and_check(
        MASTER_DIR,
        tex_src=None,
        exact_pages=None,
        markers=["Aryorithm", "ProtoProof", "BoundAI", "OrbitLock", "Extreme-Physics", "Table 6."],
    )
    ok2 = compile_and_check(
        OFFER_DIR,
        tex_src=PROTOPROOF_PAPER_TEX,
        exact_pages=2,
        markers=["ProtoProof", "134,599,343", "1,500", "3,500", "5,000", "References"],
    )
    print(f"\n=== ALL_CLEAN={ok1 and ok2} ===")
    return 0 if (ok1 and ok2) else 1


if __name__ == "__main__":
    sys.exit(main())