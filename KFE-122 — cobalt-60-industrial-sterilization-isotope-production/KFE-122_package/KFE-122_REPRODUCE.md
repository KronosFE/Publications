# Reproduce, KFE-122

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** from the public nuclear data in `data/`; the nuclear data themselves are the published
public values, cited to their libraries in `KFE-122_PROVENANCE.md`.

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
python3 KFE-122_make_figures.py
#    -> ../figures/KFE-122_fig1_xsec.{png,svg}
#    -> ../figures/KFE-122_fig2_routes.{png,svg}
#    -> ../figures/KFE-122_fig3_buildup.{png,svg}

# 2) verify the paper holds the public canon + nuclear-data anchors and the competing-interests line is exact
python3 KFE-122_verify_canon.py
#    -> "OK: public anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-122_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the 59Co(n,gamma)60Co excitation function on log-log axes, highest at thermal energy (about 37.2 b) and
  falling to of order 1 mb at 14 MeV, with the moderated-field band and the 14.1 MeV DT line marked near the bottom.
- **Figure 2**: the thermal capture cross section of the capture-made industrial radionuclides on a logarithmic scale,
  191Ir(n,gamma)192Ir about 954 b, 169Tm(n,gamma)170Tm about 105 b, 74Se(n,gamma)75Se about 52 b and 59Co(n,gamma)60Co
  about 37.2 b.
- **Figure 3**: the conceptual cobalt-60 specific activity against irradiation time at two moderated fluxes, of order
  200 Ci/g at two years at a flux of order 1e14, well below the carrier-free ceiling of about 1130 Ci/g.
- **Canon check**: passes; all required public values present and the competing-interests line exact.

## A one-line reproduction of two central claims
Cobalt-60 is a thermal-capture product, and the source strength follows from the public fusion power:
```python
# 59Co(n,gamma)60Co is strong at thermal energy and weak at 14 MeV: the field must be moderated
sigma_thermal_b, sigma_14MeV_b = 37.2, 0.0012      # ENDF/B-VIII.0; Mughabghab
assert sigma_thermal_b / sigma_14MeV_b > 1e4       # about four orders of magnitude
print('cobalt-60 is a thermal-capture product; the fusion field must be moderated')

# the source strength follows from the public canon fusion power
P_fus_W, E_DT_J = 85.04e6, 17.59e6 * 1.602176634e-19   # 85.04 MW; 17.59 MeV per DT reaction
rate = P_fus_W / E_DT_J
print(f'order-of-magnitude source strength = {rate:.2e} neutrons/s  (order 3e19; public canon, not a measured yield)')
assert 2e19 < rate < 4e19
```

## Data inputs
- `data/KFE-122_xsec.csv`, the 59Co(n,gamma)60Co excitation function, drives Figure 1.
- `data/KFE-122_routes.csv`, the capture-made industrial radionuclides and their thermal cross sections, drives Figure 2 and
  Table 1.
- `data/KFE-122_buildup.csv`, the conceptual specific activity against irradiation time, drives Figure 3.
- `data/KFE-122_decay.csv`, the cobalt-60 to nickel-60 decay scheme.
- `data/KFE-122_canonical_anchors.csv`, `inputs/KFE-122_public_anchors.json`, the public canon and nuclear-data anchors.
- `data/KFE-122_gates.csv`/`.json`, the public results roster (established vs honest finding per row).

File integrity is checked against `KFE-122_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-122_CHECKSUMS.sha256
```
