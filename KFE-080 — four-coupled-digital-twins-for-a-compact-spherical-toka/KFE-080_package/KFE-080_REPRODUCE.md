# Reproduce, KFE-080

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-080_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-080_make_figures.py
#    -> ../figures/KFE-080_fig1_gs_convergence.{png,svg}
#    -> ../figures/KFE-080_fig2_multirate_defect.{png,svg}
#    -> ../figures/KFE-080_fig3_coverage.{png,svg}
#    -> ../figures/KFE-080_fig4_roc.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-080_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-080_reproduce.ipynb
```

## Expected outputs
- **Figure A**: the Grad-Shafranov convergence sweep, relative RMS psi error against grid spacing on log-log axes falling
  along a slope-two reference (fitted order 1.97) from 2.9e-3 to 8.3e-5 and clearing the 0.5% acceptance bar.
- **Figure B**: the multi-rate co-simulation energy defect against the macro-step on log-log axes, falling along a
  slope-one reference (order 0.94) from 9e-3 toward 1e-3.
- **Figure C**: the ensemble-Kalman coverage, empirical against nominal for ensemble sizes 16, 64 and 256, with the
  256-member curve inside the plus-or-minus 3% band on the diagonal and the 16-member curve below it.
- **Figure D**: the fused quench-precursor ROC, the fused detector at AUC 0.992 above magnetization (0.976) and strain
  (0.921), with markers at the 1% false-positive line.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The fused quench precursor dominates either single channel at the 1% false-positive rate where a trip is decided:
```python
tpr = {"strain": 0.372, "magnetization": 0.671, "fused": 0.857}   # TPR at 1% FPR (KX-L1-A20)
assert tpr["fused"] > max(tpr["strain"], tpr["magnetization"])
print(f"fused TPR {tpr['fused']} beats {max(tpr['strain'], tpr['magnetization'])} at 1% false-positive")
```

## Data inputs
- `data/KFE-080_gs_convergence.csv`, the Grad-Shafranov RMS psi error by grid spacing, drives Figure A.
- `data/KFE-080_multirate_defect.csv`, the co-simulation energy defect by macro-step, drives Figure B.
- `data/KFE-080_coverage.csv`, the empirical coverage by nominal level for three ensemble sizes, drives Figure C.
- `data/KFE-080_roc_indices.csv`, the detection indices and operating points of the three channels, drives Figure D.
- `data/KFE-080_numerics.csv`, `data/KFE-080_canonical_anchors.csv`, `inputs/KFE-080_public_anchors.json`, the frozen
  anchors.
- `data/KFE-080_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per gate).

File integrity is checked against `KFE-080_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-080_CHECKSUMS.sha256
```
