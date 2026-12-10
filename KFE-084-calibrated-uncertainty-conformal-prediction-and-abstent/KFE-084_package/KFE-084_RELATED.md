# Related records, KFE-084

This record is the **calibration and abstention layer** of the Kronos autonomous-control stack: the discipline that
lets a learned fusion controller carry calibrated uncertainty and hand authority back to a deterministic floor out of
distribution. It is built on a demonstrated 40,000-sample uncertainty budget of the Hyperion breeder, formalises three
mechanisms as explicit inequalities (conformal coverage, a quorum of epistemic detectors, a graded ladder to a certified
floor), and maps each onto the named modes of the control-AI failure-mode analysis. Every anchor carries a gate serial
that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-007 | AI and Quantum Computing for Fusion | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-011 | Negative-Triangularity Confinement | breeder | 10.5281/zenodo.24546759 |
| KFE-076 | A Certified Control-Barrier Safety Clamp | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-079 | Neural-Operator Flux Surrogates for Control-Latency Transport | cross-cutting | 10.5281/zenodo.24546906 |
| KFE-080 | Four Coupled Digital Twins for a Compact ST Breeder | cross-cutting | 10.5281/zenodo.24546907 |
| KFE-085 | Runtime Assurance with Signed-Ledger Provenance | cross-cutting | 10.5281/zenodo.24546915 |
| KFE-086 | Out-of-Distribution Detection and Epistemic Gating | cross-cutting | 10.5281/zenodo.24546916 |
| KFE-089 | Causal Intervention Models for Regulator-Facing Control | cross-cutting | 10.5281/zenodo.24546921 |
| KFE-091 | The Plasma Diagnostic Suite and Graph-Network Reconstructor | cross-cutting | 10.5281/zenodo.24546926 |
| KFE-095 | Global Sensitivity and Uncertainty Quantification | cross-cutting | 10.5281/zenodo.24546932 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Is built on** KFE-095 (global sensitivity and uncertainty quantification): the 40,000-sample Monte-Carlo budget and
  the Sobol ranking that identify the dominant driver are the substrate this calibration layer is built on.
- **Hands authority to** KFE-076 (certified control-barrier safety clamp): the fail-closed floor the abstention layer
  routes an out-of-distribution query to is the control-barrier clamp that holds {beta_N <= 3.5} forward-invariant.
- **Shares its abstention discipline with** KFE-086 (out-of-distribution detection and epistemic gating): the epistemic
  quorum that throttles authority beyond the validated envelope is recorded there as a machine-readable extrapolation
  ledger.
- **Sits beneath** KFE-085 (runtime assurance with signed-ledger provenance): every hand-off, coverage check and vote
  is written to the hash-chained, signed decision ledger that is the hardware-failsafe last line beneath the AI.
- **Wraps** KFE-079 (neural-operator flux surrogates): the conformal wrapper attaches to the abstention-monitored
  transport surrogate without retraining, one calibration procedure certifying the whole model zoo of the control stack.
- **Certifies** KFE-091 (the plasma diagnostic suite and graph-network reconstructor): the graph-network state
  reconstructor is one of the black-box point models the distribution-free wrapper certifies.
- **Is graded by** KFE-077 (maturity-gated actuation authority): the graded authority ladder binds verification
  credibility to the runtime authority a learned policy is granted.
- **Rides** KFE-080 (four coupled digital twins): the calibrated budget is carried into the control loop by the
  propagated-uncertainty twin set.
- **Is made interpretable by** KFE-011 (negative-triangularity confinement): the result that fixes the dominant driver
  H98 is the reason the epistemic signal is a physically meaningful quantity rather than an abstract feature-space
  distance.
- **Is complemented by** KFE-089 (causal intervention models): abstention answers "should I act?"; the causal companion
  answers "why, and what would acting change?" for every retained action.
- **Is part of** KFE-007 (AI and quantum computing for fusion): this is the calibration-and-abstention layer of the
  broader Kronos AI-and-quantum control programme.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A12, KX-L1-A5, HX-03,
  KFE-CF-SH-073, KFE-CF-SH-095, KFE-CF-SH-143, KFE-CF-SH-027, KX-L1-A13, FREEZE-CONF) are frozen register anchors.
- **Serves** KFE-002 (the breeder platform): the Hyperion breeder is the machine whose operating uncertainties this
  layer propagates and calibrates.

## Breeder and burner
The machine whose uncertainties are propagated is the deuterium-tritium **breeder** (Hyperion), treated function-first
and making no net-electricity claim. The same calibration-and-abstention pattern transfers to the burner design plane,
where the companion campaign finds an engineering gain Q_E = 1.317 +/- 0.14 with P(Q_E > 1) = 1.0 across the design
ranges, confirming the method is a property of the approach, not of one machine.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the KRONOS_TOOLKIT uq module and the evaluate_breeder plant evaluator for the Monte-Carlo budget; a SALib-style
Saltelli design for the Sobol upgrade; OpenMC for the neutronics cross-anchor; CGYRO for the confinement ground truth;
the control-barrier clamp as the certified floor; and the conformal, selective-risk and quorum computations as the
calibration-and-abstention stack).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546914
- Edition front door: https://www.kronosfusionenergy.com/publications
