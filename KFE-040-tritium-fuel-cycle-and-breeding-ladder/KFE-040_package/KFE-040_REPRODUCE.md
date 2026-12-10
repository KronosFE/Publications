# Reproduce, KFE-040

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-040_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-040_make_figures.py
#    -> ../figures/KFE-040_fig1_ladder.{png,svg}
#    -> ../figures/KFE-040_fig2_doubling.{png,svg}
#    -> ../figures/KFE-040_fig3_fleet.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-040_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-040_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the confirmed breeding ladder: per-unit surplus S = (TBR - 1) times the burn rate 4.769 kg-T/fpy at
  the three rungs, net TBR 1.062 (surplus 0.30), 1.190 (0.91) and 1.419 (about 2.0), with the 1 and 2 kg-T/yr surplus
  bars and the required TBR 1.28 / 1.08.
- **Figure 2**: start-up inventory and doubling time: the fleet doubling time T2 = I_0 ln2 / S at I_0 = 4.77 kg-T
  (11.2, 3.6, 1.7 yr across the ladder), and the start-up charge I_start = Lambda_T tau_eff (2.38, 4.77, 9.54 kg-T at
  tau_eff 0.5 / 1 / 2 yr).
- **Figure 3**: per unit versus fleet: the 4 kg-T/yr national-scale target reached by two advanced units (4.0) or four
  to five solid-beryllium units (3.64 to 4.55), never a single unit.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of the central claim
The per-unit surplus law is exact on the register scenario anchors at the frozen burn rate:
```python
LAMBDA = 4.769  # kg-T per full-power year
assert round((1.34 - 1) * LAMBDA, 4) == 1.6215     # register anchor
assert round((1.80 - 1) * LAMBDA, 4) == 3.8152     # register anchor
# and the tritium-limited fleet doubling time at the advanced rung
import math
assert round(4.77 * math.log(2) / 2.0, 1) == 1.7   # T2 = I_0 ln2 / S
```

## Data inputs
- `data/KFE-040_ladder.csv`, the three-rung breeding ladder (net TBR, surplus, doubling time), drives Figure 1.
- `data/KFE-040_doubling.csv`, the doubling-time curve and the start-up charge, drives Figure 2.
- `data/KFE-040_fleet.csv`, the fleet-aggregation scenarios against the 4 kg-T/yr target, drives Figure 3.
- `data/KFE-040_gates.csv`/`.json`, the public breeding / fuel-cycle gate roster (verdict and domain per gate).
- `data/KFE-040_canonical_anchors.csv`, `inputs/KFE-040_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-040_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-040_CHECKSUMS.sha256
```
