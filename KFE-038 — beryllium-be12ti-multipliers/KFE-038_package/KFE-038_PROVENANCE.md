# Provenance & validation, KFE-038

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding
(for example beryllium net TBR 1.054, Be12Ti 1.002, the library spread 0.5 to 0.6 percent, the canonical breeding
anchor 1.189, and the activation collapse of 39 percent in the first second).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the multiplier qualification:

| Domain | Code | Role |
|--------|------|------|
| Neutron transport | OpenMC | continuous-energy Monte-Carlo transport of the 14.06 MeV deuterium-tritium source in coupled mode on the closing geometry; the breeding ratio is scored as the tritium-production reaction rate per source neutron; multiplier sweeps reach a relative standard deviation of about 5e-4 on net TBR at 1.2e8 source histories |
| Nuclear data | FENDL-3.2 (production); ENDF/B-VIII.0 (cross-library) | the evaluated libraries; the net TBR is reproduced across FENDL-3.2 and ENDF/B-VIII.0 to 0.54 percent on beryllium and 0.63 percent on lead |
| CAD migration | DAGMC | direct-CAD Monte-Carlo pipeline carrying the one-dimensional material-swap result to CAD-faithful three-dimensional geometry (reported in the companion) |
| Activation | FISPACT-II / ALARA-class depletion | the Bateman activation and waste-routing system on the converged flux and its collapsed multigroup spectrum; per-constituent classification against the United States NRC 10 CFR 61 limits |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set and the self-sufficiency and inventory-doubling reductions |

The test bed is the blanket configuration that closes tritium at the design point: an outboard-and-divertor breeder
with the multiplier at 80 percent volume fraction, lithium-6 enrichment 0.90, a tungsten-over-steel first wall, and a
30 cm inboard mantle dedicated to tungsten-carbide and steel shield rather than breeder. Neutrons are transported
through this fixed geometry at the frozen breeder design point config-22021 (R_0 1.20 m, aspect ratio 2.5,
triangularity -0.30, kappa 2.0), and only the breeder-zone multiplier material is changed between cases, exactly as
licensed by the pebble-bed homogenisation. Five media span the credible design space: elemental beryllium and the
beryllide Be12Ti as helium-cooled pebbles, a lead pebble, and the self-cooled liquids PbLi and FLiBe. All runs use
deterministic seeds and are regenerable from the archived inputs. A neutron-balance closure check is enforced on
every run (leakage 0.121, source-normalised (n,2n)/S0 0.0339, nuclear heating 74.6 MW of the 85 MW fusion power).
The heavy first-principles transport and depletion ran on a GPU high-performance-computing campaign; the reduced-order
reductions ran on an in-house verification node, so no reduced result enters the design record without a
reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced neutronics and activation model,
  with any method condition stated plainly (for example the coverage fraction f_cov = 0.90 as a stated scaling of the
  one-dimensional lever, a condition and not a caveat; the one-dimensional, homogenised, radial-infinite-cylinder
  geometry of the capture runs; the beginning-of-life flux used for the activation inventory).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The ranking is established as a physical
result rather than a code artefact by two checks: reproduction across an independent nuclear-data evaluation
(FENDL-3.2 versus ENDF/B-VIII.0) to 0.5 to 0.6 percent, and a verification post-diction (BV-05) in which beryllium at
the closing configuration reproduces the stored on-disk breeding anchor (net TBR 1.0537 against 1.0533). The one open
item is carried as an honest, binding statement: the reported ratios are beginning-of-life values, and the coupled
depletion study that time-integrates lithium-6 burnup and helium swelling to end of life (gate BR-L2-A7d) is the
queued work.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or
   vendor named and no random-seed value printed.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder is kept distinct from the tandem-mirror burner, which is a separate machine in a separate fuel cycle; the
   burner plug field is named only to contrast two magnets.

`scripts/KFE-038_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the multiplier ranking, the breeding ladder and the activation history are
  shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the net blanket TBR lever, the concept down-select,
  the nuclear-data uncertainty, the CAD-faithful neutronics, the activation companion, the breeding ladder and the
  consumable centrepost; a human-readable `KFE-038_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
