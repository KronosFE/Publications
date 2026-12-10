# Related records, KFE-057

This record is the first-wall tritium-architecture node of the Kronos breeder fuel-cycle chain. It computes the
first-wall permeation loss term on the real tungsten-over-steel stack, ranks the candidate plasma-facing liquids on the
equilibrium tritium driving pressure, ranks the oxide permeation barriers, and closes the recovery loop with a getter
train. The permeation loss term feeds the plant-level self-sufficiency bookkeeping; the plasma-facing liquid it selects
is the same lithium that carries the exhaust; and the steel wall it runs on and the damage traps it omits are developed
in the linked companion records. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-040 | The Tritium Fuel Cycle and Breeding Ladder | breeder | 10.5281/zenodo.24546844 |
| KFE-041 | A Real-Time Tritium-Accountancy Twin | breeder | 10.5281/zenodo.24546847 |
| KFE-046 | A Flowing-Lithium Vapor-Box Divertor | breeder | 10.5281/zenodo.24546855 |
| KFE-056 | Qualifying Reduced-Activation Ferritic-Martensitic Steel | breeder | 10.5281/zenodo.24546867 |
| KFE-037 | First-Wall and Plasma-Facing-Component Lifetime Under 14 MeV Loading | breeder | 10.5281/zenodo.24546840 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Feeds** KFE-040 (the tritium fuel cycle and breeding ladder): the first-wall permeation loss term enters the
  fractional-loss budget of the self-sufficiency condition that the breeding ladder carries to the fleet level.
- **Feeds** KFE-041 (the real-time tritium-accountancy twin): the bounded first-wall holdup (about 8 to 10 g T per
  full-power year into structure and coolant) is what the accountancy twin carries as a measured, in-vessel term.
- **Shares its exhaust loop with** KFE-046 (the flowing-lithium vapor-box divertor): the same lithium that protects the
  fuel cycle at the first wall carries the strike-point heat flux and the in-loop tritium extraction.
- **Runs on the wall qualified by** KFE-056 (reduced-activation ferritic-martensitic steel): the 2 mm Eurofer97-class
  wall whose permeability and trap spectrum this permeation solve uses is qualified under 14 MeV loading there.
- **Is bounded by** KFE-037 (first-wall and plasma-facing-component lifetime): the neutron-damage traps omitted from
  the clean-material inventory here are the displacement and bubble damage quantified in the lifetime study; they raise
  the retained inventory but not the steady loss flux.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A12, BR-L2-A25, BR-SX-03,
  BR-SX-17, HX-16, BR-CX-25) are frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion can hold its first-wall tritium budget as a small,
  bounded and accountable term is the fuel-cycle question this architecture answers.

## Breeder, named by function
The architecture here serves the breeder (Hyperion) first wall and fuel cycle, and the flowing-lithium exhaust is a
co-benefit of the same wall-chemistry choice. The product lines are named by function throughout: the breeder breeds,
the burner burns.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (FESTIM on the FEniCS platform for the finite-element permeation solve, verified against the analytic
two-layer series-resistance limit; a Sieverts driving-pressure screen for the plasma-facing-liquid ranking and the
oxide barrier PRF ladder; and the flowing-lithium thermofluids layer for the divertor handled heat flux).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546868
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
