# Related records, KFE-045

This record is the power-exhaust concept down-select of the breeder. It states the governing scrape-off-layer
transport, the geometric flux-expansion scalings, the Lengyel impurity-radiation integral and the liquid-metal
vapor-box evaporation limit as explicit equations, ranks every advanced-divertor option by delivered target heat flux
and detachment robustness, and states the selection: a stacked solid-target divertor (Super-X on a double-null
equilibrium with a snowflake near-null, seeded to detachment at 0.5% argon) as the primary and a flowing-lithium
vapor-box as the redundant radiation-free closure. The common upstream boundary it scores against comes from the
negative-triangularity edge study; the stacked-lever portfolio is developed in full in the detachment-portfolio
companion; and the redundant path is developed in the flowing-lithium vapor-box divertor paper. Every anchor carries
a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition, built records)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-013 | The Negative-Triangularity Edge: Heat-Flux Width and the SOL Boundary | breeder | 10.5281/zenodo.24546761 |
| KFE-044 | A Stacked Detachment Portfolio (Super-X, Double-Null, Snowflake) | breeder | 10.5281/zenodo.24546853 |
| KFE-046 | A Flowing-Lithium Vapor-Box Divertor | breeder | 10.5281/zenodo.24546855 |
| KFE-051 | Blanket and Divertor Thermal-Hydraulics | breeder | 10.5281/zenodo.24546860 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Scores against the boundary of** KFE-013 (the negative-triangularity edge): the heat-flux width 0.21 mm and the
  scrape-off-layer condition that every candidate here is measured against are frozen inputs from that study, so each
  option is ranked against one common upstream boundary rather than a self-selected one.
- **Is developed in full by** KFE-044 (a stacked detachment portfolio): the Super-X, double-null and snowflake
  stacking quantified here as 0 / 52 / 95% Monte-Carlo closure is carried forward there as the full portfolio that
  cuts the required argon seed fraction.
- **Shares its redundant path with** KFE-046 (a flowing-lithium vapor-box divertor): the radiation-free liquid-metal
  closure at 0.16 MW/m2 and the in-loop tritium extraction are developed there.
- **Takes its coolable cap from** KFE-051 (blanket and divertor thermal-hydraulics): the 5 to 10 MW/m2 CuCrZr
  monoblock cap and the heat-removal budget that define the closure target are set there (BR-SX-15).
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (HX-14, HX-14b, HX-15, HX-16,
  BR-CX-02, BR-CX-08, BR-CX-24, BR-CX-25, BR-SX-09, BR-SX-15, BR-L2-A21, BR-L2-A11b-s3, P3-CFD-02, BR-L1-A12) are
  frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion can handle its own exhaust is decided at the
  divertor, which is the question this down-select answers.

## Companion studies referenced in prose (deeper topical companions)
The real-time detachment control that regulates the radiated-power fraction with a radiative-collapse guard, and the
peeling-ballooning access to the ELM-free pedestal that removes the transient edge loads, are deeper topical
companions in the Kronos 2026 series; they are referenced in the paper prose and carry their own Dec 2026 Edition
records.

## Breeder, not burner
The divertor treated here serves the deuterium-tritium breeder (Hyperion). Its mission is tritium, helium-3 and
14 MeV neutrons, never net electricity; the power exhaust is a heat-handling problem, not a net-power claim. The
D-3He tandem-mirror burner is a distinct machine in a distinct fuel cycle, named by function throughout and kept
separate.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (a reduced two-point model with the Eich heat-flux width; a free-boundary Grad-Shafranov solver; a
1-D SD1D/Hermes-3 solve in the BOUT++ framework; a 2-D UEDGE slab scan; an EIRENE-class neutral model; a Lengyel
arbiter on the ADAS cooling functions; an N = 4000 Monte-Carlo detachment sampler; a flowing-film thermofluid model;
and a real-CAD divertor thermofluid solve, with the full-fidelity SOLPS-ITER solve as the queued arbiter).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546854
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
