# Related records, KFE-090

This record establishes the build-time machine-learning-operations discipline for the Hyperion breeder control stack:
the frozen-anchor promotion gate and its formal-verification and bit-stability predicates, the physics-balanced and
bit-reproducible multi-GPU training that produces gate-passing models, the content-addressed lineage hardened into a
signed, hash-chained ledger, the versioned data contract, and the drift, canary and rollback loop. Every anchor carries
a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-078 | Sub-Millisecond Neural Equilibrium Reconstruction Robust to Sensor Dropout | breeder | 10.5281/zenodo.24546903 |
| KFE-079 | Neural-Operator Flux Surrogates for Control-Latency Transport | cross-cutting | 10.5281/zenodo.24546906 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546907 |
| KFE-081 | Model-Predictive Burn Control Inside a Certified Safe Envelope | cross-cutting | 10.5281/zenodo.24546908 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction and Abstention | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-085 | Runtime Assurance with Signed-Ledger Provenance | cross-cutting | 10.5281/zenodo.24546915 |
| KFE-088 | Safe Reinforcement Learning from Operator Feedback | cross-cutting | 10.5281/zenodo.24546920 |
| KFE-091 | The Plasma Diagnostic Suite and Real-Time State Estimation | breeder | 10.5281/zenodo.24546926 |
| KFE-094 | A Real-Time Optimization Backbone for Fusion Plasma Control | cross-cutting | 10.5281/zenodo.24546929 |
| KFE-104 | Verification-First Fusion Modeling: Independent-Library Gate Reproduction | cross-cutting | 10.5281/zenodo.24546948 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (KX-L1-A10, KX-L1-A6, KX-L1-A11,
  KX-L1-A12, KX-L1-A14, and the engineering serials KFE-CF-SH-128/129/133/135) are frozen register anchors.
- **Sits in** KFE-007 (AI and quantum-control foundation): the AI and real-time-control foundation this operations layer
  extends.
- **Is bounded by** KFE-076 (certified control-barrier safety filter) and **governed by** KFE-077 (maturity-gated
  actuation authority): the certified clamp and the authority policy beneath the learned layer, here applied to the
  software supply chain.
- **Promotes** KFE-078 (sub-millisecond neural equilibrium reconstruction) and KFE-079 (neural-operator flux surrogates):
  the surrogates the gate admits to authority.
- **Feeds** KFE-080 (four coupled digital twins) and KFE-081 (model-predictive burn control): the models and controllers
  promotion delivers to the control cycle.
- **Reads the confidence certified by** KFE-084 (calibrated uncertainty, conformal prediction and abstention).
- **Is the build-time twin of** KFE-085 (runtime assurance with signed-ledger provenance): the same lineage discipline at
  runtime beneath the served controller.
- **Routes operator overrides into** KFE-088 (safe reinforcement learning from operator feedback): the gated re-training
  loop that must re-clear the promotion predicate.
- **Draws features from** KFE-091 (the plasma diagnostic suite and real-time state estimation) and **re-optimises on**
  KFE-094 (a real-time optimization backbone).
- **Shares its verification spine with** KFE-104 (verification-first fusion modeling): the byte-for-byte
  computational-provenance catalogue and the independent-library gate reproduction.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the machine this control stack serves: a fuel mission, with a
gain Q 3.076 and fusion power P_fus 85.04 MW that are the fusion performance the control stack holds, and no
net-electricity claim. The burner (Aegis and MetroVolt) is a separate machine that carries the net-electric story. The
breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are wholly separate magnets; both appear in the 19-anchor
set the gate protects, and the two devices are never conflated.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes: a FreeGS / FreeGSNKE free-boundary Grad-Shafranov solver for the reference equilibria; the CGYRO gyrokinetic
solver and OpenMC neutronics for the transport, breeding and activation anchors; the reduced-order anchor engine and the
PyTorch physics-informed surrogate and graph estimator (KX-L1-A11, KX-L1-A12); the formal MMS/GCI/Sobol/PCMM verification
suite (KX-L1-A6); and the Gaussian-process Bayesian optimiser with approximate-Bayesian calibration (KX-L1-A14).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546923
- Edition front door: https://www.kronosfusionenergy.com/publications
