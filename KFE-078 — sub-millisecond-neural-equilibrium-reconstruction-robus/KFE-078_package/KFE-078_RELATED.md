# Related records, KFE-078

This record establishes a real-time reconstruction stack for the Hyperion breeder: the physics-informed equilibrium
surrogate that supplies the flux map at control latency, the graph virtual-sensor mesh that assimilates the diagnostics
and watches for disruption and quench precursors, the radiation-survivable in-winding NV-diamond channel, and the
calibrated-uncertainty and epistemic-gating layer that defers to a deterministic baseline out of distribution. Every
anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability of a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546764 |
| KFE-026 | Quench Detection and NV-Diamond Sensing | breeder | 10.5281/zenodo.24546816 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-079 | Neural-Operator Flux Surrogates for Control-Latency Transport | cross-cutting | 10.5281/zenodo.24546906 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction and Abstention | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-086 | Out-of-Distribution Detection and Epistemic Gating | cross-cutting | 10.5281/zenodo.24546916 |
| KFE-091 | The Plasma Diagnostic Suite and Real-Time State Estimation | breeder | 10.5281/zenodo.24546926 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (KX-L1-A11, KX-L1-A12, KX-L1-A20,
  KX-L1-A22, KX-L1-A5, KX-L1-A14, SH-037, SH-043) are frozen register anchors.
- **Sits in** KFE-007 (AI and quantum-control foundation): the AI and real-time-control foundations this stack extends.
- **Reconstructs against** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the frozen negative-triangularity
  breeder configuration, coil set and profiles that define the ground-truth equilibrium.
- **Deepens** KFE-026 (quench detection and NV-diamond sensing): the fused strain-rate and magnetization quench channel
  and the in-winding NV magnetometer are developed in depth there.
- **Feeds** KFE-076 (certified control-barrier safety filter): the certified safety clamp that consumes this
  reconstruction and keeps the learned actuation inside a forward-invariant safe set.
- **Is governed by** KFE-077 (maturity-gated actuation authority): the principle that binds verification credibility to
  runtime control authority.
- **Is paralleled by** KFE-079 (neural-operator flux surrogates): the transport-surrogate side of the same control-latency
  programme.
- **Inherits coverage from** KFE-084 (calibrated uncertainty, conformal prediction and abstention): the split-conformal
  and abstention machinery wrapped around every estimator.
- **Is throttled by** KFE-086 (out-of-distribution detection and epistemic gating): the machine-readable extrapolation
  ledger that withdraws authority beyond the validated envelope.
- **Generalises** KFE-091 (the plasma diagnostic suite and real-time state estimation): the graph-neural state estimator
  against the full magnetics, Thomson, interferometry and bolometry set.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the machine this reconstruction stack serves: a fuel mission,
with a gain Q 3.076 and fusion power P_fus 85.04 MW that are the fusion performance the control stack holds, and no
net-electricity claim. The burner (Aegis and MetroVolt) is a separate machine that carries the net-electric story. The
breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are wholly separate magnets; the two devices share a
design register but not a coil, and the quench sensor is modelled on each magnet's own load line.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes: a FreeGS-family free-boundary Grad-Shafranov solver for the reference equilibria; a PyTorch physics-informed
surrogate for the flux reconstruction; a PyTorch message-passing graph mesh and a NumPy/SciPy matched filter for the
state estimate and the fused precursor; and an analytic NV shot-noise model.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546903
- Edition front door: https://www.kronosfusionenergy.com/publications
