# Reproduce, KFE-084

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics and calibration gates are re-run upstream with the named codes
(see `KFE-084_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-084_make_figures.py
#    -> ../figures/KFE-084_fig1_budget.{png,svg}
#    -> ../figures/KFE-084_fig2_coverage.{png,svg}
#    -> ../figures/KFE-084_fig3_quorum.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-084_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-084_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the calibrated uncertainty budget, each of the four figures of merit as its own P5 to P95 band with the
  mean and the frozen anchor marked; every anchor inside its band, the fusion-gain anchor 3.076 sitting left of the mean
  3.85 to show the right skew.
- **Figure 2**: conformal coverage calibration, empirical against nominal coverage, the normalised split-conformal
  wrapper tracking the diagonal to a maximum deviation of 1.0% inside the plus-or-minus 3% band, the naive Gaussian
  interval under-covering in the right tail.
- **Figure 3**: the ensemble-doubt quorum risk-coverage curves, the single fooled detector inflating to 0.45 against
  0.19 for a healthy channel at 20% coverage, while the majority quorum carrying the same corrupted channel stays near
  its uncorrupted curve (0.36 against 0.32 at half coverage).
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
Every frozen anchor sits inside its demonstrated P5 to P95 band, and the frozen gain is on the conservative side of the
mean:
```python
Q_P5, Q_mean, Q_P95 = 1.34, 3.85, 8.51   # 40,000-sample budget percentiles (KX-L1-A5)
Q_anchor = 3.076                          # frozen design-point fusion gain (BR-L1-A12)
assert Q_P5 <= Q_anchor <= Q_P95          # the anchor lies inside the calibrated band
assert Q_anchor < Q_mean                  # and below the mean, the conservative choice
print(f"anchor {Q_anchor} inside [{Q_P5}, {Q_P95}] and below the mean {Q_mean}: OK")
```

## Data inputs
- `data/KFE-084_budget.csv`, the four-figure-of-merit P5/mean/P95/anchor budget, drives Figure 1.
- `data/KFE-084_coverage.csv`, the empirical conformal and naive-Gaussian coverage against nominal, drives Figure 2.
- `data/KFE-084_quorum.csv`, the selective-risk-versus-coverage curves for the single and quorum detectors, drives
  Figure 3.
- `data/KFE-084_sensitivity.csv`, the rank-correlation and Sobol ranking that identifies the dominant driver.
- `data/KFE-084_accept.csv`, the pre-registered acceptance criteria and their demonstrated status.
- `data/KFE-084_canonical_anchors.csv`, `inputs/KFE-084_public_anchors.json`, the frozen anchors.
- `data/KFE-084_gates.csv`/`.json`, the public gate roster (verdict and domain per gate).

File integrity is checked against `KFE-084_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-084_CHECKSUMS.sha256
```
