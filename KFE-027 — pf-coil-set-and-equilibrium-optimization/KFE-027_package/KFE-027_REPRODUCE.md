# Reproduce, KFE-027

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs.
The record reproduces its **figures**; the underlying physics gates are re-run upstream with the named codes (see
`KFE-027_PROVENANCE.md`) and frozen here as public-canon anchors.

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
python3 KFE-027_make_figures.py
#    -> ../figures/KFE-027_fig1_boundary.{png,svg}
#    -> ../figures/KFE-027_fig2_beta.{png,svg}
#    -> ../figures/KFE-027_fig3_magnets.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-027_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-027_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the inverse-isoflux boundary control. The sixteen isoflux control points on the target Miller
  negative-triangularity boundary (delta -0.30) and the converged free-boundary separatrix (delta -0.334) that
  reproduces the reversed outboard curvature, with the eight-coil PF set and the central solenoid.
- **Figure 2**: the normalized-beta margins. The zero-dimensional (1.53), two-dimensional equilibrium (2.13), and
  native profile-family (2.44) values of beta_N against the no-wall Troyon limit (g 3.5) and the stricter no-wall
  kink limit (g 2.8); the equilibrium is a factor 1.64 below Troyon and the external kink binds first at 1.15 to
  1.31x.
- **Figure 3**: the peak-field ladder of the three distinct magnet systems: the poloidal-field vertical field
  (about 2.1 T), the toroidal-field centrepost (16.84 T), and the burner plug coil (26.49 T).
- **Canon check**: passes; all required public values present.

## Data inputs
- `data/KFE-027_boundary.csv`, the target and converged Miller boundary parameters, drives Figure 1.
- `data/KFE-027_beta_margins.csv`, the normalized-beta values and the no-wall limits, drives Figure 2.
- `data/KFE-027_magnets.csv`, the three magnet peak fields, drives Figure 3.
- `data/KFE-027_gates.csv`/`.json`, the public equilibrium and stability gate roster (verdict and domain per gate).
- `data/KFE-027_canonical_anchors.csv`, `inputs/KFE-027_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-027_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-027_CHECKSUMS.sha256
```
