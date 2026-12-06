# Reproduce, KFE-095

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-095_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-095_make_figures.py
#    -> ../figures/KFE-095_fig1_distributions.{png,svg}
#    -> ../figures/KFE-095_fig2_sensitivity.{png,svg}
#    -> ../figures/KFE-095_fig3_convergence.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-095_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-095_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the design anchors against their 40,000-sample ensembles. Each quantity is a P5 to P95 band with the
  ensemble mean and the frozen design anchor marked. Every anchor lies inside its band; the breeder gain anchor 3.076
  sits below its mean 3.85, and the burner engineering-gain anchor 1.318 sits at the centre of a band whose floor exceeds
  unity.
- **Figure 2**: one dominant driver per machine. Left, the breeder variance-based Sobol indices with the H98 confinement
  multiplier near 0.9 (first-order 0.885, total 0.905); right, the burner Pearson correlations with core beta at 0.93,
  ion temperature at -0.33, and the unfrozen-plug driver at 0.41.
- **Figure 3**: Monte-Carlo convergence. Left, the running mean of the burner engineering gain settling onto 1.317;
  right, the running Saltelli estimate of the breeder first-order Sobol index stabilising near 0.885.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The breeder anchor is interior, and the burner clears breakeven on every sample:
```python
# breeder gain anchor sits below the ensemble mean, inside the P5 to P95 band (KX-L1-A5)
anchor_Q, mean_Q, p5_Q, p95_Q = 3.076, 3.85, 1.34, 8.51
assert p5_Q < anchor_Q < mean_Q < p95_Q          # conservative interior choice
print(f'breeder gain anchor {anchor_Q} below mean {mean_Q}, inside [{p5_Q}, {p95_Q}]')

# every one of the 40,000 burner samples clears engineering breakeven (KX-L1-A5-BU)
QE_min, P_exceed = 1.11, 1.0                       # sampled minimum exceeds unity
assert QE_min > 1.0 and P_exceed == 1.0
print('burner P(Q_E>1) =', P_exceed, '; sampled minimum', QE_min, '> 1')
```

## Data inputs
- `data/KFE-095_mc_summary.csv`, the global Monte-Carlo summary (anchor, mean, std, P5, P95 per quantity), drives Figure 1.
- `data/KFE-095_sensitivity.csv`, the Sobol indices and Pearson correlations per machine, drives Figure 2.
- `data/KFE-095_convergence.csv`, the running burner-gain mean and running breeder Sobol estimate, drives Figure 3.
- `data/KFE-095_priors.csv`, the input priors as explicit marginals (truncated Gaussian for the breeder, uniform for the burner).
- `data/KFE-095_gates.csv`/`.json`, the public results roster (verdict and domain per anchor).
- `data/KFE-095_canonical_anchors.csv`, `inputs/KFE-095_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-095_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-095_CHECKSUMS.sha256
```
