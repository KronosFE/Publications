# Provenance & validation, KFE-109

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the ratified Hyperion operating point (Q 3.076, fusion
power 85.04 MW, plasma current 9.66 MA, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0,
triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T). The balance-of-plant anchors are the power
balance and coolant duty (neutron power 67.79 MW, charged-particle power 17.25 MW, energy multiplication 1.15, blanket
thermal power 95.2 MW, helium mass flow 91.7 kg s^-1 at a 200 K rise, inlet volumetric flow about 14.8 m^3 s^-1;
BR-L1-A9), the passive decay-heat rejection (decay heat 0.95 MW at 1 s and 95 kW at 1 day, exponent 0.203, radiative
wall temperatures about 711 C and about 290 C over a 36 m^2 area at emissivity 0.5, below the about 710 C sub-damage
ceiling; BR-L1-A9), the two-magnet cryogenic envelope (centrepost 16.84 T with margin 49.5 K at load fraction 0.27; plug
coil 26.49 T with margin 37.1 K at load fraction 0.43; KX-L1-A15), the 4.5 K refrigeration penalty (about 65.7 W per W
lifted ideally, about 219 W per W for a plant at 30 percent of Carnot; BR-L1-A9), the vacuum base (about 1e-7 Pa;
BR-L1-A9, KFE-CF-SH-123), and the two conversion routes (breeder recuperated He Brayton at about 0.6 of Carnot in the
mid-30 percent range; burner direct energy conversion at 0.49 plant and 0.70 module efficiency, neutron fraction 5.44
percent; BR-L1-A9).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the balance of plant:

| Domain | Code | Role |
|--------|------|------|
| Nuclear-heating source | OpenMC Monte-Carlo neutron transport | CAD-faithful geometry; the volumetric nuclear-heating source for the blanket power split and the residual cold-mass heating |
| Activation inventory | FISPACT-II-class activation inventory | grounds the post-shutdown decay-heat anchors; the full isotope-resolved inventory is the honest next step |
| Thermal-fluid closure and transient | thermal-fluid twin (implicit Euler + Newton) | conjugate heat-transfer closure and the loss-of-forced-cooling transient; A-stable, first-order, verified against a 4e5-step reference |
| Cryogenic plant | Carnot refrigeration model + constrained load-balancing optimiser | the 4.5 K cold-mass load budget and the cryoplant load-balancer |
| Vacuum and conversion | zero-dimensional pump-down ODE; recuperated-Brayton and direct-conversion efficiency models | vacuum scheduling and the two conversion routes |

The heavy transport and sweep solves ran on a GPU high-performance-computing campaign, with the protective loops hosted
on an in-house digital-twin node. No hardware model or vendor is named, and no economic quantity is computed anywhere in
the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / constructed**: the criterion is closed on the ratified design point (the thermal balance, the
  passive decay-heat rejection, the walk-away transient, the two-magnet envelope, the refrigeration penalty, the vacuum
  base and the two conversion routes), or is constructed on the demonstrated envelope (the cryoplant load-balancer, the
  refrigeration-COP optimiser, the vacuum scheduler and the effectiveness-NTU fouling monitor).
- **Honest next step**: the balance-of-plant-level decay-heat surrogate (M_n 1.15 and the two-anchor power law) stands
  in for a full, isotope-resolved activation inventory, which is the named follow-on.

Solver correctness is established by the method of manufactured solutions and a grid-convergence-index study for the
discretised transport and thermal operators, and by cross-checking the analytic balances against the twin at the design
point; the loss-of-forced-cooling integrator is verified by a self-convergence study against a 4e5-step reference, which
confirms the first-order accuracy of backward Euler and the correctness of the analytic Jacobian.

## The honest gate
1. **A balance-of-plant-level decay-heat surrogate.** The M_n 1.15 blanket energy multiplication and the t^-0.203
   two-anchor power-law decay curve are balance-of-plant-level surrogates for a full, isotope-resolved
   activation-inventory calculation of the FISPACT-II class on the as-built material inventory. The dedicated
   activation-inventory study is the honest next step; it is expected to refine the shape of the decay-heat curve
   without overturning the passive-rejection conclusion, which already carries conservative-area margin (the compact
   plasma-facing area only) and a finite-thermal-mass transient that sits well below the quasi-static bound. The claim
   made here is deliberately the robust one: not that the decay curve is known to isotopic precision, but that passive
   rejection has so much margin that the precise shape of the curve does not change the survival conclusion.

## Firewall (public-safe by construction)
This package is the **public balance-of-plant evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign", "an in-house digital-twin node"), with no hardware model or
   vendor named and no compute-cost information. The affiliation is given as "a family-owned American company" with no
   address.
2. **Scope-level.** The breeder (Hyperion) is the machine this balance of plant serves, with a fuel mission and no
   net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine. The breeder centrepost (16.84 T) and
   the burner plug coil (26.49 T) are held distinct throughout; no cryogenic result borrows a field from the other
   device. No supply-chain, blueprint, or roadmap content beyond the public canon timeline appears; economics, siting
   and service-level content are reported separately and are not part of this deposit. The product lines are named by
   function throughout.

`scripts/KFE-109_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the power balance, the decay-heat and walk-away curves, the two-magnet and refrigeration-penalty deck,
  the vacuum pump-down and the conversion efficiencies are shipped as CSV and rendered as inline figures regenerated
  from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the cold-mass cryogenics study, the blanket and
  divertor thermal-hydraulics, the consumable centrepost, the vacuum vessel, the 26.49 T plug coil, the burner direct
  converter, the four coupled digital twins, the breeding blanket, and the CAD-faithful neutronics; a human-readable
  `KFE-109_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).
