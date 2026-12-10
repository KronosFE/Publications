# Provenance & validation, KFE-036

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the largest Class-C index 9.4 x 10^-3, the first-wall flux 5.628 x 10^14 n/cm2/s, the one-year decay heat
62 W/kg, the plasma thermal energy 16.06 MJ, the net tritium export 3.79 kg/yr).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the activation and waste study:

| Domain | Code | Role |
|--------|------|------|
| Neutron transport | OpenMC + DAGMC | continuous-energy Monte Carlo on ENDF/B-VIII.0 with CAD-faithful geometry; 175-group VITAMIN-J flux tally (BR-L2-A23) |
| Transmutation and decay | ALARA | full-chain Bateman inventory, adaptive linear-chain expansion truncated at 1e-7; activity, decay heat and 10 CFR 61 waste indices (BR-L1-A10) |
| Inventory cross-check | FISPACT-II | independent matrix-exponential inventory for cross-validation (BR-L1-A10) |
| Matrix exponential | CRAM | Chebyshev Rational Approximation Method; machine-precision, unconditionally stable across the Bateman stiffness |
| Shutdown dose | rigorous-two-step (R2S) | the activated inventory defines a decay-photon source for a second transport solve |
| Design point / fuel / energy | KRONOS_TOOLKIT (KODEX) | design-point anchor set, fuel balance (net tritium 3.79 vs toolkit 3.836), stored-energy terms (ENV-A3, ENV-A4) |

Two model fidelities are used and cross-checked: a full three-dimensional tally that fixes the R2S source spectra and
the absolute normalization, and a two-zone plane-slab inventory model (a 3 cm EUROFER-97 first wall backed by a 50 cm
breeder zone of EUROFER with a beryllium multiplier and a Li4SiO4 ceramic enriched to 90% Li-6) for the extended-fluence
per-component classification. The two fidelities agree on the trajectory and on the class assignment, and the two
inventory solvers (ALARA and FISPACT-II) agree on all one-full-power-year trajectories. The physical flux is placed on
an absolute basis by the fusion source rate S_n = P_fus / Q_DT = 3.02 x 10^19 n/s; the uncollided-current estimate at
the 1.89 MW/m2 wall load (8.39 x 10^13 n/cm2/s) is consistent with the tallied first-wall value once in-scattered
contributions are included. The Monte Carlo transport and the parametric cooling sweeps ran on a GPU
high-performance-computing campaign; the inventory solve and the analytic cross-checks were evaluated on an in-house
verification node, so that no reduced result enters the design record without a reference check. No hardware model or
vendor is named, and no compute-cost figure is reported.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the quantity is reproduced on the frozen, independently re-run transport-then-inventory chain
  with any method condition stated plainly (for example the hundred-year breeder residue given under a no-purge tritium
  accounting that books bred tritium in place, a condition and not a caveat).
- **Closed-demonstrated**: the named confirming calculation has restored the omitted channels or measured the quantity.

A result is retired only by its named confirming analysis, never by a reduced model alone. The one open item is carried
as an honest, binding statement: the tungsten and tantalum activation cross-sections were absent from the reduced
library used for the first-wall component, so the tungsten armour was excluded and the EUROFER re-normalized to its
exact retained number densities; the first-wall 0-to-10-year activity and decay-heat figures are conservative lower
bounds that can only rise modestly when the W/Ta channels are restored on the same ALARA chain. This does not affect the
central result: the Class-C index margin is two orders of magnitude, and the long-lived fraction is set by the absence
of Nb/Mo/Zr rather than by W/Ta. The embodied-material figures are reference-class
order-of-magnitude estimates.

## Firewall (public-safe by construction)
This package is the **public engineering evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute
   descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor
   named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   on-axis field (8.0 T) and the peak centrepost field (16.84 T) are kept as the two distinct magnet systems they are.

`scripts/KFE-036_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the activity-decay trajectories, the per-component 10 CFR 61 waste indices and the
  waste-class clearance timeline are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the breeder platform, the register, the isotopes paper, the
  REBCO-irradiation paper, and the magnets paper; a human-readable `KFE-036_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
