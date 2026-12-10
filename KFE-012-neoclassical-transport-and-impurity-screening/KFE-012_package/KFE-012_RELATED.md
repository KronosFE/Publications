# Related records, KFE-012

This record is the collisional-transport layer of the breeder confinement case: the neoclassical baseline that
sits beneath the turbulent transport. The bootstrap current it fixes feeds the current-drive budget, the
neoclassical poloidal flows feed the rotation study, and the impurity-screening regime feeds the radiated-power
budget. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-018 | Bootstrap-Aligned Steady-State Current Sustainment | breeder | 10.5281/zenodo.24546774 |
| KFE-048 | Collisional-Radiative Impurity-Radiation Modeling | breeder | 10.5281/zenodo.24546857 |
| KFE-020 | Toroidal Rotation and Flow-Shear Stabilization | breeder | 10.5281/zenodo.24546806 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |

## How this record connects
- **Sits beneath** KFE-011 (the turbulence study): this neoclassical transport is the collisional baseline under
  the negative-triangularity turbulent transport that sets the confinement; together they are the two halves of
  the same confinement picture.
- **Feeds** KFE-018 (current drive) and the solenoid-free startup study: the bootstrap fraction f_bs = 0.155 the
  kinetic solve grounds is the self-driven current the external current-drive budget balances against (~8.2 MA).
- **Feeds** KFE-020 (rotation): the neoclassical poloidal flow (k_i ~ 1.17) is the collisional flow baseline on
  which the turbulence-driven and externally-driven rotation sits.
- **Feeds** KFE-048 (impurity radiation): the banana-regime temperature-screening regime sets the high-Z residue
  the collisional-radiative radiated-power budget must account for.
- **Underpins** KFE-002 (the breeder platform): the power balance there assumes a reachable solenoid-free
  steady-state operating point, which the bootstrap baseline makes quantitative.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L2-A16, BR-L2-A6,
  BR-L2-A29) are frozen register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (NEO for the drift-kinetic neoclassical transport, the Sauter / Koh / modified-Sauter /
Hirshman-Hinton analytic bootstrap models in the same GACODE theory module, radas over the ADAS collisional-
radiative data for the impurity cooling functions, and CGYRO for the companion turbulent transport).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546760
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
