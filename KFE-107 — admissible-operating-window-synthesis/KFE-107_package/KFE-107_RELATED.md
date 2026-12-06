# Related records, KFE-107

This record is a systems and constraint-synthesis result for the Hyperion breeder: it derives the source-strength /
centrepost-life invariance as a conservation law, writes the admissible plasma-current window as a constraint
intersection with a named binding set, and certifies the whole object as a control-barrier-invariant safe set. Every
anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic Neutron-Source and Breeding Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-032 | CAD-Faithful Neutronics and the Net Tritium-Breeding Ratio | breeder | 10.5281/zenodo.24546830 |
| KFE-092 | Centrepost Prognostics and Remaining-Useful-Life Control | breeder | 10.5281/zenodo.24546927 |
| KFE-105 | Two-Code Cross-Validation of Negative-Triangularity Turbulence Suppression | cross-cutting | 10.5281/zenodo.24546949 |
| KFE-108 | Red-Teaming the Frozen Design Point: Current-Drive and Beta-Headroom Margins | breeder | 10.5281/zenodo.24546954 |
| KFE-111 | Operating the Consumable Centrepost: Swap Logistics, Fleet RAMI, Radial-Budget Reconciliation | breeder | 10.5281/zenodo.24546959 |
| KFE-112 | Fleet Availability under Consumable-Centrepost Swap Cadence | breeder | 10.5281/zenodo.24546962 |
| KFE-104 | Verification-First Fusion Modeling: Frozen Anchors and a Computational-Provenance Catalog | cross-cutting | 10.5281/zenodo.24546948 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (BR-L1-A2, BR-L1-A7, BR-L1-A12,
  BR-L1-A13, BR-L1-A13b, BR-L2-A19, BR-SX-12, BR-SX-16, BR-CX-09, KX-L1-A21) are frozen register anchors.
- **Sits on** KFE-002 (the Hyperion platform): the strategic neutron-source and breeding mission that the window serves.
- **Draws its source term from** KFE-032 (CAD-faithful neutronics): the frozen 14 MeV source, wall load and centrepost
  fluence that drive both the invariance and the fluence ceiling.
- **Schedules against** KFE-092 (centrepost prognostics and remaining-useful-life control): the estimator that turns the
  swap cadence of the invariance into a scheduled replacement.
- **Assumes the confinement of** KFE-105 (two-code cross-validation of negative-triangularity turbulence suppression):
  the confinement basis on which the operating plane rests.
- **Is red-teamed by** KFE-108 (red-teaming the frozen design point): the headroom in the constraints that do not bind
  here, probed under current-drive and profile uncertainty.
- **Feeds** KFE-111 (operating the consumable centrepost): the swap logistics, fleet RAMI and the about 2 cm
  radial-budget reconciliation that fixes the exact position of the ceiling, the one open gate of this paper.
- **Is priced operationally by** KFE-112 (fleet availability under consumable-centrepost swap cadence): the merged-fleet
  capacity factor that is the operational price of the invariance.
- **Is verified by** KFE-104 (verification-first fusion modeling): the byte-for-byte computational-provenance discipline
  behind every frozen anchor cited here.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is a 14 MeV neutron source with a fuel mission; its gain Q
3.076 and fusion power P_fus 85.04 MW are the fusion performance the window is drawn around, with no net-electricity
claim. The burner (Aegis and MetroVolt) is a separate machine that carries the net-electric story. The breeder centrepost
(16.84 T) and the burner plug coil (26.49 T) are wholly separate magnets with their own operating-window analyses;
conflating the two fields would corrupt both the fluence ceiling and the current window derived here, so keeping them
separate is load-bearing.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes: a Kronos reduced-order toolkit for the power balance, source strength and window edges; OpenMC with DAGMC for the
wall load, dpa and centrepost fast-fluence shield scan; a FreeGS-family free-boundary Grad-Shafranov solver for the q95
and ideal-MHD margins; CGYRO with a TGLF/TGYRO cross-check for the negative-triangularity confinement basis; and a
control-barrier-function quadratic program for the window forward-invariance certification.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546951
- Edition front door: https://www.kronosfusionenergy.com/publications
