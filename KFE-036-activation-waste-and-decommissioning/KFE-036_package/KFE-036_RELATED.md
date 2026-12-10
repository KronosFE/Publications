# Related records, KFE-036

This record is the end-of-life activation and waste layer of the breeder environmental case. The same 14 MeV neutron
field that breeds the fuel loads and activates every in-vessel component; this paper tallies that field, propagates the
activation inventory through the waste classes as it cools, and closes the passive-safety, stored-energy,
decommissioning-footprint and fuel-balance envelope. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-010 | Isotopes and 14 MeV Applications | breeder | 10.5281/zenodo.24546756 |
| KFE-024 | REBCO Conductor Materials Under Irradiation | breeder | 10.5281/zenodo.24546814 |
| KFE-005 | High-Field Demountable Magnets for the Breeder | breeder | 10.5281/zenodo.24546746 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Retires** KFE-002 (the breeder platform): the machine whose first wall must breed fuel and survive 14 MeV neutrons
  is the machine whose end-of-life activation inventory, waste class and decommissioning footprint this record computes.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A10, BR-L2-A23, ENV-A1, ENV-A2,
  ENV-A3, ENV-A4) are frozen register anchors.
- **Shares its field with** KFE-010 (isotopes and 14 MeV applications): the fast-neutron field that activates every
  in-vessel component is the same field that breeds the fuel and manufactures the isotopes, so the activation account
  is inseparable from the mission.
- **Is bounded by** KFE-024 (REBCO conductor materials under irradiation): the material response of the in-vessel
  components under the same 14 MeV neutron flux, which sets the displacement damage that drives the
  component-replacement cadence and hence the mass flow through the decommissioning stream.
- **Draws its stored-energy terms from** KFE-005 (high-field demountable magnets): the 16.84 T centrepost and the coil
  system whose radiologically inert field energy of order 0.3 GJ is tallied in the stored-energy envelope here.

Companion activation-and-materials studies, the spatially-resolved shutdown-dose twin, the neutron-streaming and
occupational-dose maps, the first-principles low-activation alloy screening that furnishes the clearable endpoint, the
centrepost displacement-damage lifetime, the tritium accident source term, and the byproduct-material licensing thesis,
are reported separately in the Kronos 2026 series.

## Code family
KODEX is published at **https://github.com/KronosFE/hyperion-activation** and re-runs each anchor alongside the standard community
codes (OpenMC coupled to CAD geometry through DAGMC for the neutron transport and the 175-group VITAMIN-J flux, ALARA
with independent cross-validation against FISPACT-II for the transmutation and decay inventory and the 10 CFR 61 waste
indices, the matrix exponential evaluated by the Chebyshev Rational Approximation Method, and a rigorous-two-step
coupling for the shutdown dose).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546836
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
