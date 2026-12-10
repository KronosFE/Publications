# Provenance & validation, KFE-011

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records
the code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public
canon rounding (for example the converged ion-scale suppression 42%, Q_i 37.2 vs 64.2 gyro-Bohm).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the confinement study:

| Domain | Code | Role |
|--------|------|------|
| Nonlinear gyrokinetics (the NT lever) | CGYRO | continuum delta-f gyrokinetics, ion and electron scale, linear spectrum |
| Quasilinear cross-check | TGLF · TGYRO | independent transport model; flux-driven profile consistency |
| Neoclassical baseline | NEO | drift-kinetic collisional transport beneath the turbulence |
| Independent gyrokinetic code | GENE | cross-code corroboration of the mechanism |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | 0-D power/particle balance anchor (Q = 3.076 at 85.04 MW) |

The two configurations compared, NT (delta = -0.30) and its PT twin (delta = +0.30), differ only in the single
equilibrium shape input, holding gradients, collisionality and beta fixed. The ion scale is converged at the
real mass ratio (mu = 3672); the electron scale is resolved at the standard reduced mass ratio (mu = 400), the
established and published ETG practice. The computationally dominant nonlinear gyrokinetics ran on a GPU
high-performance-computing campaign; the quasilinear, neoclassical, and reduced-order solves run on commodity
CPU. Three reproducibility practices are baked in: a deterministic seed fixes every stochastic element; the
CGYRO linear solver is byte-verified against the bundled reference case (gamma = +0.318 c_s/a,
omega = -0.2384, gate BR-L2-A18b); and every headline number is a frozen gate whose input decks and
saturated-flux records are openly deposited for independent re-execution.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced physics, with any
  method condition stated plainly (for example the electron-scale mu = 400, a condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The suppression is corroborated in
sign and approximate magnitude against the TCV and DIII-D negative-triangularity campaigns; that comparison is
corroborative, not a calibration against a matched discharge. The one open item is carried as an honest, binding
statement: the fully coupled multi-scale real-mass electromagnetic production run (gate BR-L2-A1c-MS) is a
deferred strengthening item, and a transport reduction is not a stability proof.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware
   model or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-011_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the cross-method suppression synthesis, the ETG flux table, and the
  turbulence gate roster are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the breeder platform paper, the register, and the KODEX
  code family; a human-readable `KFE-011_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
