# Reproduce, KFE-011

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named
codes (see `KFE-011_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate both figures from data/
python3 KFE-011_make_figures.py
#    -> ../figures/KFE-011_fig1_nt_suppression.{png,svg}
#    -> ../figures/KFE-011_fig2_quiet_basin.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-011_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-011_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: four suppression bars, ion scale ~42%, electron scale ~79–80%, linear spectrum 31–60%, and a
  quasilinear TGLF cross-check at 36.8% mean, all relative to the positive-triangularity twin.
- **Figure 2**: the Dimits quiet-basin model, NT and PT saturated ion heat flux versus a/L_Ti, with the
  converged CGYRO endpoints (Q_i 37.2 NT, 64.2 PT) at the operating gradient a/L_Ti = 3.0,
  above the effective threshold a/L_Ti ~ 2.1.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-011_nt_suppression.csv`, drives Figure 1 and the Figure 2 endpoints.
- `data/KFE-011_etg_flux.csv`, the electron-scale ETG flux table (NT vs PT at three gradients).
- `data/KFE-011_gates.csv`/`.json`, the public turbulence gate roster (verdict and domain per gate).
- `data/KFE-011_canonical_anchors.csv`, `inputs/KFE-011_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-011_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-011_CHECKSUMS.sha256
```
