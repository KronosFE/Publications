# Related records, KFE-044

This record is the divertor power-exhaust layer of the breeder. It treats the divertor as a requirement closed
by a bounded portfolio: it derives the exhaust requirement, composes three geometric power-spreading levers,
walks the required argon seed down a ladder, turns that into a Monte-Carlo closure probability, and names the
one two-dimensional confirmation still owed. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-013 | The Negative-Triangularity Edge (heat-flux width) | breeder | 10.5281/zenodo.24546761 |
| KFE-045 | A Divertor-Exhaust Concept Down-Select | breeder | 10.5281/zenodo.24546854 |
| KFE-046 | A Flowing-Lithium Vapor-Box Divertor | breeder | 10.5281/zenodo.24546855 |
| KFE-047 | Real-Time Detachment Control for a Super-X Divertor | breeder | 10.5281/zenodo.24546856 |
| KFE-048 | Collisional-Radiative Impurity-Radiation Modeling | breeder | 10.5281/zenodo.24546857 |
| KFE-051 | Blanket and Divertor Thermal-Hydraulics | breeder | 10.5281/zenodo.24546860 |

## How this record connects
- **Rests on** KFE-013 (the negative-triangularity edge): the heat-flux width lambda_q and the ELM-free,
  steady scrape-off-layer boundary condition are the upstream input this exhaust screening starts from.
- **Serves** KFE-002 (the breeder platform): the platform closes only if the divertor can dissipate the
  parallel heat flux at a tolerable impurity seed, which is exactly what this portfolio establishes.
- **Sits within** KFE-045 (the divertor-exhaust concept down-select): that companion ranks Super-X, snowflake,
  X-point-target and liquid-metal geometries by peak heat flux and detachment window; this paper is the
  seed-fraction-focused screening inside that down-select.
- **Offers a second closing path** through KFE-046 (the flowing-lithium vapor-box divertor), which removes
  impurity seeding entirely.
- **Hands the operating point to** KFE-047 (real-time detachment control), which holds the detached point in
  real time with a radiative-collapse guard, and draws the radiated-power budget from KFE-048.
- **Takes its target limit from** KFE-051 (blanket and divertor thermal-hydraulics), which sets the CuCrZr
  coolable limit and the walk-away margin.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (HX-14, HX-15, HX-14b,
  BR-L1-A1, BR-L1-A7, BR-L1-A12, BR-L2-A21, BR-L2-A11-SUM, BR-SX-09, BR-CX-02, HX-16, P3-CFD-02, BR-L2-A11b-s3)
  are frozen register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (the analytic two-point and Lengyel solver, SD1D/Hermes-3 on BOUT++, UEDGE, SOLPS-ITER with
B2.5-EIRENE for the owed two-dimensional confirmation, and FreeGS for the free-boundary Super-X and double-null
equilibria).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546853
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
