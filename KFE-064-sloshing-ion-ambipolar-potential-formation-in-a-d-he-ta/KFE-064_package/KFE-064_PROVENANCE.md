# Provenance & validation, KFE-064

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The plug anchors are the sloshing potential profile (twin off-midplane peaks at
z/L_m 0.24, ambipolar well depth 0.38 T_i, AG-CX-01); the density-ratio Pareto (plug potential 248.7 keV at R 16,
e phi_i/T_i 2.76 against the Boltzmann target ln 16 = 2.773, operating electron temperature 89.7 keV; Q_E 1.318, 2.73,
23.5 over R 16, 20, 24; local gain sensitivity 1.1 at the knee, AG-CX-02); the end-cell stabilizer scan
(gamma/omega_ci 0.037, 0.024, 0.011, suppressed by f_s 0.30 to 0.45; saturated amplitude 145x to 3x the noise floor,
AG-CX-03); and the non-Maxwellian tail (supra-thermal shoulder above 4 T_i, converter eta 0.49, AG-CX-04). The reference
operating point the study sits on is Q_E 1.318, neutron fraction 5.44 percent, plug field 26.49 T (BU-L1-A1).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the plug:

| Domain | Code | Role |
|--------|------|------|
| Sloshing potential formation | KRONOS_TOOLKIT reduced kinetic-orbit integrator | guiding-centre plus Boris pusher for ~1e5 plug ions on a 2048-cell axial grid; Boltzmann potential iterated to a fixed point (relative change < 1e-4); twin peaks z/L_m 0.24, well 0.38 T_i |
| Density-ratio Pareto | KRONOS_TOOLKIT mirror power-balance evaluator | closes the Boltzmann-Pastukhov plug relations over R in [8,24] at step 0.5 (33 points); logarithmic gain sensitivity by central differences; phi_i 248.7 keV at R 16, Q_E 1.318 to 23.5 |
| End-cell microstability | WarpX 1-D hybrid particle-in-cell (AMReX) | kinetic ions, fluid electrons; 90 keV, 10 T, anisotropy 2; growth rate from the clean exponential window (fit R^2 >= 0.99); gamma/omega_ci 0.037 to suppressed, f_s 0.30 to 0.45 |
| Non-Maxwellian tail | CQL3D-class bounce-averaged Fokker-Planck solver | Rosenbluth-MacDonald-Judd collisions; beam source and loss-cone sink; implicit (backward-Euler) steady state; supra-thermal shoulder above 4 T_i |

The heavy orbit, sweep, particle-in-cell and Fokker-Planck solves ran on a GPU high-performance-computing campaign; no
reduced result enters the plug record without a reference-code check (WHAM cross-checks against the published
FBIS/CQL3D-class figures). No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the reduced-kinetic and one-dimensional hybrid nature of the potential-formation,
  stabilizer and tail models, which establish the mechanisms and the operating window rather than the fully
  three-dimensional self-consistent plug).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The sloshing potential, the density-ratio Pareto, the stabilizer suppression and the non-Maxwellian tail are
closed-on-model by the named solvers. The fully three-dimensional, self-consistent kinetic confirmation of the coupled
plug is carried as the open item (see the honest gate).

## The honest gate
1. **A fully three-dimensional, self-consistent kinetic confirmation of the coupled plug is not yet in hand.** The
   potential-formation, stabilizer and tail results are reduced-kinetic and one-dimensional hybrid models that establish
   the mechanisms and the operating window; they do not resolve the fully three-dimensional coupling of the sloshing
   orbits, the ambipolar potential, and the DCLC/AIC spectrum in a finite-length high-field plug. A three-dimensional
   kinetic (full particle-in-cell) confirmation, built to the same 90 keV, anisotropy-2 parameters and the canonical
   R = 16, is the natural next step.
2. **The engineering-gain closure inherits the synchrotron and recirculation assumptions** of the companion
   power-balance papers, which those papers carry in full.
3. **A residual Alfven-ion-cyclotron branch** remains after the warm-fill stabilises the DCLC loss-cone: because a cold
   warm-fill does not quench the anisotropy-driven branch, an energetic isotropic stabilizer is specified, and the
   residual AIC branch is a plug-gate caveat carried in the companion microstability study, not a showstopper.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information.
2. **Scope-level.** The burner (Aegis and MetroVolt) is the power machine and carries the net-electric story; the
   breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The plug field is
   held distinct from the breeder centrepost throughout; no plug result borrows a centrepost number. No supply-chain,
   blueprint, or roadmap content beyond the public canon timeline appears; economics is reported separately and is not
   part of this deposit. The product lines are named by function throughout.

`scripts/KFE-064_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the sloshing potential profile, the density-ratio Pareto, the stabilizer growth-rate and fluctuation
  scan, the turning-point geometry and the non-Maxwellian tail are shipped as CSV/JSON and rendered as inline figures
  regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the Aegis housing, the design-space map, the plug
  coil, the direct converter, the microstability study, the synchrotron closure, and the control suite; a
  human-readable `KFE-064_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, R. J. Weggel, C. F. Weggel).
