# Reproduce, KFE-087

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** and re-derives its central claims from the frozen anchors; the production transfer bridge
trains at scale on the GPU high-performance-computing campaign described in `KFE-087_PROVENANCE.md`, while the deterministic
mechanism study is light enough to run on any node.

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
python3 KFE-087_make_figures.py
#    -> ../figures/KFE-087_fig1_transfer.{png,svg}
#    -> ../figures/KFE-087_fig2_coverage.{png,svg}
#    -> ../figures/KFE-087_fig3_ledger.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-087_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-087_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the cross-machine transfer curve, held-out target AUC against labelled target shots n_t for the transfer
  and from-scratch models; the transfer curve sits above the from-scratch curve at every budget, the cold-start gain is
  +0.05 AUC at n_t = 5 (0.68 versus 0.62), and the two converge near 0.85 at n_t = 400.
- **Figure 2**: the coverage calibration, empirical coverage on the shifted target versus nominal level; the raw
  transferred model under-covers while split-conformal recalibration restores coverage to the diagonal, holding mean
  absolute miscoverage to about 1 percent across nominal 0.5 to 0.98.
- **Figure 3**: the extrapolation ledger, the breeder reach beyond the nine-device ledger edge, 1.48x in field, 3.9x in
  current and 2.0x in density, with the nine-device confinement ratio 0.93 to 1.46 (mean 1.19, standard deviation 0.21).
- **Canon check**: passes; all required public values present and the competing-interests line exact.

## Data inputs
- `data/KFE-087_transfer.csv`, the held-out target AUC against n_t for the transfer and from-scratch models, drives
  Figure 1.
- `data/KFE-087_coverage.csv`, the empirical coverage of the raw and recalibrated models against nominal level, drives
  Figure 2.
- `data/KFE-087_ledger.csv`, the breeder reach factors and the nine-device post-diction statistics, drives Figure 3.
- `data/KFE-087_roc.csv`, the target ROC curves at the n_t = 12 cold-start budget (transfer, from-scratch, source-only).
- `data/KFE-087_devices.csv`, the shaping- and drive-plane coordinates of the three sources, the ledger edge and the
  breeder.
- `data/KFE-087_fleet.csv`, the federated, centralised and single-unit held-out new-unit AUC against the number of units.
- `data/KFE-087_gates.csv`/`.json`, the acceptance-criteria and basis roster (criterion, basis, verdict).
- `data/KFE-087_canonical_anchors.csv`, `inputs/KFE-087_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-087_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-087_CHECKSUMS.sha256
```
