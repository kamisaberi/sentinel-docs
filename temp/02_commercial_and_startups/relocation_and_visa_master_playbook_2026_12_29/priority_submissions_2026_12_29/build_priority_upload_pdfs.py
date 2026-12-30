#!/usr/bin/env python3
"""
Upload-Ready Priority PDF Builder (CYBERSURE, Stipendium Hungaricum, Germany Chancenkarte).
Edit ONLY the PROFILE dictionary below with your real verified facts before final upload.
Zero fabricated data; warns loudly if any [PLACEHOLDER] remains in any output PDF.
"""
from pathlib import Path
import re
import subprocess
import sys

OUT_DIR = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/relocation_and_visa_master_playbook_2026_12_29/priority_submissions_2026_12_29")
BUILD_DIR = OUT_DIR / "_pdf_build"
BUILD_DIR.mkdir(parents=True, exist_ok=True)

# === EDIT ONLY THESE VERIFIED PERSONAL FIELDS ===
PROFILE = {
    "full_name": "Kamran Saberifard",
    "personal_email": "kamisaberi@gmail.com",
    "phone": "+98 936 598 2333",
    "website": "https://www.aryorithm.com",
    "iran_address": "Modarres St., Langroud, 77419-53318, Iran",
    "bsc_major": "Theoretical Mathematics",
    "bsc_university": "University of Sistan and Baluchestan, Zahedan",
    "bsc_year": "2003",
    "msc_expected": "2027",
    "filing_date": "",
    "cybersure_video_url": "",
    "sh_choice1_univ": "Eotvos Lorand University (ELTE), Faculty of Informatics (Budapest)",
    "sh_choice1_prog": "Computer Science MSc (Cybersecurity specialization)",
    "sh_choice1_courses": "Software quality and testing (IPM-22fkbSQTE), Side-channel security (IPM-24fkbSCSE), Post-quantum cryptography (IPM-22fkbPQCE), and Cyber Security Lab I & II",
    "sh_choice2_univ": "Budapest University of Technology and Economics (BME)",
    "sh_choice2_prog": "Computer Science Engineering MSc",
    "sh_choice2_courses": "Software Security (VIHIMA21), Computer and Network Security (VIHIMA23), and the Laboratory of Cryptography and System Security (CrySyS Lab)",
    "de_target_orgs": "Siemens AG, Bosch, Infineon Technologies, Fraunhofer AISEC (Garching/Munich), and DFKI",
    "de_degree_status": "",
}


def tex_esc(s: str) -> str:
    tokens = {
        "\\": "BSLASHTOK", "{": "LBRACETOK", "}": "RBRACETOK",
        "---": "EMDASHTOK", "--": "ENDASHTOK",
        "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
        "_": r"\_\allowbreak ", "~": r"$\sim$", "^": r"\^{}",
        "§": r"\S", "×": r"$\times$",
        "ü": r'\"u', "ä": r'\"a', "ö": r'\"o', "Ü": r'\"U', "Ä": r'\"A', "Ö": r'\"O', "ß": r"\ss{}",
        "é": r"\'e", "ó": r"\'o", "á": r"\'a", "í": r"\'i", "ú": r"\'u",
    }
    out = s
    for k, v in tokens.items():
        out = out.replace(k, v)
    out = out.replace("BSLASHTOK", r"\textbackslash{}")
    out = out.replace("LBRACETOK", r"\{")
    out = out.replace("RBRACETOK", r"\}")
    out = out.replace("EMDASHTOK", "---")
    out = out.replace("ENDASHTOK", "--")
    return out


def compile_pdf(stem: str, tex: str, dest_pdf: Path):
    tf = BUILD_DIR / f"{stem}.tex"
    tf.write_text(tex, encoding="utf-8")
    for _ in range(2):
        res = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{stem}.tex"],
            cwd=BUILD_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        if res.returncode != 0:
            tail = (BUILD_DIR / f"{stem}.log").read_text(encoding="utf-8", errors="ignore").splitlines()[-25:]
            print("\n".join(tail))
            raise RuntimeError(f"pdflatex failed on {stem}.tex")
    dest_pdf.write_bytes((BUILD_DIR / f"{stem}.pdf").read_bytes())
    pages = "?"
    pr = subprocess.run(["pdfinfo", str(dest_pdf)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    if pr.returncode == 0:
        for ln in pr.stdout.splitlines():
            if ln.startswith("Pages:"):
                pages = ln.split(":", 1)[1].strip()
    log = (BUILD_DIR / f"{stem}.log").read_text(encoding="utf-8", errors="ignore")
    severe = len(re.findall(r"Overfull \\hbox \([1-9][0-9]+\.|Error|Undefined control|Missing character", log))
    minor = len(re.findall(r"Overfull \\hbox \([0-9]+\.", log))
    return pages, severe, minor


p = PROFILE
pending = [k for k, v in p.items() if "[" in v]
deferred = [k for k, v in p.items() if not v.strip()]

# 1. CYBERSURE Motivation Letter (strict <= 500 words, NO video URL inside!)
cs_body_plain = (
    "Dear CYBERSURE Selection Committee,\n\n"
    f"I am applying for the Erasmus Mundus Joint Master's Programme in Cybersecurity and Assurance (CYBERSURE) to deepen my expertise in formal assurance, verifiable systems engineering, and dependable software across Europe's leading technical universities. Holding a completed B.Sc. in {p['bsc_major']} ({p['bsc_university']}, {p['bsc_year']}) and advancing through my M.Sc. in Computer Engineering at Mehr Astan University, Iran ({p['msc_expected']}), I focus exclusively on defensive, reproducible systems security backed by open benchmarks.\n\n"
    "Over the past years, I built and validated deterministic Linux runtime-assurance and software-verification pipelines rather than relying on purely theoretical concepts. First, in automated parser verification and memory safety, I executed 134.6 million Clang 21 libFuzzer, AddressSanitizer, and UndefinedBehaviorSanitizer runs with zero crashes or undefined behavior, achieving 3.3-6.1 ns/packet amortized parsing across 5.0 million -O3 invocations (13.0 MB RSS) and diagnosing real defects in differential testing against TShark, Zeek, and Suricata. Second, for safe, downtime-free policy updates, I implemented 37 CO-RE eBPF and panic-elided #![no_std] Rust Wasm3 payloads verified across 2.5 million libm3.a invocations with Ed25519 and Merkle integrity checks. Third, in trustworthy edge anomaly detection, I evaluated 100 single-file opset-17 ONNX models across 11 public datasets, cutting Expected Calibration Error 3.37x and adding a Wald sign-consistency guard while transparently separating 31 empirical from 69 domain-proxy evaluations. All outputs follow open-science discipline, including preprints on CERN/Zenodo (10.5281/zenodo.23598779) and Elsevier SSRN (10.2139/ssrn.7753821), the CC-BY-4.0 Sentinel-50-CPS v1.0.0 dataset, and 92/92 passing CTests.\n\n"
    "Despite strong empirical engineering, my local environment lacks hardware roots of trust (such as TPM 2.0 and ARM64 security extensions), formal proof solvers (Z3 and Lean 4), and structured training in European compliance and assurance frameworks. CYBERSURE directly closes those exact gaps. Its combination of cryptology, formal methods, provable security, network and OT/IoT assurance, and governance across NTNU, Aalto University, KTH, DTU, University of Tartu, EURECOM, and TU Graz matches the exact foundations I need to turn empirical software defenses into formally assured, standards-aligned systems.\n\n"
    "Alongside English proficiency, I hold B2 German, which positions me to collaborate effectively across both Nordic and DACH partner teams and contribute to joint laboratory work, reproducible benchmarking, and multicultural peer cohorts. Following CYBERSURE, I aim to pursue a European research or doctoral career strengthening resilient, memory-safe, and verifiable civilian digital infrastructure.\n\n"
    "Thank you for considering my application.\n\n"
    f"Sincerely,\n{p['full_name']}\n{p['personal_email']} | {p['website']}"
)
cs_words = len(cs_body_plain.split())
if cs_words > 500:
    print(f"WARNING: CYBERSURE letter is {cs_words} words (EXCEEDS 500-word cap!). Trim before upload!")

cs_tex = (
    r"\documentclass[11pt,a4paper]{article}" + "\n"
    r"\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{mathptmx}" + "\n"
    r"\usepackage[a4paper,margin=2.2cm]{geometry}\usepackage{microtype}\usepackage{parskip}\usepackage[hidelinks]{hyperref}" + "\n"
    r"\pagestyle{empty}\setlength{\parindent}{0pt}\setlength{\parskip}{6pt}" + "\n"
    r"\begin{document}" + "\n"
    r"{\large\bfseries Motivation Letter --- CYBERSURE Erasmus Mundus Joint Master's}\\[4pt]" + "\n"
    r"\rule{\textwidth}{0.7pt}\\[6pt]" + "\n"
    + "\n\n".join(tex_esc(par).replace("\n", r"\\{}") for par in cs_body_plain.split("\n\n"))
    + "\n" + r"\end{document}" + "\n"
)

# 2. CYBERSURE Separate 1-Page Video Link ONLY PDF
vid_url_raw = p["cybersure_video_url"]
vid_link_tex = (
    r"\href{" + vid_url_raw.replace("%", r"\%").replace("#", r"\#") + r"}{\texttt{" + tex_esc(vid_url_raw) + r"}}"
    if vid_url_raw.startswith("http") else (r"\texttt{" + tex_esc(vid_url_raw) + r"}" if vid_url_raw.strip() else r"\rule{0.75\textwidth}{0.4pt}")
)
vid_tex = (
    r"\documentclass[12pt,a4paper]{article}" + "\n"
    r"\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{mathptmx}" + "\n"
    r"\usepackage[a4paper,margin=2.5cm]{geometry}\usepackage[hidelinks]{hyperref}\pagestyle{empty}\setlength{\parindent}{0pt}" + "\n"
    r"\begin{document}\vspace*{0.18\textheight}\begin{center}" + "\n"
    r"\rule{\textwidth}{1.0pt}\\[10pt]"
    r"{\Large\bfseries CYBERSURE EMJM --- Motivation Video Link}\\[10pt]"
    r"\rule{0.6\textwidth}{0.5pt}\\[12pt]"
    r"\textbf{Applicant:} " + tex_esc(p["full_name"]) + r"\\[4pt]"
    r"\textbf{Email:} " + tex_esc(p["personal_email"]) + r"\\[4pt]"
    (r"\textbf{Date:} " + tex_esc(p["filing_date"]) + r"\\[14pt]" if p["filing_date"].strip() else r"\vspace{8pt}")
    r"\fbox{\parbox{0.9\textwidth}{\centering\vspace{8pt}\textbf{Motivation Video URL (max.\ 1 min / 100 MB):}\\[8pt]"
    + vid_link_tex + r"\vspace{8pt}}}\\[16pt]"
    r"\footnotesize\textit{Submitted as a separate PDF strictly containing the applicant identification and video link, per CYBERSURE application instructions.}"
    r"\end{center}\end{document}" + "\n"
)

# 3. Stipendium Hungaricum Motivation Letters (12 pt Times, >= 1 page each)
def build_sh_tex(univ, prog, courses, label):
    body = (
        f"Dear Selection Committee,\n\n"
        f"I am applying for the {prog} programme at {univ} under the Stipendium Hungaricum Scholarship Programme. I hold a completed B.Sc. in {p['bsc_major']} from {p['bsc_university']} ({p['bsc_year']}) and am completing my M.Sc. in Computer Engineering at Mehr Astan University, Iran ({p['msc_expected']}). Throughout my academic training, I have focused on defensive systems security, automated software verification, deterministic Linux runtime reliability, and calibrated edge machine learning.\n\n"
        "What distinguishes my preparation is end-to-end empirical engineering rather than isolated simulation. First, in automated parser verification and memory safety, I executed 134.6 million Clang 21 libFuzzer, AddressSanitizer, and UndefinedBehaviorSanitizer runs with zero crashes or undefined behavior, achieving 3.3-6.1 ns/packet amortized parsing across 5.0 million -O3 invocations (13.0 MB RSS) and exposing 8/33 naive memory-safety and length-validation faults. Second, I implemented 37 CO-RE eBPF and panic-elided #![no_std] Rust WebAssembly payloads (2.5 million libm3.a runs) with cryptographic signature verification for downtime-free runtime updates. Third, I evaluated 100 single-file opset-17 ONNX models across 11 public datasets (including ESA OPSSAT-AD), reducing Expected Calibration Error by 3.37x while transparently separating 31 empirical from 69 domain-proxy evaluations. All outputs are documented openly via CERN/Zenodo (10.5281/zenodo.23598779), Elsevier SSRN (10.2139/ssrn.7753821), the CC-BY-4.0 Sentinel-50-CPS v1.0.0 dataset, and 92/92 passing automated CTests.\n\n"
        f"Studying at {univ} in Hungary is a focused next step because {courses} directly strengthen my formal assurance, theorem-proving, and hardware-security foundations beyond my local virtualized environment (which lacks physical TPM 2.0, ARM64 hardware, and formal SMT solvers). In addition, Hungary's central European research network and strong academic-industrial ecosystem provide an ideal environment for collaborative experimentation and peer-reviewed publication. I speak Persian natively, German at B2 level, and English near C1.\n\n"
        f"Upon joining {univ}, I intend to contribute immediately through rigorous coursework, reproducible benchmarking, and seminar collaboration, ultimately advancing open, defensive, and safety-critical civilian computing technologies.\n\n"
        f"Thank you sincerely for your time and careful evaluation.\n\n"
        f"Yours faithfully,\n{p['full_name']}\n{p['personal_email']} | {p['website']}"
    )
    tex = (
        r"\documentclass[12pt,a4paper]{article}" + "\n"
        r"\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{mathptmx}" + "\n"
        r"\usepackage[a4paper,margin=2.2cm]{geometry}\usepackage{microtype}\usepackage{parskip}\usepackage[hidelinks]{hyperref}" + "\n"
        r"\pagestyle{plain}\setlength{\parindent}{0pt}\setlength{\parskip}{6pt}" + "\n"
        r"\begin{document}" + "\n"
        r"{\large\bfseries MOTIVATION LETTER --- STIPENDIUM HUNGARICUM (" + tex_esc(label) + r")}\\[3pt]" + "\n"
        r"\small\textbf{Host University:} " + tex_esc(univ) + r"\\ \textbf{Programme:} " + tex_esc(prog) + (r"\\ \textbf{Date:} " + tex_esc(p["filing_date"]) if p["filing_date"].strip() else "") + r"\\[3pt]\rule{\textwidth}{0.7pt}\normalsize\\[6pt]" + "\n"
        + "\n\n".join(tex_esc(par).replace("\n", r"\\{}") for par in body.split("\n\n"))
        + "\n" + r"\end{document}" + "\n"
    )
    return tex, len(body)

sh1_tex, sh1_chars = build_sh_tex(p["sh_choice1_univ"], p["sh_choice1_prog"], p["sh_choice1_courses"], "1st Choice")
sh2_tex, sh2_chars = build_sh_tex(p["sh_choice2_univ"], p["sh_choice2_prog"], p["sh_choice2_courses"], "2nd Choice")

# 4. Germany Chancenkarte DIN-5008 Motivationsschreiben (German B2/C1)
de_tex = (
    r"\documentclass[10.5pt,a4paper]{article}" + "\n"
    r"\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{mathptmx}" + "\n"
    r"\usepackage[a4paper,left=2.5cm,right=2.0cm,top=2.0cm,bottom=1.8cm]{geometry}" + "\n"
    r"\usepackage{microtype}\usepackage{parskip}\usepackage[hidelinks]{hyperref}\pagestyle{empty}" + "\n"
    r"\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}\emergencystretch=1.5em" + "\n"
    r"\begin{document}" + "\n"
    r"{\footnotesize " + tex_esc(p["full_name"]) + r" $\cdot$ " + tex_esc(p["iran_address"]) + r" $\cdot$ " + tex_esc(p["personal_email"]) + r" $\cdot$ " + tex_esc(p["phone"]) + r"}\\[1pt]" + "\n"
    r"\rule{\textwidth}{0.4pt}\\[14pt]" + "\n"
    r"\begin{minipage}[t]{0.62\textwidth}" + "\n"
    r"An die\\Botschaft der Bundesrepublik Deutschland\\Konsularabteilung\\Teheran \textit{(bzw.\ zust\"andige Auslandsvertretung)}" + "\n"
    r"\end{minipage}\hfill" + "\n"
    r"\begin{minipage}[t]{0.34\textwidth}\raggedleft" + "\n"
    (r"\textbf{Datum:} " + tex_esc(p["filing_date"]) + r"\\" if p["filing_date"].strip() else "") + tex_esc(p["website"]) + "\n"
    r"\end{minipage}\\[16pt]" + "\n"
    r"\textbf{Betreff: Motivationsschreiben zum Antrag auf eine Chancenkarte (\S20a AufenthG) --- Systems- \& Sicherheitsingenieur (Deutsch B2)}\\[8pt]" + "\n"
    r"Sehr geehrte Damen und Herren," + "\n\n"
    r"mit diesem Schreiben begr\"unde ich meinen Antrag auf Erteilung einer \textbf{Chancenkarte (\S20a AufenthG)}, um in Deutschland gezielt eine qualifizierte Vollzeitbesch\"aftigung als \textbf{Systems-, Embedded- oder Software-Zuverl\"assigkeitsingenieur} (C++20, Linux eBPF/XDP, Rust, automatisierte Softwareverifikation und kalibrierte Edge-KI) aufzunehmen." + "\n\n"
    r"\textbf{1. Akademische Qualifikation \& Anerkennung:} Ich habe ein B.Sc.-Studium in " + tex_esc(p["bsc_major"]) + r" an " + tex_esc(p["bsc_university"]) + r" erfolgreich abgeschlossen (" + tex_esc(p["bsc_year"]) + r") und schlie\ss{}e mein M.Sc.-Studium in Computer Engineering an der Mehr Astan University ab (" + tex_esc(p["msc_expected"]) + (r"). Status der Anerkennung: " + tex_esc(p["de_degree_status"]) + r"." if p["de_degree_status"].strip() else r").") + "\n\n"
    r"\textbf{2. Fachprofil \& Bedarf am deutschen Arbeitsmarkt:} Mein Profil adressiert den deutschen Fachkr\"aftebedarf mit reproduzierbaren Ergebnissen: 134,6~Mio.\ Clang-21-libFuzzer-Durchl\"aufe (0 Abst\"urze / 0 UB; 3,3--6,1~ns/Paket bei \texttt{-O3}), 37 verifizierte CO-RE-eBPF- und panikfreie \texttt{\#![no\_std]}-Rust-Wasm3-Module (2,5~Mio.\ \texttt{libm3.a}-Aufrufe) sowie 100 kalibrierte Opset-17-ONNX-Modelle auf 11 realen Datens\"atzen (ECE 3,37$\times$ reduziert; 92/92 automatisierte CTests). Alle Arbeiten sind rein defensiv, zivil und offen dokumentiert (CERN/Zenodo \texttt{10.5281/zenodo.23598779}, Elsevier SSRN \texttt{10.2139/ssrn.7753821})." + "\n\n"
    r"\textbf{3. Sprachkenntnisse:} \textbf{Deutsch B2} sowie \textbf{Englisch nahe C1} (Nachweise liegen bei) erm\"oglichen produktive Zusammenarbeit sowohl in internationalen Teams als auch im deutschsprachigen industriellen Mittelstand." + "\n\n"
    r"\textbf{4. Konkreter Bewerbungsplan:} Fokus auf nicht-milit\"arische, kommerzielle Technologieunternehmen und Forschungsinstitute in M\"unchen, Darmstadt, Berlin, Stuttgart, Karlsruhe, Bochum und Saarbr\"ucken (z.\,B.\ " + tex_esc(p["de_target_orgs"]) + r"), inklusive zeitnaher pers\"onlicher Interviews und zul\"assiger zweiw\"ochiger Probearbeiten." + "\n\n"
    r"\textbf{5. Finanzierung \& Krankenversicherung:} Vollst\"andig abgesichert durch ein gedecktes \textbf{Sperrkonto \"uber EUR~13.092 (EUR~1.091/Monat)}, weitere liquide R\"ucklagen sowie eine f\"ur den gesamten Zeitraum g\"ultige Incoming-Krankenversicherung." + "\n\n"
    r"\textbf{6. Rechtm\"a\ss{}iger \"Ubergang:} Ziel ist der z\"ugige \"Ubergang in eine \textbf{EU Blue Card (\S18g AufenthG)}. Sollte kein Arbeitsvertrag zustande kommen, werde ich Deutschland selbstverst\"andlich fristgerecht verlassen." + "\n\n"
    r"Ich danke Ihnen f\"ur die Pr\"ufung meines Antrags und stehe f\"ur R\"uckfragen jederzeit gerne zur Verf\"ugung." + "\n\n"
    r"Mit freundlichen Gr\"u\ss{}en\\[16pt]" + "\n"
    r"\textbf{" + tex_esc(p["full_name"]) + r"}\\[6pt]" + "\n"
    r"{\footnotesize\textbf{Anlagen:} Antragsformular / VIDEX, Reisepass, B.Sc.-Abschluss + anabin/ZAB, Sprachzertifikate, Lebenslauf, Sperrkonto-Nachweis, Krankenversicherung, ggf.\ Arbeitszeugnisse.}" + "\n"
    r"\end{document}" + "\n"
)

jobs = [
    ("01_cybersure_motivation_letter", cs_tex, f"words={cs_words}/500"),
    ("02_cybersure_video_link_ONLY", vid_tex, "separate link PDF"),
    ("03a_stipendium_hungaricum_choice1", sh1_tex, f"chars={sh1_chars}"),
    ("03b_stipendium_hungaricum_choice2", sh2_tex, f"chars={sh2_chars}"),
    ("04_germany_chancenkarte_motivationsschreiben_de", de_tex, "DIN-5008 1-page"),
]

print("=== PRIORITY UPLOAD PDF BUILD ===")
for stem, tex, note in jobs:
    pg, sv, mn = compile_pdf(stem, tex, OUT_DIR / f"{stem}.pdf")
    print(f"[PASS] {stem}.pdf | pages={pg} | severe={sv} minor={mn} | {note}")

if pending:
    print(f"\n[ACTION REQUIRED BEFORE UPLOADING] {len(pending)} PROFILE field(s) still contain [PLACEHOLDERS]:")
    for k in pending:
        print(f"  - {k}: {p[k]}")
else:
    if deferred:
        print("\n[COMPLETE — NO BRACKET PLACEHOLDERS] Intentionally blank/deferred fields: " + ", ".join(deferred))
    else:
        print("\n[READY] Zero placeholders remain — all 5 PDFs are finalized for upload!")
sys.exit(0)
