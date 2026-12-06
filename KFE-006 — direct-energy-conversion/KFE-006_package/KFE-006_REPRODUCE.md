# Reproduce, KFE-006

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics anchors are re-run upstream with the
named codes (see `KFE-006_PROVENANCE.md`) and frozen as public-canon anchors.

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

# 1) regenerate the four figures from data/
python3 KFE-006_make_figures.py
#    -> ../figures/KFE-006_fig1_charged_feedstock.{png,svg}
#    -> ../figures/KFE-006_fig2_axial_split.{png,svg}
#    -> ../figures/KFE-006_fig3_efficiency_ladder.{png,svg}
#    -> ../figures/KFE-006_fig4_power_balance.{png,svg}

# 2) verify the paper holds public canon
python3 KFE-006_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-006_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the charged-power feedstock, 94.56 % charged against a 5.44 % neutron fraction of the
  4298.5 MW fusion power.
- **Figure 2**: the electron-dominant axial exit, 55.5 % electron/thermal against 44.5 % directed ion, robust
  across 20 to 200 keV.
- **Figure 3**: the efficiency ladder, the 0.49 frozen anchor just below the 0.52 net-positive knee, the
  balance closed at the 0.70 Moir–Barr design value, below the 0.85 ceiling.
- **Figure 4**: the power-balance chain, 1903.8 MWe direct (54.1 % of gross) plus 1618.2 MWe thermal, gross
  3522.0 MWe against 2672.0 MWe recirculating input for net +850.0 MWe.
- **Canon check**: passes; all required public values present, competing-interests line exact.

## Data inputs
- `data/KFE-006_charged_feedstock.csv`, drives Figure 1.
- `data/KFE-006_axial_split.csv`, drives Figure 2.
- `data/KFE-006_converter_ladder.csv`, drives Figure 3.
- `data/KFE-006_power_balance.csv`, drives Figure 4.
- `data/KFE-006_canonical_anchors.csv`, `data/KFE-006_design_point.csv`,
  `inputs/KFE-006_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-006_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-006_CHECKSUMS.sha256
```
