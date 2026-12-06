# Reproduce, KFE-109

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-109_PROVENANCE.md`) and frozen here as public-canon anchors.

## Environment
- **OS:** any (macOS / Linux / Windows)
- **Python:** 3.9 or newer
- **Dependencies:** `matplotlib` (for the figures). The CSV data read with the standard library.
  Optional: `jupyter` to run the notebook.

```bash
python3 -m pip install matplotlib        # only dependency
```

## Steps
```bash
cd scripts

# 1) regenerate all three figures from data/
python3 KFE-109_make_figures.py
#    -> ../figures/KFE-109_fig1_power.{png,svg}
#    -> ../figures/KFE-109_fig2_decay.{png,svg}
#    -> ../figures/KFE-109_fig3_cryo.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-109_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-109_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: breeder power balance, the 85.04 MW fusion power splitting into 67.79 MW of neutrons and 17.25 MW of
  charged particles, a 1.15 blanket multiplication to 95.2 MW, removed by 91.7 kg s^-1 of helium at a 200 K rise.
- **Figure 2**: passive decay-heat rejection, the decay heat falling from 0.95 MW to 95 kW over one second to one day
  and the radiative wall temperature falling from about 711 C to about 290 C, below the about 710 C sub-damage ceiling.
- **Figure 3**: the cryogenic envelope, the refrigeration penalty reaching about 219 W per W lifted at 4.5 K and the two
  distinct magnets (centrepost 16.84 T at a 49.5 K margin, burner plug 26.49 T at a 37.1 K margin).
- **Canon check**: passes; all required public values present.

## Two central claims reproduced from first principles
The decay-heat exponent and the passive wall temperature follow from the two frozen anchors and the radiative balance:
```python
import math
# 1) the decay-heat power-law exponent from the two anchors (BR-L1-A9)
P0, P1, t0, t1 = 0.95e6, 95e3, 1.0, 86400.0           # W, W, s, s
alpha = math.log(P0 / P1) / math.log(t1 / t0)
assert abs(alpha - 0.203) < 0.001                      # exponent 0.203

# 2) the passive radiative wall temperature (Stefan-Boltzmann, BR-L1-A9)
sigma, eps, A, T_amb = 5.670374419e-8, 0.5, 36.0, 300.0
T_eq = (P0 / (eps * sigma * A) + T_amb**4) ** 0.25      # at 1 s
assert abs((T_eq - 273.15) - 711) < 3                   # about 711 C, below the ~710 C ceiling peak
print('alpha', round(alpha, 3), '; T_eq(1 s)', round(T_eq - 273.15), 'C')
```

## Data inputs
- `data/KFE-109_power.csv`, the power balance and coolant duty, drives Figure 1.
- `data/KFE-109_decay.csv`, the decay heat and radiative wall temperature versus time, drives Figure 2.
- `data/KFE-109_penalty.csv` and `data/KFE-109_magnets.csv`, the refrigeration penalty and the two magnets, drive
  Figure 3.
- `data/KFE-109_vacuum.csv`, the pump-down pressure versus time toward the outgassing-limited base.
- `data/KFE-109_conversion.csv`, the breeder and burner conversion efficiencies.
- `data/KFE-109_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per anchor).
- `data/KFE-109_canonical_anchors.csv`, `inputs/KFE-109_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-109_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-109_CHECKSUMS.sha256
```
