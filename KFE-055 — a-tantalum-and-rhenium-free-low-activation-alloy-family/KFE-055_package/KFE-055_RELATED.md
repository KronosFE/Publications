# Related records, KFE-055

This record is the tantalum- and rhenium-free node of the Kronos low-activation materials chain. It takes the
near-neutral low-activation refractory-alloy screen and its Ta-bearing baseline, and designs a single, internally
consistent, Ta- and Re-free alloy family that is duty-matched to the three plasma-facing stations of the machine set:
the first wall and divertor of the compact spherical-tokamak breeder and the direct-energy-converter electrode of its
companion burner. The central result is that the low-activation exclusion carries no phase-stability penalty: every
member sits at or below its tantalum-bearing analogue computed by the identical method. The compositional targets
established here feed the lifetime, erosion and activation studies of the broader platform de-risking chain; the
radiation-tolerant processing route that realizes them, the discovery pipeline, and the correlated-electron chemistry
beyond DFT are developed in the linked companion records. Every anchor carries a gate serial that resolves in the
register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-053 | First-Principles Near-Neutral Low-Activation Refractory Alloys | cross-cutting | 10.5281/zenodo.24546862 |
| KFE-054 | A Radiation-Tolerant Refractory High-Entropy Alloy for Fusion Plasma-Facing Components | cross-cutting | 10.5281/zenodo.24546865 |
| KFE-058 | A Machine-Learning Interatomic-Potential to Activation-Transport Pipeline | cross-cutting | 10.5281/zenodo.24546869 |
| KFE-102 | Quantum Chemistry Beyond DFT for Low-Activation Fusion Alloys | cross-cutting | 10.5281/zenodo.24546944 |
| KFE-037 | First-Wall and Plasma-Facing-Component Lifetime Under 14 MeV Loading | breeder | 10.5281/zenodo.24546840 |
| KFE-036 | Component Activation, Waste-Class Routing and Decommissioning | breeder | 10.5281/zenodo.24546836 |
| KFE-049 | Plasma-Material Interaction in a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546858 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Extends** KFE-053 (the near-neutral low-activation refractory-alloy screen): that record established the
  formation-energy methodology and the tantalum-bearing baseline; this one removes tantalum and rhenium at the design
  stage and proves the removal carries no phase-stability penalty.
- **Is realized by** KFE-054 (the radiation-tolerant refractory high-entropy alloy): the entropy-stabilized
  design-and-processing route that turns these near-neutral compositional targets into a usable, microstructurally
  stable single-BCC microstructure.
- **Is produced by** KFE-058 (the discovery pipeline): the CHGNet machine-learning-potential pre-screen, the DFT
  confirmation, and the OpenMC / FISPACT-II class activation down-selection are developed at length in the dedicated
  methods paper.
- **Is deepened by** KFE-102 (quantum chemistry beyond DFT): correlated-electron corrections to the DFT formation
  energies for the same low-activation chemistry, and the fault-tolerant resource estimates that bound what a quantum
  computer would need to go beyond PBE.
- **Feeds** KFE-037 (first-wall and plasma-facing-component lifetime): the displacement and helium loads
  (18.85 dpa/fpy, about 226 appm/fpy) the first-wall member must survive, and the lifetime analysis under 14 MeV
  loading.
- **Feeds** KFE-036 (component activation and waste-class routing): the low-activation clearance behaviour that
  excluding tantalum and rhenium is designed to secure.
- **Feeds** KFE-049 (plasma-material interaction): the erosion and redeposition budget that sets the divertor member's
  surface lifetime, separate from this thermodynamic screen.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L2-A37, BR-L2-A37a/b/c,
  BR-L2-A31, BR-L2-A32, BR-L2-A34, BR-L2-A35, BR-L2-A8, BR-L2-A9, BR-L2-A24, BR-L2-A26, BR-L1-A12) are frozen register
  anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion can be built out of alloys that keep refractory
  performance while activating little is the materials question this family answers.

## Cross-cutting materials, breeder and burner
The alloys designed here serve the breeder (Hyperion) first wall and divertor and the burner direct-energy-converter
electrode. The product lines are named by function throughout: the breeder breeds, the burner burns; the low-activation
alloy design language is common to both.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (a CHGNet machine-learned interatomic potential through the pymatgen interface for the pre-screen;
Quantum ESPRESSO plane-wave DFT with the PBE functional on special-quasirandom-structure cells, cross-checked by a
second independent plane-wave solver, for the confirmation).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546866
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
