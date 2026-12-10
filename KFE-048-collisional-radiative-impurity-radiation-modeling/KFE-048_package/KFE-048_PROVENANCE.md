# Provenance & validation, KFE-048

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze
with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records
the code that produced it and the conditions that make it hold. Full precision is not claimed beyond the public
canon rounding (for example the tungsten core cooling factor 5.70e-32 W m3 at mean charge 61.9, the hydrogenic
budget 4.670 MW, the tungsten tolerance 0.19 MW per ppm, the core-purity target 3 ppm).

## How the evidence was produced
The radiated-power budget was closed on the frozen config-22021 plasma model by a collisional-radiative
cooling-curve run cross-checked against an independent radiation-transport solve. Each gate names the code that
produced it. The public code stack for the radiated-power ledger:

| Domain | Code | Role |
|--------|------|------|
| Coronal cooling curves | radas (KODEX) with OpenADAS ADF11 | ionisation balance, cooling factor L_z and mean charge for tungsten and argon |
| Density-resolved verification | ColRadPy | the full charge-state collisional-radiative balance where a finite-density check was wanted |
| Hydrogenic continuum budget | KRONOS_TOOLKIT CYTRAN-class solver | bremsstrahlung and reabsorbed synchrotron, independent of the ADAS route |
| Profile integral | KRONOS_TOOLKIT | the tolerance functional and the effective-charge partition on the config-22021 plasma model |

Verification is by **cross-method redundancy**: the hydrogenic radiation budget is computed two independent ways,
by the CYTRAN-class radiation-transport solver (register serial KX-L1-A3) and by the ADAS hydrogenic cooling
factor (serial BR-L2-A29), and their agreement to within 10 to 20 percent is the verification statement. The
tungsten cooling curve is corroborated against the benchmarked tungsten cooling-factor set in the published
literature: the core value and the near-1 keV maximum reproduce the established shape and magnitude. Every figure
is regenerated deterministically from the archived cooling tables by a single deposited script. The
collisional-radiative grid sweep, embarrassingly parallel over the temperature-density grid and over charge
states, ran on a GPU high-performance-computing campaign; the reduced-order profile integrals ran on commodity
CPU. No proprietary or licence-gated data is required to reproduce the results; all atomic data are public
OpenADAS.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced physics, with any method
  condition stated plainly (for example the ADAS hydrogenic cross-check evaluated with the temperature clamped at
  the 10 keV top of the hydrogenic grid, a condition and not a caveat, because the residual is the known square-root
  temperature scaling of bremsstrahlung).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The one open item is carried as an
honest, binding statement: a transport-resolved, charge-state-non-equilibrium edge collisional-radiative model
coupled to a scrape-off-layer solver is the named next step. It refines the edge argon behaviour and the seeding
efficiency but does not change the core-purity budget, which is set by the core value of the tungsten cooling
factor and is robust to the coronal assumption (grid-halving shifts the core value by less than 0.5 percent).

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware
   model or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit.

`scripts/KFE-048_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the tungsten and argon cooling curves, the hydrogenic radiation budget and
  its cross-check, and the tungsten core-purity headroom are shipped as CSV/JSON and rendered as inline figures
  regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the neoclassical
  impurity-screening transport paper, the negative-triangularity edge, the radiative-boundary density limit, the
  first-wall lifetime, the divertor portfolio, and the detachment-control companion; a human-readable
  `KFE-048_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
