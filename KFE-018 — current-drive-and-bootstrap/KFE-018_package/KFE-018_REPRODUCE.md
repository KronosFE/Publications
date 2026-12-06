# Reproduce, KFE-018

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-018_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-018_make_figures.py
#    -> ../figures/KFE-018_fig1_current_balance.{png,svg}
#    -> ../figures/KFE-018_fig2_bootstrap_profile.{png,svg}
#    -> ../figures/KFE-018_fig3_power_vs_fbs.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-018_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-018_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the steady-state current balance, a small 1.50 MA bootstrap segment (15.5 percent) and a large
  8.16 MA external-drive segment summing to the 9.66 MA plasma current; the device is current-drive-dominated.
- **Figure 2**: the bootstrap current density versus radius, NEO drift-kinetic below the Sauter closure, with the
  NEO/Sauter ratio 0.811 / 0.843 / 0.873 at r/a 0.5 / 0.6 / 0.7 (NEO about 16 percent below Sauter in the banana
  regime).
- **Figure 3**: required drive power versus bootstrap fraction, the frozen point at f_bs 0.155 and 118.5 MW, and
  the whole plausible range spanning only about 101 to 130 MW (-15 to +10 percent).
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-018_current_balance.csv`, drives Figure 1 (the global current balance).
- `data/KFE-018_bootstrap_profile.csv`, the NEO and Sauter bootstrap densities by surface, drives Figure 2.
- `data/KFE-018_power_sensitivity.csv`, the drive-power sensitivity to bootstrap fraction, drives Figure 3.
- `data/KFE-018_gates.csv`/`.json`, the public current-sustainment gate roster (verdict and domain per gate).
- `data/KFE-018_canonical_anchors.csv`, `inputs/KFE-018_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-018_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-018_CHECKSUMS.sha256
```
