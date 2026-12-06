# Related records, KFE-091

This record establishes the Hyperion breeder diagnostic suite and its real-time state estimator as one Bayesian inverse
problem: the forward observation model of each diagnostic, the maximum-a-posteriori estimator with its posterior
covariance, observability of the controller-relevant internal state as a Fisher-information property, the graph-neural
reconstructor and its graceful degradation, the fused quench precursor and its lead time, and the radiation-survivable
in-winding NV-diamond channel. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability of a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546764 |
| KFE-043 | A Neutronics and Activation Digital Twin | breeder | 10.5281/zenodo.24546851 |
| KFE-048 | Collisional-Radiative Impurity-Radiation Modeling | breeder | 10.5281/zenodo.24546857 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-078 | Sub-Millisecond Neural Equilibrium Reconstruction Robust to Sensor Dropout | breeder | 10.5281/zenodo.24546903 |
| KFE-080 | Four Coupled Digital Twins | cross-cutting | 10.5281/zenodo.24546907 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction and Abstention | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-086 | Out-of-Distribution Detection and Epistemic Gating | cross-cutting | 10.5281/zenodo.24546916 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (KX-L1-A12, KX-L1-A20, KX-L1-A22,
  AG-CX-30, BR-L1-A12, BR-L1-A4, BR-L1-A5, BR-L2-A29, SH-037, SH-043, SH-094) are frozen register anchors.
- **Sits in** KFE-007 (AI and quantum-control foundation): the AI and real-time-control foundations this suite extends.
- **Reconstructs against** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the frozen negative-triangularity
  breeder configuration the magnetics chain inverts to.
- **Validates the neutron camera against** KFE-043 (neutronics and activation digital twin): the Monte-Carlo source
  balance the collimated camera unfolds against.
- **Calibrates the bolometry against** KFE-048 (collisional-radiative impurity-radiation modeling): the impurity cooling
  curves the radiated-power chain is anchored to.
- **Feeds** KFE-076 (certified control-barrier safety filter): the certified safety clamp that consumes this state
  estimate and keeps the learned actuation inside a forward-invariant safe set.
- **Is specialised by** KFE-078 (sub-millisecond neural equilibrium reconstruction): the virtual-sensor mesh that takes
  the graph estimator to the equilibrium-reconstruction task in depth.
- **Supplies the shadow state to** KFE-080 (four coupled digital twins): the recursive filter's lead-the-plant estimate
  that the multi-rate co-simulation plans over.
- **Inherits coverage from** KFE-084 (calibrated uncertainty, conformal prediction and abstention): the predictive-interval
  and abstention machinery the epistemic gate reads.
- **Is throttled by** KFE-086 (out-of-distribution detection and epistemic gating): the machine-readable extrapolation
  ledger that withdraws authority beyond the validated envelope.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the machine this suite instruments: a fuel mission, with a
gain Q 3.076 and fusion power P_fus 85.04 MW that are the fusion performance the control stack holds, and no
net-electricity claim. The burner (Aegis and MetroVolt) is a separate machine that carries the net-electric story. The
breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are wholly separate magnets; the two devices share a
design register but not a coil, and the in-winding NV channel is specified on the breeder centrepost load line.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes: a FreeGS-family free-boundary Grad-Shafranov solver for the reference equilibrium; OpenMC for the neutron-camera
forward model; a collisional-radiative solver for the bolometry emissivity; a PyTorch message-passing graph estimator and
a NumPy/SciPy matched filter for the state estimate and the fused precursor; a scikit-learn ridge surrogate for the
observability study; an extended/unscented/ensemble Kalman recursion for the temporal fusion; and an analytic NV
shot-noise model.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546926
- Edition front door: https://www.kronosfusionenergy.com/publications
