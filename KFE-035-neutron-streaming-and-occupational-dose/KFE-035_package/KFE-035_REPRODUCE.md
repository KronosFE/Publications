# Reproduce, KFE-035

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-035_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-035_make_figures.py
#    -> ../figures/KFE-035_fig1_tbr.{png,svg}
#    -> ../figures/KFE-035_fig2_streaming.{png,svg}
#    -> ../figures/KFE-035_fig3_activation.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-035_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-035_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: net tritium breeding ratio across geometric fidelity: CAD-faithful DAGMC 1.014, frozen recipe 1.026,
  double-null with ports 1.07, single-null with ports 1.12, and the realistic arbiter near 1.17, all against the
  1.05 design floor and the 1.00 self-sufficiency line.
- **Figure 2**: duct-streaming transmission versus aspect ratio L/a on log-log axes: the straight-duct line-of-sight
  law falling as a^2/L^2, the straight-duct total with its wall-scatter floor, and a single dog-leg more than two
  orders of magnitude below, with the tungsten-plug anchor (0.15x, a 6.5x reduction).
- **Figure 3**: specific activity versus cooling time for the first wall and breeder zone: first-wall 2.64x10^14 Bq/kg
  at shutdown falling to 7.13x10^13 at one year and 2.70x10^7 at 100 years, with the 10 CFR 61 Class-C index staying
  at or below 2.6x10^-3 (low-level waste, not greater-than-Class-C).
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-035_tbr.csv`, the breeding-fidelity ladder, drives Figure 1.
- `data/KFE-035_streaming.csv`, the duct-streaming transmission samples, drives Figure 2.
- `data/KFE-035_activation.csv`, the two-zone activity-versus-cooling-time inventory, drives Figure 3.
- `data/KFE-035_balance.csv`, the closed neutron and power balance; `data/KFE-035_ports.csv`, the port budget and
  streaming mitigations.
- `data/KFE-035_gates.csv`/`.json`, the public streaming / dose gate roster (verdict and domain per gate).
- `data/KFE-035_canonical_anchors.csv`, `inputs/KFE-035_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-035_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-035_CHECKSUMS.sha256
```
