# Related records, KFE-035

This record is the third-leg neutron account of the breeder: the duct-streaming law, the port penalty on tritium
breeding, and the rigorous-two-step shutdown dose and waste class. It closes the account in three dimensions on
CAD-faithful geometry, from the streaming penetration through the activation to the maintainer's dose. Its source
term and blanket belong to the breeder platform, its transport basis is shared with the consumable-centrepost
neutronics, and the 14 MeV output it both captures and must shield against is the input to the isotope applications.
Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-002 | Hyperion as a Strategic-Materials Platform: Gain, Tritium Breeding, He-3 Co-Production, and 14 MeV Neutron Output | breeder | 10.5281/zenodo.24546741 |
| KFE-023 | The Consumable Centrepost: Coverage-versus-Protection Neutronics, Coil Integrity, and Fused Quench Detection | breeder | 10.5281/zenodo.24546813 |
| KFE-010 | Isotopes and 14 MeV Neutron Applications | cross-cutting | 10.5281/zenodo.24546756 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-008 | The Kronos Strategic-Materials Platform | platform | 10.5281/zenodo.24546751 |

(DOIs are the Dec 2026 Edition records. Further companions referenced in the paper, the neutronics-and-activation
digital twin KFE-043, the component-activation and waste-routing study KFE-036, the centrepost life-limiter KFE-033,
and the nuclear-data uncertainty quantification KFE-034, carry their own Dec 2026 Edition records.)

## How this record connects
- **Closes the neutron account of** KFE-002 (Hyperion as a strategic-materials platform): the 14 MeV source, the
  blanket recipe and the breeding target of that paper are the inputs this record carries through the real ports and
  penetrations to a with-ports net TBR of 1.12 / 1.07.
- **Shares its transport basis with** KFE-023 (the consumable centrepost): the CAD-faithful OpenMC/DAGMC chain and
  the centrepost flux field are developed alongside the centrepost neutronics; the streaming and activation here run
  on the same geometry.
- **Supplies the shielded output to** KFE-010 (isotopes and 14 MeV neutron applications): the same 14 MeV flux this
  shield must contain is the resource those applications use.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-OUT-3, BR-L1-A5, BR-L2-A22,
  BR-L2-A7b, BV-05B, BOM-06, BR-L2-A23, KX-L1-A3, BR-L1-A12) are frozen register anchors.
- **Underpins** KFE-008 (the strategic-materials platform): the occupational-safety and breeding case this record
  closes is a load-bearing part of the integrated architecture.

## Companion neutronics and activation records
The bulk-neutronics, activation-twin, waste-routing, centrepost life-limiter and nuclear-data-uncertainty companions
share this transport basis and carry their own Dec 2026 Edition records: the neutronics-and-activation digital twin
(KFE-043, 10.5281/zenodo.24546851), the component-activation and waste-routing study (KFE-036,
10.5281/zenodo.24546836), the centrepost life-limiter (KFE-033, 10.5281/zenodo.24546831), and the nuclear-data
uncertainty quantification for tritium breeding (KFE-034, 10.5281/zenodo.24546834).

## Code family
KODEX is published at **https://github.com/KronosFE/hyperion-activation** and re-runs each anchor alongside the standard
community codes (OpenMC with the ENDF/B-VIII.0 library for the three-dimensional neutron and photon transport, DAGMC
for CAD-faithful tracking, CADIS and FW-CADIS adjoint-driven weight windows for deep-streaming variance reduction,
and ALARA on the 175-group VITAMIN-J structure for the activation and rigorous-two-step shutdown dose, cross-checked
against FISPACT-II).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546835
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
