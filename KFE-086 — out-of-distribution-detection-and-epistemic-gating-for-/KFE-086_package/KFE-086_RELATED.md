# Related records, KFE-086

This record establishes the epistemic-gating layer of the Kronos autonomous controller: the mapped validated envelope,
the two complementary out-of-distribution detectors, the machine-readable nine-device extrapolation ledger, the
calibrated epistemic uncertainty with its distribution-free conformal guarantee, and the single composite
authority-throttle law with its certified control-barrier floor. Every anchor carries a serial that resolves in the
register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-078 | Sub-Millisecond Neural Equilibrium Reconstruction Robust to Sensor Dropout | breeder | 10.5281/zenodo.24546903 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction and Abstention | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-085 | Runtime Assurance with Signed-Ledger Provenance | cross-cutting | 10.5281/zenodo.24546915 |
| KFE-095 | Global Sensitivity and Uncertainty Quantification across the Design Planes | cross-cutting | 10.5281/zenodo.24546932 |
| KFE-104 | Verification-First Fusion Modeling: Code-Provenance Backbone | cross-cutting | 10.5281/zenodo.24546948 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (KX-L1-A1, KX-L1-A7, KX-L1-A14,
  KX-L1-A6, and the monitor serials KFE-CF-SH-040 and KFE-CF-SH-075) are frozen register anchors.
- **Sits in** KFE-007 (AI and quantum-control foundation): the AI and real-time-control foundations this gating layer
  extends.
- **Throttles to** KFE-076 (certified control-barrier safety filter): the certified deterministic floor the composite
  min-rule blends toward as authority falls, which renders the safe set forward-invariant.
- **Is governed by** KFE-077 (maturity-gated actuation authority): the principle that binds verification credibility to
  runtime control authority.
- **Guards** KFE-078 (sub-millisecond neural equilibrium reconstruction): a reconstruction stack whose authority this
  extrapolation ledger withdraws beyond the validated envelope.
- **Shares machinery with** KFE-084 (calibrated uncertainty, conformal prediction and abstention): the split-conformal
  coverage and abstention layer wrapped around every estimator, which develops the handing-back-to-a-floor decision in full.
- **Closes under** KFE-085 (runtime assurance with signed-ledger provenance): the zero-trust, hardware-failsafe last line
  under which every gate event is logged.
- **Draws its error bar from** KFE-095 (global sensitivity and uncertainty quantification): how the envelope's error bar
  propagates across the breeder and burner design planes.
- **Follows the discipline of** KFE-104 (verification-first fusion modeling): the independent-library gate reproduction and
  computational-provenance backbone.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the machine whose autonomous control stack this layer guards:
a fuel mission and a neutron-source role, with a gain Q 3.076 and fusion power P_fus 85.04 MW that are the fusion
performance the control stack holds, and no net-electricity claim. The companion burner (Aegis and MetroVolt) is a
separate machine with an engineering gain Q_E 1.318, a neutron power fraction 5.44 percent, a direct-energy-converter
efficiency 0.70 (design basis; 0.49 floor), and a distinct high-field plug coil at 26.49 T. The breeder centrepost (16.84 T) and the burner plug
coil (26.49 T) are wholly separate magnets; the nine-device extrapolation ledger spans both lines and keeps each
machine's evidence on its own account, never borrowing one device's support for the other.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes: a coupled 0-D / 1-D design-closure model for the nine-corner envelope map; a convolutional autoencoder with a
feature-space Mahalanobis score for the out-of-distribution detector; a kernel-weighted nine-device extrapolation ledger;
a Gaussian-process Bayesian-optimization campaign for the calibrated confinement posterior; and a formal
verification-and-validation suite (MMS, GCI, Sobol, PCMM).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546916
- Edition front door: https://www.kronosfusionenergy.com/publications
