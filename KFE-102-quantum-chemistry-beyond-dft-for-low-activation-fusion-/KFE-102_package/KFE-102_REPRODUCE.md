# Reproduce, KFE-102

This package is self-contained for the public baseline. The frozen anchors live in `inputs/` and `data/`; the scripts in
`scripts/` regenerate the figures and confirm the canon. No network access, no proprietary code, and no quantum hardware
are required: the fragment results are classical statevector emulations, archived here as frozen values.

## Environment
- Python 3.9 or newer.
- `matplotlib` (figure generation only). No other third-party dependency.
- Standard library: `csv`, `json`, `glob`, `os`, `sys`.
- Optional, for the end-to-end chemistry re-run from source (not required to reproduce the figures): the KODEX quantum
  family at https://github.com/KronosFE/kronos-quantum, with a Gaussian-basis quantum-chemistry stack (PySCF-class) for the
  integrals and CASSCF/CCSD reference and a statevector simulator for the ADAPT-VQE circuits.

## Steps
1. Regenerate the three package figures from the frozen CSVs:
   ```
   python3 scripts/KFE-102_make_figures.py
   ```
   writes `figures/KFE-102_fig1_wall.{png,svg}`, `figures/KFE-102_fig2_vqe.{png,svg}`,
   `figures/KFE-102_fig3_resource.{png,svg}`.
2. Confirm the published paper carries the public-canon anchors and the fixed competing-interests line:
   ```
   python3 scripts/KFE-102_verify_canon.py
   ```
3. Re-run the reproduce notebook end-to-end (regenerates the per-fragment residual figure from the frozen anchors):
   ```
   jupyter nbconvert --to notebook --execute scripts/KFE-102_reproduce.ipynb
   ```

## Expected outputs
- Figure 1 (the DFT wall): the functional spread band above 300 mHa, the single-determinant stall at 24 mHa, the 1.6 mHa
  chemical-accuracy line, and the ADAPT-VQE residual below 0.05 mHa, nearly four orders below the spread.
- Figure 2 (per-fragment residual): every fragment (TiH, VH+, VH0, CrH, FeH, CrH CAS(5,5)) below the 1.6 mHa line, the
  largest being CrH CAS(5,5) at 0.0475 mHa.
- Figure 3 (offline-kernel ladder): alloy-chemistry QPE at about 1e9 Toffoli (the most tractable), the equilibrium linear
  solve at about 1e17 T, and the QUBO scheduling kernel at about 1e19 to 1e23 T.
- The canon check prints `OK` with no missing anchors.

## Verifying integrity
Every file is listed in `KFE-102_MANIFEST.txt` with a SHA-256 in `KFE-102_CHECKSUMS.sha256`. Verify with:
```
cd KFE-102_package && shasum -c KFE-102_CHECKSUMS.sha256
```

## Note on scope
No cost, budget, or compute-spend quantity is part of this package. The fault-tolerant resource figures describe a machine
that does not yet exist and are reported as costs, not present-day capabilities. No quantum advantage is claimed at any
demonstrated scale.
