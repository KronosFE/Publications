# Related records, KFE-020

This record is the rotation, flow-shear and error-field-correction layer of the breeder confinement case. The
quiet negative-triangularity core is held near its one binding stability limit actively, by the plasma's rotation,
the shear in its E x B flow, and the correction of the residual non-axisymmetric fields that would otherwise brake
that rotation. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability of the Breeder | breeder | 10.5281/zenodo.24546764 |
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-012 | Neoclassical Transport, Poloidal Flows and Impurity Screening | breeder | 10.5281/zenodo.24546760 |
| KFE-015 | Vertical Stability and Control of the Breeder | breeder | 10.5281/zenodo.24546765 |
| KFE-016 | Disruptions and Runaway Electrons | breeder | 10.5281/zenodo.24546766 |
| KFE-018 | Bootstrap-Aligned Steady-State Current Sustainment | breeder | 10.5281/zenodo.24546774 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Holds the stability base of** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the binding n=1
  external-kink margin and the Mercier/ballooning verdicts are taken from that equilibrium; this paper shows what
  rotation and wall coupling do with the small no-wall margin.
- **Operates in the quiet basin of** KFE-011 (negative-triangularity turbulence suppression): the marginal linear
  growth rate the flow-shear controller must beat is the quiet-basin threshold from that nonlinear-gyrokinetic
  study; negative triangularity lowers the right-hand side of the suppression criterion.
- **Refines the bootstrap baseline of** KFE-012 (neoclassical transport and poloidal flows): the first-principles
  drift-kinetic bootstrap here removes a systematic over-prediction from the current profile the controller shapes.
- **Shares the vertical leg with** KFE-015 (vertical stability and control): the PD vertical controller is the
  third element of the locked-mode-avoidance layer, developed in full there.
- **Feeds the disruption endpoint of** KFE-016 (disruptions and runaway electrons): a locked mode is the dominant
  deterministic path to disruption, and the current-quench window quoted here is the input to that study.
- **Underpins** KFE-002 (the breeder platform): autonomous operation assumes this control layer holds the plasma
  near its limit.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L2-A19, BR-L2-A16, BR-CX-33,
  BV-03, BR-L2-A10, KFE-CF-BR-006, KFE-CF-BR-015) are frozen register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (FreeGS for the free-boundary equilibrium, NEO for the drift-kinetic bootstrap, CGYRO for the
marginal growth-rate reference, NIMROD for the extended-MHD arbiter, and the Fitzpatrick/Buttery error-field
torque balance for the locked-mode threshold).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546806
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
