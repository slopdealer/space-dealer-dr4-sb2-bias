# Gaia DR4 SB2 orbits with TESS eclipses: AL Dor masses to 0.5 percent and a possible short-period mass bias (AS-002)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

[![Zenodo DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24887362-blue?style=flat-square)](https://zenodo.org/records/24887362)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.24887361-0f4c81?style=flat-square)](https://doi.org/10.5281/zenodo.24887361)
[![Program](https://img.shields.io/badge/Program-Space%20Dealer%20Astronomy-0f4c81?style=flat-square)](https://slopdealer.com/research/programs/astronomy/)
[![License: MIT](https://img.shields.io/badge/License-MIT-16a34a?style=flat-square)](LICENSE)

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Paper ID:** `AS-002` | **Permanent Archive:** `10.5281/zenodo.24887362` | **Version:** `1.0.0` (2026-12-06)

---

## What We Found & Why It Matters

Immediately following the December 2026 ESA Gaia DR4 release, we calibrated Gaia DR4 double-lined spectroscopic binary (`SB2`) orbits combined with NASA TESS 2-minute eclipse photometry against the gold-standard Detached Eclipsing Binary Catalogue (`DEBCat`, Southworth 2015, `374` systems; `17` astrometrically verified precision controls).

- **AL Dor masses to `0.48%` precision, within `0.3%` of DEBCat:** Joint Gaia DR4 `SB2` + TESS eclipse modeling of **`AL Dor`** (`P = 14.905 d`, `e = 0.198`) recovers **`M1 = 1.0999 +/- 0.48% M_sun`** and **`M2 = 1.0992 +/- 0.48% M_sun`**, agreeing within **`-0.27%` and `-0.24%`** of `0.05%` `DEBCat` ground truth (`19x` tighter than Gaia DR4 isochrone masses) while validating cleanly on strictly withheld Sector `S6`. On the eccentric single-eclipse binary **`HD 38774`** (`P = 23.922 d`, `e = 0.6375`), joint modeling flags a `~20%` offset against Gaia DR4 isochrone masses (`1.18 / 1.16 M_sun` vs `1.46 / 1.43 M_sun`).
- **A possible short-period Gaia DR4 `SB2` mass bias (post-hoc bins; full-sample rank test `p = 0.35`):** Across `17` verified `DEBCat` benchmarks, **`5 of 6` (`83.3%`)** short-period binaries (`P <= 5.2 d`) exhibit unphysical implied inclinations **`sin^3 i > 1.02`** (peaking at **`sin^3 i = 1.1013` / `+10.13%`** on `EK Cep` and `q_err = -4.72%` on `ZZ UMa`), compared to **`0 of 5`** at `P >= 10 d` (Fisher exact **`p = 0.0152`**; Mann-Whitney `p = 0.0411`).
- **Practical calibration rule for the Gaia DR4 community:** Require **`P >= 10 d`** when deriving `< 1%` dynamical masses from Gaia DR4 `SB2` orbits, and apply a **`+2%` to `+10%` systematic line-blending warning flag** below `P = 6 d`.

![Gaia DR4 SB2 x TESS Dynamical Masses and Short-Period Line-Blending Bias](fig1_dr4_sb2_masses_and_bias.png)
*Figure 1: Joint Gaia DR4 `SB2` + TESS eclipse mass recovery on `AL Dor` (withheld Sector `S6`) and `HD 38774` (withheld Sector `S8`), alongside the empirical `sin^3 i` short-period line-blending bias across all 17 astrometrically verified `DEBCat` benchmarks.*

---

## Key Verified Results

| Period Regime | Sample (`n`) | Exceeding `sin^3 i > 1.02` | Extreme System / Error | Operational Guidance |
| --- | ---: | ---: | --- | --- |
| **Long-Period Calibrated (`P >= 10 d`)** | `5` | **`0 / 5` (`0.0%`)** | Max `sin^3 i = 1.0123` (`RW Lac`); `AL Dor` `q_err = -0.01%`, mass err `-0.27% / -0.24%` | **Gold regime** for `< 1%` dynamical masses |
| **Intermediate Transition (`5.2 < P < 10 d`)** | `6` | `2 / 6` (`33.3%`) | `TYC 5962-2159-1` (`1.0477`), `HS Aur` (`1.0456`) | Inspect RVS broadening / template mismatch |
| **Short-Period Bias Zone (`P <= 5.2 d`)** | `6` | **`5 / 6` (`83.3%`)** | **`EK Cep` (`1.1013`, `+10.13%`)**, `ZZ UMa` (`q_err = -4.72%`) | **Flag `+2%` to `+10%`** systematic inflation (`Fisher p = 0.0152` vs `P >= 10 d`) |

### Precision Benchmark Recovery (Strictly Withheld TESS Sectors)
- **`AL Dor` (`TIC 55497281`, `P = 14.905 d`, `e = 0.198`):** Train `S3, S4, S5` -> strictly withheld `S6` in-eclipse `chi2_red = 1.59`, `RMS = 341 ppm`; `M1 = 1.0999 +/- 0.48% M_sun`, `M2 = 1.0992 +/- 0.48% M_sun` (`-0.27% / -0.24%` vs `DEBCat` `1.1018 / 1.1028 M_sun`).
- **`HD 38774` (`TIC 350518984`, `P = 23.922 d`, `e = 0.6375`):** Train `S2, S5, S7` -> strictly withheld `S8` in-eclipse `chi2_red = 1.60`, `RMS = 643 ppm`; `M1 = 1.1767 +/- 5.35% M_sun`, `M2 = 1.1648 +/- 5.06% M_sun` (`i = 83.606 deg`), vs Gaia DR4 isochrones `1.461 / 1.429 M_sun` (`~20%` discrepancy).

---

## Archive Contents

Raw TESS FITS binaries are not mirrored here to keep this archive lightweight (`< 5 MB`); all 8 public MAST SPOC 2-minute FITS files and the `DEBCat` snapshot (`debs_20260520.dat`) are indexed by filename and SHA-256 hash in `tess_and_debcat_input_manifest.json`.

- `canonical_dr4_sb2_numbers.json`: Single source of truth for all reconciled benchmark masses, withheld-sector metrics, and all 17 `DEBCat` calibration binaries.
- `debcat_17_calibration_audit.csv` and `debcat_17_calibration_audit.json`: Complete 17-system astrometrically verified `DEBCat` x Gaia DR4 `SB2` calibration table.
- `al_dor_sb2_dossier_scrubbed.json` and `hd38774_sb2_dossier_scrubbed.json`: Path-scrubbed dynamical mass dossiers for `AL Dor` (`TIC 55497281`) and `HD 38774` (`TIC 350518984`).
- `tess_and_debcat_input_manifest.json`: Exact SHA-256 provenance manifest of the 8 TESS SPOC light curves and `DEBCat` catalog snapshot.
- `fig1_dr4_sb2_masses_and_bias.png` and `fig1_dr4_sb2_masses_and_bias.pdf`: 300-DPI white-background composite validation figure.
- `verify_dr4_sb2_bundle.py`: Zero-dependency Python 3 verification script reproducing regime counts, exact Fisher test (`p = 0.01515`), `AL Dor` accuracy (`-0.27% / -0.24%`), and bundle hygiene checks.
- `.zenodo.json`, `CITATION.cff`, `LICENSE`: Zenodo metadata, citation file, and MIT license.

---

## Quick Verification

Requires only standard-library Python 3.9+ (pure CPU, no external downloads):

```bash
python verify_dr4_sb2_bundle.py
```

Expected final line:

```text
OVERALL_PASS: True | Errors: 0
```

---

## Explicit Limits and Citation

1. Sample size is `n = 17` astrometrically verified `DEBCat` x Gaia DR4 precision `SB2` systems; larger ground-based SB2 compilations will sharpen the exact transition slope between `5.2 d` and `10 d`.
2. `HD 38774` (`e = 0.6375`) is a single-eclipse eccentric binary whose secondary eclipse misses at apastron, so its argument of periastron relies on the Gaia DR4 RV prior and its `5.1-5.4%` mass uncertainty is set by Gaia `K1, K2` precision.
3. Direct re-reduction of individual Gaia DR4 epoch RVS spectra remains an open follow-up test to separate rotational broadening from template mismatch.

If you use this archive or calibration rule, please cite `CITATION.cff` (Sean Russell, 2026, Space Dealer, Slop Dealer Research Institute, DOI `10.5281/zenodo.24887362`), alongside `DEBCat` (Southworth 2015), ESA Gaia DR4, and NASA TESS SPOC.

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the NASA TESS mission, with data from the Mikulski Archive for Space Telescopes (MAST). Earlier designations and papers for individual objects are credited in the tables and notes above.
