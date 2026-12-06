# Reproduce, KFE-031

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-031_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-031_make_figures.py
#    -> ../figures/KFE-031_fig1_lever.{png,svg}
#    -> ../figures/KFE-031_fig2_coverage.{png,svg}
#    -> ../figures/KFE-031_fig3_surplus.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-031_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-031_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the blanket breeding lever: one-dimensional net TBR rising from a below-unity bare-lithium blanket
  (0.86), through the literal beryllium-multiplied band (1.026 to 1.062) and the 5 cm solid-beryllium layer (1.158),
  to the advanced-blanket ceiling 1.420, with the 1.05 to 1.10 self-sufficiency window shaded.
- **Figure 2**: coverage scaling: device-integrated net TBR versus coverage fraction for the three recipes, with
  the net values at the nominal coverage 0.87 (0.924, 1.007, 1.235) and the coverage each recipe needs to cross
  1.05 (0.99, 0.91, 0.74).
- **Figure 3**: the surplus law S = (TBR - 1) times the burn rate 4.769 kg-T/fpy, with the register anchors on the
  line (1.6215 at TBR 1.34; 3.8152 at TBR 1.80), the advanced ceiling at about 2.0 kg-T/fpy per unit, and the
  four-unit fleet export band 3.6 to 4.5 kg-T/fpy.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of the central claim
The per-unit surplus law is exact on the register scenario anchors at the frozen burn rate:
```python
N_BURN = 4.769  # kg-T per full-power year
assert round((1.34 - 1) * N_BURN, 4) == 1.6215     # register anchor
assert round((1.80 - 1) * N_BURN, 4) == 3.8152     # register anchor
```

## Data inputs
- `data/KFE-031_lever.csv`, the one-dimensional breeding lever by blanket recipe, drives Figure 1.
- `data/KFE-031_coverage.csv`, the coverage-scaled net TBR and self-sufficiency crossing, drives Figure 2.
- `data/KFE-031_surplus.csv`, the per-unit surplus and fuel-cycle regimes, drives Figure 3.
- `data/KFE-031_gates.csv`/`.json`, the public breeding / fuel-cycle gate roster (verdict and domain per gate).
- `data/KFE-031_canonical_anchors.csv`, `inputs/KFE-031_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-031_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-031_CHECKSUMS.sha256
```
