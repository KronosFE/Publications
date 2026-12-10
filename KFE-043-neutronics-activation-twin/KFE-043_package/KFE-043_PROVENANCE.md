# Provenance & validation, KFE-043

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Values are reported per source neutron or per unit mass unless
a unit says otherwise, so they are independent of the fusion-power normalisation. Full precision is not claimed beyond
the public-canon rounding (for example the verification volume ratio 1.000000, the per-source tritium production
1.0145 plus or minus 0.0039, the first-wall decay heat 56.0 to 1.22 W/kg, and the Class-C waste index at or below
2.6e-3).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the neutronics-and-activation twin:

| Domain | Code | Role |
|--------|------|------|
| Monte-Carlo neutron and photon transport | OpenMC | continuous-energy histories tracked directly on the watertight CAD tessellation, rebuilt against the DAGMC backend; the fixed-source neutron transport that returns the breeding, heating and leakage functionals and the 175-group spectra, and the second, photon, transport step of the rigorous-two-step loop |
| CAD-to-mesh geometry | DAGMC | direct-accelerated-geometry backend; STEP faceting, watertight meshing, and the accelerated ray tracing on an oriented-bounding-box hierarchy |
| Mesh-oriented database | MOAB | stores and queries the triangular geometry and the acceleration hierarchy |
| Activation and transmutation | ALARA | solves the Bateman system pointwise via the adaptive linear-chain expansion, driven by the collapsed group spectra; forms the specific activity, decay heat and Class-C index per zone and per cooling time |
| Nuclear data | ENDF/B-VIII.0 | evaluated continuous-energy library, Doppler-broadened to the operating temperature; NJOY-processed and FENDL-benchmarked for the group collapse and an independent cross-check |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set and the twin's surrogate bookkeeping |

The chain is verified at three levels: the facet-by-facet volume identity against the analytic torus-shell solid
(serial BR-L2-A22; faceted / analytic volume ratio 1.000000), the neutron balance in which production, absorption and
leakage sum to the source within the tally error (serial BR-L1-A5; leakage 0.121, breeding ratio 1.026, at 1.2e8
histories), and the independent Serpent-class neutron-balance verifier together with the FENDL cross-check of the
nuclear data. Each run is seeded deterministically and its DAGMC geometry, OpenMC model, ALARA inputs and tally
outputs are archived as frozen anchors so the byte-identical inputs regenerate the byte-identical results. The
first-principles transport and activation ran on a GPU high-performance-computing campaign; the analytic and
cross-library checks were cross-checked on an in-house verification node, so that no reduced result enters the design
record without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Reproduced**: the criterion holds on the frozen, independently reproduced CAD-faithful transport model and the
  transport-driven activation solution, with any method condition stated plainly (for example the activation-drive
  spectra tallied in 20 batches of 20000 histories over one full-power year, a condition and not a caveat).
- **Deferred**: a strengthening or scheduled item named openly, not yet a completed production number.

A criterion is retired only by its named experiment, never by analysis alone. The result sits squarely inside
contemporary fusion-neutronics practice: CAD-faithful transport on the as-built ITER model, the rigorous-two-step
shutdown-dose method and its mesh-based descendants, the Bateman activation inventory solved by community codes, and
the 10 CFR 61.55 sum-of-fractions used since the classical long-term fusion-waste analyses. The honest items are
carried as binding statements: the demonstrated activation uses a truncated atomic-number-at-most-30 sample library,
so the first-decade first-wall inventory is a conservative lower bound while the waste classification stays robust; and
the second, photon, transport step of the rigorous-two-step loop completes the shutdown-dose map on the staged
schedule.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or
   vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder centrepost at 16.84 T is a dedicated radiation shield, distinct from the burner plug coil at 26.49 T.

`scripts/KFE-043_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the transport-chain verification, the tallied flux by zone, the activation
  inventory and the Class-C waste index are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the CAD-faithful neutronics
  chain, the component activation and waste companion, the streaming-and-dose companion, the nuclear-data uncertainty
  study, the centrepost life-limiter, the four-twin architecture, and the verification-first catalogue; a
  human-readable `KFE-043_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
