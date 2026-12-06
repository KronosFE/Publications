# Provenance & validation, KFE-032

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Values are reported per source neutron unless a unit says
otherwise, so they are independent of the fusion-power normalisation. Full precision is not claimed beyond the public
canon rounding (for example the net TBR 1.120 single-null and 1.072 double-null, the port penalty 0.142 and 0.190,
the beryllium multiplication 0.396, the verification per-source ratio 1.0145 plus or minus 0.0039).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the CAD-faithful neutronics:

| Domain | Code | Role |
|--------|------|------|
| Monte-Carlo neutron transport | OpenMC | continuous-energy histories tracked directly on the watertight CAD tessellation, rebuilt against the DAGMC backend; the fixed-source transport that returns the breeding functional, the port leakage, the zone decomposition and the neutron economy |
| CAD-to-mesh geometry | DAGMC | direct-accelerated-geometry backend; imprint-and-merge, watertight faceting, and the ray-fire streaming query on an oriented-bounding-box hierarchy |
| Mesh-oriented database | MOAB | stores and queries the triangular geometry and the acceleration hierarchy |
| Parametric CAD construction | parametric CAD-to-mesh tooling | builds and material-tags the STEP solids of the community CAD-neutronics chain |
| Nuclear data | ENDF/B-VIII.0 | evaluated continuous-energy library, Doppler-broadened to the operating temperature; the same library carries the independent constructive-solid cross-check |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set and the breeding-ladder bookkeeping |

The chain is verified at three levels: the facet-by-facet volume identity against the analytic torus-shell solid
(serial BR-L2-A22; faceted / analytic volume ratio 1.000), the shot-noise convergence against the central-limit law
(the verification run reaches a relative error of 0.38% at 10^5 histories, the production run of 40 batches of 2e6
histories reaches order 10^-4 on the ratio), and the independent-geometry cross-check of CAD against a constructive
solid transported with the same OpenMC binary and the same library (serial P3-NEUT; 1.161 / 1.118). Each run is
seeded deterministically and its DAGMC geometry, OpenMC model and tally outputs are archived as frozen anchors so the
byte-identical inputs regenerate the byte-identical results. The first-principles transport ran on a GPU
high-performance-computing campaign; the reduced-order ladder and economy bookkeeping were cross-checked on an
in-house verification node, so that no reduced result enters the design record without a reference-code check. No
hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Reproduced**: the criterion holds on the frozen, independently reproduced CAD-faithful transport model and its
  independent constructive-solid cross-check, with any method condition stated plainly (for example the production
  configuration of 40 batches of 2e6 histories at lithium-6 enrichment 0.90, a condition and not a caveat).
- **Deferred**: a strengthening or scheduled item named openly, not yet a completed production number.

A criterion is retired only by its named experiment, never by analysis alone. The result sits squarely inside
contemporary fusion-neutronics practice: CAD-faithful transport on the as-built ITER model, EU-DEMO
breeding-blanket studies reporting first-wall-integrated TBRs in the 1.1 to 1.2 band once penetrations are
represented, and the classical fuel-cycle analyses that turn a bare breeding ratio into the 1.05 acceptance gate. The
one open item is carried as an honest, binding statement: the reported TBR is a beginning-of-life value, and the
lithium-6 burnup time-integration over the operating life is bounded by the ladder headroom (1.18 to 1.20) and
carried by the real-time tritium-accountancy twin.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or
   vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder centrepost at 16.84 T is a dedicated radiation shield, distinct from the burner plug coil at 26.49 T.

`scripts/KFE-032_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the breeding ladder, the port-penalty budget and the per-source neutron economy
  are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the consumable centrepost,
  the fleet-TBR arbiter, the beryllium multiplier, the breeding ladder, the nuclear-data uncertainty quantification,
  and the streaming-and-dose companion; a human-readable `KFE-032_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
