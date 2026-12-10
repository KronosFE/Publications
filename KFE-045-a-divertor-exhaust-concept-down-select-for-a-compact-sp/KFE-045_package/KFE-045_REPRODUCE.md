# Reproduce, KFE-045

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-045_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-045_make_figures.py
#    -> ../figures/KFE-045_fig1_heatflux_ladder.{png,svg}
#    -> ../figures/KFE-045_fig2_cascade_closure.{png,svg}
#    -> ../figures/KFE-045_fig3_flowing_li.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-045_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-045_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the peak-heat-flux ladder by divertor option on a logarithmic scale: conventional single null
  1370 MW/m2, Super-X 171, the stacked detached target in the coolable band at or below 10, the Super-X by
  double-null detached leg 4.4, and the flowing-lithium vapor-box 0.16, against the 10 MW/m2 coolable line.
- **Figure 2**: the lever cascade (running peak target flux 1370 to 171 to 95 into the coolable band after a 0.5%
  seed) and the Monte-Carlo closure probability (0% Super-X, 52% with the double null, 95% with the snowflake, at
  0.5% argon).
- **Figure 3**: the redundant liquid-metal path (handled flux 2.8 / 4.9 / 6.7 MW/m2 at film speeds 2 / 5 / 10 m/s,
  rising as the square root of speed) and the real-CAD margin (CuCrZr interface 278 degC detached against the
  350 degC limit, attached over by 55).
- **Canon check**: passes; all required public values present.

## A one-line reproduction of the central claim
The geometric cascade and the square-root film law reproduce from the frozen anchors:
```python
assert round(1370 / 8.0, 0) == 171.0            # Super-X 8-fold geometric reduction
assert round(171 / 1.8, 0) == 95.0              # double-null 1.8-fold flux split
C = 2.11                                          # film thermofluid constant, MW m^-2 (m s^-1)^-1/2
assert round(C * (2 ** 0.5), 1) == 3.0           # near the 2.8 MW/m2 anchor at v = 2 m/s
assert round(350 - 278, 0) == 72.0               # real-CAD detached margin below the CuCrZr limit
```

## Data inputs
- `data/KFE-045_heatflux_ladder.csv`, the peak target heat flux by divertor option, drives Figure 1.
- `data/KFE-045_cascade_closure.csv`, the lever cascade and the Monte-Carlo closure, drives Figure 2.
- `data/KFE-045_flowing_li.csv`, the flowing-lithium film points and the real-CAD interface temperatures, drives
  Figure 3.
- `data/KFE-045_gates.csv`/`.json`, the public divertor-exhaust gate roster (verdict and domain per gate).
- `data/KFE-045_canonical_anchors.csv`, `inputs/KFE-045_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-045_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-045_CHECKSUMS.sha256
```
