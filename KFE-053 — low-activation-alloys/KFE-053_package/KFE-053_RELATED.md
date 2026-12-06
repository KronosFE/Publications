# Related records, KFE-053

This record is the composition-screen node of the Kronos low-activation materials chain. It applies a
machine-learning-screened, DFT-confirmed, activation-filtered pipeline to the first-wall, divertor, breeder-blanket
and direct-energy-converter electrode roles of the compact spherical-tokamak breeder, returns a family of near-neutral
low-activation refractory alloys, and shows that configurational entropy carries them to a negative mixing free energy
at service temperature. The compositional targets established here feed the lifetime, erosion and activation studies of
the broader platform de-risking chain; the radiation-tolerant processing route that realizes these compositions, the
tantalum- and rhenium-free family, the discovery pipeline itself, and the correlated-electron chemistry beyond DFT are
developed in the linked companion records. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-054 | A Radiation-Tolerant Refractory High-Entropy Alloy for Fusion Plasma-Facing Components | cross-cutting | 10.5281/zenodo.24546865 |
| KFE-055 | A Tantalum- and Rhenium-Free Low-Activation Alloy Family | cross-cutting | 10.5281/zenodo.24546866 |
| KFE-058 | A Machine-Learning Interatomic-Potential to Activation-Transport Pipeline | cross-cutting | 10.5281/zenodo.24546869 |
| KFE-102 | Quantum Chemistry Beyond DFT for Low-Activation Fusion Alloys | cross-cutting | 10.5281/zenodo.24546944 |
| KFE-037 | First-Wall and Plasma-Facing-Component Lifetime Under 14 MeV Loading | breeder | 10.5281/zenodo.24546840 |
| KFE-036 | Component Activation, Waste-Class Routing and Decommissioning | breeder | 10.5281/zenodo.24546836 |
| KFE-049 | Plasma-Material Interaction in a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546858 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Supplies the compositions realized by** KFE-054 (the radiation-tolerant refractory high-entropy alloy): the
  entropy-stabilized design-and-processing route that turns the near-neutral compositional targets established here
  into a usable, microstructurally stable single-BCC microstructure.
- **Is extended by** KFE-055 (the tantalum- and rhenium-free family): dropping tantalum and rhenium removes the most
  activation-problematic constituents at a modest thermodynamic cost; the DFT-level Ta-free variants are marginal to
  slightly stable (-0.002 to -0.015 eV/atom).
- **Is produced by** KFE-058 (the discovery pipeline): the CHGNet machine-learning-potential screen, the DFT
  confirmation, and the OpenMC / FISPACT-II activation down-selection are developed at length in the dedicated methods
  paper.
- **Is deepened by** KFE-102 (quantum chemistry beyond DFT): correlated-electron corrections to the DFT formation
  energies and the fault-tolerant resource estimates that bound what a quantum computer would need to go beyond PBE.
- **Feeds** KFE-037 (first-wall and plasma-facing-component lifetime): the displacement and helium loads
  (18.85 dpa/fpy, about 226 appm/fpy) the leads must survive, and the lifetime analysis under 14 MeV loading.
- **Feeds** KFE-036 (component activation and waste-class routing): the clearance-ladder behaviour that the composition
  filter is designed to secure, consistent with the component activation and decommissioning analysis.
- **Feeds** KFE-049 (plasma-material interaction): the erosion and redeposition budget that sets the plasma-facing
  surface lifetime, separate from this thermodynamic screen.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (KX-L1-A4, BR-L2-A9, BR-L2-A31,
  BR-L2-A34, BR-L2-A35, BR-L2-A37, BR-L2-A24, BR-L2-A26, BR-L1-A12) are frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion can be built out of alloys that activate little and
  clear within a human lifetime is the materials question this screen answers.

## Cross-cutting materials, breeder and burner
The alloys screened here serve the breeder (Hyperion) first wall, divertor and blanket and the burner
direct-energy-converter electrode. The product lines are named by function throughout: the breeder breeds, the burner
burns; the materials are common to both.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (a CHGNet machine-learned interatomic potential through the pymatgen interface for the composition
screen; Quantum ESPRESSO plane-wave DFT with the PBE functional on special-quasirandom-structure cells for the
confirmation; and OpenMC with a FISPACT-II class inventory solver for the activation filter).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546862
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
