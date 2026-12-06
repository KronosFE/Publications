# Reproduce, KFE-039

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-039_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-039_make_figures.py
#    -> ../figures/KFE-039_fig1_ladder.{png,svg}
#    -> ../figures/KFE-039_fig2_breeder_form.{png,svg}
#    -> ../figures/KFE-039_fig3_coverage.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-039_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-039_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the TBR ladder by concept: one-dimensional net TBR rising from a bare recipe (0.742, below the 1.05
  bar), through a beryllium-packed ceramic breeder (1.026 to 1.062) and a dedicated 5 cm solid-beryllium layer
  (1.18 to 1.20) to the outboard-thickness lever (1.2407 to 1.2545) and the advanced stack (1.419), with the
  resolved three-dimensional CAD points 1.12 (single null) and 1.07 (double null) marked as diamonds.
- **Figure 2**: the breeder-form down-select: peak structure temperature (self-cooled liquid lithium 516 degC
  against the as-configured helium-cooled ceramic bed 712 degC and the 550 degC RAFM limit) and the tritium-retention
  ladder relative to lithium (Pb-15.7Li at minus 4.6 orders, tin at minus 6.7 orders).
- **Figure 3**: the coverage discount: device-integrated net TBR versus coverage fraction for the three levers, with
  the net values at the nominal coverage 0.87 (0.924, 1.035, 1.235), the crossings of the 1.05 bar, and the shaded
  resolved three-dimensional band 1.07 to 1.12.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of the central claim
The reference net TBR is the additive inboard plus outboard ledger, and the surplus law is exact on the register
anchors at the frozen burn rate:
```python
assert round(0.2299 + 0.7960, 4) == 1.0259          # additive ledger -> reference net TBR 1.0258 (rounding)
N_BURN = 4.769  # kg-T per full-power year
assert round((1.34 - 1) * N_BURN, 4) == 1.6215       # register anchor
assert round((1.80 - 1) * N_BURN, 4) == 3.8152       # register anchor
```

## Data inputs
- `data/KFE-039_ladder.csv`, the one-dimensional TBR ladder by blanket and multiplier concept, drives Figure 1.
- `data/KFE-039_breeder_form.csv`, the breeder-form thermal and tritium-barrier data, drives Figure 2.
- `data/KFE-039_coverage.csv`, the coverage discount and the three-dimensional resolution, drives Figure 3.
- `data/KFE-039_gates.csv`/`.json`, the public blanket / fuel-cycle gate roster (verdict and domain per gate).
- `data/KFE-039_canonical_anchors.csv`, `inputs/KFE-039_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-039_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-039_CHECKSUMS.sha256
```
