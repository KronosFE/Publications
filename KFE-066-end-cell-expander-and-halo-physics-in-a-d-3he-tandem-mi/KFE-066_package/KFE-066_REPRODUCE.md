# Reproduce, KFE-066

This package regenerates its three figures and verifies its public canon from the deposited data with a single
dependency. The numbers themselves are frozen public-canon anchors; "reproduce" here means regenerate the figures from
the anchored data and confirm the paper carries the canon.

## Environment
- Python 3.9 or newer.
- One dependency: `matplotlib` (for the figures). The canon checker needs only the standard library.

```bash
python3 -m pip install matplotlib
```

## Regenerate the figures
```bash
cd scripts
python3 KFE-066_make_figures.py
```
This reads the public-safe CSVs in `../data/` and rewrites the three figures into `../figures/` as PNG and SVG:
- **Figure 1** `KFE-066_fig1_stabilizer.{png,svg}` from `KFE-066_stabilizer.csv`: the kinetic-stabilizer quench,
  gamma/omega_ci 0.037 -> suppressed as f_s rises past 0.30.
- **Figure 2** `KFE-066_fig2_mirrorratio.{png,svg}` from `KFE-066_mirrorratio.csv`: the mirror-ratio knee, Q_E saturating
  to the frozen knee R_mc 4.61, with the diamagnetic deepening from R_vac 3.09.
- **Figure 3** `KFE-066_fig3_expander.{png,svg}` from `KFE-066_expander.csv`: the expander flux-expansion floor,
  q_end = q_thr/K reaching the 2.5 MW m-2 limit at K ~ 1450x.

The expander curve (Figure 3) follows q_end = q_thr/K in closed form from the anchored floor; the stabilizer (Figure 1)
and mirror-ratio (Figure 2) points are read directly from the CSVs.

## Verify the public canon
```bash
cd scripts
python3 KFE-066_verify_canon.py
```
This confirms that every value in `inputs/KFE-066_public_anchors.json` under `require_present` appears in the paper HTML,
and that the competing-interests statement is exactly "The authors declare no competing financial interests." It exits
non-zero on any discrepancy.

## Verify package integrity
```bash
cd ..
shasum -c KFE-066_package/KFE-066_CHECKSUMS.sha256
```
Every file except the manifest and the checksum list itself is hashed; a clean run prints `OK` for each.

## Reproduce a figure end-to-end from KODEX
The notebook `scripts/KFE-066_reproduce.ipynb` walks the figure regeneration from the deposited data and links to the
KODEX code family at `github.com/KronosFE/kronos-ml`, which re-runs the underlying reduced-order power-balance toolkit,
the reduced kinetic-orbit integrator, the hybrid particle-in-cell microstability code and the Biot-Savart field solver
that produced the anchors.

## Scope
Public baseline only. No proprietary, financial, supply-chain, or intellectual-property content; the kinetic and field
solves ran on a GPU high-performance-computing campaign with no hardware model or vendor named. All values are frozen
public-canon anchors carrying their gate serials, which resolve in the Physics De-Risking Register (KFE-001).
