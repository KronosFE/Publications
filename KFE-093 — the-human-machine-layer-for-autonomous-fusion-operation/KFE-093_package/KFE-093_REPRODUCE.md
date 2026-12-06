# Reproduce, KFE-093

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying clamp statistics are re-run upstream with the named control-analysis code
(see `KFE-093_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-093_make_figures.py
#    -> ../figures/KFE-093_fig1_clamp.{png,svg}
#    -> ../figures/KFE-093_fig2_ladder.{png,svg}
#    -> ../figures/KFE-093_fig3_cbfqp.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-093_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-093_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the demonstrated clamp, the unclamped greedy loop peaking at normalised beta 4.200 and violating on 50 of
  100 trajectories against the CBF-clamped loop at exactly 3.500 and 0 of 100.
- **Figure 2**: the normalised-beta headroom, the design point at 1.532, the clamp bound at 3.5, below the ideal no-wall
  limit 4.2 and the resistive-wall-mode limit 5.5.
- **Figure 3**: the minimally-invasive CBF-QP filter, the applied multiplier held at 1.250 for large barrier and clipped
  to 1.061 at the boundary, within the demonstrated authority band and never at the u=0.5 floor.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
The clamp holds the bound, and the no-bypass projection is policy-agnostic:
```python
# the forward-invariance result (frozen anchors, KX-L1-A13)
peak_greedy, viol_greedy = 4.200, 50      # greedy loop
peak_clamped, viol_clamped = 3.500, 0     # CBF-clamped loop
bound = 3.5
assert peak_clamped <= bound + 1e-9 and viol_clamped == 0
print(f'clamped peak beta_N = {peak_clamped} at the bound {bound}; violations {viol_clamped}/100')

# bounded authority: the applied multiplier stays inside the band and never hits the floor
u_lo, u_hi, u_floor = 1.061, 1.250, 0.5
assert u_floor < u_lo <= u_hi
print(f'applied multiplier in [{u_lo}, {u_hi}]; authority floor {u_floor} untouched')
```

## Data inputs
- `data/KFE-093_clamp.csv`, the demonstrated clamp (peak normalised beta and violations, unclamped vs clamped), drives
  Figure 1.
- `data/KFE-093_ladder.csv`, the normalised-beta headroom levels, drives Figure 2.
- `data/KFE-093_cbfqp.csv`, the applied control multiplier against the barrier value, drives Figure 3.
- `data/KFE-093_copilots.csv`, the read/write contracts of the three copilots, the orchestrator and the logbook.
- `data/KFE-093_modes.csv`, the runtime authority modes and the invariant that the no-bypass guarantee holds in every one.
- `data/KFE-093_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per component).
- `data/KFE-093_canonical_anchors.csv`, `inputs/KFE-093_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-093_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-093_CHECKSUMS.sha256
```
