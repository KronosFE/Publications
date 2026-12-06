# Reproduce, KFE-120

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** from the public physics in `data/`; the physics itself is the published public values and
relations, cited to their sources in `KFE-120_PROVENANCE.md`.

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
python3 KFE-120_make_figures.py
#    -> ../figures/KFE-120_fig2_spectrum.{png,svg}
#    -> ../figures/KFE-120_fig3_windows.{png,svg}
#    -> ../figures/KFE-120_fig4_position.{png,svg}

# 2) verify the paper holds the public canon + physics anchors and the competing-interests line is exact
python3 KFE-120_verify_canon.py
#    -> "OK: public anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-120_reproduce.ipynb
```

## Expected outputs
- **Figure 2 (spectrum)**: a representative DT in-vessel spectrum as flux per unit lethargy against energy, with a thermal
  bump, a flat 1/E tail, a MeV shoulder and a sharp 14.1 MeV peak, compared with the fission (Watt) birth spectrum that peaks
  near 1.5 MeV and is negligible above about 10 MeV.
- **Figure 3 (windows)**: the energy window of each reaction channel on a logarithmic axis, with capture at the thermal end,
  (n,p) and (n,alpha) from a few MeV, and (n,2n) and (n,3n) only in the 8 to 20 MeV region crossed by the 14.1 MeV DT line.
- **Figure 4 (position)**: the conceptual flux fractions in the 14 MeV peak, the fast shoulder and the epithermal-thermal tail
  across five positions, the peak fraction shrinking and the thermal fraction growing with depth.
- **Canon check**: passes; all required public values present and the competing-interests line exact.

## A one-line reproduction of two central claims
The source strength follows from the public fusion power, and the neutron carries 0.800 of it:
```python
# the source strength follows from the public canon fusion power
P_fus_W, E_DT_J = 85.04e6, 17.59e6 * 1.602176634e-19   # 85.04 MW; 17.59 MeV per DT reaction
rate = P_fus_W / E_DT_J
print(f'order-of-magnitude source strength = {rate:.2e} neutrons/s  (order 3e19; public canon, not a measured flux)')
assert 2e19 < rate < 4e19

# the neutron carries the fraction 14.1 / 17.59 of the fusion power
f_n = 14.1 / 17.59
print(f'neutron power fraction = {f_n:.3f}  (about 0.800)')
assert 0.79 < f_n < 0.81
```

## Data inputs
- `data/KFE-120_spectrum.csv`, the representative in-vessel and fission spectra, drives Figure 2.
- `data/KFE-120_reactions.csv`, the reaction-energy windows, drives Figure 3 and Table 1.
- `data/KFE-120_position.csv`, the conceptual position trend, drives Figure 4.
- `data/KFE-120_broadening.csv`, the Brysk birth-line width against ion temperature, drives Figure 1 (the birth line, exported from the paper's inline SVG).
- `data/KFE-120_canonical_anchors.csv`, `inputs/KFE-120_public_anchors.json`, the public canon and physics anchors.
- `data/KFE-120_gates.csv`/`.json`, the public results roster (established vs honest finding per row).

File integrity is checked against `KFE-120_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-120_CHECKSUMS.sha256
```
