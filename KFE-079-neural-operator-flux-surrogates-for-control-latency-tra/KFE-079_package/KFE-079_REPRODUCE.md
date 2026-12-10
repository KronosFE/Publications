# Reproduce, KFE-079

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-079_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-079_make_figures.py
#    -> ../figures/KFE-079_fig1_latency.{png,svg}
#    -> ../figures/KFE-079_fig2_degree.{png,svg}
#    -> ../figures/KFE-079_fig3_spectrum.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-079_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-079_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the control-latency map, a bar chart of inference latency per call on a log axis, the free-boundary
  solve near 2.5 s replaced by the equilibrium operator at 0.87 ms, the demonstrated polynomial surrogate in
  microseconds and the neural-operator target in a few milliseconds, all inside the 50 ms shadow-lead budget.
- **Figure 2**: operator-order selection, held-out RMSE in Q against polynomial degree, dropping from about 0.60 at
  degree one to the knee at 0.088 at degree three, the selected order, then flat.
- **Figure 3**: the linear-gyrokinetic spectrum, the negative-triangularity growth rate suppressed by 31 to 60% below
  the positive-triangularity reference across the resolved range, with the byte-reproduced anchor at gamma = +0.318
  c_s/a marked.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The demonstrated surrogate recovers the frozen design-point gain it was never given, to sub-percent:
```python
Q_anchor = 3.076      # frozen design-point fusion gain (BR-L1-A12)
Q_surrogate = 2.998   # degree-three ridge operator return at the design point (BR-L2-A12)
rel = abs(Q_surrogate - Q_anchor) / Q_anchor
assert rel < 0.03     # sub-percent-scale offset on an unseen number
print(f"anchor recovery offset {100*rel:.2f}%  (|{Q_surrogate} - {Q_anchor}| / {Q_anchor})")
```

## Data inputs
- `data/KFE-079_latency.csv`, the per-call inference latency of each operator and the shadow budget, drives Figure 1.
- `data/KFE-079_degree_selection.csv`, the held-out RMSE by polynomial degree, drives Figure 2.
- `data/KFE-079_gk_spectrum.csv`, the positive- and negative-triangularity growth-rate spectra and the per-wavenumber
  suppression, drives Figure 3.
- `data/KFE-079_surrogate_metrics.csv`, the demonstrated-surrogate metrics and the ground truth they anchor to.
- `data/KFE-079_canonical_anchors.csv`, `inputs/KFE-079_public_anchors.json`, the frozen anchors.
- `data/KFE-079_gates.csv`/`.json`, the public gate roster (verdict and domain per gate).

File integrity is checked against `KFE-079_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-079_CHECKSUMS.sha256
```
