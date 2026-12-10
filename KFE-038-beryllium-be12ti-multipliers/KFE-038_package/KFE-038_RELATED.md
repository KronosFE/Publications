# Related records, KFE-038

This record is the neutron-multiplier qualification of the breeder tritium case. It ranks the multiplier material by
its closure margin at a single frozen geometry, shows the ranking robust to the evaluated nuclear-data library,
falsifies the dual-role hypothesis that a lead multiplier could double as inboard shield, and places the qualified
beryllium multiplier in its breeding ladder and activation context. The net blanket TBR lever the multiplier sets,
and the fleet it feeds, are developed in the consumer-to-fleet companion; the concept down-select that places this
ranking against liquid-metal options in the ceramic-versus-liquid-metal paper; the cross-section error budget behind
the library spread in the nuclear-data uncertainty paper; the coverage-versus-protection centrepost physics behind
the dual-role test in the consumable-centrepost paper; the three-dimensional confirmation of the breeding ratio in
the CAD-faithful neutronics paper; and the full component activation and waste routing in the activation companion.
Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-031 | From Tritium Consumer to Breeding Fleet: Net Blanket TBR for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546825 |
| KFE-039 | Breeding-Blanket and Neutron-Multiplier Concept Down-Select: Ceramic versus Liquid-Metal | breeder | 10.5281/zenodo.24546843 |
| KFE-034 | Nuclear-Data Uncertainty Quantification for Tritium Breeding | breeder | 10.5281/zenodo.24546834 |
| KFE-032 | CAD-Faithful Neutronics for a Compact Spherical-Tokamak Breeder (STEP-to-DAGMC) | breeder | 10.5281/zenodo.24546830 |
| KFE-036 | Component Activation, Waste-Class Routing, and Decommissioning of a Low-Activation Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546836 |
| KFE-040 | The Tritium Breeding Ladder: Per-Unit Inventory, Doubling Time and the Fleet Path to Self-Sufficiency | breeder | 10.5281/zenodo.24546844 |
| KFE-023 | The Consumable Centrepost: Coverage-versus-Protection Neutronics, Coil Integrity, and Fused Quench Detection | breeder | 10.5281/zenodo.24546813 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Sets the lever of** KFE-031 (net blanket TBR): the multiplier qualified here is the component that lifts the net
  breeding ratio from a consumer to a breeder, and the fleet surplus and helium-3 co-product follow there.
- **Is placed against liquid-metal options by** KFE-039 (concept down-select): the ceramic-pebble beryllium
  multiplier ranked first here is set against the self-cooled liquid breeders in the ceramic-versus-liquid-metal
  down-select.
- **Bounds its cross-section error with** KFE-034 (nuclear-data uncertainty): the residual spread that survives the
  FENDL-3.2 versus ENDF/B-VIII.0 cross-library agreement, dominated by the lithium-7 (n,n't) and beryllium (n,2n)
  evaluations, is budgeted there.
- **Is confirmed in three dimensions by** KFE-032 (CAD-faithful STEP-to-DAGMC neutronics): the one-dimensional net
  TBR of the material swap is carried to CAD-faithful three-dimensional geometry there.
- **Shares its activation accounting with** KFE-036 (component activation and waste routing): the full per-constituent
  activation, waste-class routing and decommissioning picture, of which the prompt-decay and Class-C result here is
  the multiplier slice, is developed there.
- **Takes its centrepost physics from** KFE-023 (the consumable centrepost): the coverage-versus-protection neutronics
  behind the dual-role test, and the centrepost fast-fluence life the swap is scored against, are that companion.
- **Feeds the fleet dynamics of** KFE-040 (the tritium breeding ladder): the surplus the multiplier makes possible is
  the input to the per-unit inventory and doubling-time analysis.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A12, BR-L1-A5, BR-L2-A7,
  BR-L2-A7u, BR-L2-A7d, BV-05) are frozen register anchors.

## Breeder, not burner
The breeder treated here is the deuterium-tritium breeder (Hyperion). The distinct tandem-mirror burner plug (peak
field 26.49 T) is named only to contrast two separate magnets with separate duties; it is a different machine in a
different fuel cycle. The two product lines are named by function throughout and are kept separate.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (OpenMC continuous-energy Monte-Carlo neutron transport on FENDL-3.2, cross-checked against
ENDF/B-VIII.0; a DAGMC direct-CAD Monte-Carlo pipeline for the three-dimensional confirmation; and FISPACT-II with
ALARA-class depletion for the Bateman activation and waste routing).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546841
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
