# Reproduce, KFE-009

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures** and the **branch-power reconstruction** of the neutron budget;
the upstream physics anchors are re-run with the named codes (see `KFE-009_PROVENANCE.md`) and frozen here as
public-canon anchors.

## Environment
- **OS:** any (macOS / Linux / Windows)
- **Python:** 3.9 or newer
- **Dependencies:** `matplotlib` (for the figures). The CSV data read with the standard library.
  Optional: `jupyter` to run the notebook.

```bash
python3 -m pip install matplotlib        # only dependency
```

## Steps
```bash
cd scripts

# 1) regenerate all four figures from data/
python3 KFE-009_make_figures.py
#    -> ../figures/KFE-009_fig1_reactivity_ladder.{png,svg}
#    -> ../figures/KFE-009_fig2_neutron_fraction.{png,svg}
#    -> ../figures/KFE-009_fig3_branch_power.{png,svg}
#    -> ../figures/KFE-009_fig4_mix_optimization.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-009_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end (also reconstructs the neutron budget)
jupyter nbconvert --to notebook --execute KFE-009_reproduce.ipynb
```

## The neutron-budget reconstruction (one-liner)
From `data/KFE-009_branch_power.csv`, apply the branching ratios and sum:
P_n = 0.749 × 124.8 + 0.800 × 176.0 = 234.3 MW, hence f_n = 234.3 / 4298.5 = 5.45 %,
reproducing the register anchor of 233.95 MW and 5.44 % to within 0.01 %.

## Expected outputs
- **Figure 1**: four log-axis bars, D–T at the reference, D–³He ~10 % of D–T, p–¹¹B < 1 %, D–D low.
- **Figure 2**: four bars, D–T ≈ 80 %, D–D ≈ 66 %, D–³He 5.44 %, p–¹¹B < 0.2 %.
- **Figure 3**: a composition bar dominated by the neutron-free D–³He channel (3868.0 MW), and the
  reconstruction matching the register anchor (233.95 MW).
- **Figure 4**: Q_E peaking near x = 0.30 (1.318) and f_n falling from ~56 % to 5.44 %.
- **Canon check**: passes; all required public values present, competing-interests line exact.

## Data inputs
- `data/KFE-009_reactivity_ladder.csv`, drives Figure 1.
- `data/KFE-009_neutron_fraction.csv`, drives Figure 2.
- `data/KFE-009_branch_power.csv`, drives Figure 3 and the reconstruction.
- `data/KFE-009_mix_optimization.csv`, drives Figure 4.
- `data/KFE-009_canonical_anchors.csv`, `data/KFE-009_scorecard.csv`,
  `inputs/KFE-009_public_anchors.json`, the frozen anchors and the graded scorecard.

File integrity is checked against `KFE-009_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-009_CHECKSUMS.sha256
```
