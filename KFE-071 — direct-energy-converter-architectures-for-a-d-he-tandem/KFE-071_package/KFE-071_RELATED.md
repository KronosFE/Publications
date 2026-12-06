# Related records, KFE-071

This record establishes the direct-energy-converter (DEC) architecture of the Kronos D–³He tandem-mirror burner: it
derives the common end-loss spectrum from the frozen operating point, scores the candidate collector families against
it, and selects the periodic multi-stage electrostatic collector, propagating the selected module efficiency through the
burner power balance. It is the converter-architecture down-select that the direct-energy-conversion baseline supplies a
module efficiency to, and the collector-physics paper supplies the microphysics to. Every anchor carries a serial that
resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-003 | The Aegis Forward-Base Burner: Q_E Closure, Plug Requirement, and Mirror Confinement | burner | 10.5281/zenodo.24546742 |
| KFE-006 | Direct Energy Conversion for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |
| KFE-070 | Direct-Energy-Converter Collector Physics in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546886 |
| KFE-055 | A Tantalum- and Rhenium-Free Low-Activation Alloy Family for First Wall, Divertor and Direct-Energy-Converter Electrodes | burner | 10.5281/zenodo.24546866 |
| KFE-066 | End-Cell, Expander, and Halo Physics in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546878 |
| KFE-067 | Tandem-Mirror End-Cell and Plug Alternatives for a D–³He Burner | burner | 10.5281/zenodo.24546881 |
| KFE-074 | The Direct-Energy-Converter-to-Load Interface: An HVDC-Native Power-Electronics Path | burner | 10.5281/zenodo.24546894 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Serves the burner** KFE-003 (the Aegis forward-base burner): the exhaust whose charged fraction this converter
  recovers, closing the engineering gain the housing paper states.
- **Supplies the module efficiency to** KFE-006 (direct energy conversion): the baseline eta_DEC = 0.70 that paper
  carries is the number this down-select shows the periodic electrostatic collector delivers with headroom.
- **Builds on** KFE-070 (direct-energy-converter collector physics): the multi-stage deceleration, secondary-emission
  and space-charge-limited grid microphysics that this architecture-level down-select sits on.
- **Is built from** KFE-055 (the tantalum- and rhenium-free low-activation alloy family): the DEC electrode material
  whose composition governs the grid-erosion and lifetime question.
- **Is conditioned by** KFE-066 and KFE-067 (the end-cell, expander, halo, and plug-alternative studies): the expander
  optics and flux-expansion trades that set the beam's perpendicular energy and space-charge density before the grids.
- **Feeds** KFE-074 (the HVDC-native DEC-to-load interface): the downstream power-electronics path the selected
  converter delivers into, reaching 88.4 percent end-to-end in three stages.
- **Resolves into** the de-risking register KFE-001: the anchor serials cited here (BV-10, AG-CX-09, AG-CX-10,
  AG-CX-12, AG-CX-13, MV-CX-01, MV-CX-04, MV-CX-27, BU-L1-A1, BU-L1-A10) are frozen register anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) is the power machine and carries the net-electric
story: routing f_dir 0.495 of the exhaust through the selected converter closes Q_E 1.318 with headroom. The breeder
(Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim; the DEC plug field is a wholly
separate magnet from the breeder centrepost. Economics is reported separately.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the mirror power-balance solver reconstructing the end-loss spectrum; the Monte-Carlo retarding-field collector
optimiser; the closed-form traveling-wave velocity-acceptance model; OpenMC/DAGMC for the duct neutronics; and Quantum
ESPRESSO for the electrode-alloy relaxation).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546887
- Edition front door: https://www.kronosfusionenergy.com/publications
