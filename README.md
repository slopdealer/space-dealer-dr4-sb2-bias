# Gaia DR4 SB2 x TESS Dynamical Stellar Masses & the Short-Period (P <= 5.2 d) RVS Line-Blending Bias

**Brand:** Space Dealer · Slop Dealer Research Institute  
**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Paper ID:** `AS-002` (`https://slopdealer.com/research/papers/as-002/`)  
**Programme Hub:** `https://slopdealer.com/research/programs/astronomy/`  
**Version:** `1.0.0` (2026-12-06)

---

## Overview

This lightweight reproducibility archive accompanies our empirical calibration of ESA Gaia DR4 double-lined spectroscopic binary (`SB2`) orbits combined with NASA TESS 2-minute eclipse photometry against the Detached Eclipsing Binary Catalogue (`DEBCat`, Southworth 2015, snapshot `2026-05-20`, `374` systems).

### Key Verified Results

1. **Sub-0.5% Model-Independent Dynamical Masses at Long Periods (`P >= 10 d`):**
   - **`AL Dor` (`TIC 55497281`, `P = 14.905 d`, `e = 0.198`):** Joint Gaia DR4 + TESS eclipse modeling (`S3, S4, S5` train; strictly withheld `S6` in-eclipse `chi2_red = 1.59`, `RMS = 341 ppm`) recovers **`M1 = 1.0999 +/- 0.48% M_sun`** and **`M2 = 1.0992 +/- 0.48% M_sun`**, agreeing within **`-0.27%` and `-0.24%`** of `0.05%` `DEBCat` ground truth (`1.1018 / 1.1028 M_sun`) and delivering `19x` tighter precision than Gaia DR4 isochrone estimates (`~9.2%`).
   - **`HD 38774` (`TIC 350518984`, `P = 23.922 d`, `e = 0.6375`):** Joint modeling of this highly eccentric single-eclipse binary (`S2, S5, S7` train; strictly withheld `S8` in-eclipse `chi2_red = 1.60`, `RMS = 643 ppm`) yields `M1 = 1.1767 +/- 5.35% M_sun` and `M2 = 1.1648 +/- 5.06% M_sun` (`i = 83.606 deg`), flagging a `~20%` discrepancy against Gaia DR4 isochrone masses (`1.461 / 1.429 M_sun`).
2. **Short-Period (`P <= 5.2 d`) Gaia DR4 `SB2` `sin^3 i > 1.02` Line-Blending Bias (`17` Verified `DEBCat` Controls):**
   - **Long-period calibrated window (`P >= 10 d`, `n = 5`):** `0/5` exceed `sin^3 i = 1.02`; max implied `sin^3 i = 1.0123` (`<= +1.23%` on `RW Lac`), mass-ratio error `|q_err| <= 1.03%` (`AL Dor = -0.01%`).
   - **Intermediate transition (`5.2 < P < 10 d`, `n = 6`):** `2/6` exceed `1.02` (`TYC 5962-2159-1` at `1.0477`, `HS Aur` at `1.0456`).
   - **Short-period bias zone (`P <= 5.2 d`, `n = 6`):** **`5/6` (`83.3%`)** exceed unphysical `sin^3 i > 1.02`, rising to **`sin^3 i = 1.1013` (`+10.13%`) on `EK Cep`** and `q_err = -4.72%` on `ZZ UMa` (Fisher exact `p = 0.0152` vs `P >= 10 d`; `p = 0.0175` vs all `P > 5.2 d`; Mann-Whitney `p = 0.0411`).
   - **Operational rule:** Require `P >= 10 d` for `< 1%` Gaia DR4 `SB2` dynamical masses and apply a `+2%` to `+10%` systematic-bias warning flag for `P < 6 d` binaries.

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

If you use this archive or calibration rule, please cite `CITATION.cff` (Sean Russell, 2026, Space Dealer, Slop Dealer Research Institute), alongside `DEBCat` (Southworth 2015), ESA Gaia DR4, and NASA TESS SPOC.
