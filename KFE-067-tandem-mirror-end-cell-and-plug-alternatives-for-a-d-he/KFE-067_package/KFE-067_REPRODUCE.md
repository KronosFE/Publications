# Reproduce, KFE-067

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-067_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-067_make_figures.py
#    -> ../figures/KFE-067_fig1_stabilizer.{png,svg}
#    -> ../figures/KFE-067_fig2_mirror.{png,svg}
#    -> ../figures/KFE-067_fig3_expander.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-067_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-067_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the kinetic-stabilizer suppression, two panels: the growth rate gamma/omega_ci falling with the
  energetic 90 keV stabilizer fraction from 0.0365 to suppressed (with the analytic threshold f_s^crit 0.31 and the
  inert cold 3 keV fill), and the saturated amplification falling 145x, 50x, 23x, 3x.
- **Figure 2**: the mirror-ratio optimum, engineering gain Q_E rising 1.150 to 1.555 over R_mc 2.98 to 7.07 with the
  design knee at R_mc 4.61 (17 T), Q_E 1.318.
- **Figure 3**: the expander flux-expansion floor, end-wall heat flux falling as the inverse law across Lambda 50 to
  2500, crossing the 2.5 MW/m2 limit at the design floor Lambda 1447x.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The analytic stabilizer threshold agrees with the kinetic onset, and the expander floor follows from flux conservation:
```python
# reduced marginal-stability threshold for the parallel anisotropy branch
A, beta_parallel = 2.0, 1.45
f_s_crit = (A - 1.0) - 1.0 / beta_parallel     # = 1 - 1/1.45
assert round(f_s_crit, 2) == 0.31               # agrees with the PIC onset near 0.30

# expander design floor from the inverse law q_end = (P_ax/A_thr)/Lambda
P_ax, A_thr, q_lim = 2.72e3, 0.752, 2.5          # MW, m2, MW/m2
Lambda_req = P_ax / (A_thr * q_lim)
assert round(Lambda_req) == 1447                 # the design floor, ~1447x
```

## Data inputs
- `data/KFE-067_stabilizer.csv`, the kinetic-stabilizer scan (growth rate and amplification by fraction, energetic and
  cold), drives Figure 1.
- `data/KFE-067_mirror_scan.csv`, the mirror-ratio scan (Q_E and expander-area penalty by R_mc), drives Figure 2.
- `data/KFE-067_expander.csv`, the expander flux-expansion floor (end-wall heat flux by Lambda), drives Figure 3.
- `data/KFE-067_magnets.csv`, the two-magnet comparison (plug coil, mirror field, breeder centrepost).
- `data/KFE-067_levers.csv`, the three end-cell levers with tested range and selected point.
- `data/KFE-067_gates.csv`/`.json`, the public end-cell gate roster (verdict and domain per gate).
- `data/KFE-067_canonical_anchors.csv`, `inputs/KFE-067_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-067_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-067_CHECKSUMS.sha256
```
