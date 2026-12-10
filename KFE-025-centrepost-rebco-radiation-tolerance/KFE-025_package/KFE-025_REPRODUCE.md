# Reproduce, KFE-025

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-025_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-025_make_figures.py
#    -> ../figures/KFE-025_fig1_breakeven.{png,svg}
#    -> ../figures/KFE-025_fig2_partition.{png,svg}
#    -> ../figures/KFE-025_fig3_infield_margin.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-025_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-025_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the critical-current break-even fluence of the two grades: un-doped 5.64e22 n/m2 against APC
  3.82e22, a factor 1.48, with the APC grade essentially on the frozen 3.9e22 limit and the ordering robust in 100%
  of 4,000 samples.
- **Figure 2**: the surviving-displacement partition by sublattice: ~78% on oxygen and ~22% on the Y/Ba/Cu cations,
  identifying chain-oxygen disorder as the dominant degradation channel.
- **Figure 3**: the competing metric: end-of-life in-field Ic margin at 16.84 T and 20 K to the 3.9e22 limit, with
  the un-doped grade falling to 1.23 (below the 1.30 floor) and the APC grade holding 1.80.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-025_breakeven.csv`, the two break-even fluences and the frozen limit, drives Figure 1.
- `data/KFE-025_partition.csv`, the oxygen / cation displacement partition, drives Figure 2.
- `data/KFE-025_infield_margin.csv`, the end-of-life in-field margins and the floor, drives Figure 3.
- `data/KFE-025_gates.csv`/`.json`, the public radiation-tolerance gate roster (verdict and domain per gate).
- `data/KFE-025_canonical_anchors.csv`, `inputs/KFE-025_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-025_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-025_CHECKSUMS.sha256
```
