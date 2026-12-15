#!/usr/bin/env python3
"""
Synchronizes author identity, Mehr Astan University affiliation, and acknowledgements
inside journal_prop17_elsevier_v2/main.tex (leaves v1 untouched).
"""

from pathlib import Path

TEX_PATH = Path("/home/kami/sentinel-docs/temp/academic_thesis_and_preprints/journal_prop17_elsevier_v2/main.tex")

OLD_FRONTMATTER = r"""\author[aryo,uva]{Kamran Saberifard\corref{cor1}}
\ead{kamran@aryorithm.com}
\author[aryo,tud]{Maarten van den Berg}
\ead{maarten@aryorithm.com}

\cortext[cor1]{Corresponding author. Research DOI: \href{https://doi.org/10.5281/zenodo.23598779}{\texttt{10.5281/zenodo.23598779}}.}
\affiliation[aryo]{organization={Aryorithm Technologies B.V., Research Division}, addressline={Science Park 402}, city={Amsterdam}, postcode={1098 XH}, country={The Netherlands}}
\affiliation[uva]{organization={Faculty of Science, Master of Science in Cybersecurity}, city={Amsterdam}, country={The Netherlands}}
\affiliation[tud]{organization={Faculty of Mechanical, Maritime and Materials Engineering, TU Delft}, city={Delft}, country={The Netherlands}}"""

NEW_FRONTMATTER = r"""\author[mau]{Kamran Saberifard\corref{cor1}}
\ead{kamran.saberifard@stu.mehrastan.ac.ir}
\ead{kamran.saberifard@aryorithm.com}
\ead{kamisaberi@gmail.com}

\cortext[cor1]{Corresponding author. Research DOIs: CERN/Zenodo \href{https://doi.org/10.5281/zenodo.23598779}{\texttt{10.5281/zenodo.23598779}} and SSRN \href{https://dx.doi.org/10.2139/ssrn.7753821}{\texttt{10.2139/ssrn.7753821}}.}
\affiliation[mau]{organization={Mehr Astan University}, city={Astaneh-ye Ashrafiyeh}, country={Iran}}"""

OLD_ACK = (
    "This work was supported by Aryorithm Technologies B.V. and the open-source community of the "
    "Blackbox Sentinel Ecosystem. We acknowledge the NASA Ames Prognostics Center of Excellence (PCoE) "
    "and the Skoltech Anomaly Benchmark (SKAB) maintainers for open-access physical benchmark data."
)

NEW_ACK = (
    "The author acknowledges Mehr Astan University for academic support and the maintainers of the "
    "NASA Ames Prognostics Center of Excellence (PCoE), the UCI Machine Learning Repository, and the "
    "Skoltech Anomaly Benchmark (SKAB) for providing open-access physical hardware datasets."
)


def main() -> None:
    text = TEX_PATH.read_text(encoding="utf-8")
    if OLD_FRONTMATTER not in text:
        raise RuntimeError("Expected frontmatter block not found in journal_prop17_elsevier_v2/main.tex")
    text = text.replace(OLD_FRONTMATTER, NEW_FRONTMATTER, 1)

    if OLD_ACK in text:
        text = text.replace(OLD_ACK, NEW_ACK, 1)

    TEX_PATH.write_text(text, encoding="utf-8")
    print(f"[OK] Synchronized Mehr Astan University affiliation and acknowledgements in {TEX_PATH}")


if __name__ == "__main__":
    main()