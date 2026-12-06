# Related records, KFE-058

This record is the reusable **discovery method** of the Kronos low-activation materials program. It formalises and
demonstrates a three-stage pipeline, a CHGNet machine-learning screen, a plane-wave-DFT confirm that measures
the surrogate error, and an OpenMC to FISPACT/ALARA activation down-select, that applies a stability filter and an
activation filter in the right order, with activation enforced from the first stage. The alloys the pipeline produced,
and their full mechanical and irradiation qualification, are reported in the companion low-activation-alloy records.
Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-053 | First-Principles Near-Neutral Low-Activation Refractory Alloys for Fusion Plasma-Facing Components | cross-cutting | 10.5281/zenodo.24546862 |
| KFE-054 | A Radiation-Tolerant Refractory High-Entropy Alloy for Fusion Plasma-Facing Components | cross-cutting | 10.5281/zenodo.24546865 |
| KFE-055 | A Tantalum- and Rhenium-Free Low-Activation Alloy Family for First Wall, Divertor and DEC Electrodes | cross-cutting | 10.5281/zenodo.24546866 |
| KFE-102 | Quantum Chemistry Beyond DFT for Low-Activation Fusion Alloys | cross-cutting | 10.5281/zenodo.24546944 |
| KFE-095 | Global Sensitivity and Uncertainty Quantification across the Breeder and Burner Design Planes | burner | 10.5281/zenodo.24546932 |
| KFE-036 | Component Activation, Waste-Class Routing, and Decommissioning of a Low-Activation Compact Spherical-Tokamak Breeder | cross-cutting | 10.5281/zenodo.24546836 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Produced** KFE-053 (first-principles near-neutral low-activation refractory alloys): the formation-energy family is
  the output of this pipeline's screen and confirm stages.
- **Down-selected** KFE-054 (the radiation-tolerant refractory high-entropy alloy): the chromium-free WTaVTi equiatomic
  flagship is the survivor this pipeline's three filters select.
- **Confirmed the palette of** KFE-055 (the tantalum- and rhenium-free family): the tantalum-free option for the
  divertor, first-wall and direct-energy-converter-electrode roles is a stage-2 result developed in full there.
- **Is extended by** KFE-102 (quantum chemistry beyond DFT): a higher-fidelity confirm stage, correlated or
  quantum-computed correlation energies for the same compositions, on a resource-honest basis.
- **Sits inside** KFE-095 (global sensitivity and uncertainty quantification): the design-plane error budget that places
  the alloy screen in context.
- **Feeds** KFE-036 (component activation, waste routing and decommissioning): the full-chain activation and waste-class
  case for the clean palette the stage-3 down-select selects.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (KX-L1-A4, BR-SX-01, BR-L2-A8,
  BR-L2-A9, BR-L2-A35, BR-L2-A31, BR-L2-A32, BR-L2-A34, BR-L2-A37, BR-L1-A10, BR-L1-A12, ENV-A2) are frozen register
  anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion's hot surfaces can be given a stable, low-activation
  materials basis is the question this discovery method answers.

## Breeder and burner
The plasma-facing roles treated here span the deuterium-tritium breeder (Hyperion), where the first wall and divertor
surfaces take the 14 MeV neutron load, and the direct-energy-converter electrode of the separate burner product, which
is a distinct machine. The product lines are named by function throughout, and no net-electricity claim is made for
either machine.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the CHGNet machine-learning interatomic potential through pymatgen for the stage-1 screen; Quantum ESPRESSO
plane-wave DFT on special quasi-random structures from mcsqs, cross-validated against a second plane-wave solver, for
the stage-2 confirm; and OpenMC Monte-Carlo transport of the 14 MeV source coupled to a FISPACT/ALARA-class inventory
for the stage-3 activation down-select).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546869
- Edition front door: https://www.kronosfusionenergy.com/publications
