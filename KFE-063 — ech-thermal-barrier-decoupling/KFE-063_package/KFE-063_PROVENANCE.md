# Provenance & validation, KFE-063

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. The headline anchors are the confining-potential cut (phi_i 248.75 ->
167.9 keV, a 33 percent reduction, with the ion-temperature lever supplying about 111 keV of the buying power), the
central-cell ECH removed (1092.5 MW), the normalised potential e phi_i/T_i 2.764 and the plugged confinement time tau_p
3.73 s, and the engineering gain Q_E 1.318 lifting toward 3 to 5 in the fully realised limit.

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the thermal-barrier decoupling:

| Domain | Code | Role |
|--------|------|------|
| Confining-potential cut / power balance | KRONOS_TOOLKIT reduced-order mirror evaluator | closes the Boltzmann relations, the barrier-depth decoupling condition, the Pastukhov confinement balance and the power balance by a damped Newton iteration to a residual below 1e-10; reference phi_i 248.75 -> 167.9 keV, Q_E 1.318, tau_p 3.73 s |
| Sloshing distribution / barrier potential | CQL3D-M class bounce-averaged Fokker-Planck | the sloshing-ion turning-point density peak and the self-consistent barrier potential under Coulomb collisions and the ECH quasilinear operator |
| Warm-fill microstability | WarpX-class hybrid particle-in-cell | drift-cyclotron-loss-cone and Alfven-ion-cyclotron growth rates; warm-fill knee f 6.25% |
| Microstability cross-check | LEOPARD-class kinetic dispersion | independent marginal threshold (5.9%), cross-check of the PIC knee |

The heavy kinetic solves ran on a GPU high-performance-computing campaign; the reduced-order layers were cross-checked
against the kinetic codes, so that no reduced result enters the design record without a reference-code check. No
hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the reduced-order nature of the power balance, the Boltzmann closure standing in for the
  self-consistent kinetic plug-potential formation, the reduced-order treatment of radiation transport).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The confining-potential cut, the recirculating-power removal and the Pastukhov closure are closed-on-model by the
verified evaluator; the barrier-depth decoupling condition is closed-form; the sloshing-ion barrier formation is
closed-on-model by the bounce-averaged Fokker-Planck solve; and the warm-fill microstability knee is closed-on-model by
the PIC and dispersion cross-check. The verification and validation protocol reproduces the frozen anchors 19 of 19 on
independent re-run (method of manufactured solutions, grid-convergence indices). The aggressive engineering-gain range,
the fully realised barrier, and the residual AIC branch are carried as open items (see the honest gate).

## The honest gate
1. **The aggressive gain assumes a fully realised barrier.** The 33 percent potential cut and the 1092.5 MW ECH deletion
   are self-consistent reduced-order and reduced-kinetic results at the design point; the aggressive engineering-gain
   range of 3 to 5 assumes complete decoupling of the plug and central-cell electrons at the modelled hot-electron
   temperature and density ratio. The barrier's ECH coupling efficiency and the collisional filling rate that sets the
   sustained depth are what a WHAM-scale barrier demonstration must confirm. No achieved Q_E above 1.318 is claimed.
2. **A carried loss-cone microstability constraint.** The warm-fill knee f 6.25% (=1/16; reduced dispersion at 5.9%) is
   a marginal threshold, not a comfortable margin, and a residual Alfven-ion-cyclotron branch survives at gamma/omega_ci
   about 0.037 across f 0 to 10 percent: a plug-gate caveat, not a showstopper.
3. **The barrier lowers the binding gate; it does not by itself close the machine.**

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information.
2. **Scope-level.** The burner (Aegis and MetroVolt) and the breeder (Hyperion) are named by function, and neither is
   presented as a net-power plant; the engineering gain Q_E reported here is a ratio of gross electric output to
   recirculating electric input. No supply-chain, blueprint, or roadmap content beyond the public canon timeline
   appears; economics is reported separately and is not part of this deposit.

`scripts/KFE-063_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the confining-potential cut, the lever decomposition, the Pastukhov enhancement, the barrier-depth
  condition, the power channels, the engineering-gain endpoints and the thermal-barrier benchmark are shipped as
  CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the sloshing-ion potential, the DCLC microstability,
  the synchrotron closure, the plug coil, the design-space map, the recirculation study and the direct converter; a
  human-readable `KFE-063_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford and G. L. Kulcinski).
