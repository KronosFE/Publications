# Related records, KFE-051

This record is the blanket-and-divertor thermal-hydraulic layer of the breeder. It closes the heat path end
to end: the helium-cooled blanket recovers the thermal power and a coolant flow removes it exactly, the
first-wall peak temperature is held by a coolant-channel gate, the parallel exhaust is brought under the
engineering limit by a stacked divertor cascade, and on loss of active cooling the machine walks away
passively. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-032 | CAD-Faithful Neutronics | breeder | 10.5281/zenodo.24546830 |
| KFE-044 | A Stacked Detachment Portfolio | breeder | 10.5281/zenodo.24546853 |
| KFE-046 | A Flowing-Lithium Vapor-Box Divertor | breeder | 10.5281/zenodo.24546855 |
| KFE-047 | Real-Time Detachment Control for a Super-X Divertor | breeder | 10.5281/zenodo.24546856 |
| KFE-050 | First-Wall Thermomechanics and Fatigue Life | breeder | 10.5281/zenodo.24546859 |
| KFE-114 | Environmental Profile, Accident Analysis and the Tritium Safety Case | breeder | 10.5281/zenodo.24546966 |

## How this record connects
- **Takes its neutron source from** KFE-032 (the CAD-faithful neutronics): the volumetric nuclear heating
  of 74.6 MW and the fast-flux normalisation used by the decay-heat depletion come from that Monte-Carlo
  transport.
- **Draws the divertor cascade from** KFE-044 (the stacked detachment portfolio): the required argon seed falls from 6.4% to about 0.5% as the Super-X, double-null and snowflake levers stack.
- **Offers a seed-free second path** through KFE-046 (the flowing-lithium vapor-box divertor), which caps the
  handled surface flux at the lithium evaporation limit.
- **Hands the detached operating point to** KFE-047 (real-time detachment control), which holds the radiated
  fraction at the operating point without tipping into collapse.
- **Hands the structural response to** KFE-050 (first-wall thermomechanics and fatigue life): the creep,
  fatigue and ratcheting under the same surface and volumetric loads treated here.
- **Feeds the passive walk-away into** KFE-114 (the environmental, accident and tritium safety case): the
  decay-heat transient bounding the structural temperature at 710 C without operator action.
- **Serves** KFE-002 (the breeder platform): the platform closes only if the heat path closes, which is what
  this record establishes.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A1, BR-L1-A5,
  BR-L1-A9, BV-06, BR-SX-15, HX-14, HX-14b, BR-L2-A21, BR-L2-A11-SUM, HX-16, BR-L2-A11b-s3) are frozen
  register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (OpenMC with ENDF/B-VIII.0 for the neutron heating and decay-heat depletion, a thermofluid
network and conjugate-heat CFD for the coolant balance and first-wall temperature, the two-point and Lengyel
engine with ADAS, UEDGE and SD1D/Hermes-3 on BOUT++ for the one-dimensional detachment, and SOLPS-ITER with
B2.5-EIRENE for the owed two-dimensional confirmation).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546860
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
