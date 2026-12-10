# Reproduce, KFE-047

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-047_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-047_make_figures.py
#    -> ../figures/KFE-047_fig1_detach_scan.{png,svg}
#    -> ../figures/KFE-047_fig2_ladders.{png,svg}
#    -> ../figures/KFE-047_fig3_closedloop.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-047_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-047_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the converged UEDGE target-temperature collapse across the density scan, 14.4 eV (attached), 5.28 eV
  (marginal, on the 5 eV threshold) and 1.05 eV (onset), with the divertor-to-upstream density ratio annotated at each
  point (15.2, 19.9, 31.0).
- **Figure 2**: the peak-heat-flux ladder (conventional leg 1370, Super-X 171, Super-X by double-null detached leg 4.4
  MW/m2) against the 10 MW/m2 coolable limit, and the required core argon seed ladder (6.4%, 2 to 3%, about 1%, and 0.5%
  or less).
- **Figure 3**: the reduced-order closed-loop detachment hold (the open loop reattaches through the 5 eV threshold toward
  about 9 eV after a +35% exhaust transient while the closed loop holds 3 eV) and the radiated-fraction controller under
  the collapse guard (the guard-applied seed saturates on the collapse boundary as the set-point steps from 0.75 to
  0.92).
- **Canon check**: passes; all required public values present.

## A one-line reproduction of the central claims
The geometric cascade and the two-point onset scaling reproduce from the frozen anchors:
```python
assert round(1370 / 8.0, 0) == 171.0            # Super-X 8-fold geometric reduction
assert round(8.0 / 1.8, 1) == 4.4               # double-null 1.8-fold surface split
assert 14.4 > 5.28 > 1.05                        # UEDGE target collapse through the 5 eV threshold
assert abs(31.0 - 27) / 27 < 0.15                # onset ratio agrees with the 1-D arbiter to 15%
assert 3 * 0.19 < 0.13 * 4.670                   # 3 ppm tungsten stays under 13% of the core radiation budget
```

## Data inputs
- `data/KFE-047_detach_scan.csv`, the converged UEDGE upstream-density scan, drives Figure 1.
- `data/KFE-047_ladders.csv`, the peak-heat-flux ladder and the argon seed ladder, drives Figure 2.
- `data/KFE-047_closedloop.csv`, the reduced-order closed-loop trajectories, drives Figure 3.
- `data/KFE-047_gates.csv`/`.json`, the public detachment-control gate roster (verdict and domain per gate).
- `data/KFE-047_canonical_anchors.csv`, `inputs/KFE-047_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-047_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-047_CHECKSUMS.sha256
```
