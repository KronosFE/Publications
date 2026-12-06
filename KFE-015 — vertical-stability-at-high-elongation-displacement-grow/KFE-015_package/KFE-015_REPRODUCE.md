# Reproduce, KFE-015

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-015_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-015_make_figures.py
#    -> ../figures/KFE-015_fig1_response.{png,svg}
#    -> ../figures/KFE-015_fig2_elongation.{png,svg}
#    -> ../figures/KFE-015_fig3_vde_loads.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-015_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-015_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the closed-loop vertical response to a 5 mm disturbance, peaking at 8.1 mm at about 3.54 ms as the
  fast pole (-964 /s) arrests the growth, then reversing and decaying on the slow resistive-relaxation timescale,
  against the open-loop runaway.
- **Figure 2**: the normalized vertical growth gamma_tau_w and the PF-converter rating versus elongation, both
  scaling as 1/(kappa_c - kappa): 8.05 and 49 MVA at the operating kappa 2.0, crossing the feedback ceiling
  (gamma_tau_w 15) at kappa_max ~ 2.37 (19% headroom, ~91 MVA), diverging at the critical elongation ~2.8.
- **Figure 3**: the VDE-endpoint loads versus current-quench time over the L/R band 7-19 ms at halo current
  ~2.9 MA: the halo-driven vertical (~23 MN) and sideways (~19 MN) loads are quench-time-insensitive while the
  eddy-current load rises at fast quench.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-015_response.csv`, the closed-loop and open-loop vertical excursion (closed loop evaluated from the stated
  modal solution), drives Figure 1.
- `data/KFE-015_elongation.csv`, the normalized growth and converter rating versus elongation, drives Figure 2.
- `data/KFE-015_vde_loads.csv`, the VDE-endpoint loads versus current-quench time, drives Figure 3.
- `data/KFE-015_gates.csv`/`.json`, the public gate roster (verdict and domain per gate).
- `data/KFE-015_canonical_anchors.csv`, `inputs/KFE-015_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-015_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-015_CHECKSUMS.sha256
```
