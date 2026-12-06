# Reproduce, KFE-083

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-083_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-083_make_figures.py
#    -> ../figures/KFE-083_fig1_microstability.{png,svg}
#    -> ../figures/KFE-083_fig2_dec_dispatch.{png,svg}
#    -> ../figures/KFE-083_fig3_robustness.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-083_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-083_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the plug microstability window, the DCLC growth rate crossing zero at a warm-fill fraction of 5.9%,
  essentially at the 6.25% design target, with the AIC branch flat at gamma/omega_ci about 0.037 across the full fill
  range.
- **Figure 2**: the direct-converter dispatch, electric gain Q_E against converter efficiency eta_DEC, holding Q_E = 1.318 at the design-basis eta_DEC = 0.70 and reaching break-even Q_E = 1 at eta_DEC = 0.53, above the 0.49 floor.
- **Figure 3**: the global robustness, the 40,000-sample Monte-Carlo distribution of Q_E (mean 1.317, standard deviation
  0.14, P(Q_E > 1) = 1.0) and the design-plane driver ranking with the central-cell beta dominant at 0.93.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The burner reaches break-even (electric gain Q_E = 1) if the direct-converter efficiency degrades from the design-basis 0.70 to 0.53, since the first-order dispatch at fixed recirculation is Q_E = 1.318 * (eta_DEC / 0.70):
```python
eta_op, Q_E_op = 0.70, 1.318          # design-basis operating point (BU-L1-A10); 0.49 is the floor
eta_breakeven = eta_op / Q_E_op        # efficiency at which Q_E falls to 1
assert abs(eta_breakeven - 0.53) < 5e-3
print(f"break-even eta_DEC {eta_breakeven:.3f}  (Q_E = 1 at eta_DEC = 0.70 / 1.318)")
```

## Data inputs
- `data/KFE-083_microstability.csv`, the DCLC and AIC growth rates versus warm-fill fraction, drives Figure 1.
- `data/KFE-083_dec_dispatch.csv`, the electric gain versus converter efficiency, drives Figure 2.
- `data/KFE-083_uq_qe.csv` and `data/KFE-083_uq_drivers.csv`, the frozen Monte-Carlo summary and the driver ranking,
  drive Figure 3.
- `data/KFE-083_alpha_channeling.csv`, the recovered ion power versus antenna power, and `data/KFE-083_suite.csv`, the
  sixteen controllers, and `data/KFE-083_latency.csv`, the loop latency allocation, back the tables.
- `data/KFE-083_canonical_anchors.csv`, `inputs/KFE-083_public_anchors.json`, the frozen anchors.
- `data/KFE-083_gates.csv`/`.json`, the public gate roster (verdict and domain per gate).

File integrity is checked against `KFE-083_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-083_CHECKSUMS.sha256
```
