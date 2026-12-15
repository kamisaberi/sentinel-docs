#!/usr/bin/env python3
"""
Finalizes sole-author CRediT and Declaration of Competing Interest statements
inside journal_prop17_elsevier_v2/main.tex (leaves v1 untouched).
"""

from pathlib import Path

TEX_PATH = Path("/home/kami/sentinel-docs/temp/academic_thesis_and_preprints/journal_prop17_elsevier_v2/main.tex")

OLD_CREDIT = (
    r"\textbf{Kamran Saberifard:} Conceptualization, Methodology, Software, Formal Analysis, "
    r"Investigation, Data Curation, Writing -- Original Draft. \textbf{Maarten van den Berg:} "
    r"Supervision, Validation, Resources, Project Administration, Writing -- Review \& Editing."
)
NEW_CREDIT = (
    r"\textbf{Kamran Saberifard:} Conceptualization, Methodology, Software, Formal Analysis, "
    r"Investigation, Data Curation, Validation, Visualization, Writing -- Original Draft, "
    r"Writing -- Review \& Editing."
)

OLD_COI = (
    "The authors declare that they have no known competing financial interests or personal "
    "relationships that could have appeared to influence the work reported in this paper."
)
NEW_COI = (
    "The author declares that he has no known competing financial interests or personal "
    "relationships that could have appeared to influence the work reported in this paper."
)


def main() -> None:
    text = TEX_PATH.read_text(encoding="utf-8")
    if OLD_CREDIT in text:
        text = text.replace(OLD_CREDIT, NEW_CREDIT, 1)
    if OLD_COI in text:
        text = text.replace(OLD_COI, NEW_COI, 1)
    TEX_PATH.write_text(text, encoding="utf-8")
    print(f"[OK] Finalized sole-author CRediT & COI statements in {TEX_PATH}")


if __name__ == "__main__":
    main()