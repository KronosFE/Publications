# Related records, KFE-050

This record is the thermomechanics-and-fatigue layer of the breeder first-wall case. The plasma-facing components live inside a
14 MeV neutron field, a cyclic surface heat load and a demount-remate maintenance duty at once; this paper evaluates every
candidate failure mode on one frozen design point and identifies the binding one. Every anchor carries a gate serial that resolves
in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-037 | First-Wall and Plasma-Facing-Component Lifetime Under 14 MeV Loading | breeder | 10.5281/zenodo.24546840 |
| KFE-032 | CAD-Faithful Neutronics and the Net Tritium-Breeding Ratio | breeder | 10.5281/zenodo.24546830 |
| KFE-029 | Vacuum-Vessel Structural Mechanics | breeder | 10.5281/zenodo.24546821 |
| KFE-033 | The Centrepost Life-Limiter | breeder | 10.5281/zenodo.24546831 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Shares the binding mode with** KFE-037 (first-wall and PFC lifetime under 14 MeV loading): that companion develops the
  displacement, swelling and erosion channels in depth, and its 18.85 dpa per full-power-year displacement cadence is exactly the
  one mode that binds here. This record is the thermomechanics-and-fatigue complement: it adds the conjugate-heat-transfer,
  thermoelastic-stress and strain-life modes and shows that each carries margin.
- **Is driven by** KFE-032 (CAD-faithful neutronics): the frozen 14 MeV first-wall spectrum and the 1.885 MW/m2 wall load are the
  common source term for the volumetric heating, the displacement rate and the helium generation, so one field drives heat, damage
  and gas together.
- **Is the thermomechanical complement of** KFE-029 (vacuum-vessel structural mechanics): the reported 516 C profile is a
  one-dimensional reduction pinned to the two-dimensional conjugate-heat-transfer anchor, and the full three-dimensional
  thermomechanical pass on the as-built heat path is developed with the vacuum-vessel structural record.
- **Is the first-wall twin of** KFE-033 (the centrepost life-limiter): the same displacement-limited, scheduled-replacement logic
  that sets the consumable centrepost's cartridge cadence sets the first wall's service interval; together they define the plant's
  component-replacement schedule.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A13, BR-L1-A13b, BR-SX-15, QS-12,
  BR-L2-A24, BR-L2-A26, AG-CX-27, BV-04, BR-SX-02) are frozen register anchors.

Companion plasma-material-interaction, RAFM-steel qualification, permeation-barrier and wall-chemistry, and remaining-useful-life
studies, which develop the net-erosion physics, the measured mechanical qualification that would replace the conservative
embrittlement budget, the barrier design, and the fleet replacement cadence, are reported separately in the Kronos 2026 series and
are referenced in prose here without live links until they are rebuilt to this edition.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community codes
(OpenMC coupled to CAD geometry through DAGMC for the frozen 14 MeV source term, a finite-element conjugate-heat-transfer solver
for the peak structural temperature, a finite-element structural and Coffin-Manson-Basquin fatigue model for the strain-life,
LAMMPS molecular-dynamics cascades folded to NRT and corrected to arc-dpa for the displacement damage, a rate-theory and
kinetic-Monte-Carlo stack for the bubble swelling, and RustBCA cross-checked against SRIM for the sputter yield).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546859
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
