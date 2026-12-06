# Provenance & validation, KFE-042

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with
its gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code
that produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon
rounding (for example the net makeup demand 170.2 kg-He3/fpy, the gross consumption rate 1.315 x 10^21 s^-1, the
closure ratio 192 / 105 / 45 breeders per burner, the equilibrium decay supply 0.89 / 1.62 / 3.82 kg/yr, and the
charging times 12.3 / 40.9 / 81.9 yr).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the helium-3 supply balance:

| Domain | Code | Role |
|--------|------|------|
| Fuel-cycle balance | KRONOS_TOOLKIT fuel-cycle module (KODEX) | integrates the Bosch-Hale reactivities over the burner profiles to obtain the branch powers and the consumption rate; advances the decay-reservoir ODE to equilibrium and along the transient; forms the closure functional |
| Reactivity | Bosch-Hale R-matrix parameterisation | Maxwellian reactivities for the D-3He channel and the two D-D branches that set the burn and reseed rates |
| Neutron source and parasitic D-D budget | OpenMC with a DAGMC direct-CAD pipeline on ENDF/B-VIII.0 | cross-checks the 14 MeV and D-3He neutron source terms that fix the neutron fraction and the parasitic D-D budget |
| Burner operating point | global Monte-Carlo uncertainty quantification | a 4 x 10^4-sample ensemble over the plug and central-cell design variables locates the operating point and returns the engineering gain with its spread (KX-L1-A5-BU) |
| Surplus-tritium rate | breeder blanket neutronics (companion breeding-ladder analysis) | supplies the per-unit surplus-tritium rate that sets the equilibrium decay supply |

The closure question is posed as a comparison of two rates: the rate at which a burner consumes helium-3 and the rate
at which a breeder can source it by tritium decay. The burner consumption is fixed by the D-3He branch power
(3868 MW of a 4298.5 MW total) and the 18.35 MeV released per reaction, giving a gross rate of 1.315 x 10^21 s^-1;
crediting the 18.1% in-machine D-D reseed gives the net makeup demand of 170.2 kg/fpy. The breeder supply is the
equilibrium of a first-order decay reservoir fed by the surplus-tritium rate: at equilibrium the decay helium-3 rate
equals the surplus-tritium rate (0.89 / 1.62 / 3.82 kg/yr), the reservoir charges on the tritium mean life
(17.77 yr), and it demands a standing bank of 15.8 to 67.9 kg per unit. The first-principles reaction-rate and
reservoir numerics ran on a GPU high-performance-computing campaign; the reduced-order balance and ODE layers, and
the analytic closure reductions, ran on an in-house verification node, so that no reduced result enters the design
record without a reference check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced balance, with any method
  condition stated plainly (for example the equilibrium-reservoir idealisation, the single reference burner operating
  point, the fixed D-D recycle fraction).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The closure result is established as a bookkeeping identity: the consumption rate is reproduced independently from
the branch-power ledger and from the annual-mass route, and the two agree; the branch powers sum exactly to the
total fusion power (3868.0 + 124.8 + 129.7 + 176.0 = 4298.5 MW); and the closure ratios reproduce the frozen
BR-OUT-4 anchor 192 / 105 / 45 within rounding (the low-end formula value 170.2 / 0.89 = 191.2 rounds to the anchor
192). The terrestrial and lunar supply benchmarks are reported as **estimated** rows drawn from cited literature,
not as Kronos results.

## The honest findings
1. **The lunar-supply timeline is an external input.** The approximately 2038 to 2040 gate on burner-scale helium-3
   is a program assumption drawn from the lunar-resource literature and mission planning, not a result of the balance
   presented here. The balance establishes only that no indigenous, terrestrial route closes the loop, leaving the
   lunar route as the residual supply and its schedule as an external input.
2. **The lunar-scale sizing is schematic.** Sourcing one burner-year of 170.2 kg at a 15 wt-ppb regolith grade
   requires processing of order 11.3 million tonnes of regolith and mining of order 2.5 km^2 to 3 m depth per
   burner-year. This is a schematic estimate from cited regolith concentrations, presented to show that the lunar
   route is an industrial undertaking on a late-2030s timescale, not a Kronos result.

Neither finding affects the sign or the order of magnitude of the closure ratio, which is set by the
two-order-of-magnitude gap between supply and demand that no admissible parameter choice closes.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property
   framing, and financials are dropped; only serial, machine, layer, domain, title, and verdict are published.
   Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model
   or vendor named and no compute-cost information.
2. **Scope-level.** Neither machine is presented as net-power; the breeder's helium-3 is a strategic co-product, not
   revenue, and decay-sourced supply is not fleet fuel. No supply-chain, blueprint, or roadmap content beyond the
   public canon timeline appears; economics is reported separately and is not part of this deposit. The breeder and
   the D-3He tandem-mirror burner are named by function and kept distinct, and their two magnets (the breeder
   centrepost and the burner plug) are never conflated.

`scripts/KFE-042_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the closure ladder, the supply-versus-demand gap, the decay transient, and the
  burner branch ledger are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the breeding ladder, the
  breeding lever, the advanced-fuel scorecard, the isotope and helium-3 co-production mission, the integrated
  platform and helium-3 flywheel, and direct energy conversion; a human-readable `KFE-042_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and
  a canon verifier.
