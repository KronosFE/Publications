# Reproduce, KFE-104

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The record
reproduces its **figures**; the underlying neutronics, gyrokinetic, equilibrium and surrogate gates are re-run upstream with the
named codes (see `KFE-104_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-104_make_figures.py
#    -> ../figures/KFE-104_fig1_xlib.{png,svg}
#    -> ../figures/KFE-104_fig2_mms.{png,svg}
#    -> ../figures/KFE-104_fig3_verdict.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-104_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-104_reproduce.ipynb
```

## Expected outputs
- **Figure 1 (fig1_xlib)**: the cross-library net tritium-breeding ratio at the two beryllium splits; local ENDF/B-VIII.0 against
  original cloud FENDL-3.2 (1.1775 vs 1.1801; 1.2039 vs 1.2006), agreement under 0.3 percent and below the Monte-Carlo statistics,
  both above the self-sufficiency floor.
- **Figure 2 (fig2_mms)**: the Grad-Shafranov manufactured-solution convergence on log-log axes; the discrete L2 error tracks the
  ideal second-order line from 1.7e-3 on the coarse grid to 4.4e-5 on the fine grid, observed order of accuracy 2.02.
- **Figure 3 (fig3_verdict)**: the verdict distribution over the 328 completed public gates; 176 reproduced, 90 estimated, 22
  derived, 10 delivered, 23 revised.
- **Canon check**: passes; all required public values present and the competing-interests line exact.

## Data inputs
- `data/KFE-104_xlib.csv`, the cross-library net TBR at the two blanket splits, drives Figure 1.
- `data/KFE-104_mms.csv`, the manufactured-solution grid sequence and pairwise observed order, drives Figure 2.
- `data/KFE-104_verdict.csv`, the verdict distribution over the completed public gates, drives Figure 3.
- `data/KFE-104_anchors.csv`, the frozen anchor set with evidence tag and reproduction tier.
- `data/KFE-104_codes.csv`, the solver-provenance catalog (code, role, reference benchmark, gate).
- `data/KFE-104_gates.csv`/`.json`, the public verification gate roster (verdict and domain per gate).
- `inputs/KFE-104_public_anchors.json`, the frozen anchor deck with the `require_present` list.

File integrity is checked against `KFE-104_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-104_CHECKSUMS.sha256
```
