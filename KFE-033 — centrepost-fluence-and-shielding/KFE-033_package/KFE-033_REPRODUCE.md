# Reproduce, KFE-033

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-033_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-033_make_figures.py
#    -> ../figures/KFE-033_fig1_fluence.{png,svg}
#    -> ../figures/KFE-033_fig2_life.{png,svg}
#    -> ../figures/KFE-033_fig3_cadence.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-033_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-033_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: fast-fluence attenuation. The centrepost fast fluence falls from 2.928e25 (bare) to 1.729e23 n/m2/fpy
  (full WC) on a logarithmic axis, a factor of 169 over the 45 cm standoff, with the effective removal coefficient
  hardening from 0.070 to 0.141 per cm with depth.
- **Figure 2**: cartridge life at three ceilings. Life versus shield thickness at the conservative (1e22), REBCO
  (3.9e22), and optimistic (1e23 n/m2) ceilings; the design point is the full 45 cm WC standoff at the REBCO ceiling,
  0.226 fpy, with every candidate below the 0.13 fpy admissibility floor.
- **Figure 3**: replacement cadence and swap-limited fleet availability. ~4.5 swaps/fpy (design) and ~2.0 (mid-current),
  availability 0.590 (design) and 0.648 (mid-current), both below the 0.69 capacity-factor target.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-033_trade.csv`, the shield trade (fast fluence, net TBR, life at three ceilings per split), drives
  Figures 1 and 2.
- `data/KFE-033_removal.csv`, the per-interval effective removal coefficient and e-folding length, annotates Figure 1.
- `data/KFE-033_cadence.csv`, the replacement cadence and swap-limited availability at the two operating points,
  drives Figure 3.
- `data/KFE-033_gates.csv`/`.json`, the public life-limiter gate roster (verdict and domain per gate).
- `data/KFE-033_canonical_anchors.csv`, `inputs/KFE-033_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-033_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-033_CHECKSUMS.sha256
```
