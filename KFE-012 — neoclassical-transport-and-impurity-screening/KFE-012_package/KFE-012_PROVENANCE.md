# Provenance & validation, KFE-012

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records
the code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public
canon rounding (for example the bootstrap ratio NEO/Sauter = 0.843 at r/a = 0.6, trapped fraction f_t = 0.685).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the neoclassical study:

| Domain | Code | Role |
|--------|------|------|
| Drift-kinetic neoclassical transport | NEO (GACODE) | bootstrap current, neoclassical fluxes, trapped fraction, parallel and poloidal flows; full linearized Fokker-Planck collision operator, kinetic electrons |
| Analytic bootstrap comparison | Sauter / Koh / modified-Sauter / Hirshman-Hinton | same GACODE theory module, identical geometry and normalization as the kinetic solve |
| Impurity cooling functions | radas (ADAS) | collisional-radiative cooling curves (tungsten, argon) at the 15 keV core |
| Turbulent transport (companion) | CGYRO | nonlinear gyrokinetics above this collisional baseline (reported separately) |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | integrated bootstrap fraction f_bs = 0.155 the current-drive budget uses |

The solve uses a Miller local equilibrium on the frozen breeder operating point (aspect ratio 2.5, elongation
2.0, triangularity -0.30, q95 = 3.0, B_0 = 8.0 T, flat density 4.0e20 m^-3, parabolic 15 keV temperature) at
three mid-radius surfaces r/a = 0.5, 0.6, 0.7, with a velocity-space resolution of 8 energy, 17 pitch-angle and
25 poloidal points and the full collision operator, confirmed converged to better than about 1%. The
computationally dominant solves ran on a GPU high-performance-computing campaign; the neoclassical and analytic
solves run on commodity CPU. Reproducibility is enforced at the register level: the config-22021 anchor, the NEO
input decks and the three-surface driver are archived with the deposit, the run is stamped with the exact build,
and an independent re-run reproduces the NEO-to-Sauter ratio (register verdict: reproduced).

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced physics, with any method
  condition stated plainly (for example the three-surface local solve, a condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The bootstrap reduction is
consistent in direction and magnitude with the published neoclassical literature, which reports the Sauter fit
over-predicting at low collisionality, and the impurity-screening picture is consistent with negative-triangularity
experiments reporting flat-to-hollow core impurity profiles. The one open item is carried as an honest, binding
statement: the integrated bootstrap magnitude (gate BR-L2-A6) awaits a full-profile multi-species NEO run from a
converged free-boundary equilibrium, and a local three-surface integral returns f_bs ~ 0.075-0.087 against the
toolkit anchor of 0.155.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware
   model or vendor named and no compute-cost information reported.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-012_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the per-surface NEO bootstrap table, the analytic-model bracket, the
  impurity cooling curves, and the neoclassical gate roster are shipped as CSV/JSON and rendered as inline figures
  regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the turbulence study, the current-drive and impurity-radiation
  papers, the breeder platform, the register, and the KODEX code family; a human-readable `KFE-012_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
