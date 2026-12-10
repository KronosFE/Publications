# Reproduce, KFE-088

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying control and calibration anchors are re-run upstream with the named
KRONOS-toolkit modules (see `KFE-088_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-088_make_figures.py
#    -> ../figures/KFE-088_fig1_trajectory.{png,svg}
#    -> ../figures/KFE-088_fig2_crossings.{png,svg}
#    -> ../figures/KFE-088_fig3_h98.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-088_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-088_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: a representative closed-loop rollout of normalised beta over 100 steps; the unshielded loop rises through
  the certified limit 3.5 to a peak of 4.200 while the control-barrier-shielded loop holds exactly on the boundary at
  3.500.
- **Figure 2**: cumulative limit crossings; the unshielded loop accumulates 50 while the shielded loop stays flat at 0.
- **Figure 3**: the confinement posterior H_98 1.007 plus or minus 0.030, a tight, well-centred bell recovering
  H_98 about 1.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of two central claims
Forward invariance is a one-line inductive consequence of the per-step barrier, and the shield turns 50 crossings into 0:
```python
# the discrete-time barrier certificate: h_0 >= 0 implies h_k >= 0 for all k
import csv
rows = list(csv.DictReader(open('../data/KFE-088_trajectory.csv')))
h_shielded = [float(r['h_shielded'].replace('+','')) for r in rows]
assert min(h_shielded) >= 0.0                       # forward invariance (criterion A1)
cross_sh = int(rows[-1]['cum_crossings_shielded'])
cross_un = int(rows[-1]['cum_crossings_unshielded'])
print(f'crossings: shielded {cross_sh}, unshielded {cross_un}  (anchor: 0 vs 50)')
assert cross_sh == 0 and cross_un == 50

# the realised actuation never reaches the available floor u_min = 0.5 (criterion A2)
u = [float(r['u_shielded']) for r in rows]
print(f'realised authority band = [{min(u)}, {max(u)}]  (anchor: [1.061, 1.250])')
assert min(u) >= 1.061 and max(u) <= 1.250 and min(u) > 0.5
```

## Data inputs
- `data/KFE-088_trajectory.csv`, the representative closed-loop rollout (normalised beta, barrier value, actuation and
  cumulative crossings, shielded and unshielded), drives Figures 1 and 2.
- `data/KFE-088_safety.csv`, the campaign summary (peak beta_N, minimum barrier value, crossings per policy).
- `data/KFE-088_h98.csv`, the confinement posterior and the Bayesian-optimisation summary, drives Figure 3.
- `data/KFE-088_bo.csv`, the best-so-far gain over the 200-evaluation surrogate campaign.
- `data/KFE-088_cluster.csv`, the safe-learning stack (mechanism, serial, relation, acceptance).
- `data/KFE-088_acceptance.csv`, the eight pre-registered acceptance inequalities A1 to A8.
- `data/KFE-088_gates.csv`/`.json`, the public acceptance-criteria roster (verdict and domain per anchor).
- `data/KFE-088_canonical_anchors.csv`, `inputs/KFE-088_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-088_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-088_CHECKSUMS.sha256
```
