# Provenance & validation, KFE-013

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records
the code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public
canon rounding (for example lambda_q = 0.207 mm, q_par = 27.4 GW/m2, the UEDGE collapse 14.4 -> 5.28 -> 1.05 eV).

## How the evidence was produced
The edge problem was closed on the frozen config-22021 equilibrium by a coupled code campaign. Each gate names
the code that produced it. The public code stack for the power-handling study:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary equilibrium | FreeGS | config-22021 equilibrium; B_theta,OMP and the connection length |
| Flux-driven transport / upstream BC | TGYRO · KRONOS_TOOLKIT (KODEX) | P_SOL, tau_E, H_98 (the SOL boundary condition) |
| Heat-flux width + two-point + Lengyel | KRONOS_TOOLKIT (KODEX) · ADAS | lambda_q, q_par, target load, seed fraction |
| Converged 2-D detachment | UEDGE 8.1.2 | density-driven target collapse, compression n_t/n_u |
| Converged 1-D fluid + neutral | SD1D on BOUT++ | nitrogen-seeding detachment at the divertor-throat flux |
| Independent 1-D cross-check | self-written solver (sol1d.py) | full-q_par detachment threshold |
| Plasma-material interaction | RustBCA | deuterium-on-tungsten sputtering, target erosion |

Verification is by **cross-method redundancy**: the detachment threshold is computed four independent ways
(analytic two-point, analytic Lengyel, converged SD1D, and the independent 1-D solver), and the UEDGE
compression ratio is checked against an independent 1-D arbiter (n_t/n_u = 31 vs ~27, within ~15%). Every figure
is regenerated deterministically from the archived scan outputs by a single deposited script. The
computationally dominant edge-code sweeps and the equilibrium and transport solves ran on a GPU
high-performance-computing campaign; the reduced-order two-point and Lengyel engine and the one-dimensional
solvers ran on commodity CPU. No proprietary or licence-gated data is required to reproduce the reduced-order
and one-dimensional results.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced physics, with any method
  condition stated plainly (for example the SD1D solve evaluated at the 5.0 GW/m2 divertor-throat flux, a
  condition and not a caveat, because the absolute seed fraction scales with q_par).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The detachment picture is
corroborated against the established SOL, detachment and negative-triangularity literature (the Eich and
Goldston heat-flux-width predictors, the two-point and detachment phenomenology, the impurity-seeding exhaust
strategy from present devices through ITER to DEMO, the MAST-U Super-X detachment demonstration, and the Kuang
highly-radiative NT pilot-plant analysis). The one open item is carried as an honest, binding statement: the
2-D SOLPS-ITER divertor solve (gate BR-L2-A11b-s3) is the confirming step that fixes the absolute threshold and
the stacked-geometry seed fractions.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware
   model or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-013_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the exhaust ladder, the converged UEDGE density scan, the cross-method
  detachment table, and the seeding-and-geometry ladder are shipped as CSV/JSON and rendered as inline figures
  regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the confinement paper, the register, the breeder platform,
  and the ELM-free-pedestal and flowing-lithium companions; a human-readable `KFE-013_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
