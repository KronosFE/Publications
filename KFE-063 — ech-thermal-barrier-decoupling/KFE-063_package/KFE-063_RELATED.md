# Related records, KFE-063

This record books the thermal-barrier decoupling that cuts the ion-confining potential of the Kronos D–³He
tandem-mirror burner and removes the central-cell electron-cyclotron heating from the recirculating budget. It is the
single largest of the burner's plug levers: it enters the self-consistent barrier-potential formation as a Boltzmann
closure, it carries the loss-cone microstability alongside, and it feeds the operating-window map and the
recirculation-resolved gain closure. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-064 | Sloshing-Ion Ambipolar-Potential Formation in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546875 |
| KFE-061 | Velocity-Space Microstability at the DCLC Knee | burner | 10.5281/zenodo.24546872 |
| KFE-062 | Synchrotron Radiation Transport in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546873 |
| KFE-028 | Engineering the 26.49 T Plug Coil of a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546820 |
| KFE-059 | Tandem-Mirror Design-Space Mapping for a D–³He Burner | burner | 10.5281/zenodo.24546870 |
| KFE-068 | Recirculation-Resolved Q_E Closure in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546884 |
| KFE-006 | Direct Energy Conversion for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Enters as a Boltzmann closure of** KFE-064 (sloshing-ion ambipolar-potential formation): the self-consistent
  formation of the barrier and plug potential that this paper enters through the barrier-depth condition and the
  sloshing density profile is treated kinetically there.
- **Carries alongside** KFE-061 (velocity-space microstability at the DCLC knee): the warm-fill knee f 6.25 percent and
  the residual AIC branch that bound the strongly non-Maxwellian plug are developed there.
- **Takes the electron temperature from** KFE-062 (synchrotron radiation transport): the radiation-transport balance
  that pins the operating electron temperature at 89.72 keV is developed there.
- **Serves the plug magnet of** KFE-028 (the 26.49 T plug-coil engineering study): the high-field plug coil that holds
  the confining potential the barrier makes affordable.
- **Feeds the operating window of** KFE-059 (tandem-mirror design-space mapping): the potential cut and the recirculating
  budget this paper books are the plug slice of that sensitivity-mapped design space.
- **Resolves recirculation with** KFE-068 (recirculation-resolved Q_E closure): the recirculation accounting with the
  plug gate carried open is developed there.
- **Uses the converter of** KFE-006 (direct energy conversion): the direct converter at eta_DEC 0.49 in the
  engineering-gain balance is developed there.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (KX-L1-A13-BU, BU-L1-A1, BU-L2-A5,
  BU-L2-A7, BU-SX-01, KX-L1-A6) are frozen register anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) and the breeder (Hyperion) are named by what they do:
the breeder breeds and the burners burn. Neither machine is presented here as a net-power plant; this record reports an
engineering gain Q_E, the ratio of gross electric output to recirculating electric input, which the thermal barrier
lifts from 1.318 toward 3 to 5 in the fully realised limit. The de-risking programme covers the whole line, the breeder
and both burners; this paper is the burner's plug-mechanism slice. Economics is reported separately.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the Kronos reduced-order mirror evaluator closing the Boltzmann relations, the barrier-depth decoupling
condition, the Pastukhov confinement balance and the power balance; a bounce-averaged Fokker-Planck solver of CQL3D-M
class for the sloshing distribution and the self-consistent barrier potential; and a hybrid particle-in-cell code of
WarpX class cross-checked against a kinetic-dispersion solver of LEOPARD class for the DCLC and AIC warm-fill knee).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546874
- Edition front door: https://www.kronosfusionenergy.com/publications
