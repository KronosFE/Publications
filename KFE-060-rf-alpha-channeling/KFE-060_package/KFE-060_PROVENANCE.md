# Provenance & validation, KFE-060

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. The headline channeling results (recoverable charged fraction 8
percent to about 80 percent, recovery up to 195 MW into the fuel ions, plug-localised warm-fill RF 40 to 110 MW, the
precluded full-volume fill of about 3.7 GW) are serial BU-L2-A8; the frozen operating point (Q_E 1.318, P_fus 4298.5 MW,
phi_i 248.75 keV, neutron fraction 5.44 percent) is serial BU-L1-A1 and is an input, never re-fitted.

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the channeling study:

| Domain | Code | Role |
|--------|------|------|
| Channeling kinetics | KRONOS_GPU_FP (in-house GPU Fokker-Planck module) | bounce-averaged Fokker-Planck plus RF quasilinear kinetics in a reduced (v, xi) velocity space; conservative finite-volume discretisation to a steady residual below 1e-8; recoverable fraction 8 to 80 percent, recovery up to 195 MW (BU-L2-A8) |
| Operating point (input) | KRONOS_TOOLKIT reduced-order mirror engine | the frozen M-45 0-D power balance; Q_E 1.318, P_fus 4298.5 MW, phi_i 248.75 keV (BU-L1-A1), an input never re-fitted |
| RF deposition / accessibility | GENRAY ray-tracing code | resonant deposition and wave accessibility cross-check along the field profile |
| Mirror kinetics cross-check | CQL3D-M bounce-averaged mirror solver | Fokker-Planck plug and end-loss kinetics cross-check |
| Loss-cone microstability | WarpX particle-in-cell; LEOPARD and Smilei | DCLC and AIC velocity-space branches setting the warm-fill requirement (BU-L2-A5, BU-L2-A7) |
| Discretisation verification | V and V suite (MMS / GCI / Sobol) | manufactured-solution convergence; observed order of accuracy 1.98 (KX-L1-A6) |

The heavy sampling and kinetic solves ran on a GPU high-performance-computing campaign; the reduced-order kinetics were
cross-checked against the ray-tracing and particle-in-cell codes, so that no reduced result enters the design record
without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the reduced two-dimensional nature of the kinetic solve, the idealised wave field standing
  in for a self-consistent ICRF launcher, and the magnetic-only loss-cone boundary).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The recoverable-fraction lever, the RF ledger, and the classical split are closed-on-model by the verified kinetic
solver; the solver itself is verified by the manufactured-solution convergence to observed order 1.98. The
plugged-branch antenna coupling, the self-consistent wave-field solve, and the residual AIC branch are carried as open
items (see the honest gate).

## The honest gate
1. **The channeling lever is a reduced-model result.** The 80 percent recoverable fraction and the 195 MW recovery are
   outputs of a two-dimensional (v, xi) bounce-averaged Fokker-Planck solve with a quasilinear RF operator,
   zero-dimensional in configuration space, with an idealised wave field and no full ICRF ray tracing, mode-conversion
   physics, or resonance-overlap accessibility (these are GENRAY cross-checks, not resolved self-consistently). The
   warm-fill loss cone is magnetic-only.
2. **The ledger closes only under plug localisation.** The channeled power balance closes when the warm fill and
   channeling wave are confined to about 1 to 3 percent of the central-cell volume; it does not close for a full-volume
   fill, whose about 3.7 GW RF cost (about 85 percent of P_fus) is precluded.
3. **No channeling antenna has been built.** This is a modelled lever; the closing engineering step is a launcher and
   coupling design and a full wave-field solve, and realistic coupling and ash-diffusion losses will reduce the
   idealised fraction. A residual Alfven-ion-cyclotron branch (gamma/Omega_ci about 0.037) remains after the warm-fill
   stabilises the DCLC loss cone: a plug-gate caveat, not a showstopper.

The lever does not change the plug-gated closure: the engineering gain Q_E 1.318 is untouched.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information.
2. **Scope-level.** The burner (Aegis and MetroVolt) is the power machine and carries the net-electric story; the
   breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The engineering gain
   is set by the plug gate and is not changed by channeling. No supply-chain, blueprint, or roadmap content beyond the
   public canon appears; economics is reported separately and is not part of this deposit. The product lines are named
   by function throughout.

`scripts/KFE-060_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the recoverable-fraction lever, the RF and channeling power ledger, the fusion power branches, the
  resonance ladder, and the manufactured-solution convergence are shipped as CSV/JSON and rendered as inline figures
  regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the tandem-mirror design-space operating point, the
  Aegis housing, the plug coil, the recirculation-resolved closure, the DCLC microstability study, and the direct
  converter; a human-readable `KFE-060_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford and G. L. Kulcinski).
