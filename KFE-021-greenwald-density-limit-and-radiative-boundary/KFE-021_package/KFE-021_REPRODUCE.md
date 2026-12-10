# Reproduce, KFE-021

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-021_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-021_make_figures.py
#    -> ../figures/KFE-021_fig1_density_axis.{png,svg}
#    -> ../figures/KFE-021_fig2_gain_window.{png,svg}
#    -> ../figures/KFE-021_fig3_target_te.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-021_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-021_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the Greenwald-fraction axis, the operating point at 0.35, the seeded-detachment onset at 0.6, and
  the Greenwald limit at 1.0, with a density headroom of a factor about 2.9.
- **Figure 2**: the fusion-gain window over the nine-point corner grid, Q 2.735-3.460 (fusion power 58.6-118.9
  MW), with the design point 3.076 enclosed near the centre, not pinned to an edge.
- **Figure 3**: the divertor target-temperature collapse from the UEDGE scan, 14.4 eV attached through 5.28 eV
  marginal (at the 5 eV threshold) to 1.05 eV at detachment onset near 0.6 of the Greenwald density.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-021_density_axis.csv`, the operating point, detachment onset and limit, drives Figure 1.
- `data/KFE-021_gain_window.csv`, the corner-grid gain window and the design point, drives Figure 2.
- `data/KFE-021_edge_scan.csv`, the UEDGE target-temperature collapse, drives Figure 3.
- `data/KFE-021_mission_points.csv`, the representative operating points and the source/wall invariant.
- `data/KFE-021_gates.csv`/`.json`, the public operating-window gate roster (verdict and domain per gate).
- `data/KFE-021_canonical_anchors.csv`, `inputs/KFE-021_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-021_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-021_CHECKSUMS.sha256
```
