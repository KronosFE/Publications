# Reproduce, KFE-014

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-014_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-014_make_figures.py
#    -> ../figures/KFE-014_fig1_margins.{png,svg}
#    -> ../figures/KFE-014_fig2_vertical.{png,svg}
#    -> ../figures/KFE-014_fig3_grid_convergence.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-014_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-014_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the operating normalized beta (2.13) against the ideal no-wall limits, a factor 1.64 below the
  Troyon pressure limit (~3.5) and 1.15-1.31x below the binding external-kink limit (~2.8), with the Monte-Carlo
  mean (1.53) below the nominal point.
- **Figure 2**: open-loop vertical growth gamma_tau_w versus elongation kappa, finite (8.05) at the nominal 2.0,
  diverging only at the critical elongation ~2.8, and crossing the feedback ceiling (gamma_tau_w 15) at
  kappa_max ~ 2.37.
- **Figure 3**: the Richardson grid-convergence audit, the equilibrium metric across 129/257/513 meshes
  converging to the extrapolated continuum value at observed order p=0.89, with the fine-grid convergence index
  0.10%.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-014_margins.csv`, drives Figure 1 (the ideal-MHD margins).
- `data/KFE-014_vertical.csv`, the open-loop vertical growth versus elongation, drives Figure 2.
- `data/KFE-014_grid_convergence.csv`, the mesh sequence and extrapolated value, drives Figure 3.
- `data/KFE-014_gates.csv`/`.json`, the public stability gate roster (verdict and domain per gate).
- `data/KFE-014_canonical_anchors.csv`, `inputs/KFE-014_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-014_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-014_CHECKSUMS.sha256
```
