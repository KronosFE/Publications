# Reproduce, KFE-032

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-032_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-032_make_figures.py
#    -> ../figures/KFE-032_fig1_ladder.{png,svg}
#    -> ../figures/KFE-032_fig2_port_penalty.{png,svg}
#    -> ../figures/KFE-032_fig3_economy.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-032_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-032_reproduce.ipynb
```

## Expected outputs
- **Figure 1** (`fig1_ladder`): the breeding ladder, net TBR by modelling fidelity and recipe: as-drawn 1.026 (low
  Be) and 1.062 (high Be), 1.18 to 1.20 with a dedicated 5 cm beryllium layer, a 1.15 to 1.20 realistic arbiter band,
  the CAD-faithful resolved-port pair 1.120 (single-null) / 1.072 (double-null), and a full ENDF/B-VIII.0
  constructive-solid cross-check 1.161 / 1.118, all at or above the 1.05 self-sufficiency gate.
- **Figure 2** (`fig2_port_penalty`): the measured cost of real ports and divertor penetrations: the port-free intact
  torus at 1.262, single-null at 1.120 and double-null at 1.072, both above the 1.05 gate, with the leakage penalty
  0.142 (single-null) and 0.190 (double-null).
- **Figure 3** (`fig3_economy`): the per-source neutron economy, a graphical form of M = TBR + parasitic absorption +
  leakage: one source neutron plus 0.396 beryllium (n,2n) neutrons give 1.396 available, of which 1.120 are consumed
  in breeding and 0.276 go to parasitic absorption and leakage.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-032_ladder.csv`, the breeding ladder across fidelity and recipe, drives Figure 1.
- `data/KFE-032_port_penalty.csv`, the intact-torus reference and the resolved-port configurations, drives Figure 2.
- `data/KFE-032_economy.csv`, the per-source neutron economy components, drives Figure 3.
- `data/KFE-032_gates.csv`/`.json`, the public neutronics gate roster (verdict and domain per gate).
- `data/KFE-032_canonical_anchors.csv`, `inputs/KFE-032_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-032_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-032_CHECKSUMS.sha256
```
