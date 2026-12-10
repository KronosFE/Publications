# Reproduce, KFE-034

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-034_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-034_make_figures.py
#    -> ../figures/KFE-034_fig1_spread.{png,svg}
#    -> ../figures/KFE-034_fig2_plane.{png,svg}
#    -> ../figures/KFE-034_fig3_bands.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-034_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-034_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the channel-resolved model-form spread at 14.06 MeV: Li-7(n,n't) 66.1% and Be-9(n,2n) 55.1% (light,
  load-bearing) within a 55 to 66% band, the structural W-184(n,2n) at 15.5%, and the trace W-184(n,gamma) at 72.3%
  on an ~1 mb cross-section.
- **Figure 2**: the sensitivity by spread plane (schematic): Li-6(n,t) high-sensitivity (0.86) and low-spread as an
  evaluated standard, the two light model-form-risk channels at the top-right, the structural channels at the
  bottom-left, with iso-contribution contours.
- **Figure 3**: the fractional tolerance on the TBR by source on a log axis: the cross-library code path at 0.3%, the
  evaluated-covariance band at about 3%, and the model-form spread at 55 to 66%, two orders of magnitude apart.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-034_channels.csv`, the channel-resolved TALYS-versus-ENDF cross-sections and deviations, drives Figure 1
  and the sortable paper table.
- `data/KFE-034_plane.csv`, the sensitivity and spread coordinates per channel, drives Figure 2.
- `data/KFE-034_bands.csv`, the fractional tolerance by source, drives Figure 3.
- `data/KFE-034_gates.csv`/`.json`, the public nuclear-data UQ gate roster (verdict and domain per gate).
- `data/KFE-034_canonical_anchors.csv`, `inputs/KFE-034_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-034_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-034_CHECKSUMS.sha256
```
