# Reproduce, KFE-020

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-020_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate all three figures from data/
python3 KFE-020_make_figures.py
#    -> ../figures/KFE-020_fig1_kink_ladder.{png,svg}
#    -> ../figures/KFE-020_fig2_bootstrap.{png,svg}
#    -> ../figures/KFE-020_fig3_error_field.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-020_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-020_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the operating normalized beta (standard 2.13, native-definition band to 2.44, 0-D anchor 1.53)
  against the no-wall external-kink limit (~2.8, binding, 1.15-1.31x) and the Troyon pressure limit (~3.5, 1.64x),
  with the resistive-wall-mode band shaded between the two limits.
- **Figure 2**: the first-principles drift-kinetic bootstrap current (NEO) below the Sauter analytic closure across
  r/a 0.5-0.7, with the NEO/Sauter ratio 0.811/0.843/0.873 in the banana regime (nu*_e ~ 0.012).
- **Figure 3**: the 2/1 locked-mode penetration threshold (b_th ~ 9.8e-4) against the intrinsic resonant field at
  0.5/1.0/2.0 mm coil assembly, with margins 4.7x/2.3x/1.2x and RMP-free operation feasible at <=1 mm.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-020_margins.csv`, drives Figure 1 (the ideal-MHD margins and the binding kink constraint).
- `data/KFE-020_bootstrap.csv`, the NEO versus Sauter bootstrap series, drives Figure 2.
- `data/KFE-020_error_field.csv`, the error-field tolerance stack, drives Figure 3.
- `data/KFE-020_vertical.csv`, the vertical-stability and closed-loop-arrest parameters.
- `data/KFE-020_gates.csv`/`.json`, the public gate roster (verdict and domain per gate).
- `data/KFE-020_canonical_anchors.csv`, `inputs/KFE-020_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-020_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-020_CHECKSUMS.sha256
```
