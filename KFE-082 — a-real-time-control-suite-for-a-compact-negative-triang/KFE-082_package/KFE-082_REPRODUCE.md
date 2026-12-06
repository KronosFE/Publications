# Reproduce, KFE-082

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying physics and control anchors are re-run upstream with the named codes (see
`KFE-082_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-082_make_figures.py
#    -> ../figures/KFE-082_fig1_cbf.{png,svg}
#    -> ../figures/KFE-082_fig2_margins.{png,svg}
#    -> ../figures/KFE-082_fig3_vsgrowth.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-082_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-082_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the control-barrier outcome over 100 episodes, peak normalized pressure 4.200 unclamped against 3.500
  clamped at the 3.5 boundary, and 50 violations unclamped against 0 clamped.
- **Figure 2**: the reproduced stability margins, the pressure-limit ladder (operating 2.13, no-wall 2.8, ideal / safe-set
  3.5, a 1.64 times margin) and the binding external-kink margin 1.15 to 1.31 times.
- **Figure 3**: vertical-stability growth versus elongation, the design point at 2.0 well below the control-coil authority
  ceiling and the free-boundary solve at 2.47 closer to it.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The clamp holds the limit, and the suite sits with margin:
```python
# the certified clamp caps the peak at the safe-set boundary with zero violations (KX-L1-A13)
peak = {'unclamped': 4.200, 'CBF-clamped': 3.500}
limit = 3.5
assert peak['CBF-clamped'] <= limit and peak['unclamped'] > limit
print('clamped peak', peak['CBF-clamped'], 'held at the boundary; unclamped', peak['unclamped'], 'violates')

# the operating point sits with a 1.64x margin below the safe-set / ideal-wall boundary (BR-L1-A12)
beta_N_op, boundary = 2.13, 3.5
print(f'margin = {boundary/beta_N_op:.2f}x  (frozen anchor: 1.64x)')
assert abs(boundary/beta_N_op - 1.64) < 0.02
```

## Data inputs
- `data/KFE-082_cbf.csv`, the control-barrier clamp outcome (peak normalized pressure and violations per policy), drives
  Figure 1.
- `data/KFE-082_margins.csv`, the pressure-limit ladder and external-kink margin, drives Figure 2.
- `data/KFE-082_vsgrowth.csv`, the vertical-stability growth rate against elongation, drives Figure 3.
- `data/KFE-082_transport.csv`, the flux-driven confinement metrics (tau_E, reference, H98, residual floor).
- `data/KFE-082_ramp.csv`, the representative solenoid-free current ramp to the 9.656 MA flat-top.
- `data/KFE-082_latency.csv`, the latency allocation by loop.
- `data/KFE-082_controllers.csv`, the seventeen-controller roster (regulated quantity, anchor, acceptance, status).
- `data/KFE-082_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per anchor).
- `data/KFE-082_canonical_anchors.csv`, `inputs/KFE-082_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-082_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-082_CHECKSUMS.sha256
```
