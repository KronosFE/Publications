# Reproduce, KFE-050

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The record
reproduces its **figures**; the underlying thermomechanics, fatigue, swelling, erosion and displacement gates are re-run upstream
with the named codes (see `KFE-050_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-050_make_figures.py
#    -> ../figures/KFE-050_fig1_margins.{png,svg}
#    -> ../figures/KFE-050_fig2_thermal.{png,svg}
#    -> ../figures/KFE-050_fig3_fatigue.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-050_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-050_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the lifetime-mode utilisation normalised to each mode's allowable limit on a log scale; bulk displacement damage
  reaches the limit and binds, the RAFM structural temperature sits at 94% of its limit (34 C margin), and sputter erosion, helium
  swelling and cyclic fatigue sit progressively further inside their limits.
- **Figure 2**: the coolant down-select, peak RAFM structural temperature versus first-wall channel depth for the self-cooled
  lithium and helium-cooled HCPB options; the lithium wall passes at 516 C for <= 6 mm depth (34 C margin) while the HCPB
  configuration overruns to 712 C and is rejected.
- **Figure 3**: the RAFM fatigue strain-life with the two design load classes; the demountable joint at 1.09e6 cycles (5434x the
  200-mate duty) and the pulsed thermal cycle with cumulative Miner damage 3e-6, both far on the long-life side.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-050_margins.csv`, the lifetime-mode utilisation (value, limit and fraction of the allowable limit per mode), drives
  Figure 1.
- `data/KFE-050_channel_map.csv`, the peak RAFM temperature versus channel depth for the two coolants, drives Figure 2.
- `data/KFE-050_fatigue.csv`, the Coffin-Manson-Basquin strain-life curve and the two load-class markers, drives Figure 3.
- `data/KFE-050_gates.csv`/`.json`, the public thermomechanics-and-fatigue gate roster (verdict and domain per gate).
- `data/KFE-050_canonical_anchors.csv`, `inputs/KFE-050_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-050_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-050_CHECKSUMS.sha256
```
