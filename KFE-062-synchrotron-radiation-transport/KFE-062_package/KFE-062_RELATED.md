# Related records, KFE-062

This record computes the synchrotron radiation loss of the Kronos D–³He tandem-mirror burner and shows that it pins the
electron temperature at the maximum-Q_E operating point. It supplies the radiation term that the burner power-balance,
design-space and closure papers consume: the reabsorbed electron-cyclotron loss, the harmonic cutoff and the
wall-reflectivity requirement that together fix where the burner runs. Every anchor carries a gate serial that resolves
in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-003 | The Aegis Forward-Base Burner: Q_E Closure, Plug Requirement, and Mirror Confinement | burner | 10.5281/zenodo.24546742 |
| KFE-006 | Direct Energy Conversion for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |
| KFE-009 | An Advanced-Fuel Scorecard for D–T, D–D, D–³He and p–¹¹B | cross-cutting | 10.5281/zenodo.24546753 |
| KFE-059 | Tandem-Mirror Design-Space Mapping for a D–³He Burner | burner | 10.5281/zenodo.24546870 |
| KFE-061 | Velocity-Space Microstability at the DCLC Knee | burner | 10.5281/zenodo.24546872 |
| KFE-068 | Recirculation-Resolved Q_E Closure in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546884 |
| KFE-095 | Global Sensitivity and Uncertainty Quantification across the Breeder and Burner Design Planes | cross-cutting | 10.5281/zenodo.24546932 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Fixes the operating point of** KFE-003 (the Aegis forward-base burner): the engineering-gain closure the Aegis
  housing paper states is set at the electron temperature this radiation balance pins.
- **Defines the charged flow for** KFE-006 (direct energy conversion): the converter recovers the non-radiated charged
  power that the synchrotron loss computed here subtracts from the charged stream.
- **Sits inside the fuel trade of** KFE-009 (the advanced-fuel scorecard): the D–³He radiation penalty that the
  scorecard weighs against D–T, D–D and p–¹¹B is the quantity computed here.
- **Feeds the 0-D balance of** KFE-059 (tandem-mirror design-space mapping): the electron-temperature closure that the
  design-space scan consumes is developed here.
- **Takes the warm-fill constraint from** KFE-061 (velocity-space microstability at the DCLC knee): the density set at
  which this balance is evaluated is bounded by the drift-cyclotron-loss-cone and Alfven-ion-cyclotron microstability
  treated there.
- **Identifies the same point with** KFE-068 (recirculation-resolved Q_E closure): the recirculation-resolved closure
  identifies the operating point as synchrotron-limited and carries the central-cell length optimisation that this
  paper's size scaling explains.
- **Enters the cross-machine UQ of** KFE-095 (global sensitivity and uncertainty quantification): the radiation term
  computed here is one of the inputs propagated in the cross-machine Monte-Carlo.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (KX-L1-A3-BU, KX-L1-A3, AG-DR-01) are
  frozen register anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) is the power machine and carries the engineering-gain
story: Q_E 1.318 at the maximum-Q_E point. The two burner housings share one physics and diverge only at balance of
plant, Aegis the fixed forward-base unit and MetroVolt the data-centre unit. The breeder (Hyperion) is a separate machine
with a fuel mission and makes no net-electricity claim; in it, at deuterium-tritium-like temperatures, radiation is only
a two-percent correction, which is the contrast this paper uses to show why the mirror, but not the tokamak, must be set
by a synchrotron transport calculation. The de-risking programme covers the whole line, the breeder and both burners;
this paper is the burner radiation-transport slice.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the Kronos toolkit mirror evaluator solve_mirror; Bosch-Hale reactivities by adaptive Gauss-Legendre quadrature; a
relativistic bremsstrahlung term with a Xie cross-check; a CYTRAN-class harmonic-resolved electron-cyclotron transport
module evaluating the reflective-cavity integral over a relativistic Maxwell-Juttner distribution in three closures,
optically thin, Trubnikov and the adopted AFJ; and a particle-in-cell code for the DCLC and AIC warm-fill constraint).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546873
- Edition front door: https://www.kronosfusionenergy.com/publications
