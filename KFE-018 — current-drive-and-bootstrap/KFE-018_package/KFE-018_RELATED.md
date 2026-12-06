# Related records, KFE-018

This record is the current-sustainment node of the breeder physics case. A compact spherical-tokamak breeder that
runs continuously must hold its full plasma current with no inductive transformer, by combining a modest
self-generated bootstrap current with a large external non-inductive drive. The balance here ties together the
pressure profile, the neoclassical baseline, and the equilibrium metric, and every anchor carries a gate serial
that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-012 | Neoclassical Transport, Poloidal Flows and Impurity Screening | breeder | 10.5281/zenodo.24546760 |
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability | breeder | 10.5281/zenodo.24546764 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits: the heating and current-drive actuator systems at 10.5281/zenodo.24546957 and the solenoid-free startup
and ramp at 10.5281/zenodo.24546783.)

## How this record connects
- **Is required by** KFE-002 (the breeder platform): a continuously operating breeder cannot be pulsed on a
  transformer's schedule, so the steady-state, solenoid-free current balance established here is a precondition for
  the platform's product claims.
- **Builds on** KFE-012 (neoclassical transport): the bootstrap current is a neoclassical return current, and the
  collisional baseline and flows of that paper are the physics beneath the bootstrap term computed here.
- **Takes its pressure profile from** KFE-011 (negative-triangularity confinement): the ELM-free negative-
  triangularity profile that fixes the pressure gradient, and therefore the bootstrap drive, is established there.
- **Uses the equilibrium metric of** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the geometric
  coefficient of the current-diffusion operator and the solenoid-free flux state come from the free-boundary solve
  of that companion.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A7, BR-L2-A6, BR-L2-A16,
  BR-CX-07, BR-L1-A11) are frozen register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (NEO for the first-principles drift-kinetic bootstrap, the Sauter-Angioni-Lin-Liu closure as the
fast surrogate, FreeGS for the free-boundary equilibrium metric, and TGYRO/TGLF with nonlinear CGYRO for the
pressure profile).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546774
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
