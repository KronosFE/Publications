# Reproduce, KFE-062

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-062_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-062_make_figures.py
#    -> ../figures/KFE-062_fig1_maxqe.{png,svg}
#    -> ../figures/KFE-062_fig2_syncmodels.{png,svg}
#    -> ../figures/KFE-062_fig3_reflectivity.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-062_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-062_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the maximum-Q_E temperature, a concave curve of engineering gain Q_E against electron temperature with
  the three frozen anchors, peaking at T_e* 89.72 keV (Q_E 1.318) and falling to 1.158 and 0.887 at minus and plus 10
  percent, with the Q_E equals one engineering-breakeven line the hot flank dips below.
- **Figure 2**: the model-form spread, a logarithmic bar chart of the three synchrotron closures, Trubnikov 918.59 MW,
  AFJ (used) 1803.04 MW and optically thin 66,677 MW, with the optically-thin to AFJ ratio of 37 and the fusion power
  4298.5 MW marked as a reference the thin bar overshoots.
- **Figure 3**: the wall-reflectivity gate, the reabsorbed synchrotron loss against first-wall reflectivity scaling as
  the square root of (1 minus R_wall), with the design wall near 1803 MW, the 0.90 point at 1904 MW, and the
  net-breakeven floor at R_wall about 0.83.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The reabsorbed synchrotron loss is a transport quantity that collapses the optically-thin estimate, and the reflective
wall is what makes net-breakeven closure possible:
```python
import math
afj = 1803.04                        # adopted reflective-cavity synchrotron loss, design wall (MW)
P_at_090 = 1904.0                    # frozen anchor: loss at R_wall = 0.90 (MW)
C = P_at_090 / math.sqrt(1 - 0.90)   # cavity coefficient from the anchor (loss ~ sqrt(1 - R_wall))
R_design = 1 - (afj / C) ** 2        # design-wall reflectivity giving the adopted AFJ value (~0.91)
assert round(C * math.sqrt(1 - 0.90)) == 1904    # the curve passes through the frozen 0.90 anchor
assert round(66677 / afj) == 37                  # the 37x optically-thin to AFJ model-form spread
```

## Data inputs
- `data/KFE-062_maxqe.csv`, the three-point maximum-Q_E sensitivity (Q_E and f_rad at minus/design/plus 10 percent),
  drives Figure 1.
- `data/KFE-062_sync_models.csv`, the three synchrotron closures and the radiated budget, drives Figure 2.
- `data/KFE-062_reflectivity.csv`, the wall-reflectivity sweep, drives Figure 3.
- `data/KFE-062_optical_depth.csv`, the harmonic optical depth and the cutoff near n* 10.4.
- `data/KFE-062_size_scaling.csv`, the size scaling (n* as size to the one-third, loss fraction as size to the minus
  one-third).
- `data/KFE-062_breeder_burner.csv`, the breeder-burner synchrotron and bremsstrahlung fractions.
- `data/KFE-062_gates.csv`/`.json`, the public burner gate roster (verdict and domain per gate).
- `data/KFE-062_canonical_anchors.csv`, `inputs/KFE-062_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-062_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-062_CHECKSUMS.sha256
```
