# Related records, KFE-046

This record is the divertor anchor of the breeder power-exhaust and tritium-control case. It formalises a
flowing-lithium vapor-box divertor with molten-salt in-loop tritium extraction, resolves the liquid-metal down-select
on the fuel-cycle criterion, and shows that the surface that best handles the exhaust power is also the surface that
best controls the tritium inventory. The geometry down-select that selected the liquid-metal surface and the stacked
flux-expansion and seeding levers upstream are developed in the concept down-select and the stacked detachment
portfolio; the SOL boundary condition that sets the incident load is the negative-triangularity edge; the real-time
regulation of the detached state is the detachment-control companion; the thermal-hydraulic and walk-away safety
envelope is the thermal-hydraulics paper; the lithium-over-tin wall chemistry and the permeation-barrier coatings
behind the film are the coatings paper; and the in-vessel inventory this divertor leaves behind is carried by the
tritium-accountancy twin. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-045 | A Divertor-Exhaust Concept Down-Select for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546854 |
| KFE-044 | A Stacked Detachment Portfolio for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546853 |
| KFE-047 | Real-Time Detachment Control for a Super-X Divertor | breeder | 10.5281/zenodo.24546856 |
| KFE-013 | The Negative-Triangularity Edge: Heat-Flux Width, the ELM-Free Pedestal, and the SOL Boundary Condition | breeder | 10.5281/zenodo.24546761 |
| KFE-051 | Blanket and Divertor Thermal-Hydraulics for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546860 |
| KFE-057 | Tritium Permeation-Barrier Coatings for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546868 |
| KFE-041 | A Real-Time Tritium-Accountancy Twin for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546847 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Selects the surface analysed in** KFE-045 (the divertor-exhaust concept down-select): the geometry down-select
  that ranked Super-X, snowflake, X-point-target and liquid-metal options chose the flowing-lithium surface demonstrated here.
- **Sits downstream of** KFE-044 (the stacked detachment portfolio): the Super-X, double-null and snowflake flux
  expansion that reduces the attached load from 1370 to 171 MW/m2 is the lever set this divertor sits in series with.
- **Takes its incident load from** KFE-013 (the negative-triangularity edge): the parallel heat flux ~27 GW/m2 and
  heat-flux width ~0.21 mm that set the two-point target load are developed there, along with the ELM-free edge that
  removes the Type-I ELM transient.
- **Is regulated by** KFE-047 (real-time detachment control): the radiated-power-fraction regulation of the detached
  Super-X state, with a radiative-collapse guard, keeps the incident load inside the handled ceiling.
- **Is integrated by** KFE-051 (blanket and divertor thermal-hydraulics): the coolant heat removal, peak-temperature
  margins and walk-away safety envelope into which this divertor is placed.
- **Is held in place by** KFE-057 (tritium permeation-barrier coatings): the lithium-over-tin wall-chemistry choice
  and the barrier coatings (Al2O3, Er2O3) that defend against the residual permeation not caught by the flowing loop.
- **Feeds** KFE-041 (the tritium-accountancy twin): the milligram-scale in-vessel inventory this divertor leaves
  behind is the holdup term that the real-time accountancy twin must carry.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L2-A25, HX-14, HX-15, HX-14b,
  HX-16, BR-SX-09, BR-CX-25, BR-SX-03, BR-CX-02, BR-CX-08, BR-L1-A12) are frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion can exhaust its concentrated power and keep its
  divertor tritium inventory small is the buildability question this divertor answers.

## Breeder, not burner
The divertor treated here is for the deuterium-tritium breeder (Hyperion), where the surface is a fuel-cycle node.
The product lines are named by function throughout.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (FESTIM on the FEniCS platform for the finite-element permeation and retention, cross-checked against
TMAP and the analytic slab solution; the two-point and Lengyel model for the edge, with a one-dimensional
SD1D/Hermes-3 cross-check; an in-house reduced thermofluid model for the film; and density-functional-theory hydride
energetics for the wall chemistry and barrier coatings).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546855
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
