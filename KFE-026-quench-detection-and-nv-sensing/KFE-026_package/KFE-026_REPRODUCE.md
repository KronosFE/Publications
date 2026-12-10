# Reproduce, KFE-026

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-026_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-026_make_figures.py
#    -> ../figures/KFE-026_fig1_roc.{png,svg}
#    -> ../figures/KFE-026_fig2_nv.{png,svg}
#    -> ../figures/KFE-026_fig3_retention.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-026_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-026_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the closed-form receiver-operating characteristic of the three detectors on a logarithmic
  false-positive axis; the fused channel reaches an area under the ROC of 0.992 against 0.976 (magnetization) and
  0.921 (strain), with the frozen 1% false-positive operating points 0.857, 0.671 and 0.372 marked. The curves are
  computed from the window means 2.00, 2.78 and 3.38 in `KFE-026_roc.csv`.
- **Figure 2**: the in-winding NV sensor. A signal-versus-noise level diagram places the 100 mT full-turn quench
  step about 1.5e9 above the per-shot floor (about 67 pT) derived from the 0.189 pT/sqrt(Hz) sensitivity at 125 kHz,
  and a log-log panel shows the shot-noise sensitivity scaling dB proportional to N_NV^(-1/2) with the operating
  point (N_NV 1e12, 0.189 pT/sqrt(Hz)) marked.
- **Figure 3**: the protective performance under NV degradation: fused with a healthy NV at 0.992, strain-only
  fallback at 0.921, graph-neural-network reconstructor at 0.980, and the model-fusion backup at the 0.95 protective
  floor with the NV channel degraded up to 39x.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-026_roc.csv`, the three detectors and their window means / AUC / true-positive rates, drives Figure 1.
- `data/KFE-026_nvsensor.csv`, the shot-noise sensitivity scaling against ensemble size, drives Figure 2.
- `data/KFE-026_retention.csv`, the four degradation configurations, drives Figure 3.
- `data/KFE-026_magnets.csv`, the two distinct magnets on their critical surfaces.
- `data/KFE-026_gates.csv`/`.json`, the public quench-detection gate roster (verdict and domain per gate).
- `data/KFE-026_canonical_anchors.csv`, `inputs/KFE-026_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-026_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-026_CHECKSUMS.sha256
```
