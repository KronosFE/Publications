# Reproduce, KFE-049

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-049_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-049_make_figures.py
#    -> ../figures/KFE-049_fig1_yield_map.{png,svg}
#    -> ../figures/KFE-049_fig2_speciation.{png,svg}
#    -> ../figures/KFE-049_fig3_closure.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-049_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-049_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the sputter-yield map, the three carrying peaks on a logarithmic scale: deuterium on tungsten
  1.35e-2 atoms per ion (on the accepted literature line of order 1e-2), the all-species tungsten peak 8.92e-2, and
  the divertor-alloy peak 1.44e-1, all at the helium 1000 eV, 60 degree corner.
- **Figure 2**: threshold physics and preferential sputtering, the analytic sputtering thresholds by target and ion
  (tungsten 213 / 147 / 114 eV for D / T / He; titanium 43 eV, vanadium 53 eV for deuterium) against the 100 eV
  operating line, and the alloy per-element partial yields at the peak showing the light titanium and vanadium carry
  the yield.
- **Figure 3**: the closure, the sheath impact energy versus target electron temperature with the tungsten threshold
  band and the detached-target 1 to 8 eV band showing design energies below threshold, and the monolayer fluence
  versus operating yield with the three matrix peaks and the unbounded sub-threshold margin.
- **Canon check**: passes; all required public values present.

## A one-line reproduction of the central claim
The analytic threshold, the sheath closure and the monolayer-fluence margin reproduce from the frozen anchors:
```python
Es, gamma = 8.68, 0.0426                       # tungsten surface binding energy (eV); D-on-W max energy transfer
assert round(Es / (gamma * (1 - gamma)), 0) == 213.0   # analytic deuterium-on-tungsten threshold E_th
assert 2 * 5 + 3 * 1 * 5 == 25                 # sheath E_imp = 2 Ti + 3 Z Te at Te = Ti = 5 eV, Z = 1 (below 213 eV)
n_ML, Y = 1.58e19, 0.0135                       # tungsten monolayer areal density (per m2); peak D-on-W yield
assert round((n_ML / Y) / 1e21, 1) == 1.2       # per-pulse monolayer fluence at the peak deuterium yield
```

## Data inputs
- `data/KFE-049_yields.csv`, the three carrying peak yields, drives Figure 1.
- `data/KFE-049_thresholds.csv` and `data/KFE-049_speciation.csv`, the analytic thresholds and the alloy partial
  yields at the peak, drive Figure 2.
- `data/KFE-049_closure.csv`, the sheath impact-energy points and the monolayer-fluence anchors, drives Figure 3.
- `data/KFE-049_gates.csv`/`.json`, the public plasma-material-interaction gate roster (verdict and domain per gate).
- `data/KFE-049_canonical_anchors.csv`, `inputs/KFE-049_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-049_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-049_CHECKSUMS.sha256
```
