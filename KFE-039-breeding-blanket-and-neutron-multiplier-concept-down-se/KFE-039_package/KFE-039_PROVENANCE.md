# Provenance & validation, KFE-039

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the reference net TBR 1.0258, the advanced-blanket ceiling 1.419, the breeder-form thermal pass
at 516 degC against the 712 degC as-configured ceramic bed, and the burn rate 4.769 kg-T/fpy).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the blanket and neutron-multiplier down-select:

| Domain | Code | Role |
|--------|------|------|
| Neutron transport | OpenMC 0.15.3 | continuous-energy Monte-Carlo transport of the 14.06 MeV fusion source; the breeding ratio is scored as the tritium-production reaction rate, tally score (n,Xt) (ENDF reaction MT = 205), normalised per source particle; each reference balance uses 1.2e8 source histories with a statistical error of +/- 0.010% on the reference net TBR |
| Nuclear data | ENDF/B-VIII.0 | the evaluated nuclear-data library; a Pb-15.7Li cross-library arbiter run confirms the ranking is not a single-library artifact |
| CAD-to-Monte-Carlo | DAGMC | direct-CAD Monte-Carlo pipeline carrying the as-drawn blanket, first-wall, multiplier, shield and centrepost geometry into the transport solver, so the coverage is evaluated on the real three-dimensional geometry rather than an idealised cylinder |
| Variance reduction | adjoint-importance weight windows | concentrate histories in the deep-penetration inboard shield where the inboard breeding contribution is otherwise poorly resolved |
| Depletion / activation | CRAM-48 | Chebyshev-rational depletion of the Bateman equations on the real first-wall spectrum for the activation feasibility gate (reported in the activation companion) |
| Conjugate heat transfer | two-dimensional CHT model | the breeder-form thermal problem with the volumetric nuclear heating taken directly from the neutronics deposition tally, so the thermal and neutronic solutions share one source of truth |
| Fuel cycle | fuel-cycle ODE integrator | the tritium-inventory rate equation, the surplus law and the startup-inventory model |
| Reduced-order design point | KRONOS_TOOLKIT (KODEX) | design-point anchor set |

The transport runs sample the equilibrium emissivity of the frozen breeder design point (Q 3.076, P_fus 85.04 MW,
delta -0.30). The reference beryllium-packed ceramic recipe closes the neutron balance to the source term: net TBR
1.0258 as the additive ledger inboard 0.2299 plus outboard 0.7960, boundary leakage 0.12064, (n,2n)/source 0.0339,
first-wall fast flux 6.999e14 n/cm2/s (E > 0.1 MeV), and nuclear heating 74.6 MW of the 85.04 MW fusion power. The
lever variables ranked across the concepts are all legitimate neutronics choices: multiplier type (none, packed
beryllium, a dedicated solid-beryllium layer, Be12Ti), beryllium volume fraction, outboard breeding-zone thickness,
lithium-6 enrichment, effective three-dimensional coverage, and breeder form (ceramic, liquid lithium, Pb-15.7Li).
The heavy first-principles neutronics (three-dimensional OpenMC transport and the CRAM-48 depletion) ran on a GPU
high-performance-computing campaign; the reduced-order and analytic fuel-cycle layers ran alongside on an in-house
HPC node so the transport fleet was never idle. No cost figures are reported anywhere, and no hardware model or
vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced neutronics and thermal model,
  with any method condition stated plainly (for example the coverage fraction as a stated scaling of the
  one-dimensional lever, a condition and not a caveat; the as-configured, two-dimensional conjugate-heat-transfer
  geometry of the HCPB thermal run).
- **Closed-demonstrated**: the named retirement experiment has measured the criterion on hardware.

A criterion is retired only by its named experiment, never by analysis alone. Three verification gates are enforced
on the neutron economy: a neutron-balance closure to the source term; a fuel-cycle anchor match, the surplus law
reproducing its register anchors exactly at TBR 1.34 and 1.80; and a cross-library arbiter, a Pb-15.7Li transport
model agreeing with the lithium-metal net TBR to within +0.004. The one open item is carried as an honest, binding
statement: the radial-budget trade between the multiplier thickness and the inboard centrepost shield (the S4
radial-space closure), together with the as-configured HCPB thermal qualification, is the queued work (gate HX-02).

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   breeder is kept distinct from the D-3He tandem-mirror burner, which is a separate machine in a separate fuel cycle
   and is named by function throughout.

`scripts/KFE-039_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the TBR ladder by concept, the coverage discount and the breeder-form thermal
  and barrier data are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the integrated-platform
  overview, the net blanket TBR and breeding fleet, the CAD-faithful neutronics, and the activation and
  waste-routing papers; a human-readable `KFE-039_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
