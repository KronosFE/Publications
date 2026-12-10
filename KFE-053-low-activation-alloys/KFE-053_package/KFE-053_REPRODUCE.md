# Reproduce, KFE-053

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying first-principles gates are re-run upstream with the named codes
(see `KFE-053_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-053_make_figures.py
#    -> ../figures/KFE-053_fig1_formation.{png,svg}
#    -> ../figures/KFE-053_fig2_gibbs.{png,svg}
#    -> ../figures/KFE-053_fig3_activation.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-053_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-053_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the near-neutral formation-energy family, a bar chart of DFT formation energy per atom for the seven
  DFT-confirmed leads (equiatomic HEA +0.003, first wall +0.007, divertor +0.015, blanket +0.021, Ta-free -0.002 to
  -0.015), all within the thermal band, with the refuted -0.172 eV/atom value marked off the family.
- **Figure 2**: the enthalpy-entropy decomposition, a grouped bar chart of the formation energy, the entropy term
  -T dS_mix at 1000 K, and their sum the Gibbs mixing free energy, which is negative (-0.11 to -0.12 eV/atom) for
  every lead.
- **Figure 3**: the activation clearance ladder, a log decay of specific activity against time, the entropy-stabilized
  HEA family crossing intermediate-level to low-level waste near ten years and low-level to clearance near one hundred
  years, against a niobium and zirconium bearing reference that stays intermediate-level.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
Once the ideal configurational mixing entropy is included, every near-neutral lead has a negative Gibbs mixing free
energy at 1000 K, so the disordered solid solution is the free-energy-preferred state:
```python
import csv
rows = list(csv.DictReader(open('../data/KFE-053_leads.csv')))
dg = [float(r['dG_mix_eV_per_atom_1000K']) for r in rows]
assert all(g < 0 for g in dg)                 # every lead negative
assert -0.124 <= min(dg) and max(dg) <= -0.107 # the -0.11 to -0.12 eV/atom band
vec = [float(r['VEC']) for r in rows]
assert max(vec) < 6.87                          # all inside the single-BCC window
```

## Data inputs
- `data/KFE-053_leads.csv`, the seven DFT-confirmed leads (formation energy, VEC, entropy, Gibbs), drives Figures 1 and 2.
- `data/KFE-053_activation.csv`, the illustrative specific-activity decay with the frozen class-crossing anchors, drives Figure 3.
- `data/KFE-053_gates.csv`/`.json`, the public low-activation-alloy gate roster (verdict and domain per gate).
- `data/KFE-053_canonical_anchors.csv`, `inputs/KFE-053_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-053_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-053_CHECKSUMS.sha256
```
