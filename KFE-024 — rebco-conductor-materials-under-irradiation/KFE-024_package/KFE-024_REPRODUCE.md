# Reproduce, KFE-024

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named
codes (see `KFE-024_PROVENANCE.md`) and frozen as public-canon anchors.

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

# 1) regenerate the five figures from data/
python3 KFE-024_make_figures.py
#    -> ../figures/KFE-024_fig1_selection_curves.{png,svg}
#    -> ../figures/KFE-024_fig2_sublattice_partition.{png,svg}
#    -> ../figures/KFE-024_fig3_stabilizer_conductivity.{png,svg}
#    -> ../figures/KFE-024_fig4_v2o3_transition.{png,svg}
#    -> ../figures/KFE-024_fig5_protection_trade.{png,svg}

# 2) verify the paper carries the public canon anchors
python3 KFE-024_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-024_reproduce.ipynb
```

## Expected outputs
- **Figure 1** (selection rule): the un-doped tape breaks even at 5.64e22 n/m2 and the APC tape at 3.82e22, a
  factor of 1.48; the frozen 3.9e22 budget sits at the APC break-even. The curve shape is the two-population
  pinning/damage model calibrated so each curve returns to its unirradiated value at its stored break-even.
- **Figure 2** (sublattice partition): oxygen absorbs about 78 percent of the displacements; the copper, barium
  and yttrium shares are apportioned by displacement threshold and site multiplicity (only the oxygen share is
  the frozen anchor).
- **Figure 3** (stabiliser): the graphene-aluminium normalised conductivity saturates to a floor while copper at
  RRR 150 falls steeply through the 30 to 35 T band (Kohler magnetoresistance model).
- **Figure 4** (V2O3 transition): the interlayer resistivity collapses by several orders of magnitude across the
  Mott transition near 160 K; the 20 K operating point sits in the insulating phase.
- **Figure 5** (protection trade): no-insulation at efficiency 0.99 and a 22-day charge, partial insulation at
  0.20 and about an hour, and the V2O3 interlayer in the fast-charge high-protection corner.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-024_selection.csv`, drives Figure 1 (model parameters + frozen break-evens).
- `data/KFE-024_sublattice.csv`, drives Figure 2.
- `data/KFE-024_stabilizer.csv`, drives Figure 3 (Kohler model parameters).
- `data/KFE-024_v2o3.csv`, drives Figures 4 and 5 (Mott parameters + protection trade).
- `data/KFE-024_canonical_anchors.csv`, `inputs/KFE-024_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-024_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-024_CHECKSUMS.sha256
```
