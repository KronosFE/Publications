# Reproduce, KFE-092

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The record
reproduces its **figures**; the underlying fluence, conductor, current-window, structural and quench gates are re-run upstream with
the named codes (see `KFE-092_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate all four figures from data/
python3 KFE-092_make_figures.py
#    -> ../figures/KFE-092_fig1_fluence_shield_life.{png,svg}
#    -> ../figures/KFE-092_fig2_life_spread.{png,svg}
#    -> ../figures/KFE-092_fig3_ood_backstop.{png,svg}
#    -> ../figures/KFE-092_fig4_current_life.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-092_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-092_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the fluence-shield-life map; the fast-fluence rate falls by more than two orders of magnitude across the practical
  shield range and the centrepost life rises from the inadmissible bare 0.003 fpy to the resolved 0.58 fpy behind 45 cm WC.
- **Figure 2**: the resolved-life spread across nine modelling bases on a log axis, spanning more than three orders of magnitude,
  with the register-resolved 0.58 fpy and the N+1 availability tiers (0.41, 0.78 fpy) marked.
- **Figure 3**: the out-of-distribution backstop; the served remaining-useful-life follows the data model in distribution but
  abstains to the conservative physics bound inside the out-of-distribution window, where the Mahalanobis score crosses its
  threshold. A deterministic synthetic estimator trace anchored to the 0.58 fpy design life.
- **Figure 4**: the current life-recovery lever; wall displacement-damage rate and centrepost life versus plasma current across the
  admissible window, with mid-current roughly doubling the life at a fusion-power cost.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-092_fluence_shield_life.csv`, the fast-fluence rate and centrepost life versus WC-shield thickness, drives Figure 1.
- `data/KFE-092_life_bases.csv`, the nine defensible life bases and their classes, drives Figure 2.
- `data/KFE-092_current_window.csv`, the damage rate, life and power across the admissible current window, drives Figure 4.
- `data/KFE-092_conductor_breakeven.csv`, the un-doped and APC break-even fluences that fix the end-of-life criterion.
- `data/KFE-092_gates.csv`/`.json`, the public prognostics gate roster (status and domain per gate).
- `data/KFE-092_canonical_anchors.csv`, `inputs/KFE-092_public_anchors.json`, the frozen anchors.
- Figure 3 is a deterministic synthetic estimator trace generated inside `KFE-092_make_figures.py` from the 0.58 fpy design life;
  it illustrates the served-RUL abstention behaviour and carries no new physics values.

File integrity is checked against `KFE-092_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-092_CHECKSUMS.sha256
```
