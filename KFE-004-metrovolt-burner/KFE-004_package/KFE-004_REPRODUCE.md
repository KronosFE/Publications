# Reproduce, KFE-004

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics anchors are re-run upstream with the
named codes (see `KFE-004_PROVENANCE.md`) and frozen as public-canon anchors.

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
python3 KFE-004_make_figures.py
#    -> ../figures/KFE-004_fig1_source_to_chip.{png,svg}
#    -> ../figures/KFE-004_fig2_fuel_neutron.{png,svg}
#    -> ../figures/KFE-004_fig3_plug_gate.{png,svg}
#    -> ../figures/KFE-004_fig4_pue_pathway.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-004_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-004_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: source-to-chip delivery, DEC-direct 88.1 % in two-to-three stages against 75.9 % for the
  conventional AC path in four-to-six stages.
- **Figure 2**: the low-neutron advantage, MetroVolt D–³He at 5.44 % against catalysed D–D (~9.5 %) and a
  same-power D–T machine (~80 %).
- **Figure 3**: the binding gate, the plug potential (248.75 kV) against the kV-class tandem-mirror record on
  a log scale.
- **Figure 4**: the facility-efficiency pathway, PUE 1.35 to 1.17 by lever.
- **Canon check**: passes; all required public values present, competing-interests line exact.

## Data inputs
- `data/KFE-004_source_to_chip.csv`, drives Figure 1.
- `data/KFE-004_fuel_neutron.csv`, drives Figure 2.
- `data/KFE-004_mirror_record.csv`, drives Figure 3.
- `data/KFE-004_pue_pathway.csv`, drives Figure 4.
- `data/KFE-004_canonical_anchors.csv`, `data/KFE-004_design_point.csv`,
  `data/KFE-004_power_balance.csv`, `data/KFE-004_product_metrics.csv`,
  `data/KFE-004_sla_reliability.csv`, `inputs/KFE-004_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-004_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-004_CHECKSUMS.sha256
```
