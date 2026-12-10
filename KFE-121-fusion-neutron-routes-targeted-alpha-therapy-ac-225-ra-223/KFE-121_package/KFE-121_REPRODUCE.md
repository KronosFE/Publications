# Reproduce, KFE-121

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The record
reproduces its **figures** from the public nuclear data in `data/`; the nuclear data themselves are the published public values,
cited to their libraries in `KFE-121_PROVENANCE.md`.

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
python3 KFE-121_make_figures.py
#    -> ../figures/KFE-121_fig1_xsec.{png,svg}
#    -> ../figures/KFE-121_fig2_branch.{png,svg}
#    -> ../figures/KFE-121_fig3_yield.{png,svg}

# 2) verify the paper holds the public canon + nuclear-data anchors and the competing-interests line is exact
python3 KFE-121_verify_canon.py
#    -> "OK: public anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-121_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the 226Ra(n,2n)225Ra excitation function rising from a threshold near 6.4 MeV to a broad maximum of order 2 b
  between 9 and 13 MeV, with the 14.1 MeV DT fusion neutron marked in the strong part of the curve.
- **Figure 2**: the spectrum fork, the (n,gamma) capture cross section falling from 12.8 b at thermal energies and the (n,2n)
  cross section rising from a 6.4 MeV threshold to about 2 b, with the thermal reactor region and the 14.1 MeV DT line marked.
- **Figure 3**: the conceptual 225Ra saturation activity against fast-neutron flux, of order 400 GBq per gram at a flux of order
  1e14, labelled as an order-of-magnitude estimate.
- **Canon check**: passes; all required public values present and the competing-interests line exact.

## A one-line reproduction of two central claims
The DT neutron clears the (n,2n) threshold, and the source strength follows from the public fusion power:
```python
# the DT fusion neutron energy is well above the 226Ra(n,2n)225Ra threshold (about 6.4 MeV)
E_DT_MeV, E_threshold_MeV = 14.1, 6.4
assert E_DT_MeV > E_threshold_MeV        # above threshold (TENDL-2021, JENDL-4.0)
print(f'DT neutron {E_DT_MeV} MeV is well above the (n,2n) threshold {E_threshold_MeV} MeV')

# the source strength follows from the public canon fusion power
P_fus_W, E_DT_J = 85.04e6, 17.59e6 * 1.602176634e-19   # 85.04 MW; 17.59 MeV per DT reaction
rate = P_fus_W / E_DT_J
print(f'order-of-magnitude source strength = {rate:.2e} neutrons/s  (order 3e19; public canon, not a measured yield)')
assert 2e19 < rate < 4e19
```

## Data inputs
- `data/KFE-121_xsec.csv`, the 226Ra(n,2n)225Ra excitation function, drives Figure 1.
- `data/KFE-121_branch.csv`, the (n,gamma) capture trend across the spectrum, drives Figure 2 with the excitation function.
- `data/KFE-121_yield.csv`, the conceptual 225Ra saturation activity against fast flux, drives Figure 3.
- `data/KFE-121_routes.csv`, the production routes and their impurity liabilities, drives Table 1.
- `data/KFE-121_decay.csv`, the actinium-225 and radium-223 decay chains.
- `data/KFE-121_canonical_anchors.csv`, `inputs/KFE-121_public_anchors.json`, the public canon and nuclear-data anchors.
- `data/KFE-121_gates.csv`/`.json`, the public results roster (established vs honest finding per row).

File integrity is checked against `KFE-121_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-121_CHECKSUMS.sha256
```
