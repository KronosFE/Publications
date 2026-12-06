# Reproduce, KFE-051

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named
codes (see `KFE-051_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate the three figures from data/
python3 KFE-051_make_figures.py
#    -> ../figures/KFE-051_fig1_power_balance.{png,svg}
#    -> ../figures/KFE-051_fig2_cascade.{png,svg}
#    -> ../figures/KFE-051_fig3_decay_heat.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-051_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-051_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the closed coolant balance, nuclear heating 74.6 MW + alpha 17.0 MW + recovered radiation
  3.6 MW stacking to P_th = 95.2 MW, with the coolant removal bar matching at 95.2 MW against the 85.04 MW
  fusion-power reference.
- **Figure 2**: the divertor mitigation cascade, the required argon seed falling from 6.4% (conventional single null) through about 2.5% (Super-X) and about 1.0% (double null) to about 0.5% (snowflake).
- **Figure 3**: the walk-away decay-heat transient on a logarithmic time axis, from 0.95 MW at 1 s to 95 kW
  at one day along P_d(t) = 0.95 (t/1s)^-0.203 MW.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-051_power_balance.csv`, drives Figure 1 (the closed coolant balance).
- `data/KFE-051_cascade.csv`, drives Figure 2 (the divertor mitigation cascade).
- `data/KFE-051_decay_heat.csv`, drives Figure 3 (the walk-away decay-heat transient).
- `data/KFE-051_firstwall.csv`, the first-wall peak-temperature options (helium/HCPB and self-cooled lithium).
- `data/KFE-051_solver_chain.csv`, the per-stage solver chain (code, role, gate, key number).
- `data/KFE-051_gates.csv`/`.json`, the public thermal-hydraulic gate roster (verdict and domain per gate).
- `data/KFE-051_canonical_anchors.csv`, `inputs/KFE-051_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-051_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-051_CHECKSUMS.sha256
```
