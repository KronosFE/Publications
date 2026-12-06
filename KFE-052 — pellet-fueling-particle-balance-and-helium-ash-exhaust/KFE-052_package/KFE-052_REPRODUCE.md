# Reproduce, KFE-052

Everything in this package regenerates from the public-safe data with no network access and no proprietary
inputs. The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named
codes (see `KFE-052_PROVENANCE.md`) and frozen here as public-canon anchors.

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

# 1) regenerate the four figures from data/
python3 KFE-052_make_figures.py
#    -> ../figures/KFE-052_fig1_particle_balance.{png,svg}
#    -> ../figures/KFE-052_fig2_density_ceiling.{png,svg}
#    -> ../figures/KFE-052_fig3_ash_exhaust.{png,svg}
#    -> ../figures/KFE-052_fig4_peaking_gain.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-052_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-052_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the steady-state particle rates on a log axis, D-T burn 6.03e19 /s, helium-ash production
  3.02e19 /s, and prompt alpha wall loss about 5e15 /s.
- **Figure 2**: the density ceiling, the first-wall neutron load for the f_G 0.36 design band (100%) and the
  f_G 0.45 gas-fueling reach (138%, a +38% penalty), with the Greenwald density far above.
- **Figure 3**: the helium-ash steady state, the ash fraction rising as f_He[%] = 0.575 tau_He[s], with the
  5% ash tolerance marked at tau_He about 8.7 s.
- **Figure 4**: the pellet peaking gain g(p) = p^2/(2p-1), from 1.00 at a flat profile to 1.33 at p = 2 and
  1.80 at p = 3.
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-052_particle_balance.csv`, drives Figure 1 (the source-to-exhaust rate budget).
- `data/KFE-052_density_ceiling.csv`, drives Figure 2 (the neutron-limited density ceiling).
- `data/KFE-052_ash_exhaust.csv`, drives Figure 3 (the helium-ash steady state and the dilution cost).
- `data/KFE-052_peaking_gain.csv`, drives Figure 4 (the pellet peaking payoff).
- `data/KFE-052_gates.csv`/`.json`, the public particle-balance gate roster (verdict and domain per gate).
- `data/KFE-052_canonical_anchors.csv`, `inputs/KFE-052_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-052_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-052_CHECKSUMS.sha256
```
