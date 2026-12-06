# Reproduce, KFE-012

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named
codes (see `KFE-012_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-012_make_figures.py
#    -> ../figures/KFE-012_fig1_bootstrap_ratio.{png,svg}
#    -> ../figures/KFE-012_fig2_model_bracket.{png,svg}
#    -> ../figures/KFE-012_fig3_impurity_headroom.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-012_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-012_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: three bars at NEO/Sauter = 0.811, 0.843, 0.873 across r/a 0.5-0.7, with the ~0.83 register-anchor
  line and the Sauter unity line, the ratio climbing toward unity as collisionality rises.
- **Figure 2**: the analytic-model bracket at r/a 0.6, NEO (1.042e-2) inside the factor-2.5 spread between the
  banana-limit Hirshman-Hinton value (4.05e-3) and Sauter / Koh (~1.24e-2).
- **Figure 3**: the tungsten radiated-power headroom, 0.19 MW/ppm with the ~3 ppm, ~0.6 MW ceiling.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-012_neo_bootstrap.csv`, drives Figure 1 and Table 1 (per-surface NEO vs Sauter, nu_1, f_t).
- `data/KFE-012_model_bracket.csv`, drives Figure 2 (five analytic models plus NEO at r/a 0.6).
- `data/KFE-012_impurity_cooling.csv`, drives Figure 3 (ADAS cooling curves and the tungsten ceiling).
- `data/KFE-012_gates.csv`/`.json`, the public neoclassical gate roster (verdict and domain per gate).
- `data/KFE-012_canonical_anchors.csv`, `inputs/KFE-012_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-012_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-012_CHECKSUMS.sha256
```
