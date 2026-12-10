# Reproduce, KFE-073

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying facility anchors are produced upstream with the named models (see
`KFE-073_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate all four figures from data/
python3 KFE-073_make_figures.py
#    -> ../figures/KFE-073_fig1_tieriv.{png,svg}
#    -> ../figures/KFE-073_fig2_btm.{png,svg}
#    -> ../figures/KFE-073_fig3_pue.{png,svg}
#    -> ../figures/KFE-073_fig4_wasteheat.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-073_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-073_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: Tier-IV attainment probability, a baseline N+1 fleet clearing 99.995 percent only 13 percent of the
  time against an N+2 fleet at 0.77 and a high-reliability module at 0.85.
- **Figure 2**: behind-the-meter versus grid-tied dispatch, delivered availability 98.5 against 92.2 percent and
  time-to-power 30 against 78 months.
- **Figure 3**: the PUE pathway as a waterfall from 1.35 to 1.17 (levers -0.05, -0.07, -0.04, -0.02), with the
  energy-reuse effectiveness 0.92.
- **Figure 4**: waste-heat reuse, electric cooling cut from 16.7 to 1.5 MWe and the heat-pump coefficient against the
  capture temperature reaching 8.7 at 55 C.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The fleet availability is a k-out-of-M reliability, and the baseline N+1 fleet of 0.995-availability modules sits just
short of Tier-IV, which is why the design specifies a longer MTBF or a second spare:
```python
from math import comb
N = 6                                           # carrying modules
a = 0.995                                        # per-module availability (2000-hour MTBF, ~10-hour repair)
def Asys(a, r):
    M = N + r
    return sum(comb(M, k) * a**k * (1 - a)**(M - k) for k in range(N, M + 1))
assert round((1 - Asys(a, 1)) * 525600, 0) == 271     # N+1 downtime ~271 min/yr, i.e. ~99.948% (short of 99.995%)
assert (1 - Asys(a, 2)) * 525600 < 26.3               # N+2 clears the Tier-IV budget of ~26.3 min/yr
```

## Data inputs
- `data/KFE-073_sla.csv`, the service-level targets and allowed downtime.
- `data/KFE-073_tier_iv.csv`, the Monte-Carlo Tier-IV attainment per configuration, drives Figure 1.
- `data/KFE-073_availability.csv`, the k-out-of-M fleet downtime curve against per-module availability.
- `data/KFE-073_btm.csv`, the behind-the-meter versus grid-tied comparison, drives Figure 2.
- `data/KFE-073_pue_lever.csv`, the PUE lever stack, drives Figure 3.
- `data/KFE-073_cop_model.csv`, `data/KFE-073_wasteheat.csv`, the heat-pump COP model and the absorption-cooling and
  reuse balances, drive Figure 4.
- `data/KFE-073_capacity_factor.csv`, `data/KFE-073_maintenance.csv`, the firming and maintenance comparisons.
- `data/KFE-073_gates.csv`/`.json`, the public facility anchor roster (verdict and domain per anchor).
- `data/KFE-073_canonical_anchors.csv`, `inputs/KFE-073_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-073_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-073_CHECKSUMS.sha256
```
