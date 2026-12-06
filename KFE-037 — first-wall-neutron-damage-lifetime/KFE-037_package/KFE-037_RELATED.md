# Related records, KFE-037

This record is the materials-lifetime (survival) layer of the breeder first-wall case. The same 14 MeV neutron field
that breeds the fuel loads the plasma-facing stack; this paper computes how long the first wall and plasma-facing
components survive that load, channel by channel, and identifies displacement embrittlement as the binding life-limiter.
Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-036 | Component Activation, Waste-Class Routing, and Decommissioning | breeder | 10.5281/zenodo.24546836 |
| KFE-032 | CAD-Faithful Neutronics and the Net Tritium-Breeding Ratio | breeder | 10.5281/zenodo.24546830 |
| KFE-033 | The Centrepost Life-Limiter | breeder | 10.5281/zenodo.24546831 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-034 | Nuclear-Data Uncertainty Quantification for Tritium Breeding | breeder | 10.5281/zenodo.24546834 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Is the survival companion to** KFE-036 (activation and waste): activation and waste tell you what the structure
  becomes as it cools; this record asks the operationally prior question of how long the wall lasts before displacement
  damage, gas swelling, surface erosion or hydrogen uptake forces its replacement.
- **Is driven by** KFE-032 (CAD-faithful neutronics): the frozen 14 MeV first-wall spectrum and the 1.885 MW/m^2 wall
  load are the single common source term for all four damage channels, so any spectrum-level uncertainty propagates
  coherently to every estimate.
- **Is the first-wall twin of** KFE-033 (the centrepost life-limiter): the same fast-fluence and dpa bookkeeping that
  sets the consumable centrepost's cartridge-replacement cadence sets the first wall's service interval; together they
  define the plant's component-replacement schedule.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L2-A24, BR-L2-A25, BR-L2-A26,
  BR-L2-A27) are frozen register anchors.
- **Is bounded by** KFE-034 (nuclear-data uncertainty quantification): the 14 MeV cross-section uncertainty that sets the
  error bar on the shared source term also bounds the damage rate computed here.

Companion plasma-material-interaction, RAFM-steel qualification, thermomechanics-and-fatigue, permeation-barrier and
wall-chemistry, and remaining-useful-life studies, which develop the net-erosion physics, the measured mechanical
qualification that would replace the conservative dpa budget, the coupled thermomechanics of the loaded wall, the
barrier design that meets the permeation requirement, and the fleet replacement cadence, are reported separately in the
Kronos 2026 series and are referenced in prose here without live links until they are rebuilt to this edition.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (OpenMC coupled to CAD geometry through DAGMC for the frozen 14 MeV source term, SPECTRA-PKA with NJOY21 recoil
matrices folded to NRT and LAMMPS molecular-dynamics cascades for the arc-dpa displacement damage, a Xolotl and SPPARKS
rate-theory and kinetic-Monte-Carlo stack for the bubble swelling, RustBCA cross-checked against SRIM for the sputter
yield, and FESTIM finite-element hydrogen transport for the tritium permeation).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546840
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
