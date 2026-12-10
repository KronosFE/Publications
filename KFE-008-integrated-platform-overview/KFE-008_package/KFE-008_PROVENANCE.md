# Provenance & validation, KFE-008

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public
freeze with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and
records the code that produced it and the conditions that make it hold. Full precision is not claimed beyond
the public canon rounding (for example Q = 3.076, Q_E = 1.318, net TBR ceiling 1.42, tau = 17.8 yr).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the integrated platform:

| Domain | Code | Role |
|--------|------|------|
| Reduced-order fuel cycle, flywheel, UQ | KRONOS_TOOLKIT (KODEX) | surplus law, flywheel ODE, fleet ratio, 40k Monte-Carlo |
| Turbulent transport (breeder NT lever) | CGYRO | nonlinear gyrokinetics, ion & electron scale |
| Quasilinear cross-check | TGYRO - TGLF | flux-driven profile and transport check |
| Neutronics / breeding | OpenMC + ENDF/B-VIII.0 | 3-D Monte-Carlo transport, breeding ladder |
| CAD-faithful neutronics | DAGMC | geometry-faithful cross-check (real ports) |
| Magnets (two distinct coils) | REBCO I_c critical-surface + FE | current-sharing margins, stress |
| Burner mirror balance | WHAM / Pastukhov benchmark | plug potential, 0-D engineering gain |

The computationally dominant workloads, the nonlinear gyrokinetics and the Monte-Carlo neutronics, ran on a
GPU high-performance-computing campaign; the reduced-order fuel-cycle, flywheel, and balance solves run on
commodity CPU, so the analytic flywheel result is reproducible on a workstation. Each headline quantity is a
frozen register serial with a byte-for-byte provenance record, re-run on an independent library or an
independent node to confirm reproduction before it enters the paper.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced physics, with any
  requirement-class input stated plainly.
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. For the platform, the distance
from closed-on-model to closed-demonstrated is two named experiments: the measured breeding ratio at
first-of-a-kind breeder operation (around 2030 to 2031) and the plug-potential demonstration on the burner.
The helium-3 flywheel result is a closed-form consequence of a measured half-life; it is carried as an honest
architectural boundary (indigenous non-closure, lunar gate), not a claim that the loop closes.

## Firewall (public-safe by construction)
This package is the **public physics-and-engineering evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment detail, intellectual-property framing,
   and financials are dropped; only serial, machine, domain, title, and verdict are published. Compute
   hardware is described qualitatively as a GPU high-performance-computing campaign, with no device names.
2. **Scope-level.** No supply-chain, blueprint, or roadmap content beyond the public canon timeline appears;
   no economic, cost, or valuation content appears anywhere, by design; helium-3 value is stated as strategic
   co-product value, explicitly not revenue. No legal or review meta appears.

`scripts/KFE-008_verify_canon.py` asserts the public canon is present and the competing-interests line is
exact; the full internal firewall sweep, which enumerates the forbidden internal values and leak patterns,
runs at build time from `_BUILD` and is not shipped in this package.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the breeding ladder, the flywheel surplus law, and the fleet ratio are
  shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register and the seven foundational sibling papers
  and to the KODEX code family; a human-readable `KFE-008_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
