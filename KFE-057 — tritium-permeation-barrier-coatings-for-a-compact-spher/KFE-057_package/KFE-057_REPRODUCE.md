# Reproduce, KFE-057

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying finite-element permeation solve and the chemistry screen are run
upstream with the named codes (see `KFE-057_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-057_make_figures.py
#    -> ../figures/KFE-057_fig1_liquids.{png,svg}
#    -> ../figures/KFE-057_fig2_permeation.{png,svg}
#    -> ../figures/KFE-057_fig3_barriers.{png,svg}
#    -> ../figures/KFE-057_fig4_divertor.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-057_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-057_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the plasma-facing liquid, a bar chart of tritium-retention advantage over tin in decades of
  driving-pressure reduction, lithium at about 6.7 orders (selected), lead-lithium at about 2.1 (coolant/breeder), tin
  at the baseline (rejected).
- **Figure 2**: first-wall permeation, a bar chart of steady permeation flux for the operating gradient (5.16e14) and
  the three isothermal cases (all 6.00e14 on the diffusion-limited line), with the retained inventory labelled.
- **Figure 3**: the barrier ladder, a log-axis bar chart of permeation-reduction factor, alumina about 10^3 and erbia
  about 3x10^2 against the PRF about 2000 requirement, with TiC and TiN ranked below (illustrative).
- **Figure 4**: the exhaust co-benefit, a line of flowing-lithium handled heat flux rising with film velocity from 2.8
  to 6.7 MW per square metre, with the vapour-shield self-limit at 8 MW per square metre marked.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The first-wall permeation flux is diffusion-limited, so it is temperature-independent and the isothermal cases all
return the geometric value, while the operating gradient sits just below it:
```python
import csv
rows = list(csv.DictReader(open('../data/KFE-057_permeation.csv')))
iso = [float(r['permeation_flux_T_m2_s']) for r in rows if r['case'].startswith('isothermal')]
assert all(abs(f - 6.00e14) < 1e12 for f in iso)   # identical at 600, 700, 800 K
op = [float(r['permeation_flux_T_m2_s']) for r in rows if r['case'].startswith('operating')][0]
assert op < 6.00e14                                 # operating gradient just below the isothermal line
frac = op / 1e20                                    # fraction of the implanted flux phi = 1e20
assert 0.0050 <= frac <= 0.0060                      # 0.00052 to 0.00060 percent permeates
```

## Data inputs
- `data/KFE-057_liquids.csv`, the liquid-metal retention ranking, drives Figure 1.
- `data/KFE-057_permeation.csv`, the four permeation and retained-inventory cases, drives Figure 2.
- `data/KFE-057_barriers.csv`, the barrier permeation-reduction-factor ladder, drives Figure 3.
- `data/KFE-057_divertor.csv`, the flowing-lithium handled heat flux versus velocity, drives Figure 4.
- `data/KFE-057_gates.csv`/`.json`, the public tritium-permeation gate roster (verdict and domain per gate).
- `data/KFE-057_canonical_anchors.csv`, `inputs/KFE-057_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-057_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-057_CHECKSUMS.sha256
```
