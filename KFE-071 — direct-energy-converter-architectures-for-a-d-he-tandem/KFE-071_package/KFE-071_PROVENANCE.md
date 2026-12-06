# Provenance & validation, KFE-071

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The converter anchors are the common end-loss spectrum (flux-weighted
Maxwellian over the ion-confining potential 248.7 keV at T_i 90 keV; mean 428.5 keV, 1st/99th percentiles 262/845 keV,
raw spread 0.30, BV-10); the periodic electrostatic collector (0.727 at three stages, 0.834 at six, ceiling
eta_grid 0.93, with the bound eta_DEC <= eta_grid and a floor at eta_grid 0.78, BV-10); the traveling-wave acceptance
law (eta_max 0.80, sigma_acc 0.18, 0.57 at the raw 0.30 spread, AG-CX-12); the stage-placement and throttle sensitivity
(three stages optimal against about thirteen uniform; eta_DEC 70.0 to 68.7 percent at 16 percent load, MV-CX-27); the
downstream conversion chain (HVDC-native 88.4 percent in three stages, solid-state-transformer 85.4 percent in four,
two-stage DEC-to-bus 98.2 percent, MV-CX-01/04); and the burner DEC power balance (P_ax 2719.7 MW, DEC electric
1903.8 MWe, thermal 1618.2 MWe, gross 3522.0 MWe, recirculating 2672.0 MWe, net 850 MWe, Q_E 1.318,
exhaust-to-electric 0.640, BU-L1-A10). The reference operating point the study sits on is Q_E 1.318, neutron fraction
5.44 percent, plug field 26.49 T, D–³He proton 14.68 MeV (BU-L1-A1).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the down-select:

| Domain | Code | Role |
|--------|------|------|
| End-loss spectrum | KRONOS_TOOLKIT solve_mirror | 0-D Pastukhov-Fowler power balance solved to a fixed point; reconstructs phi_i 248.7 keV over T_i 90 keV; the flux-weighted Maxwellian (shape-2 Gamma) end-loss spectrum |
| Electrostatic collector | Monte-Carlo retarding-field collector optimiser | N = 4e5 ions over the spectrum (seed fixed); each ion assigned to its collecting stage; grid potentials placed at equal-probability energy quantiles; module-efficiency curve and the eta_DEC <= eta_grid bound; statistical error ~1.6e-3 |
| Traveling-wave converter | TWDEC velocity-acceptance model | closed-form Gaussian phase-slip law eta_TW(sigma_E) on a 50-point spread grid, read out at the raw 0.30 spread |
| Duct neutronics | OpenMC/DAGMC Monte-Carlo transport | neutron penetration-streaming through the widest DEC end duct; sizes the tungsten penetration plug (0.15x the straight-duct dose) |
| Electrode material | Quantum ESPRESSO (PAW-PBE vc-relax) on GPU | relaxes the tantalum- and rhenium-free, near-neutral-enthalpy refractory electrode composition (Cr2Ti5V1W8, formation energy -0.015 eV/atom); feeds the grid-erosion/lifetime question |

The collector, spectrum, duct-transport and materials solves ran on a GPU high-performance-computing campaign, with
reduced-order and analytic layers on an in-house node so the fast, iterated models never contend with the fleet. No
hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the retarding-field and velocity-acceptance nature of the efficiency models, which
  establish the module efficiency and the architecture selection but not the full electromagnetic grid design).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The end-loss spectrum, the electrostatic efficiency curve and its grid-transparency bound, the traveling-wave acceptance
law, and the burner power balance are closed-on-model by the named solvers. The grid erosion and lifetime under the
sustained end-loss flux, and the full electromagnetic particle-in-cell design of the grids, are carried as open items
(see the honest gate).

## The honest gate
1. **Grid erosion and lifetime under the sustained 428 keV end-loss flux is the one open engineering item (AG-CX-10).**
   It sets the collector maintenance interval and the electrode-material choice. It is the next scheduled run, a
   GPU-fleet velocity-space particle-in-cell of the grids (WarpX or Smilei) coupled to the electrode-alloy sputtering
   response. It refines the module's durability, not its efficiency, and does not change the architecture selection.
2. **The efficiencies are from reduced models, not a full electromagnetic PIC of the grids.** Space-charge limits,
   beamlet neutralisation, and secondary-electron transport at the exhaust power density are constraints on the module's
   power density and thermal handling that the efficiency models do not capture.
3. **The Venetian-blind (AG-CX-09) and periodic-electrostatic-plug (AG-CX-13) collectors are carried as staged builds.**
   They are grounded on the validated electrostatic baseline and the classical literature rather than claimed here as
   measured points; they preserve an efficiency-upgrade path without being on the critical path to the frozen gain.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information.
2. **Scope-level.** The burner (Aegis and MetroVolt) is the power machine and carries the net-electric story; the
   breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The DEC plug field
   is held distinct from the breeder centrepost throughout. No supply-chain, blueprint, or roadmap content beyond the
   public canon timeline appears; economics is reported separately and is not part of this deposit. The product lines
   are named by function throughout.

`scripts/KFE-071_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the end-loss spectrum, the electrostatic efficiency curve, the traveling-wave acceptance law, the
  architecture down-select and the power-balance decomposition are shipped as CSV/JSON and rendered as inline figures
  regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the Aegis housing, the direct-energy-conversion
  baseline, the collector-physics paper, the electrode-alloy family, the end-cell/expander studies, and the HVDC-native
  downstream interface; a human-readable `KFE-071_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).
