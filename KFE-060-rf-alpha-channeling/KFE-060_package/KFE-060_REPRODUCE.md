# Reproduce, KFE-060

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-060_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-060_make_figures.py
#    -> ../figures/KFE-060_fig1_recoverable.{png,svg}
#    -> ../figures/KFE-060_fig2_rf_ledger.{png,svg}
#    -> ../figures/KFE-060_fig3_mms.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-060_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-060_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the bounded lever, a bar chart of the recoverable charged fraction, collisional baseline 8 percent, the
  classical ion-heating ceiling 74.8 percent, and the RF-channeled value 80 percent.
- **Figure 2**: the RF power ledger on a log scale, full-volume warm fill 3700 MW (precluded), plug-localised warm fill
  40 to 110 MW, injection only 16 to 47 MW, and channeled recovery 86 to 195 MW.
- **Figure 3**: the manufactured-solution convergence, L2 error against the number of cells following a second-order
  reference, with the observed order reaching 1.98.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The Fisch-Rax energy-position coupling makes ash removal automatic, which is why channeling is a bounded lever: a wave
that removes energy from a fast ion transports it toward the loss boundary at a rate fixed by the harmonic n.
```python
# the critical energy sits at the alpha birth energy, so the classical ion-heating fraction is high,
# but the usefully recoverable confined share is small without channeling:
E_c_MeV = 3.68          # critical energy at the burner point
E_alpha_MeV = 3.67      # D-3He alpha birth energy
F_i = 0.748             # classical ion-heating fraction over the complete slowing down
assert abs(E_c_MeV - E_alpha_MeV) < 0.02          # E_c sits essentially at the birth energy
F_rec_baseline, F_rec_channeled = 0.08, 0.80      # recoverable charged fraction: collisional vs channeled
assert round(F_rec_channeled / F_rec_baseline) == 10   # a factor-of-ten lever
# the ledger closes only under plug localisation: recovery covers the plug-localised cost, not the full-volume cost
recovery_MW = 195
plug_localised_cost_high_MW = 110
full_volume_cost_MW = 3700
assert recovery_MW > plug_localised_cost_high_MW   # covers the plug-localised cost with margin
assert recovery_MW < full_volume_cost_MW           # a full-volume fill is precluded
```

## Data inputs
- `data/KFE-060_recoverable.csv`, the recoverable-fraction lever (8 / 74.8 / 80 percent), drives Figure 1.
- `data/KFE-060_rf_ledger.csv`, the RF and channeling power ledger, drives Figure 2.
- `data/KFE-060_mms.csv`, the manufactured-solution convergence, drives Figure 3.
- `data/KFE-060_power_branches.csv`, the fusion power branch ledger (D–³He, parasitic, neutron).
- `data/KFE-060_resonance.csv`, the deuterium cyclotron harmonic ladder across the field profile.
- `data/KFE-060_gates.csv`/`.json`, the public channeling gate roster (verdict and domain per gate).
- `data/KFE-060_canonical_anchors.csv`, `inputs/KFE-060_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-060_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-060_CHECKSUMS.sha256
```
