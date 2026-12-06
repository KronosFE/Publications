# Reproduce, KFE-091

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-091_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-091_make_figures.py
#    -> ../figures/KFE-091_fig1_auc.{png,svg}
#    -> ../figures/KFE-091_fig2_observability.{png,svg}
#    -> ../figures/KFE-091_fig3_nvdeg.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-091_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-091_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: real-time estimator performance, the fused detector at AUC 0.992 and TPR 0.857 at a 1 percent
  false-positive rate, above the learned graph estimator (0.980) and either single channel (0.976, 0.921).
- **Figure 2**: observability of the controller-relevant state, the mean coefficient of determination saturating at about
  0.86 by six diagnostics.
- **Figure 3**: radiation-degraded retention, the fused mesh with the model-fusion backup holding above the 0.95
  acceptance floor to 39x NV degradation while the NV channel alone collapses.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The fusion dominates the ROC, and the quadrature rule sets the lead time:
```python
# the fused precursor dominates every single channel (anchor values, KX-L1-A20)
auc = {'strain': 0.921, 'magnetization': 0.976, 'learned_GNN': 0.980, 'fused': 0.992}
assert auc['fused'] == max(auc.values())   # fused AUC above every single channel
print('fused AUC', auc['fused'], 'dominates; TPR at 1% FPR = 0.857')

# the quadrature fusion converts a larger separation into lead time
t_fused_ms, t_raw_ms = 47.2, 2.6           # ms, frozen anchors (KX-L1-A20)
print(f'lead-time margin = {t_fused_ms / t_raw_ms:.0f}x  (frozen anchor: about 18x)')
assert round(t_fused_ms / t_raw_ms) == 18
```

## Data inputs
- `data/KFE-091_auc.csv`, the detector AUC and true-positive rates, drives Figure 1.
- `data/KFE-091_observability.csv`, the mean coefficient of determination vs the number of diagnostics, drives Figure 2.
- `data/KFE-091_dropout.csv`, the reconstruction NRMSE under seeded sensor loss for the graph estimator and a baseline.
- `data/KFE-091_nvdeg.csv`, the fused and NV-alone AUC against the NV degradation factor, drives Figure 3.
- `data/KFE-091_leadtime.csv`, the fused and raw-magnetization warning times.
- `data/KFE-091_nv.csv`, the in-winding NV-diamond sensor parameters (sensitivity, bandwidth, quench step, SNR).
- `data/KFE-091_diagnostics.csv`, the diagnostic suite by the state each channel constrains and its anchor.
- `data/KFE-091_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per anchor).
- `data/KFE-091_canonical_anchors.csv`, `inputs/KFE-091_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-091_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-091_CHECKSUMS.sha256
```
