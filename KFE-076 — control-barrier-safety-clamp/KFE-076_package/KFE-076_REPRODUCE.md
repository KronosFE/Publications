# Reproduce, KFE-076

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** and the **closed-form projection** at the heart of the filter; the underlying physics
gates (the barrier caps, the kinetic cross-checks) are re-run upstream with the named codes (see
`KFE-076_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-076_make_figures.py
#    -> ../figures/KFE-076_fig1_clamp.{png,svg}
#    -> ../figures/KFE-076_fig2_barrier.{png,svg}
#    -> ../figures/KFE-076_fig3_maturity.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-076_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-076_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the certified beta_N clamp, the pressure trajectory over the 100-step frozen run; the unfiltered greedy
  controller overshoots to 4.200 while the CBF-filtered controller is held at the 3.5 cap (max 3.500).
- **Figure 2**: forward invariance, the barrier value h(t); the filtered barrier stays non-negative (min h +0.000) above
  the certificate lower bound, while the unfiltered barrier crosses zero to -0.20.
- **Figure 3**: the de-risking layer at honest maturity, a bar per component coloured by tier, with the pre-registered
  PINN negative (1.4% against a 1.0% target) in plasma-pink.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of the central mechanism
The filter is a minimum-norm projection. For the diagonal, relative-degree-one pressure barrier, the safe edit of a
nominal command is a clip, so a proposed command that would breach the tightened barrier is replaced by the nearest one
that does not. This two-line check reproduces the headline zero-escape result for the frozen clamp:

```python
import csv, os
rows = list(csv.DictReader(open(os.path.join('..', 'data', 'KFE-076_clamp_trajectory.csv'))))
hf = [float(r['h_filtered']) for r in rows]
hu = [float(r['h_unfiltered']) for r in rows]
# filtered: zero violations, barrier non-negative throughout; unfiltered: barrier goes negative
assert sum(h < 0 for h in hf) == 0,  "filtered must never leave the safe set"
assert min(hf) >= 0.0 and round(min(hf), 3) == 0.000      # min h +0.000 (rides the boundary)
assert round(min(hu), 2) == -0.20                          # unfiltered min h -0.20
print(f"filtered violations: {sum(h < 0 for h in hf)}/100 ; unfiltered violations: {sum(h < 0 for h in hu)}/100")
```

The robust tightening is equally explicit: for the affine pressure barrier the additive margin is eta = ||grad h|| W,
with no hidden constant, exactly the quantity an auditor recomputes from the declared disturbance bound W.

## Data inputs
- `data/KFE-076_clamp_trajectory.csv`, the 100-step clamp run (beta_N and barrier h, unfiltered and filtered, plus the
  certificate and the applied control), drives Figures 1 and 2.
- `data/KFE-076_maturity.csv`, the de-risking maturity ladder, drives Figure 3.
- `data/KFE-076_adversarial.csv`, the adversarial injection campaign summary (3000/3000 caught, 0 escapes).
- `data/KFE-076_assurance_ladder.csv`, the assurance ladder (per-step invariance through OOD gating).
- `data/KFE-076_provenance.csv`, the provenance-conditioning result and the precursor channel AUCs.
- `data/KFE-076_gates.csv`/`.json`, the public gate roster (verdict and domain per gate).
- `data/KFE-076_canonical_anchors.csv`, `inputs/KFE-076_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-076_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-076_CHECKSUMS.sha256
```
