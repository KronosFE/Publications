# Related records, KFE-064

This record establishes the plug physics of the Kronos D–³He tandem-mirror burner: the self-consistent
formation of the ambipolar potential, the optimal plug-to-central density ratio, the microstability of the plug, and
the non-Maxwellian distribution that leaves it. It is the kinetic plug study that the burner design-space map enters as
a Boltzmann closure, the potential that the high-field plug coil is built to hold, and the distribution that the direct
converter collects. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-003 | The Aegis Forward-Base Burner: Q_E Closure, Plug Requirement, and Mirror Confinement | burner | 10.5281/zenodo.24546742 |
| KFE-059 | Tandem-Mirror Design-Space Mapping for a D–³He Burner | burner | 10.5281/zenodo.24546870 |
| KFE-028 | Engineering the 26.49 T Plug Coil of a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546820 |
| KFE-006 | Direct Energy Conversion for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |
| KFE-061 | Velocity-Space Microstability at the DCLC Knee | burner | 10.5281/zenodo.24546872 |
| KFE-062 | Synchrotron Radiation Transport in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546873 |
| KFE-083 | A Real-Time Control Suite for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546911 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Serves the plug of** KFE-003 (the Aegis forward-base burner): the ambipolar potential whose requirement the Aegis
  housing paper states is formed self-consistently here.
- **Closes the plug potential of** KFE-059 (the tandem-mirror design-space map): the Boltzmann closure the design-space
  map enters is treated kinetically here, with the sloshing-ion formation, the density-ratio Pareto, and the
  microstability resolved.
- **Is held by** KFE-028 (the 26.49 T plug-coil engineering study): the high-field magnet that holds the saturated
  potential this paper maps.
- **Feeds** KFE-006 (direct energy conversion): the non-Maxwellian charged-particle spectrum that leaves the plug is
  collected by the direct converter at eta 0.49.
- **Is complemented by** KFE-061 (velocity-space microstability at the DCLC knee): the warm-fill requirement and the
  residual Alfven-ion-cyclotron branch are developed there; the present result specifies an energetic isotropic
  stabilizer because a cold warm-fill does not quench the anisotropy-driven branch.
- **Is pinned by** KFE-062 (synchrotron radiation transport): the electron temperature that fixes the plug potential in
  keV, and the saturation of the potential with density ratio, follow the synchrotron-pinned electron temperature
  developed there.
- **Is regulated by** KFE-083 (the real-time control suite): the plug potential and the sloshing-ion drive are regulated
  in real time there, within the design margin this paper quantifies.
- **Resolves into** the de-risking register KFE-001: the anchor serials cited here (AG-CX-01, AG-CX-02, AG-CX-03,
  AG-CX-04, KX-L1-A2, BU-L1-A1, BU-L2-A7) are frozen register anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) is the power machine and carries the net-electric
story: Q_E 1.318 at the reference operating point. The plug field is a wholly separate magnet from the high-field
centrepost of the companion compact spherical-tokamak breeder; the two devices share a design register and a helium-3
economy but not a coil, and this record concerns only the mirror plug. The breeder (Hyperion) is a separate machine
with a fuel mission and makes no net-electricity claim.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the Kronos reduced kinetic-orbit integrator forming the sloshing potential; the mirror power-balance evaluator
over the density-ratio grid; WarpX on the AMReX framework for the drift-cyclotron-loss-cone microstability; and a
CQL3D-class bounce-averaged Fokker-Planck solver with the Rosenbluth potentials for the non-Maxwellian tail).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546875
- Edition front door: https://www.kronosfusionenergy.com/publications
