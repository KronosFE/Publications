# Related records, KFE-076

This record is the certified safety layer of the Kronos control architecture: a control-barrier filter that wraps any
nominal controller and provably keeps the compact spherical-tokamak breeder inside its declared safe operating
envelope. It is the certified floor beneath the learned and predictive controllers reported elsewhere in the series,
and the evidence node that discharges the first and most load-bearing sub-claim of the plant safety case.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability of a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546764 |
| KFE-011 | Negative-Triangularity Turbulence Suppression in a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546759 |
| KFE-081 | Model-Predictive Burn Control Inside a Certified Safe Envelope | cross-cutting | 10.5281/zenodo.24546908 |
| KFE-088 | Safe Reinforcement Learning from Operator Feedback for Fusion Control | cross-cutting | 10.5281/zenodo.24546920 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction, and Abstention for Safety-Critical Fusion Control | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-085 | Runtime Assurance with Signed-Ledger Provenance for Autonomous Fusion Control | cross-cutting | 10.5281/zenodo.24546915 |
| KFE-086 | Out-of-Distribution Detection and Epistemic Gating for Autonomous Fusion Control | cross-cutting | 10.5281/zenodo.24546916 |
| KFE-094 | A Real-Time Optimization Backbone for Fusion Plasma Control | cross-cutting | 10.5281/zenodo.24546929 |
| KFE-092 | Prognostics and Remaining-Useful-Life Estimation for the Consumable Centrepost | breeder | 10.5281/zenodo.24546927 |
| KFE-007 | AI and Quantum Computing for Fusion | cross-cutting | 10.5281/zenodo.24546750 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Certifies the operating envelope of** KFE-002 (the Hyperion breeder platform): the design point (Q 3.076,
  I_p 9.66 MA, beta_N,0 1.532) that the filter protects is the breeder's.
- **Takes its barrier caps from** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the no-wall pressure cap
  and the q-kink margin that define h_beta and h_q are the frozen stability margins carried there.
- **Rests on the quiet basin of** KFE-011 (negative-triangularity turbulence suppression): the regime that makes the
  anchor an operable point; the filter certifies excursions away from that basin.
- **Is the certified floor beneath** KFE-081 (model-predictive burn control): the reference-governor MPC optimises
  performance inside the certified safe envelope this filter defines.
- **Is the certified floor beneath** KFE-088 (safe reinforcement learning): the learned policy's exploration is confined
  to the same control-barrier-certified safe set.
- **Composes with** KFE-084 (calibrated uncertainty), KFE-086 (out-of-distribution detection) and KFE-094 (the
  real-time optimisation backbone): calibrated, abstention-aware uncertainty and OOD gating hand authority back to this
  deterministic floor when a learned component abstains or the plant leaves the validated envelope, and a general
  safety filter would call the QP backbone.
- **Names as an explicit precondition** KFE-085 (runtime assurance with signed-ledger provenance): the signed,
  hash-chained lineage check whose ledger is the subject of that companion is what the provenance-conditioning result
  (10/10 with the gate, 1/10 without) depends on.
- **Arms its precursor from** KFE-092 (centrepost prognostics and remaining-useful-life): the quench-precursor lead and
  the cartridge-life estimate feed the layer that arms the clamp before a fast event.
- **Sits in the architecture of** KFE-007 (AI and quantum computing for fusion): the broader control-and-prognostics
  stack this safety layer anchors.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (KX-L1-A13, KX-L1-A14, KX-L1-A15,
  KX-L1-A20, BR-L1-A1, BR-L1-A12, BR-L2-A19, BR-CX-09) are frozen register anchors.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the machine whose control envelope is certified here; it
carries a fuel mission and makes no net-electricity claim. The burner (Aegis and MetroVolt) is the separate power
machine. The de-risking programme covers the whole line, the breeder and both burners; this paper is the certified
safety-layer slice of the control architecture.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the closed-form CBF safety filter and its operator-splitting QP cross-check; the FreeGS free-boundary
Grad-Shafranov solver; the DCON/GPEC-class ideal-MHD margins; nonlinear CGYRO gyrokinetics; and OpenMC neutronics).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546899
- Edition front door: https://www.kronosfusionenergy.com/publications
