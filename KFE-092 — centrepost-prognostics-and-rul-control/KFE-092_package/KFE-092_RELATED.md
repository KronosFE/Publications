# Related records, KFE-092

This record is the prognostics-and-health-management layer of the breeder consumable-centrepost case. The centrepost is a
fluence-limited scheduled cartridge; this paper turns its life into a live, confidence-bounded remaining-useful-life estimate and a
fail-safe swap schedule. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-033 | The Centrepost Life-Limiter: Fast-Fluence, dpa and Shielding | breeder | 10.5281/zenodo.24546831 |
| KFE-023 | The Consumable Centrepost: Coverage-versus-Protection Neutronics and Fused Quench Detection | breeder | 10.5281/zenodo.24546813 |
| KFE-024 | REBCO Conductor and Stabilizer Materials Under Neutron Irradiation | breeder | 10.5281/zenodo.24546814 |
| KFE-025 | First-Principles Radiation Tolerance of Centrepost REBCO | breeder | 10.5281/zenodo.24546815 |
| KFE-086 | Out-of-Distribution Detection and Epistemic Gating for Autonomous Fusion Control | cross-cutting | 10.5281/zenodo.24546916 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction and Abstention | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-079 | Neural-Operator Flux Surrogates for Control-Latency Transport | cross-cutting | 10.5281/zenodo.24546906 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |

(DOIs are the Dec 2026 Edition v2 records. Deep companions cited in prose but not listed above, the admissible-operating-window
synthesis, the demountable-cartridge swap logistics and the four-unit fleet RAMI, are referenced by name until they are rebuilt to
this edition.)

## How this record connects
- **Is calibrated by** KFE-033 (the centrepost life-limiter): the fluence-shield-life map and the register-resolved 0.58 fpy design
  life behind a 45 cm WC shield are the physics-channel calibration of this estimator. KFE-033 sets the life; this record decides
  when to act on it.
- **Is the integrity-and-quench sibling of** KFE-023 (the consumable centrepost): coverage-versus-protection neutronics, coil
  integrity and fused quench detection are the structural and protective companion; this record is the maintenance-decision layer
  on top of the same cartridge.
- **Takes its end-of-life criterion from** KFE-024 (REBCO conductor and stabilizer materials under neutron irradiation) and KFE-025
  (first-principles radiation tolerance of centrepost REBCO): the break-even fast fluence that fixes the Miner damage variable,
  5.64e22 /m2 (un-doped) and 3.82e22 /m2 (APC), is a measured conductor property from these two studies.
- **Specialises the control-stack methods of** KFE-086 (out-of-distribution detection and epistemic gating), KFE-084 (calibrated
  uncertainty, conformal prediction and abstention) and KFE-079 (neural-operator flux surrogates): the out-of-distribution
  backstop, the conformal coverage and the differentiable surrogate are the actuation-stack disciplines, applied here to a
  maintenance decision rather than to control authority.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A13b, BR-SX-04, BR-SX-12, BR-SX-13,
  BR-SX-14, BR-SX-16, BR-SX-18, QS-09, QS-10, KX-L1-A15, KX-L1-A21, SH-040, SH-043, SH-073, KFE-CF-BR-019, KFE-CF-BR-107,
  BR-SXD-05, BR-SXD-06) are frozen register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community codes
(OpenMC coupled to CAD geometry through DAGMC on ENDF/B-VIII.0 for the frozen fast-fluence and displacement fields; a DFT+U and
displacement-cascade molecular-dynamics chain for the conductor break-even fluence; finite-element elasticity and the magnet-twin
quench analysis for the non-binding structural and thermal channels; a sequential-importance-resampling particle filter for the
remaining-useful-life posterior; a Mahalanobis-and-conformal out-of-distribution gate; and a multi-fidelity DeepONet-and-Fourier
neural-operator fluence surrogate trained physics-informed against the transport database).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546927
- Harvard Dataverse mirror: (Dec 2026 Edition)
- Edition front door: https://www.kronosfusionenergy.com/publications
