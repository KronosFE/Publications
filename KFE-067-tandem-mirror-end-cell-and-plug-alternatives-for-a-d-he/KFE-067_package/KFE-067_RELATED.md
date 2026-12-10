# Related records, KFE-067

This record is the end-cell down-select of the Kronos D–³He tandem-mirror burner. It takes the three coupled end-cell
jobs, plug microstability, the mirror-ratio-gain trade, and the expander flux expansion, and down-selects each with a
tested computation, closing them on one internally consistent design that delivers the frozen burner engineering gain
with the direct-conversion fraction held. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-003 | The Aegis Forward-Base Burner: Q_E Closure, Plug Requirement, and Mirror Confinement | burner | 10.5281/zenodo.24546742 |
| KFE-028 | Engineering the 26.49 T Plug Coil of a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546820 |
| KFE-006 | Direct Energy Conversion for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |
| KFE-059 | Tandem-Mirror Design-Space Mapping for a D–³He Burner | burner | 10.5281/zenodo.24546870 |
| KFE-061 | Velocity-Space Microstability at the DCLC Knee | burner | 10.5281/zenodo.24546872 |
| KFE-064 | Sloshing-Ion Ambipolar-Potential Formation in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546875 |
| KFE-066 | End-Cell, Expander, and Halo Physics in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546878 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Down-selects the end cell of** KFE-003 (the Aegis forward-base burner): the Q_E closure and plug requirement the
  Aegis housing paper states are the operating point around which this paper fixes the three end-cell levers.
- **Sets the plug magnet of** KFE-028 (the 26.49 T plug-coil engineering study): the mirror-ratio knee at R_mc 4.61
  fixes the on-axis mirror field at 17 T behind the 26.49 T plug coil whose structural and quench qualification is
  developed there.
- **Feeds the converter of** KFE-006 (direct energy conversion): the expander that meets the end-wall limit delivers the
  axial charged-particle stream to the direct converter, whose operating point (direct-conversion fraction 0.49) this
  paper holds across the mirror-ratio scan.
- **Benchmarks against** KFE-059 (tandem-mirror design-space mapping): the reduced-order mirror-ratio scan is
  benchmarked against the 0-D power balance and the Pastukhov-plug operating point mapped there.
- **Shares the microstability physics of** KFE-061 (velocity-space microstability at the DCLC knee): the warm-fill
  requirement and the residual Alfven-ion-cyclotron branch are the companion loss-cone microstability the kinetic
  stabilizer here complements.
- **Closes the plug potential with** KFE-064 (sloshing-ion ambipolar-potential formation): the self-consistent formation
  of the ambipolar potential that the stabilizer protects is treated kinetically there.
- **Shares the loss budget of** KFE-066 (end-cell, expander, and halo physics): the mirror ends that set the loss budget
  are treated there; this paper down-selects the levers that act on it.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (AG-CX-03, AG-CX-06, AG-CX-07,
  AG-CX-11) are frozen register anchors, as is the breeder centrepost field (16.84 T).

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) is the power machine and carries the engineering-gain
story: Q_E 1.318 at the frozen operating point. The two burner housings share one end-cell physics and diverge only at
balance of plant, Aegis the fixed forward-base unit and MetroVolt the data-centre unit. The breeder (Hyperion) is a
separate machine with a fuel mission and makes no net-electricity claim. The two magnets that appear in this paper, the
burner plug coil (26.49 T) and the breeder centrepost (16.84 T), are different magnets in different machines and are
kept explicitly distinct. The de-risking programme covers the whole line, the breeder and both burners; this paper is
the burner end-cell slice.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (a WarpX 1D3V electromagnetic hybrid particle-in-cell code for the kinetic stabilizer; the Kronos reduced-order
mirror evaluator closing the Pastukhov-Fokker-Planck end-loss model for the mirror-ratio scan; and a field-line
flux-conservation integrator for the expander floor).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546881
- Edition front door: https://www.kronosfusionenergy.com/publications
