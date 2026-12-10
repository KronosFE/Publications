# Provenance & validation, KFE-004

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public
freeze with its gate serial attached. The record does not re-derive physics; it presents each anchor and
records the verdict and the conditions that make it hold. Full precision is not claimed beyond the public
canon rounding (for example Q_E = 1.318, the plug potential 248.75 kV, source-to-chip 88.1 %).

## How the evidence was produced
Each result names the code that produced it. The public code stack:

| Domain | Code | Role |
|--------|------|------|
| Reduced-order balance, design point, design-space scan, UQ | KRONOS_TOOLKIT (KODEX) | 0-D mirror power balance; Monte-Carlo propagation |
| Global sensitivity & uncertainty | SALib | 40 000-sample Saltelli / Sobol decomposition |
| Plug velocity-space (loss-cone) stability | WarpX | GPU particle-in-cell; cross-checked with Smilei |
| Strong-plug Fokker-Planck + RF alpha-channeling | reduced velocity-space model + ICRF ray-tracing | bounded upside lever |
| Synchrotron radiation transport | relativistic harmonic-emission transport | benchmarked against reflective-cavity and Trubnikov models |
| Neutron source, urban dose, shield | point-kernel + OpenMC cross-check | Monte-Carlo transport |
| Plug-coil structure | finite-element analysis | peak field 26.49 T against a 667 MPa allowable |
| Power-delivery chain, fault, load-following, waste heat | circuit-level electromagnetic-transient + system-efficiency | DC-native topology, PUE pathway |
| Fleet availability | Monte-Carlo over module MTBF and redundancy | service-level-agreement model |

The campaign runs GPU-accelerated on the Kronos high-performance-computing system, organised in latency tiers
so the fast reduced-order design loops do not contend with the kinetic and transport work. Every frozen
anchor is regenerated from deposited code, a new model must reproduce the deposited result before it is
eligible for any control loop, and each gate is reproduced on an independent second library. No result
depends on unpublished or proprietary data, and no economic quantity is used or reported.

## The honest separation (robust vs conditional)
The record is built around one distinction, carried in every section. MetroVolt widens the robust set beyond
the neutron source to the whole power-electronics topology, because the delivery efficiency and facility
pathway are properties of the converter's output form and the campus wiring, not of the plasma closure:

- **Robust**, independent of the plug gate: the neutron fraction (5.44 %) and neutron power (233.95 MW); the
  source-to-chip delivery efficiency (88.1 % vs 75.9 %); the facility power-usage effectiveness (1.35 to
  1.17); the electronic load-following, grid-forming, and fault behaviour; the fleet reliability model; and
  the mobile tritium source term (~3.6 g) that underwrites a near-campus site.
- **Conditional**, contingent on retiring the plug and converter levers by experiment: the plant energy
  multiplication (1.318), the net-electric length ladder (+104 / +850 / +2832 MWe), and the site power
  density that depends on the net plant existing.
- **Requirement** (open gate): the plug density ratio n_p/n_c = 16, set by the 248.75 kV potential, retired
  only by a WHAM-scale plug-potential experiment, never by analysis. The Sobol budget shows this single gate,
  through its interaction with the central-cell beta, carries 87 % of the gain variance.
- **Declared input**: the direct-converter efficiency, carried on a conservative-to-ideal ladder
  (0.49 / 0.70 / 0.85) with a net-electric break-even near 0.52. A second load-bearing model choice, the
  synchrotron transport, demands a first-wall reflectivity R_wall >= 0.83.

## Firewall (public-safe by construction)
This package is the **public physics-and-engineering set**. Internal-boundary content is held back:
financials, supply-chain, intellectual-property specifics, forward roadmap beyond the public canon, and
compute-environment detail. `scripts/KFE-004_verify_canon.py` asserts the public canon is present and the
competing-interests line is exact; the full internal firewall sweep (forbidden-value and leak-pattern checks)
runs at build time and is not part of this public package.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard (robust / on model / requirement / declared input / honest finding), dark/light,
  print-clean.
- **Live data:** the design point, power balance, product metrics, and figure data are shipped as CSV and
  rendered as live SVG figures; the four figures regenerate from data with `scripts/KFE-004_make_figures.py`.
- **Interlinking:** DataCite `relatedIdentifiers` to the register (KFE-001), the breeder (KFE-002), the
  sibling Aegis burner (KFE-003, the same core in a forward-base housing), the magnet basis (KFE-005), and
  direct energy conversion (KFE-006), plus a human-readable `KFE-004_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
