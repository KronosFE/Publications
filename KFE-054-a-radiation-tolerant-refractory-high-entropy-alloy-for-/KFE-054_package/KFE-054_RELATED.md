# Related records, KFE-054

This record is the plasma-facing-materials anchor of the Kronos program. It identifies one radiation-tolerant
refractory high-entropy alloy, the chromium-free equiatomic W-Ta-V-Ti solid solution, establishes the physics that
makes it single-phase and radiation-tolerant, and gives a scalable two-route processing path. The formation-energy
family it anchors and the tantalum-free palette across the four plasma-facing roles are developed in the low-activation
alloy-family studies; the discovery funnel it applies is the machine-learning interatomic-potential to
activation-transport pipeline; the displacement-damage, swelling and erosion lifetime is the first-wall damage study;
and the activation, waste-routing and decommissioning case is carried by the activation study. Every anchor carries a
gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-053 | First-Principles Near-Neutral Low-Activation Refractory Alloys for Fusion Plasma-Facing Components | cross-cutting | 10.5281/zenodo.24546862 |
| KFE-055 | A Tantalum- and Rhenium-Free Low-Activation Alloy Family for First Wall, Divertor and DEC Electrodes | cross-cutting | 10.5281/zenodo.24546866 |
| KFE-058 | A Machine-Learning Interatomic-Potential to Activation-Transport Pipeline for Low-Activation Fusion Alloy Discovery | cross-cutting | 10.5281/zenodo.24546869 |
| KFE-037 | First-Wall and Plasma-Facing-Component Lifetime under 14 MeV Loading | cross-cutting | 10.5281/zenodo.24546840 |
| KFE-036 | Component Activation, Waste-Class Routing, and Decommissioning of a Low-Activation Compact Spherical-Tokamak Breeder | cross-cutting | 10.5281/zenodo.24546836 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Anchors the family of** KFE-053 (first-principles near-neutral low-activation refractory alloys): the flagship
  W-Ta-V-Ti solid solution is the lead member of the near-neutral formation-energy family developed there.
- **Shares the palette with** KFE-055 (the tantalum- and rhenium-free family): the tantalum-free option for the
  divertor, first-wall and direct-energy-converter-electrode roles is developed in full there.
- **Applies the funnel of** KFE-058 (the ML-potential to activation-transport pipeline): the CHGNet screen, the DFT on
  special quasi-random structures, and the service gates are the general discovery pipeline that this paper applies to
  select one survivor.
- **Feeds** KFE-037 (the first-wall neutron-damage lifetime): the displacement rate, swelling and erosion that set the
  replacement cadence for the plasma-facing surface are developed there.
- **Is cleared by** KFE-036 (component activation, waste routing and decommissioning): the clean-palette activation
  ladder and the waste-class case are developed there.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L2-A35, BR-SX-01, BR-L2-A8,
  BR-L2-A9, BR-SX-05, BR-L2-A26, BR-L2-A24, BR-SX-02, BR-L1-A10, BR-L1-A13, BR-L1-A12, ENV-A2) are frozen register
  anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion's hot surfaces can meet the combined strength,
  radiation-tolerance and activation constraints is the materials question this alloy answers.

## Breeder and burner
The plasma-facing roles treated here span the deuterium-tritium breeder (Hyperion), where the first wall and divertor
surfaces take the 14 MeV neutron load, and the direct-energy-converter electrode of the separate burner product, which
is a distinct machine. The product lines are named by function throughout, and no net-electricity claim is made for
either machine.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the CHGNet machine-learning interatomic potential through pymatgen for the screen; Quantum ESPRESSO plane-wave
DFT on special quasi-random structures from mcsqs, cross-validated against a second plane-wave solver; SPECTRA-PKA and
LAMMPS for the displacement cascades; a reaction-rate van-der-Waals bubble model with a kinetic-Monte-Carlo cross-check
for swelling; and OpenMC depletion with ALARA/FISPACT-class inventory for activation).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546865
- Edition front door: https://www.kronosfusionenergy.com/publications
