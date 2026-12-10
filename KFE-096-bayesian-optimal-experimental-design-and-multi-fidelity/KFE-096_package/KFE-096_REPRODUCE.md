# Reproduce, KFE-096

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** and re-confirms the demonstrated kernels; the underlying physics anchors are re-run
upstream with the named codes (see `KFE-096_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-096_make_figures.py
#    -> ../figures/KFE-096_fig1_bo_convergence.{png,svg}
#    -> ../figures/KFE-096_fig2_calibration_posterior.{png,svg}
#    -> ../figures/KFE-096_fig3_multifidelity_cost.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-096_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-096_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the surrogate-accelerated Bayesian optimisation, the sampled gain scattering across the envelope while
  the running best rises quickly and plateaus at the bound-limited edge optimum Q = 8.32, above the ratified operating
  anchor Q = 3.076.
- **Figure 2**: the calibration posterior, p(H_98 | data) sharpened well inside the uniform prior and bracketing the
  truth H_98 = 1.0, returning H_98 = 1.007 +/- 0.030 with an effective sample size of 26 of 200.
- **Figure 3**: the multi-fidelity cost study, the fused reduced-order-plus-gyrokinetic search reaching the target
  optimum Q = 8.32 at a small fraction of the single-fidelity high-fidelity spend.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The anchor is reproduced and the calibration is self-quantifying:
```python
import csv, math
bo = list(csv.DictReader(open('../data/KFE-096_bo_convergence.csv')))
best = max(float(r['running_best']) for r in bo)
assert abs(best - 8.32) < 1e-6                           # running best reaches the bound-limited edge optimum
print('running best (bound-limited edge optimum) Q =', best)

cal = list(csv.DictReader(open('../data/KFE-096_calibration.csv')))
dx = float(cal[1]['H98']) - float(cal[0]['H98'])
mean = sum(float(r['H98']) * float(r['posterior_density']) for r in cal) * dx
var = sum((float(r['H98']) - mean) ** 2 * float(r['posterior_density']) for r in cal) * dx
print(f'posterior H_98 = {mean:.3f} +/- {math.sqrt(var):.3f} (headline 1.007 +/- 0.030)')
```

## Data inputs
- `data/KFE-096_bo_convergence.csv`, the per-evaluation sampled gain and running best, drives Figure 1.
- `data/KFE-096_calibration.csv`, the H_98 prior and posterior densities, drives Figure 2.
- `data/KFE-096_multifidelity.csv`, best gain against cumulative high-fidelity-equivalent cost, drives Figure 3.
- `data/KFE-096_oed_vs_random.csv`, the OED-versus-random running-best ensemble with 10 to 90th-percentile bands.
- `data/KFE-096_calibration_noise.csv`, the posterior standard deviation and effective sample size against noise.
- `data/KFE-096_burner_transfer.csv`, the burner running-best engineering gain over 40 initial plus 160 EI evaluations.
- `data/KFE-096_architecture.csv`, the demonstrated kernel and the two layers built to it, each with its acceptance test.
- `data/KFE-096_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per anchor).
- `data/KFE-096_canonical_anchors.csv`, `inputs/KFE-096_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-096_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-096_CHECKSUMS.sha256
```
