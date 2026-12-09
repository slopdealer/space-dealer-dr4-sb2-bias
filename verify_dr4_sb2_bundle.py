"""Standalone zero-dependency verification script for the AS-002 Gaia DR4 SB2 bundle.

Run from inside the unpacked archive or repository root:
    python verify_dr4_sb2_bundle.py

Pure CPU, Python standard library only. Independently checks bundle integrity,
AL Dor / HD 38774 dynamical mass and withheld-sector metrics, 17-binary DEBCat
period-regime counts, exact Fisher test p-value, and public path hygiene.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CITATION.cff",
    ".zenodo.json",
    "canonical_dr4_sb2_numbers.json",
    "debcat_17_calibration_audit.csv",
    "debcat_17_calibration_audit.json",
    "al_dor_sb2_dossier_scrubbed.json",
    "hd38774_sb2_dossier_scrubbed.json",
    "tess_and_debcat_input_manifest.json",
    "fig1_dr4_sb2_masses_and_bias.png",
    "fig1_dr4_sb2_masses_and_bias.pdf",
]

PATH_PATTERNS = [
    r"[A-Za-z]:[/\\](?:Users|Projects)",
    r"/(?:home|Users|opt)/[A-Za-z0-9_.-]+",
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fisher_exact_two_sided(a: int, b: int, c: int, d: int) -> float:
    """Exact two-sided Fisher test using standard-library math.comb."""
    n = a + b + c + d
    r1 = a + b
    c1 = a + c

    def hyper(x: int) -> float:
        return math.comb(c1, x) * math.comb(n - c1, r1 - x) / math.comb(n, r1)

    p_obs = hyper(a)
    lo = max(0, r1 + c1 - n)
    hi = min(r1, c1)
    return sum(hyper(x) for x in range(lo, hi + 1) if hyper(x) <= p_obs + 1e-12)


def main() -> int:
    errors: list[str] = []
    checks_passed = 0

    def check(cond: bool, msg: str) -> None:
        nonlocal checks_passed
        if cond:
            checks_passed += 1
            print(f"[PASS] {msg}")
        else:
            errors.append(msg)
            print(f"[FAIL] {msg}")

    # 1. Required files and lightweight budget (< 5 MB)
    total_bytes = 0
    for rel in REQUIRED_FILES:
        p = ROOT / rel
        ok = p.exists() and p.stat().st_size > 0
        if ok:
            total_bytes += p.stat().st_size
            print(f"  file: {rel} ({p.stat().st_size} B, sha256={sha256_file(p)[:16]})")
        check(ok, f"Required file present and non-empty: {rel}")
    check(total_bytes < 5 * 1024 * 1024, f"Bundle total size < 5 MB ({total_bytes / 1e6:.2f} MB)")

    canon = json.loads((ROOT / "canonical_dr4_sb2_numbers.json").read_text(encoding="utf-8"))
    al = json.loads((ROOT / "al_dor_sb2_dossier_scrubbed.json").read_text(encoding="utf-8"))
    hd = json.loads((ROOT / "hd38774_sb2_dossier_scrubbed.json").read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / "tess_and_debcat_input_manifest.json").read_text(encoding="utf-8"))

    # 2. AL Dor dynamical mass accuracy vs DEBCat ground truth & withheld S6
    al_jb = al["joint_bayesian_eclipse_fit"]
    al_gt = al["debcat_ground_truth"]
    m_hi = max(al_jb["M1_msun"]["median"], al_jb["M2_msun"]["median"])
    m_lo = min(al_jb["M1_msun"]["median"], al_jb["M2_msun"]["median"])
    ref_hi = max(al_gt["M1_ref_msun"], al_gt["M2_ref_msun"])
    ref_lo = min(al_gt["M1_ref_msun"], al_gt["M2_ref_msun"])
    err_hi = 100.0 * (m_hi / ref_hi - 1.0)
    err_lo = 100.0 * (m_lo / ref_lo - 1.0)
    s6_chi2 = float(al_jb["holdout_prediction"]["chi2_red_in_eclipse"])
    check(
        abs(err_hi - (-0.266)) < 0.01 and abs(err_lo - (-0.238)) < 0.01 and abs(s6_chi2 - 1.589) < 0.01,
        f"AL Dor dynamical mass agreement recomputed exact: {err_hi:+.3f}% / {err_lo:+.3f}% vs DEBCat, withheld S6 chi2_red={s6_chi2:.2f}",
    )

    # 3. HD 38774 eccentric binary & withheld S8
    hd_jb = hd["joint_bayesian_eclipse_fit"]
    s8_chi2 = float(hd_jb["holdout_prediction"]["chi2_red_in_eclipse"])
    check(
        abs(float(hd["dr4_nss_orbit"]["eccentricity"]) - 0.6375) < 0.001
        and abs(s8_chi2 - 1.603) < 0.01,
        f"HD 38774 eccentric binary (e=0.6375) withheld S8 chi2_red={s8_chi2:.2f} verified",
    )

    # 4. Independently recompute 17-binary DEBCat period regimes & Fisher exact p from CSV
    with open(ROOT / "debcat_17_calibration_audit.csv", newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    short_rows = [r for r in rows if float(r["period_d"]) <= 5.2]
    mid_rows = [r for r in rows if 5.2 < float(r["period_d"]) < 10.0]
    long_rows = [r for r in rows if float(r["period_d"]) >= 10.0]
    n_short_over = sum(1 for r in short_rows if float(r["implied_sin3i_hi"]) > 1.02)
    n_mid_over = sum(1 for r in mid_rows if float(r["implied_sin3i_hi"]) > 1.02)
    n_long_over = sum(1 for r in long_rows if float(r["implied_sin3i_hi"]) > 1.02)
    p_fish = fisher_exact_two_sided(
        n_short_over, len(short_rows) - n_short_over, n_long_over, len(long_rows) - n_long_over
    )
    max_short = max(float(r["implied_sin3i_hi"]) for r in short_rows)
    max_long = max(float(r["implied_sin3i_hi"]) for r in long_rows)
    check(
        len(rows) == 17
        and n_short_over == 5 and len(short_rows) == 6
        and n_mid_over == 2 and len(mid_rows) == 6
        and n_long_over == 0 and len(long_rows) == 5
        and abs(max_short - 1.1013) < 0.001
        and abs(max_long - 1.0123) < 0.001
        and abs(p_fish - 0.01515) < 0.0005,
        f"17 DEBCat CSV regimes recomputed exact: short {n_short_over}/{len(short_rows)} (max {max_short:.4f}), "
        f"mid {n_mid_over}/{len(mid_rows)}, long {n_long_over}/{len(long_rows)} (max {max_long:.4f}), Fisher p={p_fish:.5f}",
    )

    # 5. Public input manifest completeness (8 SPOC LC FITS + DEBCat SHA-256)
    check(
        len(manifest["al_dor_tess_lcs"]) == 4
        and len(manifest["hd38774_tess_lcs"]) == 4
        and len(manifest["debcat_catalog_snapshot"]["sha256"]) == 64,
        "Public input manifest has 4 AL Dor + 4 HD 38774 SPOC LC FITS + DEBCat SHA-256 entries",
    )

    # 6. Generic path hygiene across EVERY text file in bundle (including this script)
    text_exts = {".json", ".md", ".cff", ".py", ".csv", ".txt"}
    leak_hits = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if not p.is_file():
            continue
        if p.suffix.lower() in text_exts or p.name in ("LICENSE", ".zenodo.json"):
            content = p.read_text(encoding="utf-8", errors="ignore")
            for pat in PATH_PATTERNS:
                if re.search(pat, content):
                    leak_hits.append(f"{p.name}:{pat}")
    check(len(leak_hits) == 0, f"Public path hygiene scan (hits={leak_hits})")

    print(f"Checks passed: {checks_passed} | Errors: {len(errors)}")
    print(f"OVERALL_PASS: {len(errors) == 0} | Errors: {len(errors)}")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
