#!/usr/bin/env python3
"""Safely repair escaped '\\&' column delimiters inside tabular blocks
across thesis_prop17/integrated_5scenarios_v2/figures/*_table.tex without
altering any '\\&' inside captions or prose, and wrap unscaled tables in
\\noindent\\resizebox{\\textwidth}{!}{% ... }.
"""

from pathlib import Path
import re
import sys

FIG_DIR = Path(
    "/home/kami/sentinel-docs/temp/01_academic/thesis_and_preprints/"
    "thesis_prop17/integrated_5scenarios_v2/figures"
)


def repair_table_text(text: str) -> tuple[str, int, bool]:
    """Repair only lines strictly inside \\begin{tabular}...\\end{tabular}."""
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    in_tabular = False
    delim_fixes = 0
    already_resized = "\\resizebox" in text
    wrapped = False

    for line in lines:
        if "\\begin{tabular}" in line:
            in_tabular = True
            if not already_resized:
                out.append("\\noindent\\resizebox{\\textwidth}{!}{%\n")
                wrapped = True
            out.append(line)
            continue

        if "\\end{tabular}" in line:
            in_tabular = False
            out.append(line)
            if wrapped:
                out.append("}\n")
            continue

        if in_tabular:
            fixed_line, count = re.subn(r"\\&", "&", line)
            delim_fixes += count
            out.append(fixed_line)
        else:
            out.append(line)

    return "".join(out), delim_fixes, wrapped


def main() -> int:
    if not FIG_DIR.is_dir():
        print(f"[ERROR] Missing directory: {FIG_DIR}", file=sys.stderr)
        return 1

    table_files = sorted(FIG_DIR.glob("prop17_*_table.tex"))
    if not table_files:
        print("[ERROR] No matching prop17_*_table.tex files found.", file=sys.stderr)
        return 1

    total_fixes = 0
    total_wrapped = 0
    for path in table_files:
        original = path.read_text(encoding="utf-8")
        repaired, fixes, wrapped = repair_table_text(original)
        if fixes > 0 or wrapped:
            path.write_text(repaired, encoding="utf-8")
            total_fixes += fixes
            total_wrapped += int(wrapped)
            print(f"[FIXED] {path.name}: {fixes} '\\&' -> '&', wrapped={wrapped}")
        else:
            print(f"[CLEAN] {path.name}: unchanged")

    print(
        f"\n[PASS] Processed {len(table_files)} table files: "
        f"{total_fixes} delimiters repaired, {total_wrapped} tables wrapped."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())