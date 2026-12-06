# Reproduce, KFE-022

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-022_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-022_make_figures.py
#    -> ../figures/KFE-022_fig1_ballooning.{png,svg}
#    -> ../figures/KFE-022_fig2_heatloads.{png,svg}
#    -> ../figures/KFE-022_fig3_errorfield.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-022_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-022_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the computed ballooning first-stability boundary alpha_crit(s) ~ 0.6 s, with the frozen negative-
  triangularity edge (alpha_e 0.42, s 0.95) a factor 1.45 inside the boundary (alpha_crit 0.61) and an equivalent
  H-mode pedestal driven to the boundary where the Type-I ELM cycle originates.
- **Figure 2**: the removed transient on a log axis: the Type-I ELM peak (~1028 MW/m2) against the steady single-
  null divertor load (8.0 MW/m2), the double-null split (4.4 MW/m2), and the CuCrZr stationary limit (4.0 MW/m2);
  the transient removed is ~128x.
- **Figure 3**: the 2/1 locked-mode penetration threshold rising with Greenwald fraction, reaching ~1e-3 at the
  canon f_G = 0.30, a factor ~2.3 above the intrinsic error field (~4e-4) at a <=1 mm assembly tolerance.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-022_ballooning.csv`, the computed boundary and the two edge states, drives Figure 1.
- `data/KFE-022_heatloads.csv`, the ELM transient and the steady loads, drives Figure 2.
- `data/KFE-022_errorfield.csv`, the penetration threshold and intrinsic error field, drives Figure 3.
- `data/KFE-022_gates.csv`/`.json`, the public edge-stability gate roster (verdict and domain per gate).
- `data/KFE-022_canonical_anchors.csv`, `inputs/KFE-022_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-022_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-022_CHECKSUMS.sha256
```
