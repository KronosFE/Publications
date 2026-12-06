# Provenance & validation, KFE-040

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding
(for example the burn rate 4.769 kg-T/fpy, the ladder net TBRs 1.062 / 1.190 / 1.419, the per-unit surplus
0.30 / 0.91 / 2.0 kg-T/yr, the required TBR 1.28, the start-up charge 2.38 / 4.77 / 9.54 kg-T, and the fleet doubling
times 11.2 / 3.6 / 1.7 yr).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the breeding ladder and the fuel-cycle model:

| Domain | Code | Role |
|--------|------|------|
| Neutron transport | OpenMC 0.15.3 | continuous-energy Monte-Carlo transport of the 14 MeV fusion source on CAD-faithful STEP-to-DAGMC geometry; the breeding ratio is scored as the tritium-production reaction rate, tally score (n,Xt) (ENDF reaction MT = 205), normalised per source particle; sub-percent net-TBR relative standard error at 1.2e8 source histories per configuration |
| Nuclear data | ENDF/B-VIII.0 | the evaluated library, production result; the twelve-configuration blanket sweep is driven on it |
| CAD geometry | DAGMC | direct-CAD Monte-Carlo pipeline representing the centrepost, blanket manifolds and penetrations as-built |
| Activation / depletion | CRAM48 | Chebyshev Rational Approximation Method for the stiff Bateman depletion system over a 3820-nuclide chain, bounding the non-recoverable-loss term and the shutdown-dose environment |
| Fuel cycle | fuel-cycle ODE integrator | the compartment inventory rate equations, the closed-form surplus law, the required-TBR accounting, the start-up charge, the doubling law and the linear fleet aggregation |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | frozen-anchor regression of the fuel-cycle laws; reproduces 19 of 19 canonical anchors byte-for-byte |

The capture runs use the frozen breeder design point config-22021 (R_0 1.20 m, aspect ratio 2.5, minor radius 0.48 m,
elongation 2.0, triangularity -0.30). The 14 MeV source is normalised to the frozen fusion power through
S_n = P_fus / E_DT = 3.02e19 per second at P_fus = 85.04 MW, consistent with a 14 MeV neutron power of 67.79 MW; the
global neutron balance closes with a leakage fraction of 0.121 and a first-wall nuclear heating of 74.6 MW. All runs
use deterministic seeds and are regenerable from the archived inputs. The heavy first-principles neutronics
(three-dimensional OpenMC transport and full-chain depletion) ran on a GPU high-performance-computing campaign; the
reduced-order fuel-cycle integrations and the analytic surplus, required-TBR and fleet reductions ran on an in-house
verification node, so that no reduced result enters the design record without a reference-code check. No hardware
model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced neutronics and fuel-cycle model,
  with any method condition stated plainly (for example the surplus law reduced from the full compartment balance
  under the small-loss, small-decay-drain design intent; the one-full-power-year charge adopted as the reference
  start-up inventory I_0).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The surplus law is established as a
physical result rather than a bookkeeping convenience by its exact reproduction of the register scenario anchors
(1.6215 kg-T/yr at TBR 1.34; 3.8152 at TBR 1.80). The one open item is carried as an honest, binding statement: the
advanced-blanket ceiling of net TBR 1.42 requires the advanced blanket to be built and qualified, not merely computed,
and the standing in-vessel inventory that sets the safety basis is computed by the accountancy and safety companions
and flagged here rather than asserted (gate H-G1).

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or
   vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder tritium fleet is kept distinct from the D-3He tandem-mirror burner, which is a separate machine in a
   separate fuel cycle; burner-scale helium-3 remains lunar-gated, as developed in the companion.

`scripts/KFE-040_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the breeding ladder, the doubling and fleet laws are shipped as CSV/JSON and
  rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the net-TBR lever, the
  CAD-faithful neutronics, the nuclear-data uncertainty, the accountancy twin, the D-3He lunar-gate, the blanket
  down-select and the safety case; a human-readable `KFE-040_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
