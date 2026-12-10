# Reproduce, KFE-069

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-069_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate all four figures from data/
python3 KFE-069_make_figures.py
#    -> ../figures/KFE-069_fig1_budget.{png,svg}
#    -> ../figures/KFE-069_fig2_masterlaw.{png,svg}
#    -> ../figures/KFE-069_fig3_shield.{png,svg}
#    -> ../figures/KFE-069_fig4_tritium.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-069_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-069_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the neutron budget by energy line, stacked shares of neutron power and neutron count; the hard 14.03 MeV
  D-T self-burn line is 60 percent of the power but only 21 percent of the count, and the soft 2.45 MeV D-D line the
  rest.
- **Figure 2**: the master law, neutron power linear in the triton burnup fraction from a 93.5 MW D-D floor, with the
  design point at 234 MW (f_burn 0.263) and the burn-lean lever sliding down to the floor.
- **Figure 3**: the point-kernel dose versus concrete thickness, the neutron-lean burner meeting 0.11 microsieverts per
  hour at 50 m behind 2.80 m of concrete and a same-power D-T source behind 3.06 m, a saving of only about 26 cm.
- **Figure 4**: the mobile tritium source term, about 3.6 g against roughly 1 kg for a D-T plant, about 275x smaller.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The whole budget follows from one master law, and the burn-lean lever is the asymmetry between the hard line's small
fusion-power term and its large neutron-power term:
```python
P_DD = 93.5                      # D-D neutron floor (MW)
slope = 14.03 / 2.45             # E_n^DT / E_n^DD
f_burn = 0.263                   # in-situ triton burnup fraction
P_n = P_DD * (1 + slope * f_burn)
P_hard = P_n - P_DD              # the hard 14 MeV line power
dP_fus = P_hard * 17.59 / 14.03  # fusion power carried with the hard line
lever = (P_hard / P_n) / (dP_fus / 4298.5)
assert round(slope, 2) == 5.73   # the master-law slope
assert round(P_n) == 234         # ~233.95 frozen anchor
assert round(lever, 1) == 14.6   # a 60% neutron cut for a 4.10% fusion-power penalty
```

## Data inputs
- `data/KFE-069_budget.csv`, the neutron budget by energy line (hard 14.03 MeV and soft 2.45 MeV), drives Figure 1.
- `data/KFE-069_masterlaw.csv`, the neutron power against the triton burnup fraction, drives Figure 2.
- `data/KFE-069_shield.csv`, the point-kernel dose versus concrete thickness for the lean and D-T sources, drives Figure 3.
- `data/KFE-069_tritium.csv`, the mobile tritium source term, drives Figure 4.
- `data/KFE-069_fuelscan.csv`, the neutron-fraction and wall-loading benchmarks against D-T classes.
- `data/KFE-069_gates.csv`/`.json`, the public burner siting-gate roster (verdict and domain per gate).
- `data/KFE-069_canonical_anchors.csv`, `inputs/KFE-069_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-069_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-069_CHECKSUMS.sha256
```
