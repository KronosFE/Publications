# Reproduce, KFE-029

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying structural gates are re-run upstream with the named codes (see
`KFE-029_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-029_make_figures.py
#    -> ../figures/KFE-029_fig1_loadladder.{png,svg}
#    -> ../figures/KFE-029_fig2_hierarchy.{png,svg}
#    -> ../figures/KFE-029_fig3_fracture.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-029_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-029_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the centrepost structural load-case ladder against the 800 MPa allowable; the electromagnetic
  self-field (84 MPa, 9.5x), the fast-detected quench (245 MPa, 3.3x), the unmitigated quench (476 MPa, 1.7x) and the
  real-CAD structural jacket (579 MPa, 1.38x), all below the allowable.
- **Figure 2**: the governing-load hierarchy on a log axis; the design-basis seismic base shear (~0.2 MN) about 115x
  below the disruption halo envelope (23 MN), with the full vessel-and-support VDE/halo load at 40.5 MN.
- **Figure 3**: the leak-before-break of the 316LN jacket at 4 K; the critical flaw scaling as stress^-2, 333 mm at
  the 151 MPa operating stress and 12 mm at the 800 MPa allowable, both far above the 2 mm inspection threshold.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-029_loadcases.csv`, the structural load cases and their safety factors, drives Figure 1.
- `data/KFE-029_hierarchy.csv`, the faulted mechanical loads on the support, drives Figure 2.
- `data/KFE-029_fracture.csv`, the critical-flaw curve and the inspection threshold, drives Figure 3.
- `data/KFE-029_gates.csv`/`.json`, the public structural gate roster (verdict and domain per gate).
- `data/KFE-029_canonical_anchors.csv`, `inputs/KFE-029_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-029_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-029_CHECKSUMS.sha256
```
