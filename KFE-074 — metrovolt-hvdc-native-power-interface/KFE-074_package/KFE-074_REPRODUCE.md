# Reproduce, KFE-074

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-074_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-074_make_figures.py
#    -> ../figures/KFE-074_fig1_hvdc_share.{png,svg}
#    -> ../figures/KFE-074_fig2_cascade.{png,svg}
#    -> ../figures/KFE-074_fig3_bus_step.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-074_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-074_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the HVDC-native share of gross output against converter efficiency, rising from 42 percent at the
  canonical 0.49 to 54 percent at the register 0.70 and crossing one half near 0.62.
- **Figure 2**: the conversion cascade, cumulative delivered efficiency reaching 96.5 percent in two to three stages for
  the direct-current-native path against 93.2 percent in four to five for the alternating-current path.
- **Figure 3**: the 800 V bus step response, a peak dip of 6.8 V (0.85 percent) and a return to plus/minus 0.5 percent
  within about 2.5 ms of a 40 percent load step.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The direct converter is HVDC-native and the net-export lever is stiff:
```python
# HVDC delivered as direct current at the canonical efficiency
P_ax, eta_DEC = 2719.7, 0.49          # MW, charged end-loss; Tier-2 canonical converter efficiency
P_DEC = eta_DEC * P_ax
assert round(P_DEC, 1) == 1332.7      # MW delivered as HVDC (anchor value)

# gross-to-net amplifier at the frozen engineering gain
Q_E = 1.318
A = Q_E / (Q_E - 1.0)
assert round(A, 2) == 4.14            # a 10% plasma dip costs A*10 = 41% of net export

# the conversion-stage advantage of the DC-native path
assert round(0.965 / 0.932, 3) == 1.035
```

## Data inputs
- `data/KFE-074_dcfrac.csv`, the HVDC-native share against converter efficiency, drives Figure 1.
- `data/KFE-074_power_ledger.csv`, the charged-end-loss-to-electricity ledger at eta 0.49 and 0.70.
- `data/KFE-074_cascade.csv`, the conversion cascade (per-stage and cumulative efficiency, DC and AC), drives Figure 2.
- `data/KFE-074_amplifier.csv`, the gross-to-net amplifier against the engineering gain.
- `data/KFE-074_bus_step.csv`, the 800 V bus voltage against time under a 40 percent load step, drives Figure 3.
- `data/KFE-074_convergence.csv`, the timestep refinement (settling time, peak dip, grid-convergence index).
- `data/KFE-074_gates.csv`/`.json`, the public interface anchor roster (verdict and domain per anchor).
- `data/KFE-074_canonical_anchors.csv`, `inputs/KFE-074_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-074_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-074_CHECKSUMS.sha256
```
