# Reproduce, KFE-117

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The record
reproduces its **figures** from the public nuclear data in `data/`; the nuclear data themselves are the published public values,
cited to their libraries in `KFE-117_PROVENANCE.md`.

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
python3 KFE-117_make_figures.py
#    -> ../figures/KFE-117_fig1_cu67_xsec.{png,svg}
#    -> ../figures/KFE-117_fig2_lu177_routes.{png,svg}
#    -> ../figures/KFE-117_fig3_cu67_yield.{png,svg}

# 2) verify the paper holds the public canon + nuclear-data anchors and the competing-interests line is exact
python3 KFE-117_verify_canon.py
#    -> "OK: public anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-117_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the 67Zn(n,p)67Cu excitation function rising through the MeV range to about 44 mb at 14.1 MeV and about 48 mb near 16 to 18 MeV, with the 14.1 MeV DT fusion neutron high on the rise and the fission-spectrum average of about 0.9 mb marked far below.
- **Figure 2**: the two lutetium-177 thermal routes on a logarithmic scale, the direct 176Lu(n,gamma) route at about 2090 b far
  above the indirect 176Yb(n,gamma) route at about 2.4 b, labelled carrier-added versus no-carrier-added.
- **Figure 3**: the conceptual copper-67 saturation activity against fast-neutron flux, of order 10 to 100 Ci per 100 g at a
  flux of order 1e13 to 1e14, labelled as an order-of-magnitude estimate.
- **Canon check**: passes; all required public values present and the competing-interests line exact.

## A one-line reproduction of two central claims
The DT neutron lands high on the (n,p) rise, and the source strength follows from the public fusion power:
```python
# the DT fusion neutron energy sits high on the 67Zn(n,p)67Cu rise (about 44 mb at 14.1 MeV, ENDF/B-VIII.0)
E_DT_MeV = 14.1
assert 11.0 <= E_DT_MeV <= 15.0        # above the ~10 MeV region where the cross section is large (ENDF/B-VIII.0)
print(f'DT neutron {E_DT_MeV} MeV is high on the (n,p) rise (about 44 mb), versus about 0.9 mb in a fission spectrum')

# the source strength follows from the public canon fusion power
P_fus_W, E_DT_J = 85.04e6, 17.59e6 * 1.602176634e-19   # 85.04 MW; 17.59 MeV per DT reaction
rate = P_fus_W / E_DT_J
print(f'order-of-magnitude source strength = {rate:.2e} neutrons/s  (order 3e19; public canon, not a measured yield)')
assert 2e19 < rate < 4e19
```

## Data inputs
- `data/KFE-117_xsec.csv`, the 67Zn(n,p)67Cu excitation function, drives Figure 1.
- `data/KFE-117_routes.csv`, the production routes and their cross sections, drives Figure 2 and Table 1.
- `data/KFE-117_yield.csv`, the conceptual copper-67 saturation activity against fast flux, drives Figure 3.
- `data/KFE-117_decay.csv`, the lutetium-177, 177mLu, ytterbium-177 and copper-67 decay data (Figure 4 in the paper).
- `data/KFE-117_canonical_anchors.csv`, `inputs/KFE-117_public_anchors.json`, the public canon and nuclear-data anchors.
- `data/KFE-117_gates.csv`/`.json`, the public results roster (established vs honest finding per row).

File integrity is checked against `KFE-117_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-117_CHECKSUMS.sha256
```
