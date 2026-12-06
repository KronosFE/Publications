# Reproduce, KFE-055

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures** and the **formation-energy arithmetic**; the underlying first-principles gates
are re-run upstream with the named codes (see `KFE-055_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-055_make_figures.py
#    -> ../figures/KFE-055_fig1_formation.{png,svg}
#    -> ../figures/KFE-055_fig2_gibbs.{png,svg}
#    -> ../figures/KFE-055_fig3_activation.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-055_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-055_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: removing tantalum costs no stability, a bar chart of DFT formation energy per atom for the three
  Ta-free members (divertor and first wall -0.002, DEC electrode -0.015) and their Ta-bearing analogues (first wall
  +0.007, divertor +0.015), with the equiatomic HEA +0.003 and the blanket quinary +0.021 as references; paired arrows
  mark the no-penalty margins -0.009 and -0.017 eV/atom.
- **Figure 2**: the enthalpy-entropy decomposition, a grouped bar chart of the formation energy, the entropy term
  -T dS_mix at 1000 K, and their sum the Gibbs mixing free energy, which is negative for every member; the entropy term
  (-0.08 to -0.11 eV/atom) dwarfs the few-meV enthalpy.
- **Figure 3**: the activation motivation, a log decay of specific activity against time, the tantalum-bearing analogue
  carrying a contact-dose shoulder through the tantalum-182 pathway that the tantalum-free family removes by
  construction.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of the central claim
Removing tantalum costs no stability: each tantalum-free member sits at or below its tantalum-bearing analogue of the
same duty.
```python
import csv
rows = list(csv.DictReader(open('../data/KFE-055_leads.csv')))
ef = {r['role']: float(r['Ef_eV_per_atom']) for r in rows}
assert ef['divertor (Ta-free)']   <= ef['divertor (Ta-bearing)']    # -0.002 <= +0.015
assert ef['first wall (Ta-free)'] <= ef['first wall (Ta-bearing)']  # -0.002 <= +0.007
# and every Ta-free member has a negative Gibbs mixing free energy at 1000 K
dg = [float(r['dG_mix_eV_per_atom_1000K']) for r in rows if r['family'] == 'Ta-free']
assert all(g < 0 for g in dg)
```

## Data inputs
- `data/KFE-055_leads.csv`, the three Ta-free family members and their Ta-bearing analogues (formation energy, cell
  energy, VEC, entropy, Gibbs), drives Figures 1 and 2.
- `data/KFE-055_references.csv`, the common BCC elemental references, the chromium cross-check, and the DEC-electrode
  formation-energy arithmetic.
- `data/KFE-055_activation.csv`, the illustrative specific-activity decay for the Ta-free family and a Ta-bearing
  analogue, drives Figure 3.
- `data/KFE-055_gates.csv`/`.json`, the public tantalum-free family gate roster (verdict and domain per gate).
- `data/KFE-055_canonical_anchors.csv`, `inputs/KFE-055_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-055_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-055_CHECKSUMS.sha256
```
