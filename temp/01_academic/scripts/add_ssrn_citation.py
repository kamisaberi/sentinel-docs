#!/usr/bin/env python3
"""Integrate SSRN DOI https://dx.doi.org/10.2139/ssrn.7753821 across Direction 4, Direction 6, and sentinel-docs."""
from pathlib import Path

SSRN_URL = "https://dx.doi.org/10.2139/ssrn.7753821"
SSRN_DOI = "10.2139/ssrn.7753821"

MD_FILES = [
    Path("/home/kami/sentinel-docs/docs/01-executive-and-fundraising/02-verified-benchmarks-and-doi.md"),
    Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/direction6_launch_kit/01_visa_and_incorporation/nl_rvo_step_by_step_plan.md"),
    Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/direction6_launch_kit/01_visa_and_incorporation/nl_facilitator_pitch_onepager.md"),
    Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/direction6_launch_kit/01_visa_and_incorporation/finland_complete_startup_guide.md"),
    Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/direction6_launch_kit/01_visa_and_incorporation/estonia_complete_startup_guide.md"),
    Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/direction6_launch_kit/01_visa_and_incorporation/canada_complete_startup_guide.md"),
    Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/direction6_launch_kit/02_outreach_and_pilots/pi_emails_3_variants.md"),
    Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/direction6_launch_kit/03_accelerators_and_grants/accelerators_and_grants_submissions.md"),
    Path("/home/kami/sentinel-docs/temp/04_releases_and_assurance/sentinel_50_cps_release/DATASHEET.md"),
    Path("/home/kami/sentinel-docs/temp/04_releases_and_assurance/sentinel_50_cps_release/README.md"),
]


def patch_markdown(fp: Path):
    if not fp.exists():
        print(f"[SKIP] Missing {fp}")
        return
    txt = fp.read_text(encoding="utf-8")
    if SSRN_DOI in txt:
        print(f"[OK] Already has SSRN DOI: {fp.name}")
        return

    if "10.5281/zenodo.23598779`" in txt:
        txt = txt.replace(
            "10.5281/zenodo.23598779`",
            f"10.5281/zenodo.23598779` | **14-D Sentinel Paper (SSRN):** {SSRN_URL}",
            1,
        )
    elif "10.5281/zenodo.23598779" in txt:
        txt = txt.replace(
            "10.5281/zenodo.23598779",
            f"10.5281/zenodo.23598779 | SSRN 14-D Sentinel Paper: {SSRN_URL}",
            1,
        )
    fp.write_text(txt, encoding="utf-8")
    print(f"[PASS] Patched {fp.name}")


def patch_tex_files():
    acad = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/direction6_launch_kit/02_outreach_and_pilots/academic_collaboration_letter.tex")
    if acad.exists():
        t = acad.read_text(encoding="utf-8")
        if SSRN_DOI not in t:
            t = t.replace(
                r"\textbf{Reference Preprint:} CERN / Zenodo DOI \texttt{10.5281/zenodo.23598779}",
                r"\textbf{Reference Preprints:} CERN / Zenodo DOI \texttt{10.5281/zenodo.23598779} \quad|\quad 14-D Sentinel Paper: \href{" + SSRN_URL + r"}{\texttt{SSRN " + SSRN_DOI + r"}}",
            )
            acad.write_text(t, encoding="utf-8")
            print("[PASS] Patched academic_collaboration_letter.tex")

    loi = Path("/home/kami/sentinel-docs/temp/02_commercial_and_startups/direction6_launch_kit/02_outreach_and_pilots/30day_shadow_pilot_loi.tex")
    if loi.exists():
        t = loi.read_text(encoding="utf-8")
        if SSRN_DOI not in t:
            t = t.replace(
                r"DOI: \texttt{10.5281/zenodo.23598779}",
                r"Zenodo: \texttt{10.5281/zenodo.23598779} \quad|\quad SSRN: \href{" + SSRN_URL + r"}{\texttt{" + SSRN_DOI + r"}}",
            )
            loi.write_text(t, encoding="utf-8")
            print("[PASS] Patched 30day_shadow_pilot_loi.tex")


def patch_packager():
    pkg = Path("/home/kami/sentinel-docs/temp/04_releases_and_assurance/sentinel_50_cps_release/package_sentinel_50_cps.py")
    if pkg.exists():
        t = pkg.read_text(encoding="utf-8")
        if SSRN_DOI not in t:
            t = t.replace(
                '"parent_doi": "10.5281/zenodo.23598779",',
                f'"parent_doi": "10.5281/zenodo.23598779",\n        "ssrn_14d_sentinel_doi": "{SSRN_URL}",',
            )
            pkg.write_text(t, encoding="utf-8")
            print("[PASS] Patched package_sentinel_50_cps.py")


def main():
    for fp in MD_FILES:
        patch_markdown(fp)
    patch_tex_files()
    patch_packager()


if __name__ == "__main__":
    main()