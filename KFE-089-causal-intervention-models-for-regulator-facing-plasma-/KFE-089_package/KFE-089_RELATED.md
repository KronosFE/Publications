# Related records, KFE-089

This record makes the causal structure of the Kronos twin explicit and shows that it answers both regulator-facing
questions by construction: a control action is an executable do-calculus intervention, every decision is
gradient-attributable, the population governor is identified by variance decomposition, and the safety case itself
factorises as a set of interventions. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-078 | Sub-Millisecond Neural Equilibrium Reconstruction Robust to Sensor Dropout | breeder | 10.5281/zenodo.24546903 |
| KFE-079 | Neural-Operator Flux Surrogates for Control-Latency Transport | cross-cutting | 10.5281/zenodo.24546906 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546907 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction and Abstention | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-088 | Safe Reinforcement Learning from Operator Feedback | cross-cutting | 10.5281/zenodo.24546920 |
| KFE-091 | The Plasma Diagnostic Suite and Real-Time State Estimation | breeder | 10.5281/zenodo.24546926 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (KX-L1-A13, KX-L1-A11, KX-L1-A12,
  KX-L1-A20, KX-L1-A5) are frozen register anchors.
- **Sits in** KFE-007 (AI and quantum-control foundation): the AI and real-time-control foundations this causal layer
  extends.
- **Explains why H_98 governs** via KFE-011 (negative-triangularity confinement): the negative-triangularity quiescence
  at the operating point is exactly why the confinement factor is the variable to hold.
- **Certifies interventions with** KFE-076 (certified control-barrier safety filter): the control-barrier quadratic
  program and the forward-invariance guarantee the clamp realises.
- **Is governed by** KFE-077 (maturity-gated actuation authority): the principle that binds verification credibility to
  runtime control authority, which grades the per-decision explainer's authority.
- **Reads attributions from** KFE-078 (sub-millisecond neural equilibrium reconstruction): one of the two differentiable
  mechanism families the per-decision attributions are drawn from.
- **Reads attributions from** KFE-079 (neural-operator flux surrogates): the differentiable transport surrogate on the
  same control-latency programme.
- **Sits inside** KFE-080 (four coupled digital twins): the multi-rate co-simulation architecture whose states and edges
  are the causal graph's nodes and couplings.
- **Inherits coverage and abstention from** KFE-084 (calibrated uncertainty, conformal prediction and abstention): every
  mechanism emits a mean and a variance, and authority is handed back to the deterministic floor when the variance
  exceeds a calibrated threshold.
- **Feeds** KFE-088 (safe reinforcement learning): the counterfactual comparison feeds a safe policy whose imitation and
  exploration are confined to the same control-barrier-certified safe set, deployed only behind the deterministic clamp.
- **Attributes through** KFE-091 (the plasma diagnostic suite and real-time state estimation): the graph-network state
  estimator that supplies the attributable estimate the intervention acts on.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the machine this causal control layer serves: a neutron
source with a fuel mission, with a gain Q 3.076 and fusion power P_fus 85.04 MW that are the fusion performance the
control stack holds, and no net-electricity claim. The burner (Aegis and MetroVolt) is a separate machine that shares the
same causal template with a distinct magnet set; its low neutron fraction f_n 5.44 percent makes most of its output
directly convertible through direct energy conversion. The breeder centrepost (16.84 T) and the burner plug coil
(26.49 T) are wholly separate magnets; this paper's constructions are stated for the breeder branch, with the burner
branch inheriting them through the shared template.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes: FreeGS / FreeGSNKE free-boundary Grad-Shafranov solvers for the reference equilibria; CGYRO for the gyrokinetic
transport the flux surrogate emulates; OpenMC on CAD-faithful geometry for the 14 MeV source geometry; a Saltelli / Sobol
estimator for the global-sensitivity and uncertainty layer; and an automatic-differentiation framework for the
physics-informed and graph surrogates and the Jacobians.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546921
- Edition front door: https://www.kronosfusionenergy.com/publications
