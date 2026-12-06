# Provenance & validation, KFE-034

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the Li-7(n,n't) spread -66.1%, the Be-9(n,2n) spread -55.1%, the light-channel variance share
about 95%, the usable band about +/- 3%, the cross-library reproduction 0.3%).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the nuclear-data uncertainty quantification:

| Domain | Code | Role |
|--------|------|------|
| Data processing | NJOY21 (v1.2.74) | RECONR reconstructs pointwise cross-sections to a 0.1% tolerance; BROADR Doppler-broadens; collapse to multigroup. Confirmed live: RECONR on the Be-9 ENDF/B-VIII.0 tape (MAT 425) produced a valid pointwise-ENDF tape |
| Evaluated data | ENDF/B-VIII.0 | reference cross-sections and covariances; the light breeding and standard channels anchored by the international neutron-data standards evaluation |
| Monte-Carlo transport | OpenMC | three-dimensional continuous-energy TBR transport on CAD-faithful DAGMC geometry; the net TBR response and the FENDL-3.2 cross-library reproduction |
| Default-model data | TALYS | optical-model, Hauser-Feshbach and pre-equilibrium default-model comparison cross-sections at 14.06 MeV for Be-9, Li-7 and W-184 |
| Sensitivity / uncertainty | adjoint / generalised-perturbation S/U | first-order channel sensitivities and the sandwich-rule variance partition |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The reference TBR tally converges at 1.2 x 10^8 source histories, at which the Monte-Carlo statistical error (which
falls as N to the minus one half) is negligible against the nuclear-data band; the balance closes with leakage
fraction 0.121 and 74.6 MW of neutron heating for the literal blanket recipe (net TBR 1.026), rising to the canon
anchor TBR 1.189 at 90% blanket coverage on the solid-beryllium lever. Evaluated-data provenance is confirmed by
reading ENDF/B-VIII.0 values directly from the library (for Li-7, the sum of pseudo-level inelastic partials MT52 to
82 reproduces the total triton-production cross-section MT205 to four significant figures). Independent-library
reproduction against FENDL-3.2 bounds the code-path contribution to 0.3%. The first-principles processing and
transport ran on a GPU high-performance-computing campaign; the sensitivity and sandwich-rule evaluations were
cross-checked on an in-house verification node, so that no reduced result enters the design record without a
reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced processing and transport stack and
  its channel-resolved propagation, with any method condition stated plainly (for example the model-form spread as a
  bounding proxy for the no-evaluation uncertainty, a condition and not a caveat).
- **Closed-demonstrated**: the named retirement experiment (a differential or integral measurement of the risk
  channels) has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The channel ranking found here
reproduces, on an independent device and code stack, the qualitative finding of published DEMO sensitivity and
uncertainty studies (lithium, beryllium and structural-iron channels lead, with an evaluated-covariance band at the
per-cent level). The one open item is carried as an honest, binding statement: the TALYS-versus-ENDF spread is a
model-form proxy, and a complete uncertainty budget would sample the evaluated covariance matrices of ENDF/B-VIII.0
directly, either by the deterministic sandwich rule with the full block covariance or by Total-Monte-Carlo random
sampling, and would resolve the cross-channel covariance terms the proxy neglects (gate BR-L2-A28). It does not
change the central value.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only channel, role, cross-section, deviation, class, gate and verdict are
   published. Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no
   hardware model or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   device's product is tritium, helium-3 and 14 MeV neutrons, named by function.

`scripts/KFE-034_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen channel spreads, the sensitivity and spread plane, and the tolerance-by-source ladder
  are shipped as CSV/JSON and rendered as inline figures regenerated from data, with a sortable channel table.
- **Interlinking:** DataCite `relatedIdentifiers` to the net-TBR analysis, the CAD-faithful neutronics, the
  beryllium multiplier study, the global sensitivity analysis, the register, and the breeder platform; a
  human-readable `KFE-034_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
