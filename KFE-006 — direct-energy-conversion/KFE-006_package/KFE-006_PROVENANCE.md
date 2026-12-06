# Provenance & validation, KFE-006

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public
freeze with its gate serial attached. The record does not re-derive physics; it presents each anchor and
records the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example Q_E = 1.318, P_ax = 2719.7 MW, net +850.0 MWe).

## How the evidence was produced
Each result names the code that produced it. The public code stack:

| Domain | Code | Role |
|--------|------|------|
| Reduced-order balance, design point, UQ | KRONOS_TOOLKIT (KODEX) | 0-D mirror power balance (Mode-M), design-space scan, closure |
| Global sensitivity & uncertainty | SALib | 40 000-sample Saltelli / Sobol decomposition |
| Collector, expander, travelling-wave kinetics | WarpX | GPU particle-in-cell; cross-checked with SMILEI |
| Slowing-down partition & end-loss spectrum | Fokker–Planck solver | Rosenbluth-potential 1-D solver (Stix partition) |
| Electrode activation, neutron source | OpenMC | Monte-Carlo transport |

The campaign runs GPU-accelerated on the Kronos high-performance computing system, organised in latency tiers
so the fast 0-D and circuit loops do not contend with the first-principles work. Every frozen anchor is
regenerated from deposited code, a new model must reproduce the deposited result before it is eligible for any
control loop, and each gate is reproduced against an independent second library where one exists. No result
depends on unpublished or proprietary data, and no economic quantity is used or reported.

## The honest separation (robust vs conditional vs lever)
The record is built around one distinction, carried in every section:

- **Robust**, independent of the converter: the charged-power feedstock (94.56 % charged, neutron fraction
  5.44 %), which is what makes a direct converter possible at all.
- **On model**, holding on the reproduced power balance: the engineering gain (1.318), the direct-converted
  share (54.1 %, 1903.8 MWe), and the net electric (+850.0 MWe) at the 440 m unit.
- **Declared input**: the direct-converter efficiency, carried on a conservative-to-ideal ladder
  (0.49 / 0.70 / 0.85) with a net-positive knee near 0.52; the frozen anchor sits below the ladder floor.
- **Honest finding**: the axial loss is a directed electron stream (55.5 % against 44.5 % ion), an open
  problem no published converter recovers; the quasineutral two-species expander is one bounded (about 28 %)
  embodiment of its solution.
- **The binding gate is the plug, not the converter.** The gain sensitivity to converter efficiency is
  linear and bounded (∂Q_E/∂η_dec = 1.018); the global uncertainty quantification puts every leading driver
  of Q_E in the confinement/plug set (plug density ratio, first-order Sobol index 0.41), not the converter.

## Firewall (public-safe by construction)
This package is the **public physics-and-engineering set**. Internal-boundary content is held back:
financials, supply-chain, intellectual-property specifics, forward roadmap beyond the public canon, and
compute-environment detail. `scripts/KFE-006_verify_canon.py` asserts the public canon is present and the
competing-interests line is exact; the internal forbidden-value and leak sweep runs at build time and is not
shipped in this package.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract of the converter
  train, banded-pill results scorecard (robust / on model / requirement / declared input / honest finding),
  dark/light, print-clean.
- **Live data:** the design point, power balance, and figure data are shipped as CSV and rendered as live SVG
  figures; the four figures regenerate from data with `scripts/KFE-006_make_figures.py`.
- **Interlinking:** DataCite `relatedIdentifiers` to the register (KFE-001), the two burner products
  (KFE-003 Aegis, KFE-004 MetroVolt), the magnet basis (KFE-005), and the breeder (KFE-002), plus a
  human-readable `KFE-006_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
