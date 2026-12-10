# Reproduce, KFE-010

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics gates are re-run upstream with the
named codes (see `KFE-010_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate all four figures from data/
python3 KFE-010_make_figures.py
#    -> ../figures/KFE-010_fig1_mo99_buildup.{png,svg}
#    -> ../figures/KFE-010_fig2_flux_scaling.{png,svg}
#    -> ../figures/KFE-010_fig3_materials_capability.{png,svg}
#    -> ../figures/KFE-010_fig4_source_trade.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-010_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-010_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: molybdenum-99 build-up; a 14-day irradiation reaches 1,981 Ci per 100 g natural Mo, 97.1% of
  the 2,041 Ci saturation.
- **Figure 2**: flux-scaling; the breeder first-wall flux (7.0x10^14) sits one to two orders above the
  accelerator d-Li band (10^13 to 10^14), with the frozen 2.04 kCi anchor.
- **Figure 3**: materials-qualification capability; 59x full-rate capability, and a 21.6 L volume at 315x
  IFMIF and 630x IFMIF-DONES.
- **Figure 4**: the source-strength / centrepost-life trade; the design point clears the 10 dpa/fpy floor
  inside the duty band, and the 1.79x peak (5.39x10^19 n s^-1) leaves it.
- **Canon check**: passes; all required public values present, competing-interests line exact.

## Data inputs
- `data/KFE-010_mo99_buildup.csv`, drives Figure 1.
- `data/KFE-010_flux_scaling.csv`, drives Figure 2.
- `data/KFE-010_materials_capability.csv`, drives Figure 3.
- `data/KFE-010_source_trade.csv`, drives Figure 4.
- `data/KFE-010_gates.csv`/`.json`, the four validator gates (serial, domain, verdict, live-recompute URL).
- `data/KFE-010_canonical_anchors.csv`, `inputs/KFE-010_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-010_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-010_CHECKSUMS.sha256
```
