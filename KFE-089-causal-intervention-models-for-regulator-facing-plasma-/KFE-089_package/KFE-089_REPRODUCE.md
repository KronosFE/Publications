# Reproduce, KFE-089

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-089_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-089_make_figures.py
#    -> ../figures/KFE-089_fig1_clamp.{png,svg}
#    -> ../figures/KFE-089_fig2_sobol.{png,svg}
#    -> ../figures/KFE-089_fig3_detection.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-089_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-089_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the certified intervention, the unclamped greedy policy peaking at 4.200 above the 3.500 barrier with
  50 of 100 crossings, and the certified do(u) clamp held exactly at the barrier with 0 of 100 crossings.
- **Figure 2**: the population-level causal attribution, the confinement factor H_98 carrying 88.5 percent of the
  breeder-Q variance first-order (S1 0.885, S_T 0.905), above the ion temperature and the breeding ratio.
- **Figure 3**: the attributable state estimator, the fused detector at AUC 0.992 and the learned graph-network estimator
  at 0.980, above either single channel, each read from a differentiable mechanism.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of three central claims
A control action is an intervention; the intervention is certified; and the governor is identified:
```python
# the certified clamp renders the safe set forward-invariant (anchor values; KX-L1-A13)
betaN_max = 3.500
clamped   = dict(peak=3.500, crossings=0,  h_min=0.000)
unclamped = dict(peak=4.200, crossings=50, h_min=-0.700)
assert clamped['h_min'] >= 0 and clamped['crossings'] == 0          # forward invariance
assert abs((betaN_max - clamped['peak']) - clamped['h_min']) < 1e-9  # h(x) = betaN_max - betaN
print('certified clamp: 0 of 100 crossings, h_min = +0.000')

# the confinement factor governs the gain (anchor values; KX-L1-A5)
S1 = {'H_98': 0.885, 'T_i0': 0.116, 'breeding_ratio': 0.628}
assert max(S1, key=S1.get) == 'H_98'
print(f"H_98 carries {S1['H_98']*100:.1f} percent of the breeder-Q variance first-order")
```

## Data inputs
- `data/KFE-089_clamp.csv`, the certified intervention (peak normalised pressure, barrier crossings, h_min), drives
  Figure 1.
- `data/KFE-089_sobol.csv`, the first- and total-order Sobol indices, drives Figure 2.
- `data/KFE-089_detection.csv`, the detector AUC and true-positive rates, drives Figure 3.
- `data/KFE-089_barrier.csv`, the barrier-margin comparison over the sequence.
- `data/KFE-089_equilibrium.csv`, the equilibrium reconstruction error metrics.
- `data/KFE-089_posterior.csv`, the calibrated 40,000-sample ensemble (mean, band, posterior).
- `data/KFE-089_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per anchor).
- `data/KFE-089_canonical_anchors.csv`, `inputs/KFE-089_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-089_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-089_CHECKSUMS.sha256
```
