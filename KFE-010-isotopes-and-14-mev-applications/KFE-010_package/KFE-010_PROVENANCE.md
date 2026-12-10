# Provenance & validation, KFE-010

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public
freeze with its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and
records the code that produced it and the conditions that make it hold. Full precision is not claimed beyond
the public canon rounding (for example Q = 3.076, A_sat 2.04 kCi, 1,981 Ci per 100 g).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for this record:

| Domain | Code | Role |
|--------|------|------|
| Source term & equilibrium | KRONOS_TOOLKIT (KODEX) | fixes S_n from the fusion power; reduced-order context |
| Neutron transport / production / damage | OpenMC + ENDF/B-VIII.0 | 3-D Monte-Carlo, 1.2x10^8 histories, 175-group tallies |
| CAD-faithful geometry | DAGMC | direct CAD tracking cross-check |
| Activation / transmutation / shutdown-dose | FISPACT-II | Bateman inventory, rigorous-two-step (R2S) source terms |
| Primary-damage cascades | SPECTRA-PKA + LAMMPS | recoil spectra to molecular-dynamics cascade evolution |
| Neoclassical cross-check | Sauter | bootstrap / conductivity context |

The first-wall and blanket balance was tallied over a full three-dimensional model with 1.2x10^8 source
histories, driving the first-wall group fluxes below 1% relative error, with deep-penetration target-station
and centrepost tallies converged by geometry-split weight windows. The computationally dominant Monte-Carlo
neutronics ran on a GPU high-performance-computing campaign; the activation and inventory solves run on
commodity CPU. The molybdenum-99 anchor is cross-checked two ways: against the closed-form saturation relation
using ENDF point data (about 15% agreement) and against the frozen three-dimensional target-station tally.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced physics, with any
  requirement-class input stated plainly.
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. For this record the
molybdenum-99 yield is closed-on-model and reproduced two ways; the alpha-emitter and byproduct yields are
carried honestly as **capability projections**, not operating yields; the materials-facility multipliers are
a like-for-like capability ratio against published facility specifications, not measured specimen throughput.
The distance from closed-on-model to closed-demonstrated is a dedicated target-station and irradiation
campaign on a first-of-a-kind machine around 2030-31.

## The validator gates behind this record
| Serial | Domain | Title | Verdict |
|--------|--------|-------|---------|
| BR-L1-A5 | neutronics | 3-D Monte-Carlo neutron transport (OpenMC ENDF/B-VIII.0) | reproduced |
| BR-L1-A6 | tritium | Tritium-cycle surplus and startup-inventory model | reproduced |
| BR-L1-A9 | thermal | Blanket thermal-hydraulics and walk-away decay-heat | reproduced |
| BR-OUT-2 | isotope | Helium-3 domestic flow | reproduced |

The materials-qualification capability resolves against closure criterion **H-C3**. Each gate carries a
live-recompute card at kronosfusionenergy.com/Physics_Validation_Simulation.

## Firewall (public-safe by construction)
This package is the **public physics-and-engineering evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment detail, intellectual-property framing,
   and financials are dropped; only serial, machine, domain, title, and verdict are published.
2. **Scope-level.** The breeder makes no net-electricity claim; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; the isotope and test yields are booked as capability, and
   economics is reported separately and is not part of this deposit.

`scripts/KFE-010_verify_canon.py` asserts the public canon is present and the competing-interests line is
exact; the full internal firewall sweep runs at build time and is not shipped.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the molybdenum-99 build-up, the flux-scaling, the materials-capability,
  and the source-trade data are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register and sibling papers and to the KODEX code
  family; a human-readable `KFE-010_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
