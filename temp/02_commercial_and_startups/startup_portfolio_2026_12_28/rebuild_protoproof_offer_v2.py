#!/usr/bin/env python3
# File: /home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28/rebuild_protoproof_offer_v2.py
# Author: Kamran Saberifard
# Affiliation: Department of Computer Engineering, Mehr Astan University,
#              Astaneh-ye Ashrafiyeh, Iran
# ==============================================================================
# 1. Upgrades protoproof_offer_sheet/main.pdf to an executive B2B 1-page
#    datasheet (slate-navy / steel-blue corporate aesthetic, Helvetica sans,
#    masthead band, KPI strip, 2-col risk/workflow, clean proof table, 3
#    side-by-side pricing cards, grouped protocol matrix, NDA/honesty footer).
# 2. Fixes the single 17.2pt overfull box in startup_portfolio_master_table.
# 3. Verifies exit=0, pages=1 (offer), overfull>10pt=0, blank_pages=[].
# ==============================================================================

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/startup_portfolio_2026_12_28")
OFFER_DIR = ROOT / "protoproof_offer_sheet"
MASTER_DIR = ROOT / "startup_portfolio_master_table"

OFFER_V2_TEX = r"""\documentclass[9.5pt,letterpaper]{article}
\usepackage[top=0.32in,bottom=0.30in,left=0.40in,right=0.40in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[scaled=0.95]{helvet}
\renewcommand{\familydefault}{\sfdefault}
\usepackage{microtype}
\usepackage{amsmath,amssymb,booktabs,array,tabularx,url,enumitem}
\usepackage[table]{xcolor}
\usepackage[colorlinks=true,linkcolor=steel,urlcolor=steel]{hyperref}

\definecolor{navy}{RGB}{20,37,59}
\definecolor{steel}{RGB}{44,95,143}
\definecolor{ice}{RGB}{243,246,250}
\definecolor{border}{RGB}{206,216,227}
\definecolor{muted}{RGB}{92,106,120}
\definecolor{ink}{RGB}{32,38,46}

\color{ink}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
\emergencystretch=2.5em \sloppy

\newcommand{\kpicell}[3]{%
  \fcolorbox{border}{ice}{%
    \begin{minipage}[t][1.32cm][c]{0.308\textwidth}\centering
      {\fontsize{16}{18}\selectfont\bfseries\color{navy} #1}\\[2pt]
      {\scriptsize\bfseries\color{steel} #2}\\[1pt]
      {\fontsize{6.6}{8}\selectfont\color{muted} #3}
    \end{minipage}%
  }%
}

\newcommand{\seclabel}[1]{%
  \vspace{7pt}%
  {\footnotesize\bfseries\color{steel}\MakeUppercase{#1}}\\[1.5pt]%
  {\color{steel!45}\hrule height 0.6pt}\vspace{4pt}%
}

\newcommand{\pricecard}[5]{%
  % #1 bordercolor, #2 topbg, #3 title, #4 price/term, #5 body
  \fcolorbox{#1}{white}{%
    \begin{minipage}[t][3.22cm][t]{0.308\textwidth}
      \colorbox{#2}{\parbox{\dimexpr\textwidth-2\fboxsep\relax}{%
        \vspace{3pt}\centering
        {\footnotesize\bfseries\color{white} #3}\vspace{2pt}%
      }}\\[-1pt]
      \begin{minipage}[t]{\textwidth}
        \vspace{4pt}\centering
        {\fontsize{15}{17}\selectfont\bfseries\color{navy} #4}\\[3pt]
        {\color{border}\hrule height 0.4pt}\vspace{4pt}
        \raggedright\fontsize{7.3}{9.6}\selectfont\color{ink}
        \hspace*{4pt}\parbox{\dimexpr\textwidth-8pt\relax}{#5}
      \end{minipage}
    \end{minipage}%
  }%
}

\begin{document}

% ========================= MASTHEAD BAND =========================
\noindent\colorbox{navy}{%
  \parbox{\dimexpr\textwidth-2\fboxsep\relax}{%
    \vspace{8pt}
    \begin{minipage}[c]{0.66\textwidth}
      \hspace{6pt}{\fontsize{22}{24}\selectfont\bfseries\color{white} ProtoProof}\hspace{5pt}%
      {\small\color{white!78} \textit{by Aryorithm}}\\[4pt]
      \hspace{6pt}{\small\bfseries\color{ice} Automated OT, Aerospace \& Cyber-Physical Protocol Parser Assurance}\\[2pt]
      \hspace{6pt}{\scriptsize\color{white!75} Pre-Audit Evidence for EU Cyber Resilience Act (CRA) $\cdot$ IEC 62443-4-1 $\cdot$ ISO/SAE 21434}
    \end{minipage}%
    \hfill
    \begin{minipage}[c]{0.31\textwidth}\raggedleft
      {\scriptsize\color{white!90} \textbf{Kamran Saberifard}}\\[1.5pt]
      {\scriptsize\color{white!80} Chief Systems Architect}\\[1.5pt]
      {\scriptsize\color{ice} \nolinkurl{kamran.saberifard@aryorithm.com}}\\[1.5pt]
      {\scriptsize\color{ice} \nolinkurl{https://www.aryorithm.com}}\hspace{6pt}
    \end{minipage}
    \vspace{8pt}
  }%
}
\vspace{1pt}
\noindent{\color{steel}\rule{\textwidth}{2.2pt}}

% ========================= KPI STRIP =========================
\vspace{7pt}
\noindent
\kpicell{134.60M Runs}{0 Crashes $\cdot$ 0 UB $\cdot$ 0 Hangs}{Clang 21.1.8 \nolinkurl{libFuzzer+ASan+UBSan}\\595K--1.02M exec/s across 5 flagship guards}\hfill
\kpicell{+91.0\% Coverage}{OT Dictionary Breakthrough}{\nolinkurl{ics-guard}: 189 $\to$ 361 edges (+172)\\Custom framing tokens pierce magic gates}\hfill
\kpicell{3.3--6.1 ns/pkt}{13.0 MB Peak RSS}{Installed \nolinkurl{-O3 .so} reference (5M calls)\\163--304 Mpps in-memory per guard}

% ========================= 2-COL VALUE PROP & WORKFLOW =========================
\vspace{3pt}
\noindent
\begin{minipage}[t]{0.48\textwidth}
  \seclabel{Why OEMs Fail Security Audits}
  {\fontsize{8.0}{10.8}\selectfont
  Industrial, aerospace, automotive, medical, and telecom OEMs expose binary C/C++ decoders directly to untrusted wire bytes. A single unchecked length field, truncated TLV, or teardown bug blocks enterprise procurement and compliance sign-off:
  \vspace{3pt}
  \begin{itemize}[leftmargin=11pt,itemsep=2.2pt,topsep=1pt]
    \item \textbf{Regulatory Pressure:} EU CRA, IEC 62443-4-1, and ISO/SAE 21434 expect reproducible fuzzing and regression artifacts---not ad-hoc manual tests.
    \item \textbf{Shallow Random Fuzzing Fails:} Undirected mutators stall behind magic headers (\nolinkurl{TPKT}, \nolinkurl{IEC-104}, \nolinkurl{CART}, \nolinkurl{RTSP}, \nolinkurl{GOOSE}).
    \item \textbf{Zero Hardware Disruption:} Traditional lab audits require physical PLC/HIL racks; ProtoProof executes 100\% in software under NDA.
  \end{itemize}}
\end{minipage}%
\hfill
\begin{minipage}[t]{0.48\textwidth}
  \seclabel{7--14 Day Software Delivery Workflow}
  {\fontsize{8.0}{10.8}\selectfont
  \begin{enumerate}[leftmargin=13pt,itemsep=2.8pt,topsep=1pt]
    \item \textbf{Scope \& Mutual NDA (Day 1):} Share parser source/library, CMake/Make build info, or protocol specification; zero changes to your main repo.
    \item \textbf{Isolated Harness \& Dictionary (Days 2--4):} We build standalone \nolinkurl{Clang libFuzzer+ASan+UBSan} targets, custom magic-token dictionaries, and golden/malformed corpora.
    \item \textbf{Campaigns \& Diff.\ Testing (Days 5--10):} Execute coverage-guided campaigns plus differential PCAP benchmarking vs.\ \textbf{TShark}, \textbf{Zeek}, and \textbf{Suricata}.
    \item \textbf{CI/CD Handoff \& Report (Days 10--14):} Receive ABI-safe fix guidance, reproducible \nolinkurl{CTest} replay targets, raw JSON ledgers, and an executive PDF report.
  \end{enumerate}}
\end{minipage}

% ========================= VERIFIED EVIDENCE TABLE =========================
\seclabel{Same-Machine Verified Engineering Evidence (Paper C Expanded v2 --- Dec 27, 2026)}
{\fontsize{7.5}{9.8}\selectfont
\renewcommand{\arraystretch}{1.22}
\rowcolors{2}{ice}{white}
\begin{tabularx}{\textwidth}{@{}L{4.3cm} L{3.6cm} X@{}}
\toprule
\rowcolor{white}
\textbf{\color{navy}Verified Benchmark Metric} & \textbf{\color{navy}Measured Result (Verbatim)} & \textbf{\color{navy}Concrete Engineering Value Delivered} \\
\midrule
Live Sanitized Fuzz Executions & \textbf{134,599,343 runs} (0 findings) & Continuous in-process \nolinkurl{libFuzzer+ASan+UBSan} across 21 protocols + \nolinkurl{CART 0xCA00U} (1.15$\times$--3.43$\times$ edge gain). \\
Dictionary vs.\ Undirected Ablation & \textbf{+91.0\% edges} (\nolinkurl{ics-guard}) & Proves targeted framing tokens unlock 172 additional edges (+184 features) missed by standard mutation. \\
Real Integration Faults Caught & \textbf{2 concrete issues fixed} & Surfaced Ubuntu 26.04 AppArmor dotfile denial + transitive OpenVINO/TBB \nolinkurl{dlclose()} crash (\nolinkurl{RTLD_NODELETE}). \\
World-Parser 10K-PCAP Differential & \textbf{TShark $\cdot$ Zeek $\cdot$ Suricata} & Same-host comparison: TShark 4.6.4 (137.3\,ms, 182\,MB), Zeek 9.0.2 (488.0\,ms), Suricata 8.0.3 (12.0\,s, 627\,MB). \\
Unguarded vs.\ Hardened Ablation & \textbf{8/33 naive faults vs.\ 0} & Bogus IPv4 IHL, TCP offset, MBAP/TPKT/IEC-104/GTP-U/GVCP/GOOSE length lies handled safely. \\
Automated CI/CD Regression Gate & \textbf{6/6 CTest PASS} (0.11\,s total) & Every seed and reproducer stays locked permanently inside \nolinkurl{CMakeLists.txt} / \nolinkurl{CTest} (zero standalone scripts). \\
\bottomrule
\end{tabularx}}
\rowcolors{2}{white}{white}

% ========================= PROTOCOL COVERAGE STRIP =========================
\seclabel{Pre-Built Protocol Coverage Matrix (21+ Industrial, Aerospace, Telecom, Motion \& Vision Formats)}
\noindent\fcolorbox{border}{ice}{%
  \parbox{\dimexpr\textwidth-2\fboxsep\relax}{%
    \vspace{4pt}\fontsize{7.2}{9.8}\selectfont
    \begin{tabular}{@{}L{2.55cm} L{14.2cm}@{}}
      \textbf{\color{navy}ICS / SCADA} & Modbus TCP (\nolinkurl{:502}) $\cdot$ Siemens S7Comm/COTP (\nolinkurl{:102}) $\cdot$ IEC 60870-5-104 (\nolinkurl{:2404}) $\cdot$ IEEE C37.118 Synchrophasor $\cdot$ \nolinkurl{CART}/\nolinkurl{HVDC}/\nolinkurl{SYNC} \\
      \textbf{\color{navy}Aerospace / UAV} & NATO STANAG 4586 DLI + IEEE-754 3D Waypoints $\cdot$ CCSDS 132/133 Telecommand Security (\nolinkurl{:50050}) \\
      \textbf{\color{navy}5G / Grid L2 / HFT} & IEC 61850 GOOSE (\nolinkurl{0x88B8}) \& SV (\nolinkurl{0x88BA}) $\cdot$ 3GPP 5G GTP-U/PFCP (\nolinkurl{:2152}) $\cdot$ O-RAN E2 (SCTP) $\cdot$ NASDAQ ITCH $\cdot$ PQC TLS \\
      \textbf{\color{navy}Motion / Auto} & EtherCAT L2 (\nolinkurl{0x88A4}) $\cdot$ SocketCAN / CAN-FD $\cdot$ Surgical TSN (\nolinkurl{SURG}) $\cdot$ Shared-Memory Ring (\nolinkurl{MOT1}) \\
      \textbf{\color{navy}Vision / Camera} & V4L2 / MIPI-CSI2 Raw Frames $\cdot$ \nolinkurl{VIS1}/\nolinkurl{DMS1} ShmRing $\cdot$ GigE Vision GVCP (\nolinkurl{:3956}) $\cdot$ RTSP/ONVIF (\nolinkurl{:8554/:3702}) \\
    \end{tabular}
    \vspace{3pt}
  }%
}

% ========================= 3 PRICING CARDS =========================
\seclabel{Fixed-Fee Engagement Packages (No Hardware Required $\cdot$ Zero Lock-In)}
\vspace{1pt}
\noindent
\pricecard{border}{steel}{1. RAPID PARSER AUDIT}{\texteuro{}1,500 {\fontsize{8}{9}\selectfont\color{muted}/ 5--7 days}}{%
  \begin{itemize}[leftmargin=9pt,itemsep=2.2pt,topsep=0pt]
    \item \textbf{1 protocol parser} under NDA
    \item Isolated \nolinkurl{Clang libFuzzer+ASan+UBSan} harness
    \item Custom framing-token dictionary
    \item Golden + malformed seed corpus
    \item \nolinkurl{CMake/CTest} regression target
    \item 4--6\,pp.\ PDF report + raw JSON ledgers
  \end{itemize}
}\hfill
\pricecard{navy}{navy}{2. MULTI-PROTOCOL CRA PACK (POPULAR)}{\texteuro{}3,500 {\fontsize{8}{9}\selectfont\color{muted}/ 10--14 days}}{%
  \begin{itemize}[leftmargin=9pt,itemsep=2.2pt,topsep=0pt]
    \item \textbf{Up to 4 protocol parsers} under NDA
    \item Dictionary vs.\ undirected coverage ablation
    \item Differential PCAP vs.\ \textbf{TShark, Zeek \& Suricata}
    \item ABI-preserving patch guidance for bugs found
    \item \nolinkurl{CTest} CI regression suite + reproducers
    \item Executive CRA / IEC 62443 pre-audit dossier
  \end{itemize}
}\hfill
\pricecard{border}{steel}{3. ENTERPRISE CI RETAINER}{\texteuro{}5,000 {\fontsize{8}{9}\selectfont\color{muted}/ quarter}}{%
  \begin{itemize}[leftmargin=9pt,itemsep=2.2pt,topsep=0pt]
    \item \textbf{Continuous coverage} across parser fleet
    \item Multi-hour persistent fuzz campaigns
    \item New CVE / polyglot seed corpus updates
    \item \nolinkurl{-O3} hot-path latency \& RSS profiling
    \item Quarterly pre-audit evidence refresh
    \item Direct engineer review call (2$\times$/qtr)
  \end{itemize}
}

% ========================= FOOTER: HONEST SCOPE + CTA =========================
\vspace{8pt}
\noindent
\fcolorbox{border}{ice}{%
  \parbox{\dimexpr0.61\textwidth-2\fboxsep\relax}{%
    \vspace{4pt}\hspace{3pt}%
    \parbox{\dimexpr\textwidth-6pt\relax}{%
      {\fontsize{6.9}{9.1}\selectfont\color{muted}%
      \textbf{\color{navy}Scope \& Engineering Honesty.} ProtoProof provides reproducible \textbf{dynamic sanitized verification} (L2/L3 assurance: \nolinkurl{libFuzzer}, \nolinkurl{ASan}, \nolinkurl{UBSan}, differential PCAP testing, and \nolinkurl{CTest} regression replay). It does \emph{not} constitute exhaustive mathematical proof (L4 solvers such as Z3, Lean~4, or Coq) or accredited legal certification; deliverables serve as transparent pre-audit engineering evidence for your internal QA and external certifiers. All customer code remains strictly confidential under mutual NDA.}
    }\vspace{4pt}%
  }%
}\hfill
\colorbox{navy}{%
  \parbox{\dimexpr0.365\textwidth-2\fboxsep\relax}{%
    \vspace{4.5pt}\centering
    {\footnotesize\bfseries\color{white} Start a 7-Day Scoping Call}\\[2.5pt]
    {\scriptsize\color{ice} Send your protocol(s) \& build system (CMake/Make)}\\[2pt]
    {\scriptsize\bfseries\color{white} \nolinkurl{kamran.saberifard@aryorithm.com}}\\[1.5pt]
    {\fontsize{6.5}{8}\selectfont\color{white!75} Research DOI: \nolinkurl{10.5281/zenodo.23598779} $\cdot$ \nolinkurl{ssrn.7753821}}
    \vspace{4.5pt}
  }%
}

\end{document}
"""


def compile_and_check(tdir: Path, tex_src: str | None = None, exact_pages: int | None = None, markers: list[str] | None = None) -> bool:
    tdir.mkdir(parents=True, exist_ok=True)
    tp = tdir / "main.tex"
    pp = tdir / "main.pdf"
    if tex_src is not None:
        if tp.exists() and not (tdir / "main_v1_plain.tex").exists():
            shutil.copy2(tp, tdir / "main_v1_plain.tex")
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


def patch_master_overflow() -> None:
    log_p = MASTER_DIR / "main.log"
    if log_p.exists():
        lt = log_p.read_text(errors="replace")
        for m in re.finditer(r"Overfull \\hbox \(([0-9.]+)pt too wide\).*?\n(.*?)\n", lt):
            if float(m.group(1)) > 10.0:
                print(f"  [DIAG master] {m.group(1)}pt: {m.group(2)[:120]}")
    tp = MASTER_DIR / "main.tex"
    txt = tp.read_text(encoding="utf-8")
    # Shave 0.4cm off widest columns & allow break on long underscore tokens inside Table 5
    txt = txt.replace(r"L{8.6cm} L{7.9cm}", r"L{8.0cm} L{7.8cm}")
    txt = txt.replace(
        r"\nolinkurl{direction6_launch_kit/01_visa_and_incorporation/}",
        r"\nolinkurl{direction6_launch_kit/}\allowbreak{}\nolinkurl{01_visa_and_incorporation/}",
    )
    txt = txt.replace(
        r"\nolinkurl{sentinel_soc_enterprise/industrial_dossier/}",
        r"\nolinkurl{sentinel_soc_enterprise/}\allowbreak{}\nolinkurl{industrial_dossier/}",
    )
    txt = txt.replace(
        r"L{5.9cm} L{6.8cm}",
        r"L{5.7cm} L{6.7cm}",
    )
    txt = txt.replace(
        r"L{11.2cm} L{7.8cm}",
        r"L{10.8cm} L{7.7cm}",
    )
    tp.write_text(txt, encoding="utf-8")


def main() -> int:
    print("=== REBUILDING EXECUTIVE PROTOPROOF OFFER SHEET v2 & POLISHING MASTER TABLE ===")
    patch_master_overflow()
    ok1 = compile_and_check(
        MASTER_DIR,
        tex_src=None,
        exact_pages=None,
        markers=["Aryorithm", "ProtoProof", "BoundAI", "OrbitLock", "Extreme-Physics", "Table 6."],
    )
    ok2 = compile_and_check(
        OFFER_DIR,
        tex_src=OFFER_V2_TEX,
        exact_pages=1,
        markers=["ProtoProof", "134.60M", "+91.0%", "1,500", "3,500", "5,000"],
    )
    print(f"\n=== ALL_CLEAN={ok1 and ok2} ===")
    return 0 if (ok1 and ok2) else 1


if __name__ == "__main__":
    sys.exit(main())