# Reproduce, KFE-056

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying first-principles and continuum gates are re-run upstream with the
named codes (see `KFE-056_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-056_make_figures.py
#    -> ../figures/KFE-056_fig1_thermal.{png,svg}
#    -> ../figures/KFE-056_fig2_swelling.{png,svg}
#    -> ../figures/KFE-056_fig3_dbtt.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-056_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-056_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the thermal gate, a bar chart of peak RAFM structure temperature by coolant against the approximately
  550 C creep limit; the self-cooled lithium blanket at 516 C passes with a 34 C margin, the helium-cooled variant at
  712 C fails as configured.
- **Figure 2**: the DBTT recovery curve, the modelled ductile-brittle transition shift relative to its low-temperature
  saturation against irradiation temperature, flat below 350 C, rolling off through the recovery knee near 385 C, and
  small by the 516 C operating point.
- **Figure 3**: helium swelling against the concern band, a log bar chart of the Fe-9Cr structure (0.017 percent) and
  the tungsten armour (0.024 percent) at 226 appm He per full-power year, both two orders of magnitude below the 1 to 5
  percent concern band.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The thermal gate selects the self-cooled lithium blanket: the self-cooled case clears the creep limit with margin while
the helium-cooled case does not, as configured.
```python
import csv
rows = list(csv.DictReader(open('../data/KFE-056_thermal.csv')))
d = {r['coolant']: r for r in rows}
li = d['self-cooled lithium']
assert float(li['peak_temp_C']) < float(li['limit_C'])          # self-cooled lithium clears the creep limit
assert float(li['margin_C']) == 34                               # with a 34 C margin
he = [r for r in rows if r['verdict'] == 'fail'][0]
assert float(he['peak_temp_C']) > float(he['limit_C'])          # helium-cooled fails as configured
```

## Data inputs
- `data/KFE-056_thermal.csv`, the coolant-option peak structure temperatures and the creep limit, drives Figure 1.
- `data/KFE-056_dbtt.csv`, the modelled DBTT shift versus irradiation temperature, drives Figure 2.
- `data/KFE-056_swelling.csv`, the helium-driven swelling against the concern band, drives Figure 3.
- `data/KFE-056_gates.csv`/`.json`, the public RAFM qualification gate roster (verdict and domain per gate).
- `data/KFE-056_canonical_anchors.csv`, `inputs/KFE-056_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-056_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-056_CHECKSUMS.sha256
```
