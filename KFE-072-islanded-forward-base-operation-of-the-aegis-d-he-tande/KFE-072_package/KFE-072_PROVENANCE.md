# Provenance & validation, KFE-072

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. The frozen operating point is Q_E 1.318 (the damped-Newton root
1.31812, quoted 1.318), neutron fraction 5.44 percent, and DEC efficiency 0.70 (design basis; 0.49 floor); the net-output scaling, the islanded
envelope, the black-start store, the fuel-autonomy package, and the helium-3 flows follow as frozen gates.

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the islanded-operation case:

| Domain | Code | Role |
|--------|------|------|
| Power balance / net-output scaling | KRONOS_TOOLKIT 0-D tandem-mirror power-balance solver (Pastukhov-plug, Mode-M) | closes the confinement, direct-conversion and net-power relations self-consistently; returns Q_E 1.318, f_n 5.44%, and the +104.2 / +850.0 / +2831.9 MWe scaling points |
| Fuel cycle / inventory | KRONOS_TOOLKIT fuel-cycle and inventory model | integrates the helium-3 and tritium reservoirs; breeder banked 0.9 kg/yr, burner recycle 18.1%, self-bred tritium 32 kg/fpy, net demand 170.2 kg/fpy |
| Neutronics | Monte-Carlo neutronics with CAD geometry | neutron fraction, neutron power, the burn-lean budget (234 to 93.5 MW) and the shielded-housing dose |
| Tritium transport | tritium-transport model | in-vessel retention, permeation, and the self-bred-tritium accountancy |
| Islanded dispatch / control | microgrid dispatch and control simulator | integrates the bus balance, the plasma lag and the buffer state; exercises the AI load-following controller and the black-start sequencer under a certified control-barrier clamp |

The offline multi-physics Monte-Carlo, the twin retraining and the model-discovery pipeline ran on a GPU
high-performance-computing campaign; the reduced-order and analytic layers (the 0-D power balance, the fuel-cycle
inventory integration, and the microgrid dispatch simulation) ran on an in-house computing node, so the fast
control-loop evaluation never contends with the training fleet. No hardware model or vendor is named, and no compute-cost
information is part of this record.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the 0-D nature of the power balance, the reduced-order treatment of the islanded dispatch,
  the concept-class status of the load-following envelope).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The net-output scaling, the black-start store, the fuel-autonomy package, the helium-3 flows and the burn-lean trade are
closed-on-model (adjudicated gates) by the named solvers; the islanded load-following envelope is a modelled,
concept-class result whose full closed-loop demonstration on the plant twin is the next verification step. The
fleet-closure requirement is reported as the one honest gate.

## The honest gate
1. **Fleet-scale helium-3 supply is the one gated input.** A plant-scale burner's 170.2 kg/fpy net helium-3 demand
   requires about 45 to 190 breeders per burner across the plausible net breeding-ratio range (TBR 1.186 to 1.80), so the
   indigenous breeder-burner flows seed and partly sustain the loop but do not close it at single-unit scale. Fleet-scale
   helium-3 is lunar-gated on a late-2030s schedule; near-term units run on bankable, tritium-derived and self-bred
   helium-3.
2. **The islanded load-following envelope is a modelled, concept-class result.** The DEC-trim, buffer-rating and
   black-start numbers are adjudicated gates, while the full closed-loop demonstration on the plant twin is the next
   verification step.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information.
2. **Scope-level.** The burner (Aegis) is the power machine and carries the net-electric story; the breeder (Hyperion)
   is a separate machine with a fuel mission and makes no net-electricity claim. No supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics is reported separately and is not part of this deposit.
   The product lines are named by function throughout.

`scripts/KFE-072_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the net-output scaling, the islanded load-following envelope, the black-start audit, the fuel-autonomy
  package, the helium-3 symbiosis flows, the burn-lean trade and the fleet closure are shipped as CSV/JSON and rendered
  as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the Aegis burner, the direct converter, the
  design-space map, the recirculation closure, the neutron-lean siting case, the helium-3 fuel cycle, the blanket
  breeding lever, and the MetroVolt interface; a human-readable `KFE-072_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford and G. L. Kulcinski).
