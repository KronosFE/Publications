# Related records, KFE-014

This record is the equilibrium-and-ideal-stability layer of the breeder confinement case. A self-consistent
free-boundary equilibrium that clears the ideal-MHD limits is the field every downstream result assumes; the
margins here are the physics basis the breeder platform paper depends on, and every anchor carries a gate serial
that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-015 | Vertical Stability and Control of the Breeder | breeder | 10.5281/zenodo.24546765 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-005 | The REBCO High-Field Superconductor Basis | cross-cutting | 10.5281/zenodo.24546746 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Underpins** KFE-002 (the breeder platform): every downstream claim (confinement, neutronics, breeding, magnet
  loads) assumes the machine holds a self-consistent, ideal-MHD-stable equilibrium, which is exactly what this
  paper establishes with quantified margins.
- **Is the equilibrium complement of** KFE-011 (negative-triangularity confinement): the stable global equilibrium
  shown here is the field in which the turbulent-transport suppression of that paper operates.
- **Flags into** KFE-015 (vertical stability and control): the free-boundary elongation couples to the vertical
  mode, resolved in outline here and carried in full in the companion vertical-stability and poloidal-field-coil
  papers.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A12, HX-06, BR-L2-A19,
  BV-03, BR-CX-06, KX-L1-A11) are frozen register anchors.
- **Builds on** the high-field magnet basis (KFE-005) that sets the compact, low-aspect-ratio, high-current shape
  in which the stability margins are evaluated.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (FreeGS for the free-boundary equilibrium, NIMROD for the extended-MHD arbiter, the Mercier
(DCON-form) and Connor-Hastie-Taylor ballooning criteria for the local ideal metrics, and a physics-informed
neural surrogate for the kilohertz equilibrium).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546764
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
