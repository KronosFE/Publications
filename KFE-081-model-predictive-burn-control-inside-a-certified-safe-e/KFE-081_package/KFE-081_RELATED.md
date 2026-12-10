# Related records, KFE-081

This record is the model-predictive burn controller of the Kronos control architecture: a receding-horizon MPC that
optimises the fusion gain inside a certified safe envelope, its every command filtered through a control-barrier
projection that renders the normalised-pressure safe set forward-invariant. Performance is model-predictive; safety is
a mathematical certificate; the two are composed so that no prediction error can produce an unsafe action.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability of a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546764 |
| KFE-011 | Negative-Triangularity Turbulence Suppression in a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546759 |
| KFE-079 | Neural-Operator Flux Surrogates for Control-Latency Transport | cross-cutting | 10.5281/zenodo.24546906 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | cross-cutting | 10.5281/zenodo.24546907 |
| KFE-082 | A Real-Time Control Suite for a Compact Negative-Triangularity Spherical-Tokamak Breeder | cross-cutting | 10.5281/zenodo.24546910 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction, and Abstention for Safety-Critical Fusion Control | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-007 | AI and Quantum Computing for Fusion | cross-cutting | 10.5281/zenodo.24546750 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Controls the burn of** KFE-002 (the Hyperion breeder platform): the design point (Q 3.076, I_p 9.66 MA,
  beta_N,0 1.532) the controller holds is the breeder's.
- **Is bounded by** KFE-076 (the certified control-barrier safety filter): the CBF clamp that renders {beta_N <= 3.5}
  forward-invariant is the certified floor this MPC optimises inside; that companion lists this paper as the controller
  it protects.
- **Takes its pressure cap from** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the conservative
  beta_N 3.5 limit sits below the no-wall Troyon-type boundary established there.
- **Rests on the quiet basin of** KFE-011 (negative-triangularity turbulence suppression): the regime that makes the
  anchor an operable point and anchors the confinement the surrogate predicts.
- **Plans against** KFE-079 (neural-operator flux surrogates for control-latency transport): the differentiable
  transport surrogate developed for the control loop; the ridge degree-three predictor here is its fast linear cousin.
- **Is fed by** KFE-080 (four coupled digital twins): the predictive-twin shadow that leads the plant by 50 to 100 ms.
- **Is one member of** KFE-082 (the real-time control suite): profile, shape, vertical-stability, q-profile and ramp
  controllers that all sit behind the same certified clamp under one composition rule.
- **Hands authority back to the floor through** KFE-084 (calibrated uncertainty, conformal prediction and abstention):
  when a learned component abstains out of distribution, the deterministic clamp is where authority falls.
- **Sits in the architecture of** KFE-007 (AI and quantum computing for fusion): the broader control programme this
  controller anchors.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (KX-L1-A13, BR-L2-A12, BR-L1-A1,
  BR-L1-A11, BR-L2-A19, KX-L1-A1) are frozen register anchors.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the machine whose burn is controlled here; it carries a
fuel mission and makes no net-electricity claim. The burner (Aegis and MetroVolt) is the separate power machine, and
the identical L0-L7 control architecture and the identical MPC/CBF formulation transfer to it, swapping only the plant,
its actuators and its physics models, with the burner energy-gain set-point Q_E 1.318 replacing Q as the tracked
output. The de-risking programme covers the whole line, the breeder and both burners.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (the closed-form CBF safety clamp and its warm-started operator-splitting QP solver; the ridge
degree-three transport surrogate; nonlinear CGYRO gyrokinetics; and the reduced-order power and particle balance).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546908
- Edition front door: https://www.kronosfusionenergy.com/publications
