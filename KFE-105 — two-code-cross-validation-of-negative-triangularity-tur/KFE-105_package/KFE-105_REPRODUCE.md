# Reproduce, KFE-105

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The record
reproduces its **figures**; the underlying gyrokinetic fluxes, linear spectrum, quasilinear flux-matched confinement and
robustness scans are re-run upstream with the named GACODE codes (see `KFE-105_PROVENANCE.md`) and frozen here as public-canon
anchors. The linear reference is byte-identical to the bundled benchmark reg01 (gamma = +0.3179 in a-units), so any reader with the
CGYRO/QLGYRO path can reproduce it to the last digit.

## Environment
- **OS:** any (macOS / Linux / Windows)
- **Python:** 3.9 or newer
- **Dependencies:** `matplotlib` (for the figures). The CSV/JSON data read with the standard library.
  Optional: `jupyter` to run the notebook.

```bash
python3 -m pip install matplotlib        # only dependency
```

## Steps
```bash
cd scripts

# 1) regenerate all four figures from data/
python3 KFE-105_make_figures.py
#    -> ../figures/KFE-105_fig1_flux.{png,svg}
#    -> ../figures/KFE-105_fig2_etg.{png,svg}
#    -> ../figures/KFE-105_fig3_dimits.{png,svg}
#    -> ../figures/KFE-105_fig4_summary.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-105_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-105_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the CGYRO nonlinear heat flux, negative versus positive triangularity, at ion scale (Q = 37.2 vs 64.2, real mass)
  and electron scale (Qe = 23.4 vs 110.7 at a/L_Te = 3.0); a 38 to 42 percent ion-scale and 79 to 80 percent electron-scale
  suppression.
- **Figure 2**: the electron-scale (ETG) ladder, Qe versus a/L_Te; negative triangularity is essentially quiet (Qe = 0.21) at
  a/L_Te = 2.0 and the fractional suppression is largest at that lowest drive.
- **Figure 3**: the transport-stiffness (Dimits) curve; the operating point at a/L_T = 1.30 sits deep in the sub-Dimits quiet basin
  while the flux rises about 430x above the knee at a/L_T = 2.0 to 2.3.
- **Figure 4**: the cross-validation summary; the ion-scale flux, the ETG flux, the linear spectrum, the collisionality scan and
  the quasilinear confinement all place the suppression well above zero.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-105_flux.csv`, the ion- and electron-scale saturated fluxes at negative and positive triangularity, drives Figure 1.
- `data/KFE-105_etg_ladder.csv`, the electron-scale ETG flux versus the electron temperature gradient, drives Figure 2.
- `data/KFE-105_dimits.csv`, the ion gyro-Bohm flux versus the ion temperature gradient (the transport-stiffness curve), drives
  Figure 3.
- `data/KFE-105_xval_summary.csv`, the suppression range for each independent measure, drives Figure 4.
- `data/KFE-105_spectrum.csv`, the linear growth-rate spectrum gamma(k_y) at negative and positive triangularity (reference data).
- `data/KFE-105_robustness.csv`, the collisionality scan and the finite-beta points (reference data).
- `data/KFE-105_gates.csv`/`.json`, the public cross-validation gate roster (verdict and domain per gate).
- `data/KFE-105_canonical_anchors.csv`, `inputs/KFE-105_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-105_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-105_CHECKSUMS.sha256
```
