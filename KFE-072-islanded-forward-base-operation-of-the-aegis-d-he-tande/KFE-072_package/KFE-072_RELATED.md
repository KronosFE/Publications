# Related records, KFE-072

This record is the islanded-operation case for the Kronos D–³He tandem-mirror burner, packaged as the fixed Aegis
installation. It takes the burner physics core and its subsystem studies (the operating point, the direct converter, the
0-D design-space map, the recirculation-resolved closure, the neutron-lean siting case, the helium-3 fuel cycle, and the
blanket breeding lever) and assembles them into a single grid-independent operating envelope: a near-linear net-output
scaling, an islanded load-following depth with a certified stability bound, a black-start audit, a one-year fuel
autonomy package, a breeder-burner helium-3 symbiosis, a burn-lean neutron trade, and the fleet-closure requirement.
Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-003 | The Aegis Forward-Base Burner: Q_E Closure, Plug Requirement, and Mirror Confinement | burner | 10.5281/zenodo.24546742 |
| KFE-006 | Direct Energy Conversion for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |
| KFE-059 | Tandem-Mirror Design-Space Mapping for a D–³He Burner | burner | 10.5281/zenodo.24546870 |
| KFE-068 | Recirculation-Resolved Q_E Closure in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546884 |
| KFE-069 | The Neutron-Lean Siting Case for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546885 |
| KFE-042 | Helium-3 Fuel Cycle | cross-cutting | 10.5281/zenodo.24546848 |
| KFE-031 | Blanket Tritium-Breeding Lever | breeder | 10.5281/zenodo.24546825 |
| KFE-074 | MetroVolt HVDC-Native Power Interface | burner | 10.5281/zenodo.24546894 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Operates** KFE-003 (the Aegis forward-base burner): the Q_E closure and plug requirement that the burner-physics
  paper states are run here as a grid-independent installation.
- **Relies on** KFE-006 (direct energy conversion): the electrostatic converter whose absence of a thermal time constant
  makes the millisecond islanded load-following trim physically available.
- **Sits on the operating window of** KFE-059 (tandem-mirror design-space mapping): the 0-D power balance and net-gain
  map whose reference point this islanded case dispatches.
- **Closes recirculation with** KFE-068 (recirculation-resolved Q_E closure): the recirculation accounting behind the
  net fraction delivered to the bus.
- **Tightens the neutron signature with** KFE-069 (the neutron-lean siting case): the burn-lean trade developed there as
  a siting knob.
- **Draws its fuel logic from** KFE-042 (the helium-3 fuel cycle) and KFE-031 (the blanket tritium-breeding lever): the
  non-closing, lunar-gated helium-3 supply and the tritium-breeding ratios that set the fleet-closure arithmetic.
- **Shares one physics with** KFE-074 (the MetroVolt HVDC-native power interface): the second burner housing and its
  millisecond load interface.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (KX-L1-A9, BU-L1-A1, AG-CX-14,
  AG-CX-16, AG-CX-17, AG-CX-20, AG-SX-01, AG-L1-A6, AG-L1-A8, BR-OUT-2, BR-OUT-4, BR-CX-16, MV-CX-29) are frozen register
  anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis) is the power machine and carries the net-electric story: the frozen
operating point closes at Q_E 1.318. The breeder (Hyperion) is a separate machine with a fuel mission and makes no
net-electricity claim; it appears here only as the banked tritium-to-helium-3 source of the symbiosis. The de-risking
programme covers the whole line, the breeder and both burners; this paper is the burner islanded-operation slice.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the Kronos 0-D tandem-mirror power-balance solver; the Kronos toolkit fuel-cycle and inventory model; Monte-Carlo
neutronics with CAD geometry; a tritium-transport model; and a microgrid dispatch and control simulator exercising the
AI load-following controller and the black-start sequencer under a certified control-barrier clamp).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546888
- Edition front door: https://www.kronosfusionenergy.com/publications
