# Reproduce, KFE-003

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics anchors are re-run upstream with the
named codes (see `KFE-003_PROVENANCE.md`) and frozen as public-canon anchors.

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

# 1) regenerate the four figures from data/
python3 KFE-003_make_figures.py
#    -> ../figures/KFE-003_fig1_fuel_neutron.{png,svg}
#    -> ../figures/KFE-003_fig2_plug_gate.{png,svg}
#    -> ../figures/KFE-003_fig3_converter_ladder.{png,svg}
#    -> ../figures/KFE-003_fig4_availability.{png,svg}

# 2) verify the paper holds public canon and leaks nothing
python3 KFE-003_verify_canon.py
#    -> "OK: public canon anchors present; no forbidden internal value; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-003_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the low-neutron advantage, Aegis D–³He at 5.44 % against catalysed D–D (~9.5 %) and a
  same-power D–T machine (~80 %).
- **Figure 2**: the binding gate, the Aegis plug potential (248.75 keV) against the kV-class tandem-mirror
  record on a log scale.
- **Figure 3**: the converter lever, engineering gain linear in direct-converter efficiency, crossing net
  break-even near 0.52; the design basis (0.70) closes at Q_E = 1.318.
- **Figure 4**: the forward-base envelope, fleet capacity factor by redundancy tier (steady-state
  availability 83.3 / 95.7 / 98.8 %).
- **Canon check**: passes; all required public values present, no forbidden internal value.

## Data inputs
- `data/KFE-003_fuel_neutron.csv`, drives Figure 1.
- `data/KFE-003_mirror_record.csv`, drives Figure 2.
- `data/KFE-003_converter_ladder.csv`, drives Figure 3.
- `data/KFE-003_availability.csv`, drives Figure 4.
- `data/KFE-003_canonical_anchors.csv`, `data/KFE-003_design_point.csv`,
  `data/KFE-003_power_balance.csv`, `inputs/KFE-003_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-003_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-003_CHECKSUMS.sha256
```
