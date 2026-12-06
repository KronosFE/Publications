# Reproduce, KFE-019

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-019_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-019_make_figures.py
#    -> ../figures/KFE-019_fig1_flux_budget.{png,svg}
#    -> ../figures/KFE-019_fig2_current_build.{png,svg}
#    -> ../figures/KFE-019_fig3_runaway_precursor.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-019_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-019_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the solenoid-free volt-second budget, the inductive partition (external 14.5 Wb + internal
  5.8 Wb = 20.3 Wb) against the register anchor (~20 Wb) and the empirical Ejima rule (19.3 Wb), with the
  resistive 5.8 Wb carried by the beams.
- **Figure 2**: the non-inductive current build to the 9.66 MA flat-top, reaching 95% in 42 s at 0.22 MA/s with
  the loop voltage below 1.4 V, and the driven (8.16 MA) plus bootstrap (1.50 MA) components.
- **Figure 3**: the runaway precursor lead times against the 30 ms always-armed SPI requirement, the
  physics-informed (31 ms) and fused-magnet (47.2 ms) channels clearing it and the 8.5 ms GNN warning below it.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-019_flux_budget.csv`, drives Figure 1 (the volt-second partition and the two cross-check anchors).
- `data/KFE-019_ramp_trajectory.csv`, the current build versus time, drives Figure 2.
- `data/KFE-019_runaway_precursor.csv`, the precursor lead times, drives Figure 3.
- `data/KFE-019_current_balance.csv`, the non-inductive current closure (8.16 + 1.50 = 9.66 MA).
- `data/KFE-019_qprofile.csv`, the safety-factor evolution along the ramp.
- `data/KFE-019_convergence.csv`, the temporal-convergence check of the current-build integrator.
- `data/KFE-019_gates.csv`/`.json`, the public startup/ramp gate roster (verdict and domain per gate).
- `data/KFE-019_canonical_anchors.csv`, `inputs/KFE-019_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-019_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-019_CHECKSUMS.sha256
```
