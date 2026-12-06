# Related records, KFE-016

This record is the disruption, runaway-electron and electromagnetic-load layer of the breeder design case. It
takes a verified free-boundary equilibrium as its input, quantifies the three disruption branches on that
equilibrium, and passes a load-and-timing basis forward to the structural and control companions. Every anchor
carries the gate serial BR-L2-A10, which resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability of the Breeder | breeder | 10.5281/zenodo.24546764 |
| KFE-015 | Vertical Stability and VDE Avoidance of the Breeder | breeder | 10.5281/zenodo.24546765 |
| KFE-029 | Vacuum-Vessel and Support Structural Mechanics | breeder | 10.5281/zenodo.24546821 |
| KFE-087 | Cross-Machine Transfer Learning for Disruption Prediction | breeder | 10.5281/zenodo.24546917 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Rides on** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the NIMROD-verified free-boundary
  equilibrium that establishes the design point is the ground state on which all of the reduced-order disruption
  estimates are evaluated.
- **Hands its load basis to** KFE-029 (vacuum-vessel and support structural mechanics): the halo-current fraction
  0.35 I_p (~3.38 MA) and the eddy-current load from the flux change are the inputs the vessel and first-wall
  mechanical design are sized to react.
- **Is bounded operationally by** KFE-015 (vertical stability and VDE avoidance): vertical-control authority is the
  first line of defence against the vertical displacement event that drives the halo current.
- **Draws its trigger from** KFE-087 (cross-machine transfer-learning disruption prediction), which supplies the
  precursor lead time that lets a mitigation system fire inside the current-quench window.
- **Resolves into** the de-risking register KFE-001: the gate serial cited here (BR-L2-A10) is a frozen register
  anchor, graded estimated.
- **Supports** KFE-002 (the breeder platform): a quantified disruption basis and a stated mitigation requirement
  are part of what makes the compact high-current breeder a credible machine.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (FreeGS and NIMROD for the verified free-boundary equilibrium, DREAM for the fluid-kinetic runaway
corroboration, OpenMC for the activated-structure runaway-seed context; the Rosenbluth-Putvinski avalanche and the
Connor-Hastie and Aleynikov-Breizman threshold fields for the reduced-order chain).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546766
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
