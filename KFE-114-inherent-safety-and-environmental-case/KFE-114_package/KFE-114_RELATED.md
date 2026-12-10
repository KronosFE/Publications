# Related records, KFE-114

This record is the environmental and safety layer of the breeder case. It names the dominant radiological hazard, the mobilizable
tritium inventory, propagates a defensible accident source term through an explicit dispersion and dose calculation, sizes the
emergency-planning zone against a named protective-action guide, and closes the secondary hazards (walk-away decay heat, stored
energy, activation, waste and the life cycle) at the same frozen design point. Every anchor carries a gate serial that resolves in
the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-040 | The Tritium Breeding Ladder | breeder | 10.5281/zenodo.24546844 |
| KFE-043 | A Neutronics and Activation Digital Twin (R2S shutdown dose) | breeder | 10.5281/zenodo.24546851 |
| KFE-036 | Component Activation, Waste-Class Routing and Decommissioning | breeder | 10.5281/zenodo.24546836 |
| KFE-057 | Tritium Permeation Barriers and the Lithium Wall | breeder | 10.5281/zenodo.24546868 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |

## How this record connects
- **Takes its inventory from** KFE-040 (the tritium breeding ladder): the frozen fuel-cycle model fixes the mobilizable pools
  (blanket 4.8 g, processing ~675 g) and the burn throughput that this record carries as the load-bearing source-term inputs.
- **Takes its activation from** KFE-043 (the neutronics and activation digital twin): the rigorous-two-step transport-plus-inventory
  calculation supplies the specific-activity, decay-heat and shutdown-dose trajectories closed here.
- **Feeds** KFE-036 (activation, waste-class routing and decommissioning): the Class-C routing and the copper-centrepost
  consumable handled here as a scheduled cartridge are developed in full there.
- **Is confined by** KFE-057 (tritium permeation barriers and the lithium wall): the barrier design and wall chemistry deliver the
  required permeation-reduction factor of about 2000 that keeps the processing pool behind its barrier.
- **Rests on** KFE-002 (Hyperion as a strategic-materials platform): the frozen design point (85.04 MW, 9.66 MA, centrepost
  16.84 T) and the 14 MeV neutron-source mission.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-CX-17, BR-SX-17, BR-L1-A6, BR-L2-A23,
  BR-L2-A25, BR-L1-A9, BR-L1-A10, ENV-A1, ENV-A2, ENV-A3, ENV-A4, BR-SX-11) are frozen register anchors.

The companion neutron-streaming and occupational-dose study, the byproduct-material licensing analysis (the thesis that a
compact ST breeder licenses under NRC 10 CFR Part 30 rather than Part 50), and the neutron-lean siting case for the D-3He
tandem-mirror burner develop the on-site dose, the licensing posture and the burner contrast; they are reported separately in the
Kronos 2026 series and are referenced in prose here without live links until they are rebuilt to this edition.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community codes
(OpenMC coupled to CAD geometry through DAGMC on a rigorous-two-step inventory and depletion calculation for the activation, decay
heat and shutdown dose; a FESTIM/TMAP-class McNabb-Foster diffusion-trapping solver for the first-wall permeation; the Kronos
fuel-cycle compartment solver for the inventory ledger; and the ground-level Gaussian-plume and HTO-dose solver of this paper for
the dispersion, dose and EPZ).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546966
- Harvard Dataverse mirror: on deposit with the Kronos 2026 series
- Edition front door: https://www.kronosfusionenergy.com/publications
