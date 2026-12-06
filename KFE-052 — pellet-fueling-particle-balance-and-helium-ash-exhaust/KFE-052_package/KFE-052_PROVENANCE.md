# Provenance & validation, KFE-052

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records
the code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public
canon rounding (for example S_alpha = 3.02e19 /s, the D-T burn 6.03e19 /s, the density fractions f_G 0.45 and
0.36, the helium-ash ceiling tau_He about 8.7 s, and the peaking gain 1.33x and 1.80x).

## How the evidence was produced
The particle balance was closed on the frozen config-22021 equilibrium by a chained stack of codes. Each gate
names the code that produced it. The public code stack for the particle balance:

| Domain | Code | Role |
|--------|------|------|
| 0-D power and particle balance | KRONOS_TOOLKIT (KODEX) | folds the Bosch-Hale D-T reactivities over the design profiles to return P_fus, Q, S_alpha and the fuel throughput; the burn-up and startup inventory come from the same fuel-cycle module |
| Alpha orbit-following | in-house guiding-centre follower, arbitrated with ASCOT5 (1e5 markers) | the confined fraction 99.99% and the first-wall alpha load |
| Edge, neutral and pumping | SOLPS-ITER (B2.5-EIRENE) | the divertor pumping and helium-exhaust geometry that set the effective helium confinement time and the enrichment factor; recycling-neutral penetration cross-checked with SD1D |
| Species transport | one-dimensional finite-volume solver (self-written) | the deposition and ash-accumulation sweeps across peaking factor, tau_He and launch speed, vectorised across the parameter ensemble |

Verification is by **method redundancy and closed-form limits**: the one-dimensional species solver is checked
against the analytic parabolic steady state to machine precision and against the zero-dimensional helium
relation n_He V / tau_He = S_alpha to within the conservation tolerance, and grid convergence is second order
in the radial step (N_rho 256). The density-ceiling and alpha-confinement anchors are frozen register results.
Every figure is regenerated deterministically from the archived scan outputs by a single deposited script. The
species transport sweeps and the alpha orbit-following ran on a GPU high-performance-computing campaign; the
reduced-order power-and-particle-balance engine ran alongside on an in-house verification node. No proprietary
or licence-gated data is required to reproduce the reduced-order and one-dimensional results.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced physics, with any method
  condition stated plainly (for example the peaking gain g(p) = p^2/(2p-1), an analytic moment identity that
  holds exactly at fixed volume-average density; the open step is the transport closure that maps a deposited
  profile to the achieved peaking factor).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The exhaust and fueling results
are corroborated against the established literature (the Reiter effective-helium-confinement-time and
divertor-enrichment framework; the dedicated helium-exhaust measurements on TEXTOR and DIII-D at 7 to 20
energy-confinement times; the neutral-gas-shielding pellet-ablation theory and the high-field-side deep-
deposition experiments on DIII-D and ASDEX Upgrade). The one open item is carried as an honest, binding
statement: the deposition-to-peaking transport closure (gate BR-CX-09b), a self-consistent core
particle-transport solve with the anomalous pinch on the negative-triangularity turbulence, is the confirming
step for the peaking gain, flagged by BR-CX-09 and owed.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign" and "an in-house
   verification node"), with no hardware model or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-052_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the particle-balance rates, the density ceiling, the helium-ash steady
  state, and the pellet peaking gain are shipped as CSV/JSON and rendered as inline figures regenerated from
  data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the fast-product
  confinement, the Greenwald density limit, the divertor portfolio, the blanket and divertor
  thermal-hydraulics, the permeation-barrier coatings, the tritium fuel cycle and the helium-3 fuel cycle, and
  the breeder real-time control suite; a human-readable `KFE-052_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
