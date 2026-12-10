# Reproduce, KFE-059

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-059_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-059_make_figures.py
#    -> ../figures/KFE-059_fig1_netgain.{png,svg}
#    -> ../figures/KFE-059_fig2_sobol.{png,svg}
#    -> ../figures/KFE-059_fig3_dec.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-059_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-059_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the net-gain database, a five by five heat grid of engineering gain Q_E over central-cell density and
  ion temperature; every one of the 25 nodes exceeds unity, from 1.107 to 1.414, with the design point (2.6, 90 keV)
  at Q_E 1.318 and the gain ridge near 85 keV.
- **Figure 2**: the global sensitivity, a bar chart of the Saltelli-Sobol indices, plug density ratio first-order 0.41
  and central-cell beta total-order 0.87.
- **Figure 3**: the direct-conversion efficiency ladder, 0.49 anchor, 0.56 floor, 0.70 design (adopted), 0.85 ceiling,
  with the 0.52 net-gain break-even marked.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The Pastukhov confinement rises exponentially in the normalised plug potential, so the plug density ratio is the
dominant lever:
```python
import math
phi_hat = 2.764                 # e phi_i / T_i at the reference point (= ln(16) to 3 figures)
R_m = 4.61                      # effective mirror ratio
g = (2*R_m + 1)/(2*R_m) * math.log(4*R_m + 2)   # Pastukhov geometric factor
enhancement = phi_hat * math.exp(phi_hat)        # the phi_hat * e^phi_hat factor
assert round(enhancement, 1) == 43.8             # ~43.8: two orders above the unplugged time
assert round(g, 2) == 3.34                        # g(R_m) ~ 3.34
# a fractional change in the density ratio moves confinement by ~(1 + phi_hat) x the exponential:
assert round(1 + phi_hat, 1) == 3.8
```

## Data inputs
- `data/KFE-059_database.csv`, the 25-point net-gain grid (Q_E by density and temperature), drives Figure 1.
- `data/KFE-059_sensitivity.csv`, the Saltelli-Sobol indices, drives Figure 2.
- `data/KFE-059_dec_ladder.csv`, the direct-conversion efficiency ladder, drives Figure 3.
- `data/KFE-059_scaling.csv`, the two-housing power-class scaling (Aegis 55 m and the 440 m reference).
- `data/KFE-059_wham.csv`, the WHAM benchmark (measured versus modelled).
- `data/KFE-059_gates.csv`/`.json`, the public burner gate roster (verdict and domain per gate).
- `data/KFE-059_canonical_anchors.csv`, `inputs/KFE-059_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-059_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-059_CHECKSUMS.sha256
```
