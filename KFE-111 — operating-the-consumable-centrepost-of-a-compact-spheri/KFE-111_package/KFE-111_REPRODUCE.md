# Reproduce, KFE-111

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The record
reproduces its **figures** and the **closed-form availability**; the underlying neutron-transport, structural, quench and
cold-mass-thermal gates are re-run upstream with the named codes (see `KFE-111_PROVENANCE.md`) and frozen here as public-canon
anchors.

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
python3 KFE-111_make_figures.py
#    -> ../figures/KFE-111_fig1_availability.{png,svg}
#    -> ../figures/KFE-111_fig2_swap_path.{png,svg}
#    -> ../figures/KFE-111_fig3_fleet.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-111_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-111_reproduce.ipynb
```

## The closed-form availability (one line of arithmetic)
The renewal-reward law needs no solver:
```
A_0 = c_0 * L / (L + c_0 * T_o),  with c_0 = 0.69, T_o = 21.5 d = 0.0589 yr
  design     L = 0.21 fpy  ->  A_0 = 0.69*0.21 / (0.21 + 0.69*0.0589) = 0.578
  mid-current L = 0.46 fpy  ->  A_0 = 0.69*0.46 / (0.46 + 0.69*0.0589) = 0.634
```
The `KFE-111_reproduce.ipynb` notebook evaluates this and the four-unit binomial/staggered fleet statistics from the frozen
inputs.

## Expected outputs
- **Figure 1**: availability A_0 versus cartridge neutron life L from the renewal-reward law, with the no-swap ceiling c_0 = 0.69,
  the design point (0.21 fpy, 0.578) and the mid-current point (0.46 fpy, 0.634), and the frozen bands shaded; the +5.6-point
  mid-current gain is the move along the concave curve.
- **Figure 2**: the 21.5-day cartridge-swap critical path as nine activities end to end, the two thermal activities (4.0 d and
  4.5 d) highlighted and together 8.5 d, 40% of the outage.
- **Figure 3**: the distribution of the number of four units simultaneously in swap under independent phasing at the design and
  mid-current points, with the deterministically staggered three-of-four online floor marked.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-111_availability.csv`, the renewal-reward availability curve and the two operating-point markers, drives Figure 1.
- `data/KFE-111_swap_path.csv`, the nine activity-on-node swap activities with durations and roles, drives Figure 2.
- `data/KFE-111_fleet.csv`, the four-unit binomial coincidence distribution and the staggered feasibility, drives Figure 3.
- `data/KFE-111_shield.csv`, the inboard fast-fluence and cartridge-life versus shield thickness (used in the inline shield figure).
- `data/KFE-111_radial.csv`, the inboard radial-build stack against the 0.72 m envelope (used in the inline radial figure).
- `data/KFE-111_gates.csv`/`.json`, the public swap-logistics, availability, integrity and radial-build gate roster.
- `data/KFE-111_canonical_anchors.csv`, `inputs/KFE-111_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-111_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-111_CHECKSUMS.sha256
```
