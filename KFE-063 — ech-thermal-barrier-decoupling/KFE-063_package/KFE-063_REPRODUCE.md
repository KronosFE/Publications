# Reproduce, KFE-063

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
python3 KFE-063_make_figures.py
```
This reads the public-safe CSVs in `../data/` and rewrites the three figures into `../figures/` as PNG and SVG:
- **Figure 1** `KFE-063_fig1_gatecut.{png,svg}` from `KFE-063_potential_cut.csv`: the confining-potential cut
  248.75 -> 167.9 keV (-33%).
- **Figure 2** `KFE-063_fig2_pastukhov.{png,svg}` from `KFE-063_pastukhov.csv`: the Pastukhov enhancement u e^u against
  the normalised potential u, operating point u 2.764.
- **Figure 3** `KFE-063_fig3_barrier.{png,svg}` from `KFE-063_barrier_depth.csv`: the barrier-depth decoupling condition
  e phi_b/T_e = ln(n_c/n_b), operating depression n_c/n_b about 3.

The Pastukhov curve (Figure 2) and the barrier-depth curve (Figure 3) are computed in closed form inside the script from
the anchored operating point, so they regenerate exactly; the gate-cut bars (Figure 1) are read directly from the CSV.

## Verify the public canon
```bash
cd scripts
python3 KFE-063_verify_canon.py
```
This confirms that every value in `inputs/KFE-063_public_anchors.json` under `require_present` appears in the paper HTML,
and that the competing-interests statement is exactly "The authors declare no competing financial interests." It exits
non-zero on any discrepancy.

## Verify package integrity
```bash
cd ..
shasum -c KFE-063_package/KFE-063_CHECKSUMS.sha256
```
Every file except the manifest and the checksum list itself is hashed; a clean run prints `OK` for each.

## Reproduce a figure end-to-end from KODEX
The notebook `scripts/KFE-063_reproduce.ipynb` walks the figure regeneration from the deposited data and links to the
KODEX code family at `github.com/KronosFE/kronos-ml`, which re-runs the underlying reduced-order mirror evaluator, the
bounce-averaged Fokker-Planck solver and the microstability codes that produced the anchors.

## Scope
Public baseline only. No proprietary, financial, supply-chain, or intellectual-property content; the kinetic solves ran
on a GPU high-performance-computing campaign with no hardware model or vendor named. All values are frozen public-canon
anchors carrying their gate serials, which resolve in the Physics De-Risking Register (KFE-001).
