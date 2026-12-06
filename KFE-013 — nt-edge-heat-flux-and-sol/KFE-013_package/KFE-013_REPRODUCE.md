# Reproduce, KFE-013

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named
codes (see `KFE-013_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-013_make_figures.py
#    -> ../figures/KFE-013_fig1_exhaust_ladder.{png,svg}
#    -> ../figures/KFE-013_fig2_uedge_detachment.{png,svg}
#    -> ../figures/KFE-013_fig3_seeding_ladder.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-013_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-013_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the exhaust ladder, parallel flux 27.4 GW/m2 and attached target 1370 / 171 MW/m2 against the
  10 MW/m2 steady material limit on a log axis.
- **Figure 2**: the converged UEDGE density scan, target temperature collapsing 14.4 -> 5.28 -> 1.05 eV across
  the 5 eV threshold with the compression rising to n_t/n_u = 31.
- **Figure 3**: the seeding-and-geometry ladder, seed fraction falling from 6.4% (single null) to ~0.5%
  (stacked advanced divertor).
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-013_exhaust.csv`, drives Figure 1 (the load ladder).
- `data/KFE-013_uedge_scan.csv`, drives Figure 2 (the converged UEDGE density scan).
- `data/KFE-013_seeding_ladder.csv`, drives Figure 3 (the seeding-and-geometry ladder).
- `data/KFE-013_cross_method.csv`, the four-method detachment-threshold table.
- `data/KFE-013_gates.csv`/`.json`, the public edge gate roster (verdict and domain per gate).
- `data/KFE-013_canonical_anchors.csv`, `inputs/KFE-013_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-013_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-013_CHECKSUMS.sha256
```
