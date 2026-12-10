# Reproduce, KFE-044

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named
codes (see `KFE-044_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate the three figures from data/
python3 KFE-044_make_figures.py
#    -> ../figures/KFE-044_fig1_seed_ladder.{png,svg}
#    -> ../figures/KFE-044_fig2_target_flux.{png,svg}
#    -> ../figures/KFE-044_fig3_montecarlo.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-044_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-044_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the argon-seed ladder, required seed falling from 6.4% (single null) through 2 to 3% (Super-X)
  and about 1% (plus double null) to about 0.5% (plus snowflake), with the composed flux spreading annotated.
- **Figure 2**: the target-flux cascade, parallel flux 27.4 GW/m2 and attached target 1370 / 171 MW/m2 against
  the 10 MW/m2 engineering limit on a log axis.
- **Figure 3**: the Monte-Carlo closure probability (N = 4000), 0% (Super-X alone), 52% (Super-X x double null),
  95% (full stack) at the 0.5% argon line.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-044_seed_ladder.csv`, drives Figure 1 (the argon-seed ladder and flux spreading).
- `data/KFE-044_target_flux.csv`, drives Figure 2 (the target-flux cascade).
- `data/KFE-044_montecarlo.csv`, drives Figure 3 (the closure probability by configuration).
- `data/KFE-044_cross_method.csv`, the four-code one-dimensional cross-verification table.
- `data/KFE-044_gates.csv`/`.json`, the public divertor gate roster (verdict and domain per gate).
- `data/KFE-044_canonical_anchors.csv`, `inputs/KFE-044_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-044_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-044_CHECKSUMS.sha256
```
