# Related records, KFE-019

This record is the startup-and-ramp layer of the breeder physics case. A compact spherical tokamak has no room
for a central solenoid, so the machine must be born and grown without a transformer; this paper shows that a
bounded flux and current budget admits a limit-avoiding path from breakdown to the 9.66 MA non-inductive flat-top.
The equilibrium it ramps through and the steady state it hands off to are established in the companion papers, and
every anchor here carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability of the Breeder | breeder | 10.5281/zenodo.24546764 |
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-016 | Disruptions, Runaway-Electron Avalanche and Electromagnetic Loads | breeder | 10.5281/zenodo.24546766 |
| KFE-018 | Bootstrap-Aligned Steady-State Current Sustainment | breeder | 10.5281/zenodo.24546774 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A7, BR-CX-07, BOM-07,
  BOM-08, BR-L2-A6, BR-L2-A16, BR-SX-10, BR-CX-31) are frozen register anchors.
- **Ramps through** the equilibrium of KFE-014: the free-boundary negative-triangularity equilibrium and its
  ideal-MHD margins are the shape the poloidal-field set holds along the ramp, and q_95 staying above the q=2
  external-kink boundary is the ramp-time statement of that paper's kink margin.
- **Delivers the plasma into** the confinement of KFE-011: the ramp hands off to the operating point whose
  turbulent-transport quiescence that paper establishes by nonlinear gyrokinetics.
- **Feeds** KFE-016 (disruptions and runaways): the runaway-electron plateau band and the always-armed
  shattered-pellet-injection timing case developed here are the mitigation basis that paper carries in full.
- **Hands off to** KFE-018 (steady-state current drive): the non-inductive flat-top that the ramp reaches is
  sustained by the driven-plus-bootstrap current architecture of that paper.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (FreeGS/FreeGSNKE for the free-boundary equilibrium sequence, a RAPTOR/TSC-class solver for the
flux-diffusion integration, NEO and the Sauter model for the bootstrap current, ASCOT5 for the neutral-beam
deposition, and DREAM for the runaway-electron avalanche).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546783
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
