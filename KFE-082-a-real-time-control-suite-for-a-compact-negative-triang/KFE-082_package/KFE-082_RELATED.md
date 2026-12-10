# Related records, KFE-082

This record establishes the real-time control suite for the Hyperion breeder: a family of seventeen closed-loop controllers
spanning core profile, plasma shape, vertical stability, q-profile and solenoid-free current ramp, unified beneath a single
certified control-barrier safety layer that is demonstrated end to end. Every anchor carries a serial that resolves in the
register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-011 | Negative-Triangularity Turbulence Suppression in a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546759 |
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability of a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546764 |
| KFE-015 | Vertical Stability at High Elongation | breeder | 10.5281/zenodo.24546765 |
| KFE-018 | Bootstrap-Aligned Steady-State Current Sustainment Without a Central Solenoid | breeder | 10.5281/zenodo.24546774 |
| KFE-019 | From Breakdown to Flat-Top: Solenoid-Free Startup | breeder | 10.5281/zenodo.24546783 |
| KFE-027 | Poloidal-Field Coil Set and Equilibrium-Current Optimization | breeder | 10.5281/zenodo.24546819 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-078 | Sub-Millisecond Neural Equilibrium Reconstruction Robust to Sensor Dropout | breeder | 10.5281/zenodo.24546903 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546907 |
| KFE-094 | A Real-Time Optimization Backbone for Fusion Plasma Control | cross-cutting | 10.5281/zenodo.24546929 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (KX-L1-A13, BR-L1-A12, BR-L1-A11,
  BR-L2-A19, BR-L1-A7, KX-L1-A11) are frozen register anchors.
- **Is built on** KFE-076 (certified control-barrier safety filter): the certified clamp (KX-L1-A13) that the whole suite
  inherits, which projects every command onto the nearest forward-invariant safe action.
- **Is governed by** KFE-077 (maturity-gated actuation authority): the principle that binds verification credibility to
  runtime control authority, the ladder from shadow-only to full.
- **Linearizes** KFE-078 (sub-millisecond neural equilibrium reconstruction): the kilohertz equilibrium surrogate the
  predictive and gain-scheduled controllers linearize (RMS flux 0.139 percent).
- **Controls against** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the frozen negative-triangularity shape,
  coil set and stability envelope the suite holds.
- **Depends on** KFE-015 (vertical stability at high elongation): the displacement growth rate and the control-coil authority
  of the open vertical-stability flag.
- **Sustains with** KFE-018 (current drive and bootstrap): the bootstrap-aligned current that carries the solenoid-free
  flat-top.
- **Ramps with** KFE-019 (solenoid-free startup): the disruption-free ramp access to the flat-top current.
- **Actuates through** KFE-027 (poloidal-field coil set): the control-coil authority the shape and vertical-stability
  controllers command.
- **Tracks the setpoint from** KFE-011 (negative-triangularity turbulence suppression): the quiescent-core turbulence
  suppression the flow-shear controller holds.
- **Runs on** KFE-094 (real-time optimization backbone): the quadratic-programming, reduced-basis and adjoint-sensitivity
  engines at control latency.
- **Sits in** KFE-007 (AI and quantum-control foundation): the AI and real-time-control foundations this suite extends.
- **Shadows** KFE-080 (four coupled digital twins): the shadow digital-twin substrate the suite shares.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the machine this control suite serves: a fuel mission, with a
gain Q 3.076 and fusion power P_fus 85.04 MW that are the fusion performance the control stack holds, and no net-electricity
claim. The burner (Aegis and MetroVolt) is a separate machine that carries the net-electric story. The breeder centrepost
(16.84 T) and the burner plug coil (26.49 T) are wholly separate magnets; the two devices share a design register but not a
coil, and no control result borrows a plug-coil number.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes: a FreeGS-family free-boundary Grad-Shafranov solver for the equilibrium and shape; the TGYRO flux-matching driver with
the TGLF quasilinear closure, cross-checked against nonlinear CGYRO, for the profiles and confinement; a reduced
Mercier/ballooning metric with an external-kink evaluation, with NIMROD for the nonlinear vertical response; the in-house
control simulator implementing the control-barrier quadratic program and the receding-horizon controller; and a
physics-informed equilibrium surrogate for the kilohertz reconstruction.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546910
- Edition front door: https://www.kronosfusionenergy.com/publications
