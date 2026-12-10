# Reproduce, KFE-048

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named
codes (see `KFE-048_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-048_make_figures.py
#    -> ../figures/KFE-048_fig1_cooling_curves.{png,svg}
#    -> ../figures/KFE-048_fig2_budget.{png,svg}
#    -> ../figures/KFE-048_fig3_headroom.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-048_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-048_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the tungsten and argon cooling curves on log-log axes, tungsten peaking near 1 keV and sitting at
  5.70e-32 W m3 in the 15 keV core, argon far weaker in the core but rising toward the 100 eV edge.
- **Figure 2**: the hydrogenic radiation budget (bremsstrahlung 3.117 + synchrotron 1.553 = 4.670 MW) and the
  independent ADAS cross-check (2.40 MW, scaled to about 2.8 MW) against the register bremsstrahlung 3.117 MW.
- **Figure 3**: the tungsten core-purity budget, the add-on rising linearly at 0.19 MW per ppm, with 3 ppm below
  the 13 percent budget line and 42 ppm at about 7.9 MW.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-048_cooling_curves.csv`, drives Figure 1 (the tungsten and argon cooling factors).
- `data/KFE-048_budget.csv`, drives Figure 2 (the hydrogenic budget and its cross-check).
- `data/KFE-048_headroom.csv`, drives Figure 3 (the tungsten core-purity headroom).
- `data/KFE-048_cross_check.csv`, the independent-route verification of the radiation budget.
- `data/KFE-048_gates.csv`/`.json`, the public radiated-power gate roster (verdict and domain per gate).
- `data/KFE-048_canonical_anchors.csv`, `inputs/KFE-048_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-048_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-048_CHECKSUMS.sha256
```
