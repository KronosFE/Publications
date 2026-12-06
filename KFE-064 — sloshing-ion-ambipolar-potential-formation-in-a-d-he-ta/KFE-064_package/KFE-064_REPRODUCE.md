# Reproduce, KFE-064

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-064_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-064_make_figures.py
#    -> ../figures/KFE-064_fig1_potential.{png,svg}
#    -> ../figures/KFE-064_fig2_pareto.{png,svg}
#    -> ../figures/KFE-064_fig3_stabilizer.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-064_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-064_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the axial plug potential, a perpendicular load building a single non-confining midplane spike against a
  50-degree sloshing load building twin off-midplane peaks at z/L_m 0.24 with a confining ambipolar well of depth
  0.38 T_i between them.
- **Figure 2**: the density-ratio-potential Pareto, the plug potential saturating near 249 keV by the canonical ratio 16
  against the engineering gain Q_E rising on a log axis along a steep cliff (1.318 to 2.73 to 23.5 over R 16 to 20 to 24).
- **Figure 3**: the end-cell stabilization, the normalised growth rate gamma/omega_ci falling 0.037, 0.024, 0.011 with
  the stabilizer fraction and fully suppressed by 0.30 to 0.45.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The Boltzmann plug requirement fixes the normalised potential from the plug density ratio, and the Pastukhov confinement
rises exponentially in it, so the plug density ratio is the dominant lever:
```python
import math
R = 16                              # canonical plug density ratio n_plug / n_c
phi_hat = math.log(R)               # e phi_i / T_e = ln R  (Boltzmann requirement)
assert round(phi_hat, 3) == 2.773   # ln 16 = 2.773, the design target (anchor value e phi_i/T_i 2.76)
enhancement = math.exp(phi_hat)     # Pastukhov confinement enhancement ~ exp(ln R) = R
assert round(enhancement) == 16     # a factor of ~16 above the collisional floor at the canonical point
csc2_50 = 1.0 / math.sin(math.radians(50))**2
assert round(csc2_50, 2) == 1.70    # the 50-degree sloshing turning mirror ratio (off-midplane peaks)
```

## Data inputs
- `data/KFE-064_potential_profile.csv`, the axial potential profiles (perpendicular and 50-degree sloshing), drives
  Figure 1.
- `data/KFE-064_pareto.csv`, the density-ratio Pareto (phi_i and Q_E against R), drives Figure 2.
- `data/KFE-064_stabilizer.csv`, the end-cell stabilizer scan (growth rate and amplitude against f_s), drives Figure 3.
- `data/KFE-064_turning_point.csv`, the sloshing turning-point geometry (csc-squared and z_t/L_m against pitch angle).
- `data/KFE-064_tail.csv`, the non-Maxwellian tail (Maxwellian versus injection-shaped distribution).
- `data/KFE-064_gates.csv`/`.json`, the public plug anchor roster (verdict and domain per anchor).
- `data/KFE-064_canonical_anchors.csv`, `inputs/KFE-064_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-064_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-064_CHECKSUMS.sha256
```
