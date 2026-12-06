# Related records, KFE-039

This record is the blanket and neutron-multiplier concept down-select of the breeder tritium case. It states the
coupled neutron-transport, fuel-cycle, conjugate-heat-transfer and permeation problems formally, ranks the candidate
blanket and multiplier concepts on a common one-dimensional (full-coverage) Monte-Carlo footing against the self-sufficiency bar
1.05, and states the selection: a beryllium-multiplied ceramic baseline with a self-cooled-lithium blanket as the
thermally robust alternative. The net blanket TBR and the breeding-fleet consequences are developed in the net-TBR
companion; the migration to CAD-faithful three-dimensional transport that resolves the net TBR in real geometry is in
the STEP-to-DAGMC neutronics paper; and the activation and waste-class routing that every concept must clear is in
the activation companion. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition, built records)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-008 | The Kronos Strategic-Materials Platform (integrated overview) | cross-cutting | 10.5281/zenodo.24546751 |
| KFE-031 | From Tritium Consumer to Breeding Fleet: Net Blanket TBR | breeder | 10.5281/zenodo.24546825 |
| KFE-032 | CAD-Faithful Neutronics for a Compact Spherical-Tokamak Breeder (STEP-to-DAGMC) | breeder | 10.5281/zenodo.24546830 |
| KFE-036 | Component Activation, Waste-Class Routing and Decommissioning | breeder | 10.5281/zenodo.24546836 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Feeds the fuel-cycle case of** KFE-031 (net blanket TBR and the breeding fleet): the beryllium-multiplied ceramic
  baseline selected here is the blanket whose per-unit surplus and fleet export that companion carries forward.
- **Is resolved in three dimensions by** KFE-032 (CAD-faithful STEP-to-DAGMC neutronics): the coverage discount used
  here is replaced there by a computed three-dimensional net TBR with explicit ports, gaps and divertor cut-outs; the
  resolved points 1.12 (single null) and 1.07 (double null) come from that as-drawn geometry.
- **Must clear the activation gate of** KFE-036 (component activation and waste-class routing): the selected ceramic
  breeder and beryllium multiplier are the components whose two-full-power-year activation inventory and waste class
  are routed there (the S3 feasibility constraint).
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A5, BR-L2-A7, BR-L2-A7u,
  BR-L2-A11h, BR-L2-A7c, BR-SX-15, BR-SX-03, BV-06, BR-L1-A6, BR-OUT-1, HX-02, BR-L1-A12) are frozen register
  anchors.
- **Underpins** KFE-002 and the integrated platform overview KFE-008: whether Hyperion breeds is decided at the
  blanket, which is the question this down-select answers.

## Companion studies referenced in prose (deeper topical companions)
The dedicated beryllium and Be12Ti multiplier down-select, the per-unit tritium breeding ladder and doubling time,
the stacked detachment divertor portfolio, the flowing-lithium vapor-box divertor with in-loop tritium extraction,
the blanket and divertor thermal-hydraulics, and the tritium permeation-barrier coating choice are deeper topical
companions in the Kronos 2026 series; they are referenced in the paper prose and will carry their own Dec 2026
Edition records.

## Breeder, not burner
The blanket treated here serves the deuterium-tritium breeder (Hyperion). Its mission is tritium, helium-3 and
14 MeV neutrons, never net electricity. The D-3He tandem-mirror burner is a distinct machine in a distinct fuel
cycle, named by function throughout and kept separate.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (OpenMC continuous-energy Monte-Carlo neutron transport on ENDF/B-VIII.0, carried into the as-drawn
three-dimensional geometry by a DAGMC CAD Monte-Carlo pipeline with adjoint-importance weight windows; a CRAM-48
depletion solve for the activation feasibility gate; a two-dimensional conjugate-heat-transfer model for the
breeder-form thermal verdict; and a fuel-cycle ordinary-differential-equation integrator for the inventory and
surplus law).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546843
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
