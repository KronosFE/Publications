# Related records, KFE-059

This record is the design-space map of the Kronos D–³He tandem-mirror burner. It takes the subsystem physics resolved
in the companion studies, the plug coil, the ambipolar potential, the direct converter, the electron-temperature
closure and the recirculation accounting, and places them on a single, sensitivity-mapped operating window: a reference
power balance, a 25-point net-gain database with a 40,000-sample uncertainty quantification, a Saltelli-Sobol ranking,
a direct-conversion efficiency ladder, a two-housing power-class scaling, and a WHAM benchmark. Every anchor carries a
gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-003 | The Aegis Forward-Base Burner: Q_E Closure, Plug Requirement, and Mirror Confinement | burner | 10.5281/zenodo.24546742 |
| KFE-028 | Engineering the 26.49 T Plug Coil of a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546820 |
| KFE-006 | Direct Energy Conversion for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |
| KFE-064 | Sloshing-Ion Ambipolar-Potential Formation in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546875 |
| KFE-062 | Synchrotron Radiation Transport in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546873 |
| KFE-068 | Recirculation-Resolved Q_E Closure in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546884 |
| KFE-095 | Global Sensitivity and Uncertainty Quantification across the Breeder and Burner Design Planes | cross-cutting | 10.5281/zenodo.24546932 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Maps the operating window of** KFE-003 (the Aegis forward-base burner): the Q_E closure and plug requirement that
  the Aegis housing paper states are mapped here across the full density-temperature plane.
- **Flags as the pacing subsystem** KFE-028 (the 26.49 T plug-coil engineering study): the global sensitivity ranks the
  plug density ratio the leading driver, so the high-field plug is the subsystem whose structural and quench
  qualification is developed there.
- **Realises the DEC ladder with** KFE-006 (direct energy conversion): the converter architecture that delivers the
  Moir-Barr design value adopted in the Q_E closure is developed there.
- **Closes the plug potential with** KFE-064 (sloshing-ion ambipolar-potential formation): the self-consistent
  formation of the ambipolar potential that this paper enters as a Boltzmann closure is treated kinetically there.
- **Pins the electron temperature with** KFE-062 (synchrotron radiation transport): the radiation-transport balance
  that sets the electron temperature at the maximum-Q_E point is developed there.
- **Resolves recirculation with** KFE-068 (recirculation-resolved Q_E closure): the recirculation accounting and the
  carried-open plug gate are developed there.
- **Is the burner slice of** KFE-095 (global sensitivity and uncertainty quantification): the 40,000-sample
  cross-machine Monte-Carlo of which this paper reports the burner slice.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BU-L1-A1, BU-L2-A2, BU-L2-A3,
  BU-L2-A5, BU-L2-A7, BU-L1-A10, BU-SX-01, BU-SX-03, AG-L1-A1, HX-05, KX-L1-A5-BU) are frozen register anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) is the power machine and carries the net-electric
story: Q_E 1.318 at the reference point. The two burner housings share one physics and diverge only at balance of
plant, Aegis the fixed forward-base unit and MetroVolt the data-centre unit. The breeder (Hyperion) is a separate
machine with a fuel mission and makes no net-electricity claim. The de-risking programme covers the whole line, the
breeder and both burners; this paper is the burner design-space slice.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the Kronos 0-D mirror evaluator closing the Pastukhov-Fokker-Planck end-loss model; Bosch-Hale reactivities by
adaptive Gauss-Legendre quadrature; the SALib Saltelli-Sobol estimator for the sensitivity indices; a 40,000-sample
evaluator ensemble for the uncertainty quantification; a particle-in-cell code for the DCLC and AIC microstability; and
a CQL3D-class mirror solver with ray tracing for the Fokker-Planck kinetics and the WHAM cross-check).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546870
- Edition front door: https://www.kronosfusionenergy.com/publications
