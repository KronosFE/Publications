# Related records, KFE-069

This record is the neutron-lean **siting case** of the Kronos D–³He tandem-mirror burner. It takes the operating point
established in the companion power-balance and plug-physics studies and translates its neutrons into a siting case: a
resolved parasitic neutron budget, a burn-lean control lever, an exponential shield law, and a mobile tritium source
term, for two housings. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-003 | The Aegis Forward-Base Burner | burner | 10.5281/zenodo.24546742 |
| KFE-004 | The MetroVolt Data-Center Burner | burner | 10.5281/zenodo.24546743 |
| KFE-009 | An Advanced-Fuel Scorecard for D–T, D–D, D–³He and p–¹¹B | cross-cutting | 10.5281/zenodo.24546753 |
| KFE-042 | The Helium-3 Fuel Cycle and the Lunar Gate | cross-cutting | 10.5281/zenodo.24546848 |
| KFE-062 | Synchrotron Radiation Transport in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546873 |
| KFE-064 | Sloshing-Ion Ambipolar-Potential Formation in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546875 |
| KFE-068 | Recirculation-Resolved Q_E Closure in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546884 |
| KFE-114 | Environmental Profile, Accident Analysis and the Tritium Safety Case | cross-cutting | 10.5281/zenodo.24546966 |
| KFE-115 | The Sub-100 MW Byproduct-Material Thesis (NRC 10 CFR Part 30) | cross-cutting | 10.5281/zenodo.24546967 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Underwrites** KFE-003 (the Aegis forward-base burner) and KFE-004 (the MetroVolt data-centre burner): one
  neutron-lean source, two housings. The fixed-defense and urban units inherit the budget, operating point and source
  term established here, and each carries a dedicated higher-fidelity dose and activation map as its confirming analysis.
- **Is motivated by** KFE-009 (the advanced-fuel scorecard): the scorecard makes the neutron-lean fuel choice explicit,
  the practical near-neutron-free option, far leaner than D–T but not neutron-free, with the penalty dominated by the
  parasitic deuterium channels rather than by the primary reaction.
- **Shares the co-product with** KFE-042 (the helium-3 fuel cycle): the self-generated tritium that the D–D triton
  branch breeds is a strategic co-product feeding the breeder-burner fuel architecture, even though it does not enlarge
  the mobile inventory a permit turns on.
- **Sits on the operating point of** KFE-064 (sloshing-ion ambipolar-potential formation) and KFE-068
  (recirculation-resolved Q_E closure): the plug physics and the recirculation-resolved engineering gain that fix the
  operating point this budget depends on.
- **Pins the electron temperature with** KFE-062 (synchrotron radiation transport): the radiation-transport balance that
  sets T_e 89.72 keV at the maximum-Q_E point, and hence the reactivities the neutron budget depends on.
- **Enables the licensing pathway of** KFE-115 (the sub-100 MW byproduct-material thesis) and shares the safety basis of
  KFE-114 (the environmental and tritium safety case): the small mobile inventory is the physical basis of the
  byproduct-material licensing pathway.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BV-07, KX-L1-A3-BU, AG-CX-16,
  MV-CX-28, MV-CX-29, M-45, BU-L1-A1, and the deferred BV-08 and AG-CX-15) are frozen register anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) is the power machine; the two housings share one
neutron-lean source and diverge only at balance of plant, Aegis the fixed forward-base unit and MetroVolt the
data-centre unit. The breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim.
The de-risking programme covers the whole line, the breeder and both burners; this paper is the burner siting slice.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the KRONOS Toolkit mirror solver closing the 0-D power balance with the Pastukhov ambipolar closure and three
synchrotron models; Bosch-Hale reactivities for the neutron split and triton kinetics; OpenMC with ENDF/B-VIII.0 for the
Monte-Carlo neutron and photon transport; and a point-kernel dose and residence-time inventory model).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546885
- Edition front door: https://www.kronosfusionenergy.com/publications
