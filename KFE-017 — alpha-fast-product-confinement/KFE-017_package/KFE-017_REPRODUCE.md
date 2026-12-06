# Reproduce, KFE-017

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-017_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-017_make_figures.py
#    -> ../figures/KFE-017_fig1_orbit_scales.{png,svg}
#    -> ../figures/KFE-017_fig2_confined_methods.{png,svg}
#    -> ../figures/KFE-017_fig3_loss_vs_ripple.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-017_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-017_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the fast-alpha orbit-width hierarchy, the Larmor radius (3.37 cm), banana width (16.0 cm, 0.33a)
  and potato width (23.1 cm, 0.48a) against the 48 cm minor radius.
- **Figure 2**: the alpha loss fraction across methods on a logarithmic axis, the refuted analytic shell estimate
  (4.5%) two orders of magnitude above the clustered full-orbit results (ASCOT5 prompt 0.023%, collisional 0.033%,
  GPU follower 0.013%), with the 1% calibration bound.
- **Figure 3**: the alpha loss fraction and peak first-wall load versus toroidal-field ripple amplitude, the loss
  staying sub-percent (0.023% axisymmetric, 0.019% at 1.0%, 0.031% at 1.5%) and the peak load of order 1 kW/m2.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-017_orbit_scales.csv`, the orbit-width hierarchy, drives Figure 1.
- `data/KFE-017_methods.csv`, the alpha loss fraction across methods, drives Figure 2.
- `data/KFE-017_ripple.csv`, the loss and peak wall load versus ripple amplitude, drives Figure 3.
- `data/KFE-017_gates.csv`/`.json`, the public confinement gate roster (verdict and domain per gate).
- `data/KFE-017_canonical_anchors.csv`, `inputs/KFE-017_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-017_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-017_CHECKSUMS.sha256
```
