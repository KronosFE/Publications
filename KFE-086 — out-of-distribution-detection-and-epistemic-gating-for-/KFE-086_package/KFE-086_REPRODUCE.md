# Reproduce, KFE-086

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics anchors are re-run upstream with the named codes (see
`KFE-086_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-086_make_figures.py
#    -> ../figures/KFE-086_fig1_envelope.{png,svg}
#    -> ../figures/KFE-086_fig2_authority.{png,svg}
#    -> ../figures/KFE-086_fig3_h98.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-086_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-086_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the mapped validated envelope, Q 2.735 to 3.460 and P_fus 58.6 to 118.9 MW, the design point
  (3.076, 85.04 MW) interior, and an out-of-distribution query outside the box.
- **Figure 2**: the out-of-distribution authority-throttle law, full authority to the throttle onset, a linear ramp to
  zero at the envelope boundary, and the deterministic floor beyond.
- **Figure 3**: the calibrated confinement posterior H98 = 1.007 plus or minus 0.030, with the 95 percent credible
  interval 0.948 to 1.066 shaded and the calibration reference at unity marked.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The design point is interior to the mapped envelope, and the composite min-rule denies the off-envelope excursion:
```python
# the frozen design point sits inside the mapped validated envelope (KX-L1-A1)
Q_lo, Q_hi = 2.735, 3.460          # frozen anchors
P_lo, P_hi = 58.6, 118.9           # MW
Q_star, P_star = 3.076, 85.04      # the frozen design point
assert Q_lo < Q_star < Q_hi and P_lo < P_star < P_hi
print('design point (3.076, 85.04 MW) is interior to the envelope')

# the bound-limited optimizer excursion is out of distribution and denied authority (KX-L1-A14)
Q_excursion = 8.3                  # the optimizer's widened-prior best case
s = abs(Q_excursion - (Q_lo + Q_hi) / 2) / ((Q_hi - Q_lo) / 2)   # box-referenced OOD score
assert s > 1.0                     # out of distribution
A_ood = 0.0 if s >= 1.0 else 1.0   # authority ceiling
print(f'excursion Q={Q_excursion}: OOD score s={s:.2f} > 1 -> authority A_ood={A_ood} (deterministic floor)')
```

## Data inputs
- `data/KFE-086_envelope.csv`, the nine-point design-closure grid, the design point and an out-of-distribution query, drives Figure 1.
- `data/KFE-086_authority_throttle.csv`, the out-of-distribution authority ceiling against the score, drives Figure 2.
- `data/KFE-086_h98_posterior.csv`, the calibrated confinement posterior density, drives Figure 3.
- `data/KFE-086_ledger.csv`, the nine-device extrapolation-ledger support (device weights and per-region support class).
- `data/KFE-086_vv.csv`, the formal verification-and-validation roster (19 of 19 anchors across four classes).
- `data/KFE-086_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per anchor).
- `data/KFE-086_canonical_anchors.csv`, `inputs/KFE-086_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-086_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-086_CHECKSUMS.sha256
```
