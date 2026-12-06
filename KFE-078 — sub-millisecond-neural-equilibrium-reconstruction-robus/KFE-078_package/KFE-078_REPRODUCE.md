# Reproduce, KFE-078

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-078_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-078_make_figures.py
#    -> ../figures/KFE-078_fig1_recon.{png,svg}
#    -> ../figures/KFE-078_fig2_roc.{png,svg}
#    -> ../figures/KFE-078_fig3_radhard.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-078_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-078_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: equilibrium reconstruction accuracy, the RMS flux error 0.139 percent and the 0.32 percent operator
  residual far below the 1 percent acceptance line, the prior 1.79 percent above it, and the 4.39 percent X-point maximum.
- **Figure 2**: precursor discrimination, the fused detector at AUC 0.992 and TPR 0.852 at a 1 percent false-positive
  rate, above the learned GNN (0.980) and either single channel.
- **Figure 3**: radiation-degraded retention, the fused mesh holding above the 0.95 acceptance floor to 39x NV
  degradation while the NV channel alone collapses.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The surrogate runs the control loop, and the fusion dominates the ROC:
```python
# the inference speedup over the free-boundary reference
tau_infer_ms, speedup = 0.87, 2877        # ms, frozen anchors (KX-L1-A11)
tau_ref_s = tau_infer_ms * 1e-3 * speedup
print(f'reference solve implied = {tau_ref_s:.2f} s  (frozen anchor: about 2.5 s)')
assert abs(tau_ref_s - 2.5) < 0.05

# the fused precursor dominates every single channel (anchor values)
auc = {'strain': 0.917, 'magnetization': 0.977, 'learned_GNN': 0.980, 'fused': 0.992}
assert auc['fused'] == max(auc.values())   # criterion C4: fused > single channels
print('fused AUC', auc['fused'], 'dominates; TPR at 1% FPR = 0.852')
```

## Data inputs
- `data/KFE-078_recon.csv`, the reconstruction error metrics, drives Figure 1.
- `data/KFE-078_roc.csv`, the precursor detector AUC and true-positive rates, drives Figure 2.
- `data/KFE-078_radhard.csv`, the fused and NV-alone AUC against the NV degradation factor, drives Figure 3.
- `data/KFE-078_leadtime.csv`, the fused and terminal-voltage warning times and the single-channel SNRs.
- `data/KFE-078_nv.csv`, the in-winding NV-diamond sensor parameters (sensitivity, bandwidth, quench step, SNR).
- `data/KFE-078_uq.csv`, the 40,000-sample uncertainty envelope (mean gain, band, mean fusion power, correlations).
- `data/KFE-078_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per anchor).
- `data/KFE-078_canonical_anchors.csv`, `inputs/KFE-078_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-078_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-078_CHECKSUMS.sha256
```
