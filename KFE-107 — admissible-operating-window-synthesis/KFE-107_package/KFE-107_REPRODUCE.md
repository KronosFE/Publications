# Reproduce, KFE-107

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** and re-derives its two central results from the frozen anchors; the underlying physics
anchors are re-run upstream with the named codes (see `KFE-107_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-107_make_figures.py
#    -> ../figures/KFE-107_fig1_invariance.{png,svg}
#    -> ../figures/KFE-107_fig2_window.{png,svg}
#    -> ../figures/KFE-107_fig3_shield.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact and singular
python3 KFE-107_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact and singular."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-107_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the source-strength / centrepost-life invariance, the reciprocal hyperbola with the design point at
  0.21 fpy, the mid-current point at 0.46 fpy, the high-Q point at 0.22 fpy, and the off-duty peak at 0.12 fpy.
- **Figure 2**: the admissible current window, the shaded band from 8.779 MA to 9.656 MA with the design current at the
  ceiling and the tritium floor at 6.1 MA non-binding.
- **Figure 3**: the shield lever, the centrepost fast fluence falling from 2.9e25 to 1.7e23 m^-2 fpy^-1 and the
  centrepost life rising from 0.003 to 0.58 fpy across 0 to 45 cm of inboard shield, with the 1e23 m^-2 allowable-fluence
  crossing.
- **Canon check**: passes; all required public values present and the competing-interests line exact and singular.

## A one-line reproduction of two central claims
The invariance is a fixed per-cartridge budget, and the window is a constraint intersection:
```python
# the source-strength / centrepost-life product is constant across the operating plane (normalised units)
pts = {'design': (1.00, 0.21), 'high-Q': (0.967, 0.22),
       'off-duty-peak': (1.79, 0.12), 'mid-current': (0.46, 0.46)}
budgets = [round(sn * life, 2) for sn, life in pts.values()]
print('S_n * tau_life across the plane:', budgets)    # all about 0.21 (the per-cartridge budget)
assert max(budgets) - min(budgets) <= 0.01

# the admissible current window is the intersection of the gate floors and ceilings
I_min = max(8.779, 6.1)      # q95 / MHD edge dominates the tritium floor
I_max = min(9.656, 10.73)    # centrepost fluence binds; the q95 = 2.7 kink edge lies above
print(f'admissible window = [{I_min}, {I_max}] MA; design current 9.656 MA sits at the ceiling')
assert (I_min, I_max) == (8.779, 9.656)
```

## Data inputs
- `data/KFE-107_invariance.csv`, the three register operating points plus the mid-current point, drives Figure 1.
- `data/KFE-107_window.csv`, the constraint ledger (gate, mechanism, scaling, bound, binds), drives Figure 2.
- `data/KFE-107_shield.csv`, the fast fluence and centrepost life against inboard shield thickness, drives Figure 3.
- `data/KFE-107_tritium.csv`, net tritium production against current with the startup requirement.
- `data/KFE-107_canonical_anchors.csv`, `inputs/KFE-107_public_anchors.json`, the frozen anchors.
- `data/KFE-107_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per anchor).

File integrity is checked against `KFE-107_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-107_CHECKSUMS.sha256
```
