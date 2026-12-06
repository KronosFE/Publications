# Related records, KFE-088

This record establishes a safe-learning loop for the Kronos controller: a control-barrier-certified safe set that confines
policy exploration by construction, an operator-feedback learning signal that improves the policy inside that set, a
calibrated bound on how far it may explore, continual learning without forgetting, gated promotion with rollback, and a
Simplex runtime-assurance architecture with an actuator-independent hardware trip beneath it. Every anchor carries a serial
that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-081 | Model-Predictive Burn Control Inside a Certified Safe Envelope | cross-cutting | 10.5281/zenodo.24546908 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction and Abstention | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-085 | Runtime Assurance with Signed-Ledger Provenance | cross-cutting | 10.5281/zenodo.24546915 |
| KFE-086 | Out-of-Distribution Detection and Epistemic Gating | cross-cutting | 10.5281/zenodo.24546916 |
| KFE-087 | Cross-Machine Transfer Learning for a Compact Spherical-Tokamak Breeder | cross-cutting | 10.5281/zenodo.24546917 |
| KFE-090 | MLOps for a Safety-Critical Fusion Control Stack | cross-cutting | 10.5281/zenodo.24546923 |
| KFE-093 | The Human-Machine Layer and Digital Operator Logbook | cross-cutting | 10.5281/zenodo.24546928 |
| KFE-096 | Bayesian Optimal Experimental Design and Multi-Fidelity Data Fusion | cross-cutting | 10.5281/zenodo.24546936 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (KX-L1-A13, KX-L1-A14, KX-L1-A6,
  SH-050, SH-052, SH-053, SH-054, SH-063) are frozen register anchors.
- **Uses** KFE-076 (the certified control-barrier safety filter): the forward-invariant shield is the innermost certified
  floor of this design, and every executed action is its projection.
- **Is governed by** KFE-077 (maturity-gated actuation authority): the principle that caps runtime authority by the
  verification maturity, the same gate that admits only 19/19-passing models.
- **Encloses** KFE-081 (reference-governor model-predictive control): the predictive controller that runs inside the same
  certified safe set, and the route by which the reduced-level certificate extends to the full coupled plant.
- **Is bounded by** KFE-084 (calibrated uncertainty, conformal prediction and abstention): the calibrated-uncertainty and
  abstention machinery that bounds how far the policy may explore.
- **Sits beneath** KFE-085 (runtime assurance with signed-ledger provenance): the layer that hosts the Simplex fallback,
  the tamper-evident takeover record, and the actuator-independent hardware trip.
- **Is throttled by** KFE-086 (out-of-distribution detection and epistemic gating): the machine-readable extrapolation
  ledger that withdraws authority beyond the validated envelope.
- **Is seeded by** KFE-087 (cross-machine transfer learning): the disruption and dynamics priors transferred from other
  machines that give the policy a competent starting point.
- **Is released through** KFE-090 (MLOps for a safety-critical fusion control stack): the versioned-lineage,
  gated-promotion backbone that governs every model release.
- **Is fed by** KFE-093 (the human-machine layer and digital operator logbook): the hash-chained logbook of operator
  actions and overrides that supplies the imitation and override-reward signals.
- **Is designed by** KFE-096 (Bayesian optimal experimental design): the active-learning experiment designer that selects
  informative queries and returns the calibrated confinement posterior.
- **Sits in** KFE-007 (AI and quantum-control foundation): the AI and real-time-control foundation this safe-learning loop
  extends.

## Breeder and burner
Function-first naming throughout. The safe-learning design is a cross-cutting control method; it is demonstrated here on
the breeder pressure limit. The breeder (Hyperion) is a fuel-mission machine, with a gain Q 3.076 and fusion power P_fus
85.04 MW that are the fusion performance the control stack holds, and no net-electricity claim. The burner (Aegis and
MetroVolt) is a separate machine that carries the net-electric story. The breeder centrepost (16.84 T) and the burner plug
coil (26.49 T) are wholly separate magnets; the two devices share a design register but not a coil.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes: a control-analysis module for the reduced beta_N plant, the barrier and the projection quadratic program; an
uncertainty-quantification module for the surrogate Bayesian optimisation and the approximate-Bayesian-computation
calibration; a verification module for the formal verification-and-validation suite; and the neural-operator surrogate twin
that gives the predictive layer its speed.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546920
- Edition front door: https://www.kronosfusionenergy.com/publications
