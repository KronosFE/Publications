# Provenance & validation, KFE-001

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public
freeze (the 2026-08-27 ratified lineage) with its gate serial attached. The register does not re-derive
physics; it re-runs each anchor from frozen inputs and records the verdict and the conditions that make
it hold. Full precision is not claimed beyond the public canon rounding (for example Q = 3.076).

## How the evidence was produced
Each gate names the code that produced it. The public code stack:

| Domain | Code | Role |
|--------|------|------|
| Turbulent transport (confinement quartet) | CGYRO | nonlinear & linear gyrokinetics |
| Neutronics / tritium breeding | OpenMC + ENDF/B-VIII.0 | 3-D Monte-Carlo transport |
| Alloys / materials | Quantum ESPRESSO | density-functional theory |
| Alpha / fast-ion confinement | ASCOT5 | orbit-following |
| Free-boundary equilibrium | FreeGS | Grad–Shafranov |
| Bootstrap current | NEO | neoclassical drift-kinetic |
| Disruption equilibrium | NIMROD | extended-MHD basis |
| Plug velocity-space stability | WarpX | particle-in-cell |
| Reduced-order design point & UQ | KRONOS_TOOLKIT (KODEX) | 0-D balance, uncertainty quantification |

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced physics, with any
  requirement-class input stated plainly.
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The demonstrated path
(G1 plug, G2 tritium, G3 He-3) ties each on-model closure to the experiment that settles it.

## Firewall (public-safe by construction)
The gate roster shipped here is the **public physics-and-engineering evidence set**. Two layers of
redaction are applied:

1. **Column-level.** Internal working annotations, compute environment, process detail,
   intellectual-property framing, financials, are dropped; only serial, machine, layer, domain, title,
   code, and verdict are published, and a handful of gate titles carrying patent-law phrasing were
   sanitized.
2. **Gate-level.** Gates in internal-boundary categories are held back: supply chain, build
   sequencing / site licensing, the forward roadmap, and media-production (film / render / library)
   items. The excluded gates are logged, not destroyed, so the boundary can be relaxed if desired.

`scripts/KFE-001_verify_canon.py` asserts the public canon is present, no forbidden internal value
appears, the competing-interests line is exact, and no leak pattern matches.

## Changelog v1 → v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract,
  banded-pill results scorecard, dark/light, print-clean.
- **Live data:** the public gate roster is shipped as data (`data/KFE-001_gates.csv`/`.json`) and
  rendered as an interactive, sortable, filterable table; the confinement quartet and roster census are
  figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the sibling papers (KFE-002…006) and the KODEX
  code family; a human-readable `KFE-001_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe
  legal, and a canon/firewall verifier.
