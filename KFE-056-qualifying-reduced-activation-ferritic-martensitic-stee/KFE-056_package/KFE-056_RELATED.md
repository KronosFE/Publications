# Related records, KFE-056

This record is the **structural-steel node** of the Kronos breeder materials network. It qualifies a reduced-activation
ferritic-martensitic structure against the coupled load set of the compact spherical-tokamak breeder, writing four
governing models (displacement damage, irradiation hardening to the DBTT shift, helium-bubble swelling, and elastic
stability) as explicit equations and showing that a single RAFM specification clears every gate at once at the frozen
operating point. It takes the same neutron field, the same displacement and helium anchors, and the same first-principles
screen as its companions, and asks the one question the others do not: does the load-bearing steel clear every gate
together? Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-051 | Blanket and Divertor Thermal-Hydraulics for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546860 |
| KFE-037 | First-Wall and Plasma-Facing-Component Lifetime Under 14 MeV Loading | breeder | 10.5281/zenodo.24546840 |
| KFE-036 | Component Activation, Waste-Class Routing and Decommissioning | breeder | 10.5281/zenodo.24546836 |
| KFE-053 | First-Principles Near-Neutral Low-Activation Refractory Alloys | cross-cutting | 10.5281/zenodo.24546862 |
| KFE-054 | A Radiation-Tolerant Refractory High-Entropy Alloy for Fusion Plasma-Facing Components | cross-cutting | 10.5281/zenodo.24546865 |
| KFE-058 | A Machine-Learning Interatomic-Potential to Activation-Transport Pipeline | cross-cutting | 10.5281/zenodo.24546869 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Shares the coolant-selection anchor with** KFE-051 (blanket and divertor thermal-hydraulics): the two-dimensional
  conjugate heat-transfer solve (BR-SX-15) that holds the structure at 516 C in the self-cooled lithium blanket and runs
  the helium-cooled variant to 712 C, and the walk-away decay-heat case (BR-L1-A9).
- **Shares the displacement anchor with** KFE-037 (first-wall and plasma-facing-component lifetime): the 18.85 dpa per
  full-power year and the helium production (BR-L1-A13, BR-L2-A26) that this qualification tests the structure against,
  and the erosion and bubble-swelling treatment of the armour.
- **Shares the activation anchor with** KFE-036 (component activation and waste-class routing): the at-or-below-Class-C
  outcome with no greater-than-Class-C waste (BR-L1-A10) and the decommissioning picture.
- **Rests on the first-principles screen of** KFE-053 (near-neutral low-activation refractory alloys): the elastic and
  formation-energy methodology behind the ductility gate (BR-SX-05), extended to the plasma-facing family.
- **Is adjacent to** KFE-054 (the radiation-tolerant refractory high-entropy alloy): the plasma-facing alloy family and
  its processing route, sharing the helium-bubble swelling and activation treatment.
- **Is produced with** KFE-058 (the discovery pipeline): the CHGNet screen, the DFT confirmation, and the OpenMC /
  FISPACT-II activation down-selection developed in the dedicated methods paper.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A12, BR-L1-A13, BR-L2-A24,
  BR-L2-A26, BR-SX-05, BR-SX-15, BR-L1-A9, BR-L1-A10) are frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion can be built around a load-bearing steel that clears
  every structural gate at once is the materials question this qualification answers.

## Breeder structural materials
The alloy qualified here is the breeding-blanket structure of the breeder (Hyperion). The product lines are named by
function throughout: the breeder breeds, the burner burns. This record is the structural-steel baseline for the
breeder.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (OpenMC for transport, depletion and activation; NJOY21, SPECTRA-PKA and LAMMPS for the cascade displacement counts;
a rate-theory route and SPPARKS for helium swelling; Quantum ESPRESSO plane-wave DFT with the PBE functional for the
Born and Pugh elastic screen; a conjugate heat-transfer solve for the coolant selection; and an ALARA-class calculation
for the waste class).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546867
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
