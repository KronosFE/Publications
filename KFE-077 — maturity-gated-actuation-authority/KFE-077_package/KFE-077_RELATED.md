# Related records, KFE-077

This record defines the governance law that sits above the Kronos autonomous control stack: it binds each subsystem's
verification credibility to the actuation authority it is permitted at runtime. It consumes the certified safe floor,
the nominal controller, the calibrated-uncertainty layer and the signed-decision ledger developed in the companion
papers, and it discharges the model-validation goal of the safety case with the frozen register evidence. Every anchor
carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-081 | Model-Predictive Burn Control Inside a Certified Safe Envelope | cross-cutting | 10.5281/zenodo.24546908 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction, and Abstention for Fusion Control | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-085 | Runtime Assurance with Signed-Ledger Provenance for Autonomous Fusion Control | cross-cutting | 10.5281/zenodo.24546915 |
| KFE-086 | Out-of-Distribution Detection and Epistemic Gating for Autonomous Fusion Control | cross-cutting | 10.5281/zenodo.24546916 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546907 |
| KFE-090 | MLOps for a Safety-Critical Fusion Control Stack | cross-cutting | 10.5281/zenodo.24546923 |
| KFE-104 | Verification-First Fusion Modeling: Frozen Anchors and a Code-Provenance Catalog | cross-cutting | 10.5281/zenodo.24546948 |
| KFE-115 | The Sub-100 MW Byproduct-Material Thesis: Licensing under NRC 10 CFR Part 30 | cross-cutting | 10.5281/zenodo.24546967 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (KX-L1-A6, KX-L1-A7, KX-L1-A11,
  KX-L1-A12, KX-L1-A13, KX-L1-A14, BR-SX-10, BR-SX-14, FREEZE-CONF) are frozen register anchors.
- **Projects onto** KFE-076 (the certified control-barrier safety filter): the deterministic safe floor is the clamp
  developed there; it is the mu = 0 corner of this paper's authority envelope.
- **Governs** KFE-081 (model-predictive burn control): the reference-governor MPC is exactly the kind of nominal
  controller u_nom this law is built to gate.
- **Fixes its membership with** KFE-084 (calibrated uncertainty and conformal prediction): the conformal quantile and
  the +/- 3 percent coverage condition that define M(x) are established there.
- **Records its decisions in** KFE-085 (runtime assurance with signed-ledger provenance): the tamper-evident,
  hash-chained ledger that discharges the auditability goal.
- **Throttles with** KFE-086 (out-of-distribution detection and epistemic gating): the extrapolation ledger that
  withdraws authority beyond the validated envelope.
- **Is checked on** KFE-080 (four coupled digital twins): the twins on which the reachability certificate and the
  closed loop are verified at plant timing.
- **Promotes models through** KFE-090 (MLOps for a safety-critical control stack): the gated model promotion and the
  measured-boot attestation that the gate's integrity root-of-trust assumes.
- **Draws its credibility axes from** KFE-104 (verification-first fusion modeling): the frozen-anchor, independent-library
  V&V record that populates the PCMM scores.
- **Serves** KFE-115 (the byproduct-material licensing thesis): the review this governance rule gives a transparent,
  evidence-indexed answer to.

## Breeder and burner
Function-first naming throughout. The governance law is demonstrated on the breeder (Hyperion), a fuel machine
with a neutron mission that makes no net-electricity claim; the scientific gain Q 3.076 is a physics energy gain, not a
net-power figure. The burner (Aegis and MetroVolt) is the power machine and carries the net-electric story; the burner
confidence from the shared anchor-confidence ensemble is reported distinctly and never folded into a breeder claim. The
breeder centrepost and the burner plug magnets are distinct machines throughout.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes: the KRONOS Research Toolkit V&V gate (manufactured solutions, grid-convergence index, Sobol sensitivity, PCMM
scoring) that earns the credibility axes; CGYRO and TGLF for the negative-triangularity transport that confirms
Q 3.076; the physics-informed equilibrium operator validated against the free-boundary FreeGS reference; OpenMC with
DAGMC for CAD-faithful neutronics; and the Hamilton-Jacobi reachability tool with neural-network output bounds that
produces the per-tier certificate.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546902
- Edition front door: https://www.kronosfusionenergy.com/publications
