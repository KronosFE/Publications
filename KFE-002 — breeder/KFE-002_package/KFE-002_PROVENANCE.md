# Provenance & validation, KFE-002

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public
freeze with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and
records the code that produced it and the conditions that make it hold. Full precision is not claimed beyond
the public canon rounding (for example Q = 3.076, net TBR 1.42).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the breeder:

| Domain | Code | Role |
|--------|------|------|
| Reduced-order design point & UQ | KRONOS_TOOLKIT (KODEX) | 0-D power/particle balance, surrogate |
| Turbulent transport (NT lever) | CGYRO | nonlinear gyrokinetics, ion & electron scale |
| Integrated transport / profiles | TGYRO · TGLF | flux-driven profile check, quasilinear cross-check |
| Free-boundary equilibrium | FreeGS · FreeGSNKE | Grad–Shafranov, ideal-MHD margins |
| Bootstrap current | NEO | neoclassical drift-kinetic |
| Alpha / fast-ion confinement | ASCOT5 | guiding-centre orbit-following |
| Neutronics / breeding / damage | OpenMC + ENDF/B-VIII.0 | 3-D Monte-Carlo transport |
| CAD-faithful neutronics | DAGMC | geometry-faithful cross-check |
| Disruption basis | NIMROD-verified | current-quench & runaway avalanche |

The computationally dominant workloads, the nonlinear gyrokinetics and the Monte-Carlo neutronics, ran on a
GPU high-performance-computing campaign; the reduced-order, equilibrium, and neoclassical solves run on
commodity CPU. A subset of the gates, including the breeding ratio, was independently re-run on separate
hardware and on an independent nuclear-data evaluation (ENDF/B-VIII.0 versus FENDL), reproducing the frozen
values within stated tolerance.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced physics, with any
  requirement-class input stated plainly.
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. For the breeder, the distance
from closed-on-model to closed-demonstrated is the measured breeding ratio at first-of-a-kind operation
(around 2030–31), not open physics. The disruption result is carried as an honest, binding design
requirement: shattered-pellet mitigation, not a claim that the risk is negligible.

## Firewall (public-safe by construction)
This package is the **public physics-and-engineering evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment detail, intellectual-property framing,
   and financials are dropped; only serial, machine, layer, domain, title, and verdict are published. One
   source gate title was sanitized to the public term "low-neutron".
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-002_verify_canon.py` asserts the public canon is present, no forbidden internal value appears,
and the competing-interests line is exact.

## Changelog v1 → v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the 32-gate roster, the breeding ladder, and the NT confinement data are
  shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register and sibling papers and to the KODEX code
  family; a human-readable `KFE-002_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
