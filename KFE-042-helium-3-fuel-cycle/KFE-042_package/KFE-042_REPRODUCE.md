# Reproduce, KFE-042

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-042_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-042_make_figures.py
#    -> ../figures/KFE-042_fig1_closure_ladder.{png,svg}
#    -> ../figures/KFE-042_fig2_supply_demand_gap.{png,svg}
#    -> ../figures/KFE-042_fig3_decay_transient.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-042_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-042_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the closure ladder, 192 / 105 / 45 breeders per burner across TBR 1.186 / 1.34 / 1.80, with the
  per-unit equilibrium supply (0.89 / 1.62 / 3.82 kg/yr) printed on each bar.
- **Figure 2**: the supply-versus-demand gap on a log axis, the breeder in-vessel co-product (~0.15 kg/yr), the
  equilibrium decay supply (0.89 to 3.82 kg/yr) and the entire US national annual supply (~1.5 kg/yr) all far below
  one burner's net demand of 170.2 kg/fpy.
- **Figure 3**: the decay-reservoir charging transient, half of equilibrium at 12.3 yr, ninety percent at 40.9 yr,
  ninety-nine percent at 81.9 yr.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of the central claim
The closure ratio is just the net burner demand divided by the equilibrium decay supply, and the decay reservoir
charges on the tritium mean life:
```python
import math
NET_DEMAND = 170.2                       # kg-He3 per full-power year, one burner
for tbr, supply in ((1.186, 0.89), (1.34, 1.62), (1.80, 3.82)):
    print(tbr, round(NET_DEMAND / supply, 1), "breeders per burner")
# -> 1.186 191.2 ; 1.34 105.1 ; 1.80 44.6   (frozen BR-OUT-4 anchor 192 / 105 / 45)

LAM = math.log(2) / 12.32                # tritium decay constant, per year
for frac in (0.50, 0.90, 0.99):
    print(int(frac * 100), "% at", round(-math.log(1 - frac) / LAM, 1), "yr")
# -> 50 % at 12.3 yr ; 90 % at 40.9 yr ; 99 % at 81.9 yr
```

## Data inputs
- `data/KFE-042_closure.csv`, the closure ladder (TBR, supply, breeders per burner, t90, standing bank), drives Figure 1.
- `data/KFE-042_supply_demand.csv`, the per-unit sources and the burner demand, drives Figure 2.
- `data/KFE-042_decay.csv`, the charging-transient marker points (the script draws the smooth curve), drives Figure 3.
- `data/KFE-042_branch.csv`, the burner fusion-power branch ledger that sums to 4298.5 MW.
- `data/KFE-042_gates.csv`/`.json`, the public helium-3 supply-balance gate roster (verdict and domain per gate).
- `data/KFE-042_canonical_anchors.csv`, `inputs/KFE-042_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-042_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-042_CHECKSUMS.sha256
```
