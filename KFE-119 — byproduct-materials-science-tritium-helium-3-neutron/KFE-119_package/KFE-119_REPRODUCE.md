# Reproduce, KFE-119

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** from the public nuclear data in `data/`; the nuclear data themselves are the published
public values, cited to their libraries in `KFE-119_PROVENANCE.md`.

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
python3 KFE-119_make_figures.py
#    -> ../figures/KFE-119_fig1_xsec.{png,svg}
#    -> ../figures/KFE-119_fig3_ingrowth.{png,svg}
#    -> ../figures/KFE-119_fig2_budget.{png,svg}

# 2) verify the paper holds the public canon + nuclear-data anchors and the competing-interests line is exact
python3 KFE-119_verify_canon.py
#    -> "OK: public anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-119_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the 6Li(n,alpha)T and 3He(n,p)T 1/v cross sections, about 940 b and 5330 b at thermal energy, falling toward
  the fast region with a 6Li resonance near 240 keV, and 7Li(n,n'alpha)T rising from a 2.47 MeV threshold to about 0.3 b near
  the 14.1 MeV DT line.
- **Figure 2**: the schematic neutron-economy budget, one source neutron lifted by multiplication and drawn down by parasitic
  absorption and leakage to a net breeding ratio, with the self-sufficiency floor at one and the required margin band 1.05 to
  1.15 (illustrative, not a Kronos value).
- **Figure 3**: tritium decay and helium-3 ingrowth of a held inventory, crossing at 50 percent after the 12.32 yr half-life
  and reaching about 94 percent helium-3 by fifty years.
- **Canon check**: passes; all required public values present and the competing-interests line exact.

## A one-line reproduction of two central claims
The source strength follows from the public fusion power, and the held-inventory decay follows from the public half-life:
```python
import math
# order-of-magnitude source strength from the public canon fusion power
P_fus_W, E_DT_J = 85.04e6, 17.59e6 * 1.602176634e-19   # 85.04 MW; 17.59 MeV per DT reaction
rate = P_fus_W / E_DT_J
print(f'order-of-magnitude source strength = {rate:.2e} neutrons/s  (order 3e19; public canon, not a measured yield)')
assert 2e19 < rate < 4e19

# a held tritium inventory converts to helium-3 at about 5.5 percent per year (public 12.32 yr half-life)
t_half = 12.32                                   # years (NNDC / DDEP / NIST)
lam = math.log(2) / t_half
frac_first_year = 1 - math.exp(-lam)
print(f'fraction of a held tritium inventory that becomes helium-3 in one year = {100*frac_first_year:.1f}%  (about 5.5%)')
assert 0.05 < frac_first_year < 0.06
```

## Data inputs
- `data/KFE-119_xsec.csv`, the 6Li(n,alpha)T, 7Li(n,n'alpha)T and 3He(n,p)T cross sections, drives Figure 1.
- `data/KFE-119_budget.csv`, the conceptual neutron-economy budget per source neutron, drives Figure 2.
- `data/KFE-119_ingrowth.csv`, the tritium decay and helium-3 ingrowth of a held inventory, drives Figure 3.
- `data/KFE-119_decay.csv`, the tritium and helium-3 decay data.
- `data/KFE-119_canonical_anchors.csv`, `inputs/KFE-119_public_anchors.json`, the public canon and nuclear-data anchors.
- `data/KFE-119_gates.csv`/`.json`, the public results roster (established vs honest finding per row).

File integrity is checked against `KFE-119_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-119_CHECKSUMS.sha256
```
