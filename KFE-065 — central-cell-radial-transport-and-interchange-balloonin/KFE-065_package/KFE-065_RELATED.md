# Related records, KFE-065

This record certifies the two gates that come before confinement for the Kronos D–³He tandem-mirror burner central cell:
the sideways MHD stability of the column (interchange and its finite-beta ballooning generalisation) and the
velocity-space microstability of its loss-cone distribution (the DCLC and AIC branches), and it bounds the one
carried-open channel, central-cell cross-field transport. It takes the subsystem physics resolved in the companion
studies, the plug coil, the ambipolar potential, the end-cell stabiliser and the microstability map, and states each
gate as a pre-registered inequality evaluated at the frozen operating point. Every anchor carries a gate serial that
resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-003 | The Aegis Forward-Base Burner: Q_E Closure, Plug Requirement, and Mirror Confinement | burner | 10.5281/zenodo.24546742 |
| KFE-061 | DCLC Loss-Cone Microstability in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546872 |
| KFE-064 | Sloshing-Ion Ambipolar-Potential Formation in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546875 |
| KFE-066 | End-Cell Expander and Halo Physics in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546878 |
| KFE-028 | Engineering the 26.49 T Plug Coil of a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546820 |
| KFE-059 | Tandem-Mirror Design-Space Mapping for a D–³He Burner | burner | 10.5281/zenodo.24546870 |
| KFE-095 | Global Sensitivity and Uncertainty Quantification across the Breeder and Burner Design Planes | cross-cutting | 10.5281/zenodo.24546932 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Certifies the central cell of** KFE-003 (the Aegis forward-base burner): the Q_E closure and plug requirement that
  the Aegis housing paper states rest on a central cell whose two pre-confinement gates this paper formalises and clears.
- **Is the companion of** KFE-061 (DCLC loss-cone microstability): the DCLC/AIC velocity-space map is developed in
  detail there and summarised here as the microstability gate.
- **Enters the plug potential from** KFE-064 (sloshing-ion ambipolar-potential formation): the self-consistent formation
  of the ambipolar potential that this paper uses as a Boltzmann closure (e phi_c/T_e = ln 16 = 2.77) is treated
  kinetically there.
- **Closes the residual flute drive with** KFE-066 (end-cell expander and halo physics): the energetic end-cell
  stabiliser that removes the residual interchange drive, and the end-loss budget, are developed there.
- **Depends on the plug magnet** KFE-028 (the 26.49 T plug-coil engineering study): the high-field plug behind the
  ambipolar potential is engineered there with its own quench margin.
- **Underpins the operating-window map** KFE-059 (tandem-mirror design-space mapping): the design-space scan sits on a
  central cell whose stability and microstability gates this paper certifies.
- **Is the central-cell slice of** KFE-095 (global sensitivity and uncertainty quantification): the 40,000-sample
  cross-machine Monte-Carlo of which this paper reports the central-cell slice, confirming beta_c as the dominant driver.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (AG-DR-03, AG-CX-07, BU-L1-A1,
  BU-L2-A5, BU-L2-A6, BU-L2-A7, KX-L1-A5-BU, KX-L1-A18-BU, HX-23) are frozen register anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) and the breeder (Hyperion) are named by function.
Neither machine is framed as a net-power plant: the engineering gain Q_E 1.318 reported here is a model closure
conditioned on the plug gate, which the two pre-confinement gates of this paper are part of retiring. The breeder
(Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The de-risking programme covers
the whole line, the breeder and both burners; this paper is one central-cell slice of that evidence set.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (electromagnetic particle-in-cell for the DCLC and AIC microstability; a kinetic-dispersion solver for the DCLC
zero-growth warm-fill threshold; a reduced-MHD chain for the interchange flute integral and ballooning eigenproblem; a
bounce-averaged Fokker-Planck / gyrokinetic mirror solver for the central-cell radial transport; and the Kronos toolkit
UQ driver on the 0-D mirror balance for the 40,000-sample robustness analysis).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546876
- Edition front door: https://www.kronosfusionenergy.com/publications
