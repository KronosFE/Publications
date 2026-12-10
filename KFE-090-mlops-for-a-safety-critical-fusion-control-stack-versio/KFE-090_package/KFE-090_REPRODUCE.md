# Reproduce, KFE-090

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-090_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-090_make_figures.py
#    -> ../figures/KFE-090_fig1_gate.{png,svg}
#    -> ../figures/KFE-090_fig2_pinn.{png,svg}
#    -> ../figures/KFE-090_fig3_auc.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-090_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-090_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: component acceptance scorecard, every component that feeds the frozen-anchor gate at or near full
  acceptance, annotated with its headline metric (19/19 reproduce, 19/19 formal V&V, bit-stable across 3 environments,
  RMS psi 0.139 percent at 2877x, H98 1.007 plus or minus 0.030, AUC 0.980).
- **Figure 2**: equilibrium surrogate accuracy, the delivered 0.139 percent RMS flux error and 0.32 percent operator
  residual inside the 1 percent band, the prior 1.79 percent above it, and the 0.87 ms vs about 2.5 s speedup (2877x).
- **Figure 3**: weak-fault detection, the learned ensemble at AUC 0.980 and TPR 0.729 at 1 percent FPR, above the single
  channels (0.917, 0.977) and approaching the matched-filter fusion ceiling 0.9917.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The surrogate runs inside the control cycle, and the gate is a conjunction a single shifted anchor rejects:
```python
# the inference speedup over the free-boundary reference
tau_infer_ms, speedup = 0.87, 2877        # ms, frozen anchors (KX-L1-A11)
tau_ref_s = tau_infer_ms * 1e-3 * speedup
print(f'reference solve implied = {tau_ref_s:.2f} s  (frozen anchor: about 2.5 s)')
assert abs(tau_ref_s - 2.5) < 0.05

# the frozen-anchor gate is a conjunction over 19 anchors
n_a, tau = 19, 0.01
gate = lambda residuals: all(r <= tau for r in residuals)
assert gate([0.0]*n_a)                     # every anchor intact -> promote
assert not gate([0.0]*7 + [0.05] + [0.0]*11)  # one anchor shifted 5% -> reject
print('gate rejects a single shifted anchor among', n_a)
```

## Data inputs
- `data/KFE-090_components.csv`, the component acceptance scores and headline metrics, drives Figure 1.
- `data/KFE-090_pinn.csv`, the equilibrium surrogate RMS error and operator residual, drives Figure 2.
- `data/KFE-090_auc.csv`, the detector AUC and true-positive rates, drives Figure 3.
- `data/KFE-090_gate.csv`, the 19-anchor by 3-environment reproduction matrix.
- `data/KFE-090_calibration.csv`, the ABC posterior and the bound-limited Bayesian-optimisation corner.
- `data/KFE-090_gates.csv`/`.json`, the public acceptance roster (verdict and domain per component).
- `data/KFE-090_canonical_anchors.csv`, `inputs/KFE-090_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-090_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-090_CHECKSUMS.sha256
```
