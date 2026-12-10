# Related records, KFE-102

This record gives a resource-honest account of beyond-DFT quantum chemistry for the Kronos low-activation
alloy screen: an ADAPT-VQE correlation energy at chemical accuracy on the correlated 3d-alloy fragments, nearly four orders of
magnitude below the density-functional functional spread, with a four-qubit validation, a circuit-efficiency result, and a
fault-tolerant full-cell resource estimate. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Strand | DOI |
|-----|-------|--------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-097 | Resource-Honest Quantum Computing for Fusion | cross-cutting | 10.5281/zenodo.24546939 |
| KFE-053 | Low-Activation Refractory Alloys for Fusion Plasma-Facing Components | breeder / materials | 10.5281/zenodo.24546862 |
| KFE-055 | A Tantalum- and Rhenium-Free Low-Activation Alloy Family | breeder / materials | 10.5281/zenodo.24546866 |
| KFE-058 | A Machine-Learning Interatomic-Potential Materials-Discovery Pipeline | breeder / materials | 10.5281/zenodo.24546869 |
| KFE-025 | Centrepost REBCO Radiation Tolerance in a Compact Spherical-Tokamak Breeder | breeder / magnets | 10.5281/zenodo.24546815 |
| KFE-103 | A Tensor-Network Kinetic Solver for Fusion Transport | cross-cutting | 10.5281/zenodo.24546945 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (BR-SX-07, KX-L1-A17, KX-L3-A2,
  KX-L1-A16, BR-SX-06) are frozen register anchors.
- **Deepens** KFE-007 (AI and Quantum Computing for Fusion): this is the deep beyond-DFT chemistry member of the series,
  carrying in full the ADAPT-VQE result and the fault-tolerant resource map the overview summarises.
- **Is the chemistry counterpart to** KFE-097 (resource-honest quantum computing for fusion): the broad quantum survey that
  reports the same ADAPT-VQE fragment result alongside the kinetic and sensing strands; this record is the full-depth
  composition-screening chemistry treatment.
- **Improves on the screen in** KFE-053 (low-activation alloys): the density-functional formation-energy screen whose
  exchange-correlation ambiguity (about 300 mHa) the ADAPT-VQE correlation energies sit nearly four orders of magnitude below.
- **Screens the family of** KFE-055 (a tantalum- and rhenium-free low-activation alloy family): the first-wall, divertor
  and converter-electrode alloy family whose 3d transition-metal fragments are the subject of the chemistry.
- **Is fed by** KFE-058 (the machine-learning interatomic-potential pipeline): the CHGNet pre-screen of the candidate
  composition space (of order 3,000 compositions) that supplies the fragments the ADAPT-VQE correction refines.
- **Has a REBCO-cell counterpart in** KFE-025 (centrepost REBCO radiation tolerance): the DFT+U electronic-structure study
  of the centrepost superconductor, the same correlated-oxide class the full-cell phase-estimation extension would target.
- **Takes as its classical frontier** KFE-103 (the tensor-network kinetic solver): the matrix-product-state family whose
  exponential bond-dimension error decay (to 2.2e-10 at rank 16) is the classical baseline any near-term quantum-advantage
  claim on the correlated many-body problem must beat.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is a neutron source with a fuel mission, a gain Q 3.076 and
fusion power P_fus 85.04 MW that are the fusion performance the design holds, and no net-electricity claim; its
plasma-facing and structural alloys are the materials this chemistry screens. The centrepost at 16.84 T is the breeder
magnet. Economics, siting and deployment content are reported separately and are not part of this record.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-quantum** and re-runs each anchor alongside the standard
community tooling.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546944
- Edition front door: https://www.kronosfusionenergy.com/publications
