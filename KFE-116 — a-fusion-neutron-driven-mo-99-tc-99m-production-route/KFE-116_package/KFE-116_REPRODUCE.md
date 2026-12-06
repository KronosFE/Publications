# Reproduce, KFE-116

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** from the public nuclear data in `data/`; the nuclear data themselves are the published
public values, cited to their libraries in `KFE-116_PROVENANCE.md`.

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
python3 KFE-116_make_figures.py
#    -> ../figures/KFE-116_fig1_xsec.{png,svg}
#    -> ../figures/KFE-116_fig2_routes.{png,svg}
#    -> ../figures/KFE-116_fig3_yield.{png,svg}

# 2) verify the paper holds the public canon + nuclear-data anchors and the competing-interests line is exact
python3 KFE-116_verify_canon.py
#    -> "OK: public anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-116_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the 100Mo(n,2n)99Mo excitation function rising from a threshold near 8.4 MeV to a broad peak of about 1.5 b at
  14 to 15 MeV, with the 14.1 MeV DT fusion neutron marked on the peak.
- **Figure 2**: the peak production cross section of the four direct routes on a logarithmic scale, the fusion (n,2n) route at
  about 1500 mb above the (p,2n) (280 mb), (gamma,n) (150 mb) and (n,gamma) (130 mb) routes.
- **Figure 3**: the conceptual saturation activity against fast-neutron flux, of order 1e3 Ci per 100 g at a flux of order
  1e14, labelled as an order-of-magnitude estimate.
- **Canon check**: passes; all required public values present and the competing-interests line exact.

## A one-line reproduction of two central claims
The DT neutron lands on the (n,2n) peak, and the source strength follows from the public fusion power:
```python
# the DT fusion neutron energy sits on the 100Mo(n,2n)99Mo cross-section peak (14 to 15 MeV)
E_DT_MeV = 14.1
assert 14.0 <= E_DT_MeV <= 15.0        # on the broad peak (ENDF/B-VIII.0, IRDFF-II)
print(f'DT neutron {E_DT_MeV} MeV is on the (n,2n) peak (about 1.5 b)')

# the source strength follows from the public canon fusion power
P_fus_W, E_DT_J = 85.04e6, 17.59e6 * 1.602176634e-19   # 85.04 MW; 17.59 MeV per DT reaction
rate = P_fus_W / E_DT_J
print(f'order-of-magnitude source strength = {rate:.2e} neutrons/s  (order 3e19; public canon, not a measured yield)')
assert 2e19 < rate < 4e19
```

## Data inputs
- `data/KFE-116_xsec.csv`, the 100Mo(n,2n)99Mo excitation function, drives Figure 1.
- `data/KFE-116_routes.csv`, the production routes and their peak cross sections, drives Figure 2 and Table 1.
- `data/KFE-116_yield.csv`, the conceptual saturation activity against fast flux, drives Figure 3.
- `data/KFE-116_decay.csv`, the molybdenum-99 / technetium-99m / technetium-99 decay chain.
- `data/KFE-116_canonical_anchors.csv`, `inputs/KFE-116_public_anchors.json`, the public canon and nuclear-data anchors.
- `data/KFE-116_gates.csv`/`.json`, the public results roster (established vs honest finding per row).

File integrity is checked against `KFE-116_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-116_CHECKSUMS.sha256
```
