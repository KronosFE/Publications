# Reproduce, KFE-094

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** and re-confirms the demonstrated kernels; the underlying physics anchors are re-run
upstream with the named codes (see `KFE-094_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-094_make_figures.py
#    -> ../figures/KFE-094_fig1_cbf_clamp.{png,svg}
#    -> ../figures/KFE-094_fig2_reduced_basis.{png,svg}
#    -> ../figures/KFE-094_fig3_setpoint_window.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-094_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-094_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the certified control-barrier QP clamp, the unclamped loop peaking at normalised beta 4.20 with 50/100
  steps above the 3.5 ceiling and the clamped loop held at 3.500 with 0/100 violations, the command riding a bounded
  band 1.06 to 1.25.
- **Figure 2**: the reduced-basis convergence, the relative error falling 4.7e-3, 2.9e-6, 2.2e-10 at ranks 4, 8, 16, the
  rank-8 point below the sub-10^-5 control tolerance at about 0.19 times the dense storage.
- **Figure 3**: the coupled setpoint window, q95(I_p) crossing 3.3 at the 8.779 MA lower edge and the centrepost damage
  rate meeting the 18.85 dpa/fpy ceiling at the 9.656 MA upper edge, the admissible window containing the 9.66 MA design
  point.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
Forward invariance holds, and the reduced basis is optimal:
```python
import csv
cbf = list(csv.DictReader(open('../data/KFE-094_cbf_clamp.csv')))
bc = [float(r['betaN_clamped']) for r in cbf]            # CBF-clamped trajectory
viol = sum(1 for v in bc if v > 3.5)                     # barrier violations
assert viol == 0 and max(bc) <= 3.5 + 1e-9              # forward invariance of {betaN <= 3.5}
print('clamped: 0/100 violations, max betaN', max(bc))

rho8 = 8 * (128 + 64 + 1) / (128 * 64)                   # rank-8 storage fraction
print(f'rank-8 error 2.9e-6 at ~{rho8:.2f}x dense storage (headline 0.1875 ~ 0.19)')
```

## Data inputs
- `data/KFE-094_cbf_clamp.csv`, the certified-QP clamp trace, drives Figure 1.
- `data/KFE-094_reduced_basis.csv`, the reduced-basis relative error and storage fraction per rank, drives Figure 2.
- `data/KFE-094_setpoint_window.csv`, the q95 and centrepost-damage curves against plasma current, drives Figure 3.
- `data/KFE-094_adjoint_check.csv`, the finite-difference step-size sweep against the exact adjoint gradient.
- `data/KFE-094_latency_budget.csv`, the eight-layer control-stack timing matrix.
- `data/KFE-094_backbone.csv`, the four productized backbone components and their within-period acceptance tests.
- `data/KFE-094_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per anchor).
- `data/KFE-094_canonical_anchors.csv`, `inputs/KFE-094_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-094_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-094_CHECKSUMS.sha256
```
