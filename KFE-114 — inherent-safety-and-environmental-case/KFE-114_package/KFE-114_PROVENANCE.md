# Provenance & validation, KFE-114

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its gate
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced it and the
conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for example the blanket mobilizable
pool 4.8 g, the processing inventory ~675 g, the specific activity of tritium 3.56e14 Bq/g, the design-basis source term 1.71e15
Bq, the emergency-planning-zone radius 0.69 km under bounding F/2 weather, the plasma stored energy 16.06 MJ, the first-wall decay
heat 56.0 W/kg at shutdown, the first-wall activity 2.64e14 Bq/kg at shutdown and 2.70e7 Bq/kg at 100 years, the 10 CFR 61 Class-C
index 2.6e-3, and the first-wall permeation 0.082 g/m2/fpy).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the safety chain, several solvers coupled and verified
independently:

| Domain | Code | Role |
|--------|------|------|
| Tritium inventory ledger | KRONOS fuel-cycle toolkit | compartment ODE for the standing pools (blanket 4.8 g, processing ~675 g) and the burn throughput (BR-CX-17, BR-SX-17, BR-L1-A6) |
| Neutron transport & activation | OpenMC + DAGMC | CAD-faithful continuous-energy Monte Carlo, rigorous-two-step (R2S) inventory and depletion for the 14 MeV spectrum, specific activity, decay heat and shutdown dose, normalized to 85.04 MW (BR-L2-A23, BR-L1-A10) |
| Permeation | FESTIM / TMAP-class | finite-element McNabb-Foster diffusion-trapping on the 0.5 mm W / 2 mm RAFM first-wall stack; first-wall permeation 0.082 g/m2/fpy (BR-L2-A25) |
| Decay-heat balance | walk-away energy balance | post-shutdown decay power and the passive radiative-rejection balance (BR-L1-A9, ENV-A3) |
| Dispersion, dose & EPZ | this paper's solver | ground-level Gaussian plume (Briggs open-country coefficients), HTO committed-dose integral and the EPZ root, with a Monte-Carlo meteorological ensemble |
| Design point | KRONOS_TOOLKIT (KODEX) | the frozen design-point anchor set (BR-L1-A13) |

The safety chain is built so the dominant hazard is identified rather than asserted: the mobilizable-tritium source term, not the
fusion power, sets the off-site consequence, and the dose, EPZ, decay-heat, activation and permeation layers are each solved from
their governing equations on one frozen design point. Two conservatisms are built into the dose calculation: a ground-level
release with no plume rise or building-wake dilution, and no credit for radioactive decay, deposition or plume depletion between
source and receptor, each of which would only reduce the computed dose. The transport-heavy layers ran on a GPU
high-performance-computing campaign; the analytic source-term, dispersion and walk-away layers were evaluated on an in-house
digital-twin node, so that no reduced result enters the design record without a reference check. No hardware model or vendor is
named, and no compute-cost figure is reported.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the quantity is reproduced on the frozen, independently re-run solver with any method condition stated
  plainly (for example the R2S transport tallies converged to below 5% statistical error in the first-wall and breeder-zone cells
  and checked by halving the mesh, and the permeation flux verified against the exact two-layer analytic steady solution).
- **Closed-demonstrated**: the named confirming calculation has resolved the reduced model or measured the quantity.

A result is retired only by its named confirming analysis, never by a reduced model alone. Three honest bounds are carried. First,
the dispersion model is a bounding Gaussian plume and assumes full oxidation to HTO; a site-specific consequence assessment with a
validated dispersion code and real meteorology would be required for a license. Second, the accident source term is a
barrier-attenuated fraction of a computed standing inventory, and the release fractions are parametric bounds rather than the
output of a plant-specific fault-tree and mobilization analysis. Third, the embodied-carbon and materials life-cycle figure is
supportable only at published-LCA-class fidelity until a bill-of-materials inventory is performed for the actual design (ENV-A1).
None of these changes the conclusion: the mobilizable tritium inventory is the dominant hazard, the resulting EPZ is sub-kilometre
for the realistic design-basis release, and there is no meltdown mechanism by construction.

## Firewall (public-safe by construction)
This package is the **public engineering evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, machine, layer, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content beyond the
   public canon timeline appears; economics is reported separately and is not part of this deposit. The on-axis field (8.0 T) and
   the peak centrepost field (16.84 T) are kept as the two distinct magnet systems they are, and the breeder centrepost and the
   burner plug coil are never conflated. The burner is carried only as the more favourable, neutron-lean contrast where relevant.

`scripts/KFE-114_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results scorecard,
  dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the tritium inventory ledger, the dose-versus-distance and EPZ-versus-mass families and the
  activation trajectories are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the tritium fuel-cycle model, the neutronics-and-activation twin, the
  activation and waste-routing record, the permeation-barrier record, the breeder platform, and the register; a human-readable
  `KFE-114_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon verifier.
