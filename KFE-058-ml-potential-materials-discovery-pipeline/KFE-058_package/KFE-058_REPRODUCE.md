# Reproduce, KFE-058

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-058_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-058_make_figures.py
#    -> ../figures/KFE-058_fig1_offset.{png,svg}
#    -> ../figures/KFE-058_fig2_confirmed.{png,svg}
#    -> ../figures/KFE-058_fig3_activation.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-058_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-058_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the measured surrogate error, a bar chart of the per-family offset E(CHGNet) minus E(DFT), all negative
  (the surrogate over-binds) by a typical 0.1 to 0.3 eV/atom, with a flagged blanket outlier at minus 0.41 eV/atom.
- **Figure 2**: the DFT-confirmed near-neutral set, a diverging bar chart of the seven leads from minus 0.015 to plus
  0.021 eV/atom, all inside the near-neutral acceptance band, the chromium-free WTaVTi equiatomic flagship at plus
  0.003.
- **Figure 3**: the activation down-select, a line chart of waste class against cooling time, the clean {W,Ta,V,Ti,Cr}
  palette descending to clearable (long-lived fraction 0.0) while the dirty Nb/Zr/Mo references stay intermediate-level
  waste (long-lived fraction 1.0).
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The confirmed enthalpies are near-neutral, so the configurational-entropy term dominates the free energy and the single
phase is favoured:
```python
kB = 8.617333262e-5    # eV/atom/K
T  = 1800.0            # K, representative fabrication temperature
import math
# equiatomic quinary configurational entropy dS_conf = kB * ln(5)
dS_conf = kB * math.log(5)      # ~ 1.39e-4 eV/atom/K
TdS = T * dS_conf               # ~ 0.25 eV/atom
dHf_max = 0.021                 # eV/atom, the most positive confirmed enthalpy (blanket)
assert TdS > dHf_max            # entropy term dwarfs every confirmed enthalpy
print(f"T dS_conf ~ {TdS:.2f} eV/atom  >  max confirmed enthalpy {dHf_max} eV/atom")
```

## Data inputs
- `data/KFE-058_surrogate_offset.csv`, the per-family measured offset E(CHGNet) minus E(DFT), drives Figure 1.
- `data/KFE-058_dft_confirmed.csv`, the seven-member confirmed near-neutral set, drives Figure 2.
- `data/KFE-058_activation.csv`, the clean-versus-dirty waste-class trajectory, drives Figure 3.
- `data/KFE-058_chgnet_screen.csv`, the stage-1 CHGNet role ranking; `data/KFE-058_attrition.csv`, the funnel counts;
  `data/KFE-058_inventory_1yr.csv`, the dominant one-year inventory.
- `data/KFE-058_gates.csv`/`.json`, the public pipeline gate roster (verdict and domain per gate).
- `data/KFE-058_canonical_anchors.csv`, `inputs/KFE-058_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-058_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-058_CHECKSUMS.sha256
```
