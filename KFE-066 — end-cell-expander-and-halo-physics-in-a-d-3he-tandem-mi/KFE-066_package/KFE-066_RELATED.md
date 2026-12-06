# Related records, KFE-066

This record assembles the end-cell, expander and halo physics of the Kronos D–³He tandem-mirror burner into one loss
budget: the sloshing-ion plug and its off-midplane well, the ECH thermal barrier that makes the plug affordable, the
kinetic-stabilizer quench of the end-cell interchange mode, the diamagnetically deepened mirror-ratio knee, the expander
flux-expansion floor, and the end-loss power handling by the direct converter and the halo scraper. It is the burner's
end-physics slice: it takes the frozen operating point as given and asks whether the ends close the loss budget, and by
how much margin. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-064 | Sloshing-Ion Ambipolar-Potential Formation in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546875 |
| KFE-063 | ECH-Sustained Thermal-Barrier Decoupling in the D–³He Tandem-Mirror Plug | burner | 10.5281/zenodo.24546874 |
| KFE-067 | Tandem-Mirror End-Cell and Plug Alternatives for a D–³He Burner | burner | 10.5281/zenodo.24546881 |
| KFE-028 | Engineering the 26.49 T Plug Coil of a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546820 |
| KFE-059 | Tandem-Mirror Design-Space Mapping for a D–³He Burner | burner | 10.5281/zenodo.24546870 |
| KFE-070 | Direct-Energy-Converter Collector Physics in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546886 |
| KFE-065 | Central-Cell Radial Transport and Interchange/Ballooning MHD Stability | burner | 10.5281/zenodo.24546876 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Assembles the well of** KFE-064 (sloshing-ion ambipolar-potential formation): the self-consistent formation of the
  sloshing plug potential that this paper enters through the off-midplane well and injection floor is treated
  kinetically there.
- **Uses the barrier of** KFE-063 (ECH-sustained thermal-barrier decoupling): the thermal barrier that carries the
  factor 2.8 in gain, holding the central electrons near 90 keV, is developed there.
- **Sits in the trades of** KFE-067 (end-cell and plug alternatives): the mirror-ratio versus end-loss optimum and the
  expander flux-expansion trades this knee and floor sit in are developed there.
- **Serves the plug magnet of** KFE-028 (the 26.49 T plug-coil engineering study): the high-field plug coil behind the
  17 T mirror throat the ends raise the potential against.
- **Takes the operating point from** KFE-059 (tandem-mirror design-space mapping): the frozen zero-dimensional power
  balance and operating window this end budget is computed at.
- **Recovers the end-loss with** KFE-070 (direct-energy-converter collector physics): the direct converter at
  eta_DEC 0.49 that recovers the axial charged-particle stream is developed there.
- **Stabilizes the central cell with** KFE-065 (central-cell radial transport and MHD): the min-B anchor and
  central-cell stabilization this paper invokes are developed there.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (AG-CX-01, AG-CX-03, AG-CX-05,
  AG-CX-06, AG-CX-11, AG-DR-03, KX-L1-A18-BU, MV-L1-A2, BU-L1-A10, BU-L1-A2) are frozen register anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) and the breeder (Hyperion) are named by what they do:
the breeder breeds and the burners burn. Neither machine is presented here as a net-power plant; this record reports an
engineering gain Q_E, the ratio of gross electric output to recirculating electric input, which the assembled ends hold
at the frozen 1.318. The de-risking programme covers the whole line, the breeder and both burners; this paper is the
burner's end-physics slice. Economics is reported separately.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the Kronos zero- and one-dimensional power-balance toolkit closing Pastukhov-Cohen confinement, Bosch-Hale
D–³He reactivity, the radiation sinks and the ambipolar potential; a reduced kinetic-orbit integrator for the
sloshing-ion density and the off-midplane well; a hybrid particle-in-cell code of WarpX class for the end-cell
interchange quench; and a Biot-Savart and paraxial field solver for the expander flux expansion, cross-checked with
TGLF on transport and OpenMC on the end-wall loading).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546878
- Edition front door: https://www.kronosfusionenergy.com/publications
