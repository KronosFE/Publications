# Related records, KFE-105

This record is the two-code cross-validation layer of the breeder confinement case. The negative-triangularity quiet basin is the
single physics choice the Hyperion confinement anchor rests on; this paper checks it with two independent gyrokinetic codes of
different fidelity, so the physics can be trusted (it survived an independent method) and can be used online (the reduced model the
control loop runs has been vetted against the first-principles code it stands in for). Every anchor carries a gate serial that
resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-011 | Negative-Triangularity Turbulence Suppression: Nonlinear Gyrokinetics of Ion- and Electron-Scale Quiescence | breeder | 10.5281/zenodo.24546759 |
| KFE-079 | Neural-Operator Flux Surrogates for Control-Latency Transport | breeder | 10.5281/zenodo.24546906 |
| KFE-012 | Neoclassical Transport, Poloidal Flows and Impurity Screening | breeder | 10.5281/zenodo.24546760 |
| KFE-022 | Peeling-Ballooning Access to the ELM-Free Pedestal | breeder | 10.5281/zenodo.24546810 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-081 | Model-Predictive Burn Control Inside a Certified Safe Envelope | cross-cutting | 10.5281/zenodo.24546908 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction and Abstention | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-086 | Out-of-Distribution Detection and Epistemic Gating | cross-cutting | 10.5281/zenodo.24546916 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1 deposits.)

## How this record connects
- **Cross-validates the nonlinear physics of** KFE-011 (negative-triangularity turbulence suppression): that companion reports the
  nonlinear CGYRO ion- and electron-scale quiescence at the operating point. This record asks the methodological question that
  determines whether that physics can be trusted and used online, by pairing the nonlinear code with an independent fast
  quasilinear model on the identical frozen case.
- **Enables** KFE-079 (neural-operator flux surrogates for control-latency transport): the Kronos digital twin runs a quasilinear
  transport surrogate inside its control loop, and that surrogate is only trustworthy if the quasilinear physics it emulates has
  itself been checked against the nonlinear code it stands in for, on the case that matters. This cross-validation supplies that
  check.
- **Rests on the collisional baseline of** KFE-012 (neoclassical transport, poloidal flows and impurity screening): the
  neoclassical contribution closes the flux-matching residual beneath the turbulent transport, and collisionality sets the
  trapped-particle drive that the robustness scan exercises.
- **Is the core complement of** KFE-022 (peeling-ballooning access to the ELM-free pedestal): the robust ELM-free
  negative-triangularity edge is the operational complement to the core quiescence quantified here.
- **Supplies the certified envelope used by** KFE-076 (control-barrier safety filter), KFE-081 (model-predictive burn control),
  KFE-084 (calibrated uncertainty and conformal prediction) and KFE-086 (out-of-distribution detection and epistemic gating): the
  cross-validated quiet basin is a non-empty safe set whose Dimits boundary is simultaneously the edge of the certified operating
  envelope and the edge of the learned surrogate's competence.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L2-A1c, REG-P13, BR-L2-A17, BR-L1-A11,
  BR-L2-A18, BR-L2-A18b, BR-L2-A18c, BR-L2-A13, BR-L2-A5, BR-L2-A3, BR-L2-A1e, KX-L1-A6) are frozen register anchors.

The verification-first and code-by-code provenance companions, which carry the formal verification-and-validation suite and the
byte-for-byte benchmark provenance that anchor the byte-exact linear reference used here, are reported separately in the Kronos
2026 series and are referenced in prose without live links until they are rebuilt to this edition.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard GACODE community
codes (nonlinear and linear CGYRO for the first-principles fluxes and the byte-exact linear reference; TGLF driven through TGYRO
for the flux-matched quasilinear transport; NEO for the neoclassical closure).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546949
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
