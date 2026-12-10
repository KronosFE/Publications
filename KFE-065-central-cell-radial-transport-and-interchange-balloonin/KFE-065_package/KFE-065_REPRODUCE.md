# Reproduce, KFE-065

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-065_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-065_make_figures.py
#    -> ../figures/KFE-065_fig1_mhd_beta.{png,svg}
#    -> ../figures/KFE-065_fig2_microstability.{png,svg}
#    -> ../figures/KFE-065_fig3_uq.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-065_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-065_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the MHD operating-pressure gate, a bar chart of the central-cell beta_c 0.55 a factor 1.82 below the
  hard beta = 1 ideal limit and next to the demonstrated gas-dynamic-trap value near 0.6.
- **Figure 2**: velocity-space microstability, two panels: the DCLC growth rate falling monotonically through zero near
  5.9 percent (operating fill 6.25 percent = 1/16), and the AIC branch flat at 0.037 plus or minus 0.003 across 0 to 10
  percent warm fill.
- **Figure 3**: global robustness, the 40,000-sample UQ of the engineering gain centred at 1.317 plus or minus 0.14,
  entirely above the net-gain threshold (P(Q_E > 1) = 1.000), dominant driver beta_c at rank correlation 0.93.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of three central relations
The loss-cone geometry, the Boltzmann plug potential and the MHD margin follow directly from the frozen scalars:
```python
import math
R_mc = 4.61                                           # mirror-cell ratio
theta_lc = math.degrees(math.asin(math.sqrt(1/R_mc))) # sin^2 theta_lc = 1 / R_mc
assert round(theta_lc, 1) == 27.8                     # loss-cone half-angle
assert round(math.log(16), 2) == 2.77                 # e phi_c / T_e = ln(16) at the design ratio
assert round(1/0.55, 2) == 1.82                       # MHD margin: beta_c = 0.55 is a factor 1.82 below beta = 1
```

## Data inputs
- `data/KFE-065_mhd_beta.csv`, the MHD operating-pressure gate (operating 0.55, demonstrated 0.6, hard limit 1.0),
  drives Figure 1.
- `data/KFE-065_dclc.csv`, the DCLC growth rate versus warm-fill fraction, and `data/KFE-065_aic.csv`, the AIC
  growth-rate map, drive Figure 2.
- `data/KFE-065_uq.csv`, the 40,000-sample global-UQ summary, drives Figure 3.
- `data/KFE-065_sideways.csv`, the Bohm and gyro-Bohm sideways-loss budget.
- `data/KFE-065_gates.csv`/`.json`, the public central-cell gate roster (verdict and domain per gate).
- `data/KFE-065_canonical_anchors.csv`, `inputs/KFE-065_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-065_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-065_CHECKSUMS.sha256
```
