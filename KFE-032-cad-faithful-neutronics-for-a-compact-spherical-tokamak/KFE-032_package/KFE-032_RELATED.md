# Related records, KFE-032

This record is the CAD-faithful neutronics layer of the breeder fuel-cycle case. It fixes the net tritium-breeding
ratio against the fabrication geometry rather than an idealised radial shell, measuring the port leakage instead of
assuming a coverage factor, and establishes that the machine clears the 1.05 self-sufficiency gate in full
three-dimensional detail. The machine whose fuel cycle it closes is the breeder platform; the shield-dominated
inboard build it accounts for is the consumable centrepost; the multiplier physics behind its 0.396 beryllium top-up
is the beryllium study; and the per-unit inventory, margin budget and multi-unit export it feeds are the breeding
ladder and the fleet-TBR arbiter. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-023 | The Consumable Centrepost: Coverage-versus-Protection Neutronics, Coil Integrity, and Fused Quench Detection | breeder | 10.5281/zenodo.24546813 |
| KFE-031 | From Tritium Consumer to Breeding Fleet: Net Blanket TBR and the Cross-Library Case for Multi-Unit Export | breeder | 10.5281/zenodo.24546825 |
| KFE-038 | Beryllium and Be12Ti Neutron Multipliers for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546841 |
| KFE-040 | The Tritium Breeding Ladder: Per-Unit Inventory, Doubling Time and the Fleet Path to Self-Sufficiency | breeder | 10.5281/zenodo.24546844 |
| KFE-034 | Nuclear-Data Uncertainty Quantification for Tritium Breeding | breeder | 10.5281/zenodo.24546834 |
| KFE-035 | Neutron Streaming, Duct and Port Penetrations, and Occupational Dose Around a 14 MeV Breeder | breeder | 10.5281/zenodo.24546835 |

(DOIs are the Dec 2026 Edition records. The blanket-and-multiplier concept down-select KFE-039, the tritium-
accountancy twin KFE-041, and the neutronics-and-activation digital twin KFE-043, referenced in the paper, carry
their own Dec 2026 Edition records.)

## How this record connects
- **Closes the fuel cycle of** KFE-002 (the breeder platform): whether the machine is a viable tritium breeder is
  decided by whether it breeds more than it burns on the as-built geometry, which is the question this record answers.
- **Accounts for the inboard build of** KFE-023 (the consumable centrepost): the centrepost is a dedicated radiation
  shield rather than a breeding region, which is why the outboard blanket carries about 64% of the breeding; its
  coverage-versus-protection neutronics is developed there.
- **Supplies the resolved-penetration geometry to** KFE-035 (neutron streaming and occupational dose): the same real
  ports and divertor penetrations that cost 0.142 to 0.190 in TBR here are the routes that carry streaming dose there.
- **Takes its multiplier physics from** KFE-038 (beryllium and Be12Ti multipliers): the 0.396 per-source-neutron
  (n,2n) top-up that makes the economy balance close is developed there.
- **Feeds** KFE-040 (the breeding ladder) and KFE-031 (the fleet-TBR arbiter): the per-unit beginning-of-life ratio
  reported here is the input to the per-unit inventory, doubling time, margin budget and multi-unit export accounting.
- **Ranks its error bar in** KFE-034 (nuclear-data uncertainty quantification): the 14 MeV cross-section channels that
  dominate the uncertainty on the breeding ratio are identified there.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L2-A22, BV-05B, BR-L2-A7,
  BR-L2-A7b, P3-NEUT, BR-L1-A12) are frozen register anchors.

## Two distinct magnets
The breeder (Hyperion) centrepost at 16.84 T is a dedicated radiation shield, not a breeding region. It should not be
conflated with the D-3He tandem-mirror burner's plug coil at 26.49 T, which is a distinct magnet in a distinct device;
the two are correctly separated throughout the register and named by function.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (OpenMC for the continuous-energy Monte-Carlo neutron transport, rebuilt against the DAGMC
direct-accelerated-geometry backend and its MOAB mesh database, with the community parametric CAD-to-mesh tooling for
the STEP solids and the ENDF/B-VIII.0 evaluated nuclear-data library).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546830
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
