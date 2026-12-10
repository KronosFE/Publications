# Provenance & validation, KFE-017

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the
code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the confined fraction 99.977%, the prompt loss 0.023%, the first-wall mean load 0.083 kW/m2).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the fast-ion and alpha-confinement study:

| Domain | Code | Role |
|--------|------|------|
| Reference orbit-following | ASCOT5 | guiding-centre / full-orbit Monte-Carlo follower for fast-ion and alpha transport in realistic fields and triangulated wall geometry |
| Cross-code follower | in-house GPU guiding-centre follower (KODEX) | independent 1,000,000-marker follower carrying toroidal-field ripple |
| Magnetic equilibrium | FreeGS | the shared 129x129 free-boundary Grad-Shafranov solution the orbits are followed on |
| Birth source | Bosch-Hale reactivity | deuterium-tritium fusion reactivity for the alpha birth profile |
| Orbit-width hierarchy & anchors | KRONOS_TOOLKIT (KODEX) | reduced-order orbit-scale set and frozen anchor deck |

The orbit-following runs on the identical free-boundary equilibrium used by the equilibrium-and-stability and
turbulent-transport gates of the register, so the orbit calculation and the confinement/stability calculations
share one plasma. The prompt loss is estimated as the birth-weighted fraction of wall-terminated markers over the
100,000-marker collisionless Ensemble A (gate BR-L2-A20); confidence intervals use the Wilson score interval. A
300-marker calibration (0 lost) established that a relaxed integrator configuration reproduces the loss at a ~70x
speed-up and bounds the prompt loss below 1% at 95% confidence. The collisional Ensemble B (6,000 markers)
integrates Coulomb collisions to a thermalisation floor of max(50 keV, 2 T_i) for the slowing-down loss and the
first-wall load map. The campaign is bitwise reproducible from a fixed seed (20260726): the same seed, equilibrium
and tolerances regenerate the loss records and the wall-load map exactly. The computationally dominant orbit
ensembles ran on a GPU high-performance-computing campaign; the reference equilibrium and the integrators were
cross-checked on an in-house verification node, so that no result enters the design record without a reference-code
check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced equilibrium and its
  orbit-following metrics, with any method condition stated plainly (for example the confinement reported as a
  guiding-centre orbit-confinement result, a condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The verification is layered:
numerically, energy is conserved across the collisionless ensemble and the integrator reproduces the analytic
banana orbit in a circular test field; cross-code, ASCOT5 (99.977% confined) and the independent 1,000,000-marker
GPU follower (99.99% confined, with ripple) agree within their statistics and with the register's prior figure;
and against theory, the full integration returns the disagreement-resolving verdict that the analytic shell
estimate (4.5%) is not reproduced. The one open item is carried as an honest, binding statement:
magnetohydrodynamically driven fast-ion transport (Alfven-eigenmode and energetic-particle-mode redistribution,
gate BR-L2-A20-AE) is outside the scope of an orbit-confinement calculation and is deferred to a dedicated
fast-ion-MHD stability study.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-017_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the orbit-width hierarchy, the loss across methods and the ripple sweep are
  shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the equilibrium paper, the confinement paper, the integrated
  platform, the register, the first-wall lifetime paper, and the KODEX code family; a human-readable
  `KFE-017_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
