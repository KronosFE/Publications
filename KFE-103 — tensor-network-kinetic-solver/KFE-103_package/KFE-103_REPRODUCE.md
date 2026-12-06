# Reproduce, KFE-103

Everything in this package regenerates from the public-safe data with no network access and no proprietary inputs. The
record reproduces its **figures**; the underlying dense and low-rank BGK solves are the frozen anchor KX-L1-A16,
cross-checked to the double-precision floor against the dense reference and archived as the rank-versus-error table and
the singular spectrum (see `KFE-103_PROVENANCE.md`).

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
python3 KFE-103_make_figures.py
#    -> ../figures/KFE-103_fig1_decay.{png,svg}
#    -> ../figures/KFE-103_fig2_spectrum.{png,svg}
#    -> ../figures/KFE-103_fig3_dim.{png,svg}

# 2) verify the paper holds public canon and the competing-interests line is exact
python3 KFE-103_verify_canon.py
#    -> "OK: public canon anchors present; competing-interests statement exact."

# 3) (optional) run the notebook end-to-end
jupyter nbconvert --to notebook --execute KFE-103_reproduce.ipynb
```

## Expected outputs
- **Figure 1**: the relative-L2 error of the distribution against the dense reference falling exponentially with bond
  dimension, fit e^(-1.34 chi) over 3 <= chi <= 16, reaching 2.9e-6 at chi=8 (0.19x dense storage) and the
  double-precision floor by chi=24, with the density and temperature moment errors tracking it in lockstep.
- **Figure 2**: the geometric Schmidt spectrum of the converged distribution falling from one to about 1e-10 by index
  sixteen, with an inset showing the Schmidt entanglement entropy saturating below 0.1 nats (first-mode weight above
  0.98): the area-law certificate of compressibility.
- **Figure 3**: the exponential-to-linear crossover, dense N^d against the linear tensor-train dN chi^2 in storage and
  per-step arithmetic versus phase-space dimension d at N=64, chi=8; a derived, exact formula evaluation, not a measured
  solve, with no solve claimed at d > 2.
- **Canon check**: passes; all required public values present and the competing-interests statement exact.

## Data inputs
- `data/KFE-103_rank_error.csv`, the relative-L2 error of the distribution and of the density and temperature moments and
  the storage ratio against bond dimension, drives Figure 1 and is the paper's central dataset.
- `data/KFE-103_singular_spectrum.csv`, the normalized Schmidt spectrum of the converged distribution, and
  `data/KFE-103_entropy.csv`, the entanglement entropy and first-mode weight against retained bond dimension, drive
  Figure 2.
- `data/KFE-103_dim_scaling.csv`, the exact dense and tensor-train storage and per-step arithmetic counts against
  phase-space dimension, drives Figure 3.
- `data/KFE-103_gates.csv`/`.json`, the public acceptance-criteria roster for gate KX-L1-A16.
- `data/KFE-103_canonical_anchors.csv`, `inputs/KFE-103_public_anchors.json`, the frozen anchors.

File integrity is checked against `KFE-103_CHECKSUMS.sha256`:
```bash
cd ..        # package root
shasum -a 256 -c KFE-103_CHECKSUMS.sha256
```
