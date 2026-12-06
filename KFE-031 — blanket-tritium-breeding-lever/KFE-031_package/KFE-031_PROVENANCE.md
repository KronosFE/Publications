# Provenance & validation, KFE-031

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the advanced-blanket net TBR ceiling 1.420, the cross-library agreement under 0.3%, the
nominal coverage fraction 0.87, the burn rate 4.769 kg-T/fpy, and the four-unit fleet export band 3.6 to 4.5
kg-T/fpy).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the net blanket TBR and the fleet model:

| Domain | Code | Role |
|--------|------|------|
| Neutron transport | OpenMC 0.15.3 | continuous-energy Monte-Carlo transport of the 14.06 MeV fusion source; the breeding ratio is scored as the tritium-production reaction rate, tally score (n,Xt) (ENDF reaction MT = 205), normalised per source particle; production runs reach a relative error of 0.01 to 0.03 on the integrated TBR at 1.2e8 source histories |
| Nuclear data | ENDF/B-VIII.0 (production); FENDL-3.2 (cross-library); ENDF/B-VII.1 (historical) | the evaluated libraries; the net TBR is reproduced across ENDF/B-VIII.0 and FENDL-3.2 to under 0.3% for every recipe |
| Variance reduction | MAGIC weight windows | iterative Monte-Carlo mesh-flux weight-window generation on a Cartesian superimposed mesh, improving the figure of merit on the deep-penetration inboard tallies by more than an order of magnitude |
| CAD migration | DAGMC | direct-CAD Monte-Carlo pipeline for the migration from the one-dimensional model to CAD-faithful three-dimensional geometry (reported in the companion) |
| Fuel cycle | fuel-cycle ODE integrator | the tritium-inventory rate equation, the closed-form inventory solution, the per-unit surplus law and the linear fleet aggregation |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The capture runs use a radial infinite-cylinder constructive-solid-geometry model (concentric cylinders with
reflective axial planes) at the frozen breeder design point config-22021 (R_0 1.20 m, aspect ratio 2.5, minor
radius 0.48 m, elongation 2.0, triangularity -0.30). The literal "A7" breeder recipe is a homogenised, volume-mixed
blanket (Eurofer-97 at 12.0 vol%, beryllium multiplier at 14.74 vol%, and Li4SiO4 ceramic breeder at 90% lithium-6
and 34.40 vol%), with a tungsten-armoured first wall and a steel reflector. The lever variables swept to reach the
advanced ceiling are all legitimate neutronics choices, none of which alters the plasma physics: lithium-6
enrichment 90 to 95%, beryllium packing fraction, a dedicated 5 cm solid-beryllium (or Be12Ti) multiplier layer,
blanket thickness, a void-reduced breeder volume fraction, and a steel reflector. All runs use deterministic seeds
and are regenerable from the archived inputs. The 14.06 MeV source is normalised to the frozen fusion power through
S_n = P_fus / E_fus = 3.01e19 per second at P_fus = 85.04 MW, consistent with a 14 MeV neutron power of 67.79 MW.
The heavy first-principles neutronics (three-dimensional OpenMC transport and full-chain depletion) ran on a GPU
high-performance-computing campaign; the reduced-order fuel-cycle integrations and the analytic self-sufficiency and
fleet reductions ran on an in-house verification node, so that no reduced result enters the design record without a
reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced neutronics and fuel-cycle model,
  with any method condition stated plainly (for example the coverage fraction f_cov = 0.87 as a stated scaling of
  the one-dimensional lever, a condition and not a caveat; the one-dimensional, homogenised, radial-infinite-cylinder
  geometry of the capture runs).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. The breeding number is established as
a physical result rather than a code artefact by two checks: reproduction across an independent nuclear-data
evaluation (ENDF/B-VIII.0 versus FENDL-3.2) to under 0.3%, and a material arbiter (lithium-metal versus Pb-15.7Li)
that changes the net TBR by only +0.004. The one open item is carried as an honest, binding statement: the
advanced-blanket ceiling of 1.420 is a one-dimensional result that requires the advanced blanket to be mechanically
and thermally designed, fabricated and qualified, and the migration to a CAD-faithful three-dimensional net TBR
(gate H-C1, the coverage gate) is the queued work that turns the coverage assumption into a computed number.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this
   deposit. The breeder tritium fleet is kept distinct from the D-3He tandem-mirror burner, which is a separate
   machine in a separate fuel cycle; burner-scale helium-3 remains lunar-gated, as developed in the companion.

`scripts/KFE-031_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the breeding lever, the coverage crossing and the surplus/fleet law are
  shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the breeding ladder, the
  CAD-faithful neutronics, the beryllium multiplier and down-select, the nuclear-data uncertainty, the consumable
  centrepost, the D-3He lunar-gate and the fleet-availability papers; a human-readable `KFE-031_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
