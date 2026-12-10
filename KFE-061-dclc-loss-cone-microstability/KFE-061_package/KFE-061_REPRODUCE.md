# Reproduce, KFE-061

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-061_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-061_make_figures.py
#    -> ../figures/KFE-061_fig1_boundary.{png,svg}
#    -> ../figures/KFE-061_fig2_aic.{png,svg}
#    -> ../figures/KFE-061_fig3_stabilizer.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-061_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-061_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the DCLC stabilization boundary, the critical warm-ion fraction f_crit against the plug-edge gradient
  scale L_n/ρ_i; the boundary rises steeply as the gradient steepens, and the design 6.25% warm fill sits on the knee at
  L_n/ρ_i 25.3 (a stable region above, a DCLC-unstable region below).
- **Figure 2**: the residual-AIC sweep, DCLC growth collapsing to zero as the warm fraction approaches f_crit while the
  AIC branch stays flat at γ/Ω_ci about 0.037 across the whole warm-fraction window.
- **Figure 3**: the energetic-stabilizer quench, γ/Ω_ci falling 0.037 → 0.024 → 0.011 → suppressed and the saturated
  amplitude falling from 145× to 3× the thermal level as the stabilizer fraction rises to 0.45.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The design warm fill is 6.25% (= 1/16). Reading the published boundary f_crit(L_n/ρ_i), the design fill crosses γ = 0
where f_crit = 6.25%, which the frozen scan places at the knee L_n/ρ_i = 25.3:
```python
f_design = 6.25
# the two boundary points bracketing the design fill
x0, y0 = 25.0, 6.37      # L_n/rho_i = 25, f_crit 6.37%
x1, y1 = 26.0, 5.96      # L_n/rho_i = 26, f_crit 5.96%
knee = x0 + (f_design - y0) * (x1 - x0) / (y1 - y0)
assert round(knee, 1) == 25.3        # the 6.25% design fill sits on the knee
```

## Data inputs
- `data/KFE-061_boundary.csv`, the DCLC marginal-stability boundary (f_crit and bare / design-fill growth vs gradient),
  drives Figure 1.
- `data/KFE-061_aic.csv`, the residual-AIC sweep (DCLC and AIC growth vs warm fill), drives Figure 2.
- `data/KFE-061_stabilizer.csv`, the energetic-stabilizer quench of the AIC residual, drives Figure 3.
- `data/KFE-061_canonical_anchors.csv`, `inputs/KFE-061_public_anchors.json`, the frozen plug operating point and
  anchors.
- `data/KFE-061_verification.csv`, the convergence and cross-code verification ledger.
- `data/KFE-061_gates.csv`/`.json`, the public plug-microstability gate roster (verdict and domain per gate).

File integrity is checked against `KFE-061_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-061_CHECKSUMS.sha256
```
