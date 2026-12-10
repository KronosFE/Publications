# Related records, KFE-052

This record is the particle-balance layer of the breeder. It closes the source-to-exhaust budget: it states
the coupled species-continuity problem, shows that the first-wall neutron load rather than the Greenwald
fraction sets the density ceiling, quantifies exactly what pellet injection buys over gas, and fixes the
helium-exhaust requirement and the fueling actuation. Every anchor carries a gate serial that resolves in the
register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-017 | Alpha / Fast-Product Confinement | breeder | 10.5281/zenodo.24546769 |
| KFE-021 | The Greenwald Density Limit and the Radiative Boundary | breeder | 10.5281/zenodo.24546809 |
| KFE-040 | Tritium Fuel Cycle and Breeding Ladder | breeder | 10.5281/zenodo.24546844 |
| KFE-042 | Helium-3 Fuel Cycle | burner | 10.5281/zenodo.24546848 |
| KFE-044 | A Stacked Detachment Portfolio (Divertor Exhaust) | breeder | 10.5281/zenodo.24546853 |
| KFE-051 | Blanket and Divertor Thermal-Hydraulics | breeder | 10.5281/zenodo.24546860 |
| KFE-054 | Tritium Permeation-Barrier Coatings | breeder | 10.5281/zenodo.24546865 |
| KFE-082 | A Real-Time Control Suite for the Breeder | breeder | 10.5281/zenodo.24546910 |

## How this record connects
- **Rests on** KFE-017 (alpha / fast-product confinement): the alpha source and the 99.99% confined fraction
  that make almost every alpha thermalize into ash come from the fast-ion study.
- **Serves** KFE-002 (the breeder platform): the platform holds its burn only if fueling, density and ash
  removal close together inside the one wall-load budget, which is exactly what this balance establishes.
- **Shares the density-limit physics with** KFE-021 (the Greenwald density limit and radiative boundary):
  this record shows that the first-wall neutron budget, not the Greenwald fraction, sets the useful ceiling.
- **Hands the ash to** KFE-044 (the divertor portfolio): the divertor must exhaust helium at essentially the
  full production rate, and KFE-044 is the power-handling case for that exhaust.
- **Takes its coolable-flux envelope and lithium wall from** KFE-051 (blanket and divertor
  thermal-hydraulics), and the exhaust-stream wall chemistry that keeps bred tritium in the loop from KFE-054
  (permeation-barrier coatings).
- **Feeds** KFE-040 (the tritium fuel cycle and breeding ladder) and, through the tritium that decays to
  helium-3, KFE-042 (the helium-3 fuel cycle).
- **Is actuated by** KFE-082 (the breeder real-time control suite): the pellet-fueling scheduler is one
  controller in that suite, tied to the operating-current window.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A1, BR-L1-A6,
  BR-L1-A12, BR-L1-A14, BR-L2-A20, BR-CX-09, BR-L2-A11, KX-L1-A21, KFE-CF-SH-046, BR-SX-15, BR-SX-03,
  BR-CX-09b) are frozen register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (the Kronos Toolkit 0-D power and particle balance, ASCOT5 for the alpha orbit-following,
SOLPS-ITER with B2.5-EIRENE for the divertor pumping geometry, SD1D for the recycling cross-check, and the
one-dimensional finite-volume species transport solver).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546861
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
