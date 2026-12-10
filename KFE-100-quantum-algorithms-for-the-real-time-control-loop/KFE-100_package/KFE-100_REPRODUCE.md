# Reproduce, KFE-100

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics and quantum anchors are re-run upstream with the named codes
(see `KFE-100_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-100_make_figures.py
#    -> ../figures/KFE-100_fig1_qml_scaling.{png,svg}
#    -> ../figures/KFE-100_fig2_resource.{png,svg}
#    -> ../figures/KFE-100_fig3_advantage.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-100_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-100_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the measured no-advantage result, the quantum-ML classifier AUC falling from 0.817 at four qubits to
  0.691 at eight, and the fault-tolerant kernel evaluation 9 to 11 orders of magnitude slower than the classical route.
- **Figure 2**: the fault-tolerant resource estimates, the linear-kinetics band at 11 to 19 logical qubits, the
  six-dimensional kinetic case at about 44 logical qubits and about 19 days, and the alloy QPE reference at about 238
  logical qubits and about 12 days.
- **Figure 3**: the resource-honest advantage map, every stack element well above the advantage bar at ratio one, the
  quantum-ML surrogate the measured 9 to 11 orders and the three solver-class designs fault-tolerant estimates.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The quantum-ML surrogate degrades with scale, and no element clears the advantage bar:
```python
# the measured quantum-ML AUC degrades with scale (the honest no-advantage result)
auc = {4: 0.817, 8: 0.691}                 # frozen anchors (BR-SX-08)
assert auc[8] < auc[4]                      # discrimination falls as the feature space grows
print('AUC', auc[4], '->', auc[8], ': exponential kernel concentration, alpha about 0.14 per qubit')

# the full-field Grad-Shafranov solve is far outside the sub-millisecond loop budget
N_T, R_T, loop = 1e17, 1e8, 1e-3            # T-gates (KX-L3), optimistic throughput, loop budget (s)
t_wall = N_T / R_T                          # seconds for one solve
assert t_wall / loop > 1e9                  # twelve orders of magnitude outside the budget (ratio 1e12)
print(f'single GS solve = {t_wall:.0e} s vs a {loop:.0e} s loop: no advantage')
```

## Data inputs
- `data/KFE-100_qml.csv`, the measured quantum-ML AUC series and the derived concentration parameters, drives Figure 1.
- `data/KFE-100_resource.csv`, the fault-tolerant logical-qubit and runtime estimates, drives Figure 2.
- `data/KFE-100_advantage.csv`, the log-ten quantum-to-classical time ratios, drives Figure 3.
- `data/KFE-100_condition.csv`, the Grad-Shafranov condition number against grid resolution (kappa proportional to
  N_perp squared).
- `data/KFE-100_tgate.csv`, the absolute T-gate wall-clock against magic-state-factory throughput.
- `data/KFE-100_roadmap.csv`, the staged quantum roadmap aligned to the Kronos milestones.
- `data/KFE-100_gates.csv`/`.json`, the public roster of the four designed algorithms, the measured characterization, the
  resource rows, and the demonstrated sensor (verdict and domain per anchor).
- `data/KFE-100_canonical_anchors.csv`, `inputs/KFE-100_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-100_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-100_CHECKSUMS.sha256
```
