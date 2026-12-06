# Reproduce, KFE-124

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** from the public data in `data/`; the engineering and radiochemistry themselves are the
published public values, cited to their sources in `KFE-124_PROVENANCE.md`.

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
python3 KFE-124_make_figures.py
#    -> ../figures/KFE-124_fig2_heat.{png,svg}
#    -> ../figures/KFE-124_fig3_separation.{png,svg}
#    -> ../figures/KFE-124_fig4_decaytime.{png,svg}

# 2) verify the paper holds the public canon + product half-life anchors and the competing-interests line is exact
python3 KFE-124_verify_canon.py
#    -> "OK: public anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-124_reproduce.ipynb
```

## Expected outputs
- **Figure (heat)**: the conduction-limited centre-line temperature rise of a cooled slab target against half-thickness, for
  three conductivities, the oxide curve reaching about a hundred kelvin at ten millimetres and the high-conductivity metal
  within a few.
- **Figure (separation)**: the per-process decontamination factor of the three separation families on a logarithmic scale,
  ion exchange and solvent extraction spanning about 10^2 to 10^4 and extraction chromatography about 10^3 to 10^6.
- **Figure (decaytime)**: the fraction of product activity surviving a 2 hour and an 8 hour separation against the product
  half-life, with Tc-99m lowest and Co-60 essentially unchanged.
- **Canon check**: passes; all required public values present and the competing-interests line exact.

## A one-line reproduction of two central relations
The conduction limit and the processing-time penalty, both from public physics:
```python
# conduction-limited centre-line temperature rise of a cooled slab target
# delta T = q''' L^2 / 2k   (one-dimensional conduction, cooled faces)
q3 = 10e6          # W/m^3  (10 W/cm^3, illustrative volumetric heating)
L  = 5e-3          # m      (5 mm half-thickness)
for k in (5.0, 40.0, 140.0):           # oxide, lanthanide metal, high-conductivity metal
    dT = q3 * L**2 / (2*k)
    print(f'k={k:5.0f} W/m/K -> delta T = {dT:7.2f} K')

# the fraction of activity surviving a separation of duration t_proc
t_proc = 8.0                            # hours
for name, T_half in (('Tc-99m', 6.01), ('Mo-99', 65.94), ('Co-60', 46187.0)):
    f = 0.5 ** (t_proc / T_half)
    print(f'{name:7s} T_1/2={T_half:>8.2f} h -> surviving fraction after {t_proc} h = {f:.3f}')
```

## Data inputs
- `data/KFE-124_heat.csv`, the conduction-limited target temperature against half-thickness, drives the heat figure.
- `data/KFE-124_separation.csv`, the decontamination-factor range per separation family, drives the separation figure.
- `data/KFE-124_decaytime.csv`, the product half-lives for the processing-time penalty, drives the decaytime figure.
- `data/KFE-124_targets.csv`, the per-product target material, reaction and separation strategy (Table 1).
- `data/KFE-124_canonical_anchors.csv`, `inputs/KFE-124_public_anchors.json`, the public canon and product half-life anchors.
- `data/KFE-124_gates.csv`/`.json`, the public results roster (established vs honest finding per row).

File integrity is checked against `KFE-124_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-124_CHECKSUMS.sha256
```
