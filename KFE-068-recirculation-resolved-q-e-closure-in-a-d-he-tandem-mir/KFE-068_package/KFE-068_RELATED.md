# Related records, KFE-068

This record is the load-bearing power-balance node of the Kronos D–³He tandem-mirror burner. It takes the subsystem
physics resolved in the companion studies, the plug coil, the ambipolar potential, the thermal barrier, the direct
converter and the synchrotron closure, and assembles them into a single, recirculation-resolved engineering-gain
ledger: a reference closure, a branch resolution, a synchrotron model-form sweep with an explicit first-wall
reflectivity requirement, a 40,000-sample uncertainty quantification, a Saltelli-Sobol ranking that names the one
carried-open gate, a conservative direct-conversion floor, and a WHAM benchmark. Every anchor carries a gate serial
that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-003 | The Aegis Forward-Base Burner: Q_E Closure, Plug Requirement, and Mirror Confinement | burner | 10.5281/zenodo.24546742 |
| KFE-059 | Tandem-Mirror Design-Space Mapping for a D–³He Burner | burner | 10.5281/zenodo.24546870 |
| KFE-062 | Synchrotron Radiation Transport in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546873 |
| KFE-063 | ECH Thermal-Barrier Decoupling in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546874 |
| KFE-064 | Sloshing-Ion Ambipolar-Potential Formation in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546875 |
| KFE-028 | Engineering the 26.49 T Plug Coil of a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546820 |
| KFE-006 | Direct Energy Conversion for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **States the closure that** KFE-003 (the Aegis forward-base burner) carries as a product requirement: the Q_E
  closure and plug requirement that the Aegis housing paper states are resolved here, loop term by loop term.
- **Builds on** KFE-059 (the tandem-mirror design-space mapping): the design-space map and the WHAM benchmark are given
  there; this paper opens up the recirculating loop at the reference point.
- **Pins the operating point with** KFE-062 (synchrotron radiation transport): the radiative-transfer closure that sets
  the electron temperature at the maximum-Q_E point is developed there; its model form is the single most consequential
  modelling choice here.
- **Sustains the plug with** KFE-063 (ECH thermal-barrier decoupling): the electron-cyclotron-heated thermal barrier
  that holds the plasma at the maximum-gain temperature is developed there.
- **Closes the plug potential with** KFE-064 (sloshing-ion ambipolar-potential formation): the self-consistent
  formation of the ambipolar potential that this paper enters as a Boltzmann closure is treated kinetically there.
- **Names as the binding magnet** KFE-028 (the 26.49 T plug-coil engineering study): the carried-open gate is the plug
  density ratio, supplied by the high-field plug coil whose structural and quench qualification is developed there.
- **Realises the DEC ladder with** KFE-006 (direct energy conversion): the converter architecture that delivers the
  Moir-Barr design value is developed there.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BU-L1-A1, KX-L1-A3-BU, AG-DR-01,
  AG-DR-02, BU-L2-A2, KX-L1-A5-BU, HX-05, BU-SX-01, AG-CX-05, AG-CX-06, ENV-A4-BU, BU-L2-A3) are frozen register
  anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) is the power machine and carries the net-electric
story: Q_E 1.318 at the reference point. The two burner housings share one physics and diverge only at balance of
plant, Aegis the fixed forward-base unit and MetroVolt the data-centre unit. The breeder (Hyperion) is a separate
machine with a fuel mission and makes no net-electricity claim; the two machines use distinct magnets, the 26.49 T
burner plug coil and the 16.84 T Hyperion centrepost. The de-risking programme covers the whole line, the breeder and
both burners; this paper is the burner power-balance node.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the Kronos 0-D mirror evaluator closing the coupled fusion, radiation and Pastukhov-Fokker-Planck end-loss
balances; Bosch-Hale reactivities; the SALib Saltelli-Sobol estimator; a 40,000-sample evaluator ensemble; a
velocity-space Fokker-Planck proton solve; and an OpenMC/DAGMC-class neutron-transport cross-check).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546884
- Edition front door: https://www.kronosfusionenergy.com/publications
