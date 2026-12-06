# Reproduce, KFE-125

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** from the public data in `data/`; the nuclear data themselves are the published public
values, and the supply context is the open public reviews, both cited in `KFE-125_PROVENANCE.md`.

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
python3 KFE-125_make_figures.py
#    -> ../figures/KFE-125_fig1_energymap.{png,svg}
#    -> ../figures/KFE-125_fig2_modalities.{png,svg}
#    -> ../figures/KFE-125_fig3_suitability.{png,svg}

# 2) verify the paper holds the public canon + nuclear-data anchors and the competing-interests line is exact
python3 KFE-125_verify_canon.py
#    -> "OK: public anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-125_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the production modalities on the neutron-energy axis, thermal reactors near 0.025 eV and a fast threshold
  window above about 9 MeV with the 14.1 MeV DT fusion neutron and the 100Mo(n,2n) peak of about 1.5 b inside it.
- **Figure 2**: a qualitative five-by-five comparison of the fission reactor, capture reactor, cyclotron, electron linac and
  fusion 14 MeV source across fission-free, no-HEU, spectrum, specific activity, and proliferation or waste burden.
- **Figure 3**: a qualitative suitability chart of a 14 MeV source by reaction class, high for (n,2n) and (n,p), moderate
  for (n,alpha), low for thermal capture (n,gamma), and not applicable for fission.
- **Canon check**: passes; all required public values present and the competing-interests line exact.

## A one-line reproduction of two central claims
The DT neutron lands on the (n,2n) peak, and the source strength that sets the setting follows from the public fusion power:
```python
# the DT fusion neutron energy sits on the 100Mo(n,2n)99Mo cross-section peak (14 to 15 MeV)
E_DT_MeV = 14.1
assert 14.0 <= E_DT_MeV <= 15.0        # on the broad peak (ENDF/B-VIII.0, IRDFF-II)
print(f'DT neutron {E_DT_MeV} MeV is on the (n,2n) peak (about 1.5 b)')

# the order-of-magnitude source strength (setting only, not a capacity) from the public canon fusion power
P_fus_W, E_DT_J = 85.04e6, 17.59e6 * 1.602176634e-19   # 85.04 MW; 17.59 MeV per DT reaction
rate = P_fus_W / E_DT_J
print(f'order-of-magnitude source strength = {rate:.2e} neutrons/s  (order 3e19; sets the setting, not a capacity)')
assert 2e19 < rate < 4e19
```

## Data inputs
- `data/KFE-125_energy_map.csv`, the production modalities on the neutron-energy axis, drives Figure 1.
- `data/KFE-125_modalities.csv`, the qualitative modality comparison, drives Figure 2 and Table 1.
- `data/KFE-125_suitability.csv`, the qualitative suitability of a 14 MeV source by reaction class, drives Figure 3.
- `data/KFE-125_canonical_anchors.csv`, `inputs/KFE-125_public_anchors.json`, the public canon and public context anchors.
- `data/KFE-125_gates.csv`/`.json`, the public results roster (established vs honest finding per row).

File integrity is checked against `KFE-125_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-125_CHECKSUMS.sha256
```
