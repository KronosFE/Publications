# Provenance & validation, KFE-044

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records
the code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public
canon rounding (for example lambda_q = 0.337 mm, q_par = 12 to 27.4 GW/m2, the seed ladder 6.4% to ~0.5%, the
Monte-Carlo closure 0 / 52 / 95%).

## How the evidence was produced
The exhaust requirement was closed on the frozen config-22021 equilibrium by a graded stack of edge-transport
codes. Each gate names the code that produced it. The public code stack for the divertor portfolio:

| Domain | Code | Role |
|--------|------|------|
| Reduced-order exhaust chain | KRONOS_TOOLKIT (KODEX) · ADAS | heat-flux width, two-point model, Lengyel seed integral, the seed ladder and the N = 4000 Monte-Carlo |
| Self-consistent 1-D multifluid | SD1D / Hermes-3 on BOUT++ | nitrogen-seeding detachment at the divertor-throat flux |
| Independent 1-D cross-check | self-written parallel solver | full-q_par detachment threshold |
| 2-D fluid (slab-reduced) | UEDGE | independent 1-D SOL three-point scan, compression n_t/n_u |
| Kinetic neutral solve | EIRENE | recycling coefficient and ionization mean-free path |
| Free-boundary equilibrium | FreeGS | the divertor-legged Super-X and double-null equilibria |
| 2-D edge standard (owed) | SOLPS-ITER (B2.5-EIRENE) | the decisive two-dimensional confirmation; deck built, run owed |

Verification is by **cross-method redundancy**: the one-dimensional seed requirement is computed four
independent ways (SD1D/Hermes-3, UEDGE, the analytic Lengyel model, and the self-written parallel solver), and
their agreement that seeding is mandatory and the seed is sub-one-percent is the verification statement. The
UEDGE compression ratio is checked against an independent one-dimensional arbiter (n_t/n_u about 31 vs about
27). Every figure is regenerated deterministically from the archived scan outputs by a single deposited script.
The computationally dominant edge-code sweeps and the Monte-Carlo propagation ran on a GPU
high-performance-computing campaign; the reduced-order two-point and Lengyel engine and the one-dimensional
solvers ran on commodity CPU. No proprietary or licence-gated data is required to reproduce the reduced-order
and one-dimensional results.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced physics, with any method
  condition stated plainly (for example the SD1D solve evaluated at the 5 GW/m2 divertor-throat flux, a
  condition and not a caveat, because the absolute seed fraction scales with q_par; the full-flux point is
  carried by the self-written and Lengyel solvers).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The portfolio is corroborated
against the established advanced-divertor literature (the Super-X flux-expansion gains and the demonstrably
wider detachment window measured on MAST Upgrade, the snowflake heat-flux reductions reported on NSTX and TCV,
and the Lengyel impurity-seeding framework from present devices through ITER to DEMO). The one open item is
carried as an honest, binding statement: the two-dimensional SOLPS-ITER divertor solve (gate BR-L2-A11b-s3),
which either confirms or refutes the one-dimensional screening, is the confirming step, now unblocked by the
free-boundary Super-X null.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware
   model or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-044_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the argon-seed ladder, the target-flux cascade, the Monte-Carlo closure,
  and the four-code cross-method table are shipped as CSV/JSON and rendered as inline figures regenerated from
  data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the negative-triangularity
  edge, the exhaust concept down-select, the flowing-lithium and detachment-control companions, the impurity-radiation
  model, and the thermal-hydraulics limit; a human-readable `KFE-044_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
