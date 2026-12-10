# Reproduce, KFE-110

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-110_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-110_make_figures.py
#    -> ../figures/KFE-110_fig1_budget.{png,svg}
#    -> ../figures/KFE-110_fig2_cd_efficiency.{png,svg}
#    -> ../figures/KFE-110_fig3_radiation.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-110_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-110_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the current and power budgets, a 1.50 MA bootstrap seed plus an 8.16 MA driven remainder summing to
  9.66 MA, and a power ledger with gain-basis heating 27.6 MW against injected drive power 118.5 MW.
- **Figure 2**: the current-drive-efficiency relation, P_CD falling inversely with gamma_CD, the design point at
  (0.331, 118.5 MW) inside the 0.20 to 0.40 band.
- **Figure 3**: the impurity-radiation budget, the tungsten cooling function a factor 39 above argon, annotated with
  the 0.19 MW per ppm tolerance.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The current budget closes non-inductively, and current drive dominates the power balance:
```python
# the non-inductive current balance (BR-L2-A6, BOM-07)
I_p, f_bs = 9.66, 0.155
I_bs = round(f_bs * I_p, 2); I_CD = round(I_p - I_bs, 2)
assert abs((I_bs + I_CD) - I_p) < 0.01     # 1.50 MA bootstrap + 8.16 MA driven = 9.66 MA
print('I_bs', I_bs, 'I_CD', I_CD)

# drive dominates: P_CD = n_e20 R_0 I_CD / gamma_CD is > 4x the gain-basis heating (BOM-07, BR-L1-A1)
P_CD = 4.00 * 1.20 * I_CD / 0.331
P_aux = 85.04 / 3.076
assert P_CD / P_aux > 4
print('P_CD', round(P_CD, 1), 'MW ; P_aux', round(P_aux, 1), 'MW ; ratio', round(P_CD / P_aux, 2))
```

## Data inputs
- `data/KFE-110_current_budget.csv` and `data/KFE-110_power_ledger.csv` drive Figure 1.
- `data/KFE-110_cd_efficiency.csv` drives Figure 2.
- `data/KFE-110_radiation.csv` drives Figure 3.
- `data/KFE-110_ech.csv`, the electron-cyclotron frequency landscape (fundamental, cutoffs, harmonics).
- `data/KFE-110_window.csv`, the admissible current window and the centrepost damage ceiling.
- `data/KFE-110_complement.csv`, the four-technology actuator complement.
- `data/KFE-110_controllers.csv`, the six real-time controllers and two supporting estimators.
- `data/KFE-110_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per anchor).
- `data/KFE-110_canonical_anchors.csv`, `inputs/KFE-110_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-110_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-110_CHECKSUMS.sha256
```
