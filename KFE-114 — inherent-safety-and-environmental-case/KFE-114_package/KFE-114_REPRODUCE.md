# Reproduce, KFE-114

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The record
reproduces its **figures**; the underlying inventory, transport, activation and permeation gates are re-run upstream with the named
codes (see `KFE-114_PROVENANCE.md`) and frozen here as public-canon anchors. The dispersion, dose and emergency-planning-zone
sizing are computed directly from the frozen source terms and the public dose factor by the deposited script.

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

# 1) regenerate all three figures from ../data/
python3 KFE-114_make_figures.py
#    -> ../figures/KFE-114_fig1_dose.{png,svg}
#    -> ../figures/KFE-114_fig2_epz.{png,svg}
#    -> ../figures/KFE-114_fig3_activation.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-114_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-114_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: committed off-site dose versus downwind distance for the 0.48 g, 4.8 g and 67.5 g released-HTO source terms under
  bounding F/2 weather; the design-basis 4.8 g release crosses the 10 mSv evacuation guide at 0.69 km, with the 1 mSv reference
  below.
- **Figure 2**: the emergency-planning-zone radius versus released HTO mass for the 10 mSv guide under bounding F/2 and typical D/5
  weather; the design-basis 4.8 g release gives 0.69 km (F/2) and 0.15 km (D/5), both far below the 16 km generic power-reactor
  plume EPZ.
- **Figure 3**: the first-wall (RAFM/Eurofer-class) and low-activation-alloy-set specific-activity decay with intermediate,
  low-level and clearable bands; both reach the clearable regime beyond a century and the 10 CFR 61 Class-C index stays
  <= 2.6e-3.
- **Canon check**: passes; all required public values present and the competing-interests statement exact.

## Data inputs
- `data/KFE-114_dose_distance.csv`, the committed dose versus distance for the three source terms (F/2), drives Figure 1.
- `data/KFE-114_epz.csv`, the EPZ radius versus released HTO mass for the 10 mSv and 1 mSv contours under F/2 and D/5, drives
  Figure 2.
- `data/KFE-114_activation.csv`, the first-wall and alloy-set specific-activity trajectories, drives Figure 3.
- `data/KFE-114_inventory.csv`, the tritium inventory ledger; `data/KFE-114_gates.csv`/`.json`, the public safety gate roster.
- `data/KFE-114_canonical_anchors.csv`, `inputs/KFE-114_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-114_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-114_CHECKSUMS.sha256
```
