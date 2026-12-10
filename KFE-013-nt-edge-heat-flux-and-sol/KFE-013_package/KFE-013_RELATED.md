# Related records, KFE-013

This record is the exhaust and divertor layer of the breeder power-handling case. Negative triangularity makes
the edge ELM-free, which turns power handling into a steady scrape-off-layer problem; this paper closes that
problem on the design equilibrium, and every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| companion | Peeling-Ballooning Access to the ELM-Free Pedestal | breeder | 10.5281/zenodo.24546810 |
| companion | A Flowing-Lithium Vapor-Box Divertor | breeder | 10.5281/zenodo.24546855 |

## How this record connects
- **Rests on** KFE-011 (NT turbulence suppression) and the companion peeling-ballooning study: the ELM-free,
  L-mode-like edge is what makes power handling a steady boundary-value problem rather than a transient one.
- **Serves** KFE-002 (the breeder platform): the platform's exhaust closes only if the divertor can dissipate
  the parallel heat flux, which is exactly what this paper establishes.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (HX-14, HX-15, HX-14b,
  BR-L1-A11, BR-L1-A12, BR-L2-A21, BR-L2-A27, BR-L2-A11-SUM, BR-SX-09, BR-L2-A11c, BR-L2-A11b-s3) are frozen
  register anchors.
- **Offers a second closing path** through the companion flowing-lithium vapor-box divertor, which removes
  impurity seeding entirely.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (FreeGS for the equilibrium, TGYRO with the KRONOS toolkit for the upstream boundary condition,
UEDGE 8.1.2 and SD1D on BOUT++ for the two converged detachment solves, and RustBCA for the plasma-material
interaction).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546761
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
