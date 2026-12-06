# Related records, KFE-112

This record is the fleet-availability and RAMI layer of the breeder case. A single unit does not make a fleet: the model converts
the single-unit component-class availability into a sized multi-unit fleet under staggered maintenance, and folds in the consumable
centrepost swap that paces the planned outage. Every anchor carries a register serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-111 | Operating the Consumable Centrepost: Demountable-Cartridge Swap Logistics, Fleet RAMI, and Radial-Budget Reconciliation | breeder | 10.5281/zenodo.24546959 |
| KFE-033 | The Centrepost Life-Limiter: Fast-Fluence, dpa and Shielding Setting the Cartridge-Replacement Cadence | breeder | 10.5281/zenodo.24546831 |
| KFE-107 | Lifetime-Constrained Operating-Window Synthesis: The Source-Strength-Centrepost-Life Trade | breeder | 10.5281/zenodo.24546951 |
| KFE-092 | Prognostics and Remaining-Useful-Life Estimation for the Consumable Centrepost | breeder | 10.5281/zenodo.24546927 |
| KFE-031 | From Tritium Consumer to Breeding Fleet: Net Blanket TBR and Multi-Unit Tritium Export | breeder | 10.5281/zenodo.24546825 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1 deposits.)

## How this record connects
- **Is derived from** KFE-111 (operating the consumable centrepost): the demountable-cartridge swap operation whose planned outage
  this fleet model sizes around. KFE-111 develops the swap logistics and the radial-budget reconciliation; this record is the
  fleet-availability complement that converts the swap cadence and the component-class reliability into a sized fleet.
- **Is paced by** KFE-033 (the centrepost life-limiter): the fast-fluence-versus-inboard-shield law (coil life 0.003 to 0.58 fpy)
  is the physical origin of the planned-outage days in the availability envelope; the ~0.58 fpy design cartridge life sets the swap
  interval.
- **Inherits the operating point from** KFE-107 (lifetime-constrained operating-window synthesis): the source-strength-versus-
  centrepost-life trade fixes the admissible current window and hence the frozen operating point that parameterises the fleet model.
- **Is scheduled by** KFE-092 (centrepost prognostics and remaining-useful-life): the dual-channel fluence-driven framework that
  schedules the cartridge replacement which is, in this model, the dominant block of planned downtime.
- **Serves the mission of** KFE-031 (from tritium consumer to breeding fleet): the multi-unit breeding mission whose firm delivery
  the fleet availability underwrites.
- **Resolves into** the de-risking register KFE-001: the register serials cited here (AG-L1-A3, HX-01, BR-L1-A1, BR-L1-A13b) are
  frozen register anchors.

Companion mission-availability, surge-duty and supply-and-buildability studies in the Kronos 2026 series are referenced in prose
without live links until they are rebuilt to this edition.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community codes. The
fleet reliability model (the anchor-pinned series-system solve, the event-driven alternating-renewal Monte-Carlo, and the
calendar-weighted k-of-N coverage functional) is published with this record and regenerates every figure from a single seeded
script; the physics anchors it consumes come from OpenMC coupled to CAD geometry through DAGMC (the three-dimensional centrepost
neutron transport) and the KRONOS_TOOLKIT reduced-order 0-D balance (the frozen operating point).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546962
- Edition front door: https://www.kronosfusionenergy.com/publications
