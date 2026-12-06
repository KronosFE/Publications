# Reproduce, KFE-068

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-068_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-068_make_figures.py
#    -> ../figures/KFE-068_fig1_ledger.{png,svg}
#    -> ../figures/KFE-068_fig2_synchrotron.{png,svg}
#    -> ../figures/KFE-068_fig3_sobol.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-068_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-068_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the recirculation-resolved power ledger, a two-panel bar chart of the plasma power balance in MW
  (charged products 4064.6, neutrons 233.95, bremsstrahlung 743.1, AFJ synchrotron 1803.0, f_rad 0.592) and the plant
  electrical ledger in MWe (gross 3522.0 split 54.1% direct and 45.9% thermal, recirculated drive 2672.0, net +850.0).
- **Figure 2**: the synchrotron-limited operating point, a bar chart of engineering gain under three closures, 0.39
  optically thin, 1.32 AFJ (adopted) and 4.56 Trubnikov, with the Q_E = 1 breakeven line marked.
- **Figure 3**: the global sensitivity, a bar chart of the Saltelli-Sobol indices, plug density ratio first-order 0.41
  (the carried-open gate) and central-cell beta total-order 0.87.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of a central claim
The engineering gain is the ratio of gross electrical output to the recirculated drive, and the recirculating fraction
is its reciprocal, so the reference ledger closes exactly:
```python
P_gross = 3522.0   # MWe gross electrical output (54.1% direct, 45.9% thermal)
P_recirc = 2672.0  # MWe recirculated plug + thermal-barrier drive and balance of plant
Q_E = P_gross / P_recirc
assert round(Q_E, 3) == 1.318             # engineering gain
assert round(P_gross - P_recirc, 1) == 850.0   # net export, MWe
assert round(P_recirc / P_gross, 3) == 0.759    # recirculating fraction = 1/Q_E
```

## Data inputs
- `data/KFE-068_ledger.csv`, the recirculation-resolved plasma and plant ledger, drives Figure 1.
- `data/KFE-068_synchrotron.csv`, the three synchrotron closures and their Q_E, drives Figure 2.
- `data/KFE-068_sensitivity.csv`, the Saltelli-Sobol indices, drives Figure 3.
- `data/KFE-068_branches.csv`, the fusion power by reaction branch.
- `data/KFE-068_reflectivity.csv`, the first-wall reflectivity requirement anchors.
- `data/KFE-068_tesens.csv`, the temperature self-consistency (Q_E and f_rad versus T_e).
- `data/KFE-068_uq.csv`, the design-space, global and net-power uncertainty studies.
- `data/KFE-068_dec_ladder.csv`, the direct-conversion efficiency ladder.
- `data/KFE-068_mirror.csv`, the mirror-ratio knee.
- `data/KFE-068_wham.csv`, the WHAM benchmark (measured versus modelled).
- `data/KFE-068_gates.csv`/`.json`, the public burner gate roster (verdict and domain per gate).
- `data/KFE-068_canonical_anchors.csv`, `inputs/KFE-068_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-068_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-068_CHECKSUMS.sha256
```
