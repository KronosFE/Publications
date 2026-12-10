# Provenance & validation, KFE-082

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced it
and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point (I_p
9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0, triangularity
-0.30, on-axis field 8 T, centrepost peak field 16.84 T), the frozen configuration of the companion free-boundary
equilibrium and ideal-MHD stability case. The control anchors are the certified safety clamp (betaN held at 3.500 with zero
violations over 100 episodes against a peak 4.200 and 50 violations unclamped; bounded command in [1.06, 1.25]; 3000 of 3000
injected unsafe actions caught with zero escapes over 150,000 control steps; KX-L1-A13), the reproduced free-boundary shape
(triangularity -0.334, q95 2.90, internal inductance 1.40, poloidal beta 0.371, operating normalized beta 2.13, a 1.64x
margin to the ideal-wall / safe-set boundary of 3.5; BR-L1-A12), the stability margins (no-wall Troyon 2.8, external-kink
margin 1.15 to 1.31x; BR-L2-A19), the flux-driven confinement (tau_E 0.410 s against a 0.358 s reference, effective H98
0.94, residual floor 0.61; BR-L1-A11), the solenoid-free flat-top current (9.656 MA at Q 3.076; BR-L1-A7), and the kilohertz
equilibrium surrogate the controllers linearize (RMS flux 0.139 percent of range; KX-L1-A11).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the control suite:

| Domain | Code | Role |
|--------|------|------|
| Free-boundary equilibrium | FreeGS-family free-boundary Grad-Shafranov solver | shape descriptors, vertical-dynamics operator, and the boundary the shape controller holds on the 129x129 grid (BR-L1-A12) |
| Flux-driven transport | TGYRO flux-matching driver with the TGLF quasilinear closure | profile setpoints and tau_E 0.410 s, cross-checked against nonlinear CGYRO (BR-L1-A11) |
| Ideal-MHD stability | reduced Mercier/ballooning metric with an external-kink evaluation; NIMROD | the q-profile controller's stability envelope and the nonlinear vertical response (BR-L2-A19) |
| Closed-loop control | in-house control simulator (CBF-QP + receding-horizon MPC) | the safety clamp exercised over the 100-episode and 150,000-step campaigns (KX-L1-A13) |
| Equilibrium surrogate | physics-informed equilibrium network (PINN) | the kilohertz real-time reconstruction the controllers linearize; RMS flux 0.139 percent (KX-L1-A11) |

The heavy training and sweep solves ran on a GPU high-performance-computing campaign. No hardware model or vendor is named,
and no economic quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / reproduced**: the criterion holds in closed loop on the certified safety layer (the pressure-limit
  forward invariance, the injected-fault capture, the bounded command), or is a frozen, independently archived solver anchor
  (the free-boundary shape, the stability margins, the confinement, the q-profile stability, the solenoid-free flat-top, the
  equilibrium surrogate).
- **Acceptance-gated target**: the tracking controller is built to the demonstrated certified pattern but is not yet measured
  in closed loop (profile tracking BR-002, shape and vertical-stability tracking BR-003, rate-limit compliance BR-042, and
  the remaining supporting controllers), each admitted to control authority only after clearing an explicit acceptance
  inequality.

Verification is enforced by energy and poloidal-flux conservation across the equilibrium-circuit coupling to tolerance, by
the automatic-differentiation Jacobian agreeing with a finite-difference reference to a tight tolerance, and by reproducing
the frozen anchors from the archived run directories. The closed-loop metrics (betaN peak, violation count, barrier value and
command bound) are regenerated from the archived control simulator and the figure-generation script deposited here.

## The honest gate
1. **Vertical stability at an elevated elongation.** The strongly-shaped column is vertically unstable on the ideal-MHD
   timescale, and this is the one open flag in the suite: the free-boundary solve sits at an elevated elongation (2.47
   against the design 2.0), so the shape-and-vertical-stability controller (BR-003) must actively hold the vertical position
   against a fast growth rate. It is addressed by the dedicated vertical-stability sub-loop and its poloidal-field
   control-coil authority, and is confirmed on a hardware-in-the-loop bench.
2. **Twin-synthetic closed-loop results.** The safety-clamp episodes and the solenoid-free ramp trajectory are numerically
   generated on the reduced model; the confirming measurement is the hardware-in-the-loop bench, which is the gate to
   full-plant authority. The reproduced physics anchors are frozen solver results, not aspirations.
3. **The remaining tracking controllers are pre-registered targets.** The CBF clamp itself is demonstrated; the reproduced
   physics setpoints are frozen anchors; the remaining controllers are built to the demonstrated certified pattern and are
   stated as pre-registered acceptance targets, not measured closed-loop results.

## Firewall (public-safe by construction)
This package is the **public control evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept qualitative
   ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost information. The
   affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is the machine this control suite serves, with a fuel mission and no
   net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine. The breeder centrepost and the burner plug
   coil are held distinct throughout; no control result borrows a plug-coil number. No supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics, siting and service-level content are reported separately and
   are not part of this deposit. The product lines are named by function throughout.

`scripts/KFE-082_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results scorecard,
  dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the control-barrier clamp outcome, the stability margins, the flux-driven transport, the solenoid-free ramp,
  the vertical-stability growth scaling, the latency allocation and the seventeen-controller roster are shipped as CSV/JSON
  and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the certified control-barrier safety filter, the
  maturity-gated authority principle, the equilibrium surrogate, the equilibrium and stability case, the vertical-stability
  study, the bootstrap and solenoid-free startup cases, the poloidal-field coil set, the negative-triangularity
  turbulence-suppression study, the real-time optimization backbone, the AI and quantum-control foundation, and the four
  coupled digital twins; a human-readable `KFE-082_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative author of the deposit record (P. I. Ford).
