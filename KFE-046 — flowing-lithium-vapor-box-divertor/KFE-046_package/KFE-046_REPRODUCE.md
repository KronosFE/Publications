# Reproduce, KFE-046

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-046_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-046_make_figures.py
#    -> ../figures/KFE-046_fig1_retention.{png,svg}
#    -> ../figures/KFE-046_fig2_ladder.{png,svg}
#    -> ../figures/KFE-046_fig3_inventory.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-046_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-046_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the retention ranking, a horizontal log bar chart of relative steady tritium loss (pure Li = 1):
  Li 1x, Li62Sn38 6,812x, PbLi 41,889x, Sn 4,760,504x, three to six orders of magnitude.
- **Figure 2**: the exhaust ladder, a descending log bar chart of peak target heat flux from a conventional attached
  target (~1370 MW/m2) through Super-X (~171) and detachment (below the ~10 MW/m2 PFC limit) to the flowing-lithium
  vapor box (~0.16), with the film handled flux band 2.8 to 6.7 MW/m2 marked.
- **Figure 3**: the tritium inventory decision, a log bar chart in grams of the static lithium trap (~1.3 kg) reduced
  in loop to a milligram-scale inventory, against the tin surface hold-up (~0.01 g) that permeates.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The retention ranking spans three to six orders of magnitude, and the thermal constraint is not binding, so the
tritium-loss objective selects lithium:
```python
loss = {"Li": 1, "Li62Sn38": 6812, "PbLi": 41889, "Sn": 4760504}
best = min(loss, key=loss.get)
assert best == "Li"
import math
assert 3 <= math.log10(max(loss.values())) <= 7   # three to six orders of magnitude
```

## Data inputs
- `data/KFE-046_retention.csv`, the relative tritium loss by candidate, drives Figure 1.
- `data/KFE-046_ladder.csv`, the peak heat flux by mitigation stage, drives Figure 2.
- `data/KFE-046_inventory.csv`, the in-vessel tritium inventory terms, drives Figure 3.
- `data/KFE-046_gates.csv`/`.json`, the public divertor gate roster (verdict and domain per gate).
- `data/KFE-046_canonical_anchors.csv`, `inputs/KFE-046_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-046_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-046_CHECKSUMS.sha256
```
