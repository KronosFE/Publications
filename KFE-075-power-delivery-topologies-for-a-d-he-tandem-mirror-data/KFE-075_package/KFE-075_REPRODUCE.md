# Reproduce, KFE-075

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-075_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate all five figures from data/
python3 KFE-075_make_figures.py
#    -> ../figures/KFE-075_fig1_dab.{png,svg}
#    -> ../figures/KFE-075_fig2_cascade.{png,svg}
#    -> ../figures/KFE-075_fig3_swing.{png,svg}
#    -> ../figures/KFE-075_fig4_fault.{png,svg}
#    -> ../figures/KFE-075_fig5_battery.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-075_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-075_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the dual-active-bridge efficiency against switching frequency, a convex curve peaking at 98.85 percent at
  the 15.81 kHz arithmetic-geometric-mean optimum.
- **Figure 2**: the conversion cascade, cumulative source-to-chip efficiency reaching 88.39 percent in three stages for
  the DEC-direct path against 85.43 percent in four for the SST-fed path.
- **Figure 3**: the island frequency after a 6 percent generation loss, grid-following falling to 49.373 Hz below the
  49.5 Hz load-shed line and grid-forming holding 49.900 Hz above it.
- **Figure 4**: the undamped LC-discharge fault current rising toward a 316.2 kA peak at 248 microseconds, with the
  2 microsecond breaker clearing on the ramp at 4.0 kA.
- **Figure 5**: the ride-through battery mass, a 12.5 t full-IT bar (not carried) against the 2.5 t critical and 3.3 t
  black-start bars (carried).
- **Canon check**: passes; all required public values present.

## A one-line reproduction of three central claims
The SST is redundant, the fault is bounded on the ramp, and ride-through is a load-classification choice:
```python
import math
# (i) the dual-active-bridge arithmetic-geometric-mean optimum
kc, ksw, kmag = 4.5e-3, 2.2e-7, 55.0
fstar = math.sqrt(kmag/ksw)                 # Hz
eta = 1 - (kc + 2*math.sqrt(ksw*kmag))
assert round(fstar/1000, 2) == 15.81        # kHz
assert round(eta*100, 2) == 98.85           # percent

# the two source-to-chip cascades
eta_dec = 0.9885 * 0.988 * 0.905
eta_sst = 0.985 * 0.970 * 0.988 * 0.905
assert round(eta_dec*100, 2) == 88.39
assert round(eta_sst*100, 2) == 85.43       # DEC-direct wins by +2.96 points, one fewer stage

# (iii) the LC fault bound
V, C, L = 10e3, 5e-3, 5e-6
Zc = math.sqrt(L/C); Ipk = V/Zc
assert round(Ipk/1000, 1) == 316.2          # kA undamped resonant peak
assert round((V/L)*2e-6/1000, 1) == 4.0     # kA let-through at a 2 us clearing time

# (iv) ride-through mass at 200 Wh/kg
rhoE = 200*3600                              # J/kg
assert round(30e6*300/rhoE/1000, 1) == 12.5 # t full-IT (not carried)
assert round(6e6*300/rhoE/1000, 1) == 2.5   # t critical set (carried)
```

## Data inputs
- `data/KFE-075_dab.csv`, the dual-active-bridge efficiency against switching frequency, drives Figure 1.
- `data/KFE-075_cascade.csv`, the two source-to-chip conversion cascades (per-stage and cumulative), drives Figure 2.
- `data/KFE-075_swing.csv`, the island frequency against time for the grid-following and grid-forming cases, drives
  Figure 3.
- `data/KFE-075_convergence.csv`, the step-refinement of the grid-forming nadir.
- `data/KFE-075_fault.csv`, the undamped LC-discharge current against time, drives Figure 4.
- `data/KFE-075_i2t.csv`, the let-through current and action integral against clearing time.
- `data/KFE-075_sourcefault.csv`, the converter-versus-grid prospective fault comparison.
- `data/KFE-075_energy.csv`, the stored energy and battery mass for the three bridge cases, drives Figure 5.
- `data/KFE-075_gates.csv`/`.json`, the public power-delivery anchor roster (verdict and domain per anchor).
- `data/KFE-075_canonical_anchors.csv`, `inputs/KFE-075_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-075_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-075_CHECKSUMS.sha256
```
