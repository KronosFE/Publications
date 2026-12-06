# Reproduce, KFE-038

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-038_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-038_make_figures.py
#    -> ../figures/KFE-038_fig1_ranking.{png,svg}
#    -> ../figures/KFE-038_fig2_ladder.{png,svg}
#    -> ../figures/KFE-038_fig3_activation.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-038_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-038_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the multiplier ranking: net TBR by breeder-zone material, beryllium closing with the widest margin
  (1.054) and Be12Ti razor-thin (1.002) above the break-even and 1.05 self-sufficiency lines, with FLiBe (0.908),
  PbLi (0.828) and lead (0.806) below.
- **Figure 2**: the breeding ladder: net TBR rising from an as-drawn 0.742 deficit through the literal recipe (1.062)
  and the 5 cm solid-beryllium layer (1.18 to 1.20) to the canonical 1.189, above the 1.05 gate and below the 1.42
  ceiling.
- **Figure 3**: breeder-zone activation: specific activity collapsing 39 percent in the first second (1.83e14 to
  1.12e14 Bq/kg) and decaying three orders of magnitude to 2.76e11 Bq/kg at 100 years, with decay heat on the second
  axis.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of the central claim
The ranking is decided by the (n,2n) threshold, not the bulk density; the beryllium-to-lead closure gap is far larger
than the Monte-Carlo error that resolves it:
```python
be, lead = 1.054, 0.806          # net TBR, closing configuration (FENDL-3.2)
assert be >= 1.05 and lead < 1.0            # beryllium self-sufficient, lead a consumer
assert round(be - lead, 3) == 0.248         # the closure gap, ~0.25 wide
mc_sigma = 5e-4                              # Monte-Carlo standard deviation on net TBR
assert (be - lead) > 400 * mc_sigma         # the gap dwarfs the statistical error
```

## Data inputs
- `data/KFE-038_ranking.csv`, the net TBR by multiplier material, drives Figure 1.
- `data/KFE-038_ladder.csv`, the breeding ladder from deficit to the canonical anchor, drives Figure 2.
- `data/KFE-038_activation.csv`, the breeder-zone activation and decay-heat history, drives Figure 3.
- `data/KFE-038_gates.csv`/`.json`, the public multiplier / activation gate roster (verdict and domain per gate).
- `data/KFE-038_canonical_anchors.csv`, `inputs/KFE-038_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-038_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-038_CHECKSUMS.sha256
```
