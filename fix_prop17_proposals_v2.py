#!/usr/bin/env python3
"""
Repairs unescaped '&' alignment tabs and raw backticks in proposal_prop17_english.tex,
and replaces the unsupported U+2014 em-dash in proposal_prop17_persian.tex inside
thesis_prop17_integrated_5scenarios_v2/.
"""

from pathlib import Path

V2_DIR = Path("/home/kami/sentinel-docs/temp/academic_thesis_and_preprints/thesis_prop17_integrated_5scenarios_v2")


def main() -> None:
    en_path = V2_DIR / "proposal_prop17_english.tex"
    en_txt = en_path.read_text(encoding="utf-8")
    en_replacements = [
        ("Surgical & Cobot Robotics", r"Surgical \& Cobot Robotics"),
        ("SCADA Pipeline & Valves", r"SCADA Pipeline \& Valves"),
        ("Aerospace UAV & Rover", r"Aerospace UAV \& Rover"),
        ("Edge Execution & Real Hardware Generalization:", r"Edge Execution \& Real Hardware Generalization:"),
        ("(`prop17\\_deep\\_survival\\_ttb\\_hazard`)", r"(\texttt{prop17\_deep\_survival\_ttb\_hazard})"),
    ]
    for old, new in en_replacements:
        en_txt = en_txt.replace(old, new)
    en_path.write_text(en_txt, encoding="utf-8")

    fa_path = V2_DIR / "proposal_prop17_persian.tex"
    fa_txt = fa_path.read_text(encoding="utf-8")
    fa_txt = fa_txt.replace(" — ", " - ")
    fa_path.write_text(fa_txt, encoding="utf-8")

    print(f"[OK] Fixed LaTeX escaping in {en_path}")
    print(f"[OK] Fixed U+2014 glyph in {fa_path}")


if __name__ == "__main__":
    main()