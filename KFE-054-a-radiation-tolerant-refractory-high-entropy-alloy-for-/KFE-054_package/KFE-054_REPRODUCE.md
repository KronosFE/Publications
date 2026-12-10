# Reproduce, KFE-054

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-054_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-054_make_figures.py
#    -> ../figures/KFE-054_fig1_formation.{png,svg}
#    -> ../figures/KFE-054_fig2_omega.{png,svg}
#    -> ../figures/KFE-054_fig3_swelling.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-054_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-054_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the refractory HEA family, a diverging bar chart of DFT formation energy for the seven family members,
  all inside the near-neutral band |dHf| < 0.025 eV/atom, the chromium-free W-Ta-V-Ti flagship at +0.003 eV/atom.
- **Figure 2**: the entropy-stabilization ladder, a log bar chart of Omega for the four enthalpy-positive members
  (flagship 111, first-wall 52, divertor 24, blanket 18), all above the Omega = 1.1 single-phase threshold.
- **Figure 3**: helium-bubble swelling, a log bar chart of volumetric swelling (tungsten 0.024%, Fe-9Cr 0.017%) far
  below the 1 to 5 percent plasma-facing limit.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The flagship enthalpy is near-neutral, so the entropy-stabilization ratio is far above threshold and the single phase
is favoured:
```python
Tm = 2777.0            # K, flagship melting point
dSmix = 11.53          # J/mol/K, R ln4 for the equiatomic quaternary
dHf_eV = 0.003         # eV/atom, DFT formation energy
eV_per_atom_to_J_per_mol = 96485.0
Omega = (Tm * dSmix) / abs(dHf_eV * eV_per_atom_to_J_per_mol)
assert Omega > 1.1          # single-phase solid solution favoured
assert round(Omega) >= 100  # two orders of magnitude above threshold
```

## Data inputs
- `data/KFE-054_family.csv`, the seven-member family (composition, formation energy, stability descriptors), drives Figure 1.
- `data/KFE-054_omega.csv`, the entropy-stabilization ratio by member, drives Figure 2.
- `data/KFE-054_swelling.csv`, the helium-bubble swelling by material, drives Figure 3.
- `data/KFE-054_displacement.csv`, `data/KFE-054_activation.csv`, the displacement counts and activation ladder.
- `data/KFE-054_gates.csv`/`.json`, the public alloy gate roster (verdict and domain per gate).
- `data/KFE-054_canonical_anchors.csv`, `inputs/KFE-054_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-054_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-054_CHECKSUMS.sha256
```
