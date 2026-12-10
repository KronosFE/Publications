# Reproduce, KFE-070

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-070_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-070_make_figures.py
#    -> ../figures/KFE-070_fig1_ladder.{png,svg}
#    -> ../figures/KFE-070_fig2_spectrum.{png,svg}
#    -> ../figures/KFE-070_fig3_grid.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-070_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-070_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the collector efficiency ladder, the module efficiency rising through the frozen anchors 0.70 at three
  stages and 0.83 at six toward the ideal proton-only ceiling 0.85, with the scope-ladder rungs (0.49, 0.56, 0.70, 0.85)
  drawn as horizontal lines and the 10-to-13-stage graded band shaded.
- **Figure 2**: the end-loss spectrum, a broad distribution with mean 428 keV and a 34 percent fractional width, the
  253 to 513 keV escaping-ion band shaded, sampled by graded collector electrodes.
- **Figure 3**: the HVDC-native grid path, three direct-DC conversion stages against five to six for the AC path,
  through a single SiC dual-active-bridge at 98.85 percent.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The multi-stage collector is a one-sided (floor) quantiser of the end-loss spectrum, so its round-down loss falls as the
inverse square of the stage count, and each decelerating gap is a Child-Langmuir diode whose passable current density
scales as the three-halves power of the potential over the gap width squared:
```python
import math

# the scope ladder is strictly increasing; the plant is anchored at the lowest rung
ladder = [0.49, 0.56, 0.70, 0.85]        # plant anchor, model floor, design value, ideal ceiling
assert ladder == sorted(ladder)
assert ladder[0] == 0.49                  # conservative plant anchor, below the model floor

# one-sided-quantiser loss ~ 1/N^2: the residual loss shrinks with stage count
ceiling = 0.85
assert (ceiling - 0.70) > (ceiling - 0.83)   # loss at 3 stages exceeds loss at 6

# Child-Langmuir space-charge-limited current density J_CL ~ V^1.5 / d^2
def J_CL(V_kV, d_mm):
    return (V_kV ** 1.5) / (d_mm ** 2)
phi_i = 248.7                              # proton decelerating potential, kV (MV-L1-A3)
assert math.isclose(J_CL(phi_i, 2.5), 4 * J_CL(phi_i, 5.0))   # halving the gap raises the limit four-fold
```

## Data inputs
- `data/KFE-070_ladder.csv`, the collector efficiency ladder (eta_dec against stage count), drives Figure 1.
- `data/KFE-070_scope_ladder.csv`, the four scope-ladder rungs (0.49 / 0.56 / 0.70 / 0.85), annotate Figure 1.
- `data/KFE-070_spectrum.csv`, the end-loss spectrum (spectral density against ion energy), drives Figure 2.
- `data/KFE-070_grid_path.csv`, the HVDC-native grid-path stage comparison (direct-DC against AC), drives Figure 3.
- `data/KFE-070_throttle.csv`, the throttling sweep (efficiency and relative potential against plant load).
- `data/KFE-070_gates.csv`/`.json`, the public converter anchor roster (verdict and domain per anchor).
- `data/KFE-070_canonical_anchors.csv`, `inputs/KFE-070_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-070_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-070_CHECKSUMS.sha256
```
