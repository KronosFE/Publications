# Reproduce, KFE-081

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures** and the **closed-form projection** at the heart of the safety clamp; the underlying
physics (the transport sweep, the reduced-order balance) is re-run upstream with the named codes (see
`KFE-081_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-081_make_figures.py
#    -> ../figures/KFE-081_fig1_envelope.{png,svg}
#    -> ../figures/KFE-081_fig2_latency.{png,svg}
#    -> ../figures/KFE-081_fig3_surrogate.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-081_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-081_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the certified safe envelope, the normalised-pressure trajectory over the 100-step frozen run; the
  unclamped greedy controller overshoots to 4.200 (50/100 crossings) while the CBF-clamped controller holds the 3.5 cap
  (max 3.500, 0/100).
- **Figure 2**: the deposited end-to-end latency budget, a hard microsecond floor (CBF projection at most 10 us inside
  an L1 worst-case 50 us) beneath a millisecond deliberative tier (MPC step 5 to 50 ms, shadow lead 50 to 100 ms).
- **Figure 3**: the transport predictor, predicted versus reduced-order Q on 100 held-out samples, R2 0.9983,
  RMSE 0.088, recovering the anchor Q 3.076.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of the central mechanism
The clamp is a minimum-norm projection. For the scalar, relative-degree-one pressure barrier h = 3.5 - beta_N the safe
edit of a nominal command is a single closed-form division, so a proposed command that would breach the tightened
barrier is replaced by the nearest one that does not. This check reproduces the headline forward-invariance result for
the frozen clamp:

```python
import csv, os
rows = list(csv.DictReader(open(os.path.join('..', 'data', 'KFE-081_clamp_trajectory.csv'))))
hf = [float(r['h_clamped']) for r in rows]
hu = [float(r['h_unclamped']) for r in rows]
# clamped: zero violations, barrier non-negative throughout; unclamped: barrier goes negative
assert sum(h < 0 for h in hf) == 0, "clamped must never leave the safe set"
assert round(min(hf), 3) == 0.000           # min h +0.000 (rides the boundary)
assert round(min(hu), 3) == -0.700          # unclamped min h -0.700
print(f"clamped violations: {sum(h < 0 for h in hf)}/100 ; unclamped violations: {sum(h < 0 for h in hu)}/100")
```

And the transport predictor reproduces its held-out goodness-of-fit from the parity file:

```python
import csv, math, os
rows = list(csv.DictReader(open(os.path.join('..', 'data', 'KFE-081_surrogate_parity.csv'))))
x = [float(r['reduced_order_Q']) for r in rows]; y = [float(r['surrogate_Q']) for r in rows]
n = len(x); xbar = sum(x) / n
ss_res = sum((a - b) ** 2 for a, b in zip(x, y)); ss_tot = sum((a - xbar) ** 2 for a in x)
print(f"R2 = {1 - ss_res / ss_tot:.4f} ; RMSE = {math.sqrt(ss_res / n):.3f}")   # -> R2 0.9983 ; RMSE 0.088
```

## Data inputs
- `data/KFE-081_clamp_trajectory.csv`, the 100-step certified-envelope run (beta_N and barrier h, unclamped and clamped,
  the class-K certificate, and the applied control), drives Figure 1.
- `data/KFE-081_latency_budget.csv`, the deposited end-to-end latency budget, drives Figure 2.
- `data/KFE-081_surrogate_parity.csv`, the 100 held-out predicted-versus-reduced-order Q samples, drives Figure 3.
- `data/KFE-081_montecarlo.csv`, the adversarial Monte-Carlo campaign summary (3000/3000 caught, 0 escapes).
- `data/KFE-081_event_taxonomy.csv`, the composed-stack event taxonomy (one owner and one escalation path per class).
- `data/KFE-081_acceptance.csv`, the acceptance criteria as inequalities and their demonstrated/specified status.
- `data/KFE-081_stack.csv`, the layered controller stack and the de-risking serials that own each element.
- `data/KFE-081_gates.csv`/`.json`, the public gate roster (verdict and domain per gate).
- `data/KFE-081_canonical_anchors.csv`, `inputs/KFE-081_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-081_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-081_CHECKSUMS.sha256
```
