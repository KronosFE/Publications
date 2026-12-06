# Related records, KFE-031

This record is the neutronics-and-fleet anchor of the breeder tritium case. It establishes the net blanket tritium
breeding ratio as a governed design lever, locates its crossing of self-sufficiency under a realistic
spherical-tokamak coverage cap, and carries the per-unit surplus through to a four-unit breeding fleet and its
strategic helium-3 co-product. The per-unit inventory and doubling dynamics are developed in the breeding-ladder
companion; the materials that set the ceiling in the beryllium and Be12Ti multiplier study; the migration from the
one-dimensional model used here to CAD-faithful three-dimensional transport in the STEP-to-DAGMC neutronics paper;
the cross-section error budget in the nuclear-data uncertainty paper; the blanket down-select in the
ceramic-versus-liquid-metal paper; the coverage-limiting centrepost physics in the consumable-centrepost paper; and
the lunar gate on burner-scale helium-3 in the D-3He fuel-cycle paper. Every anchor carries a gate serial that
resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-040 | The Tritium Breeding Ladder: Per-Unit Inventory, Doubling Time and the Fleet Path to Self-Sufficiency | breeder | 10.5281/zenodo.24546844 |
| KFE-032 | CAD-Faithful Neutronics for a Compact Spherical-Tokamak Breeder (STEP-to-DAGMC) | breeder | 10.5281/zenodo.24546830 |
| KFE-038 | Beryllium and Be12Ti Neutron Multipliers for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546841 |
| KFE-039 | Breeding-Blanket and Neutron-Multiplier Concept Down-Select: Ceramic versus Liquid-Metal | breeder | 10.5281/zenodo.24546843 |
| KFE-034 | Nuclear-Data Uncertainty Quantification for Tritium Breeding | breeder | 10.5281/zenodo.24546834 |
| KFE-023 | The Consumable Centrepost: Coverage-versus-Protection Neutronics, Coil Integrity, and Fused Quench Detection | breeder | 10.5281/zenodo.24546813 |
| KFE-042 | The D-3He Fuel Cycle Does Not Close Indigenously: Helium-3 Supply and the Lunar Gate | breeder | 10.5281/zenodo.24546848 |
| KFE-112 | Fleet Availability under Consumable-Centrepost Swap Cadence | breeder | 10.5281/zenodo.24546962 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Feeds the inventory dynamics of** KFE-040 (the tritium breeding ladder): the per-unit surplus law derived here
  (S = (TBR - 1) times the burn rate) is the input to the per-unit inventory, doubling-time and fleet-path analysis
  of that companion.
- **Is made three-dimensional by** KFE-032 (CAD-faithful STEP-to-DAGMC neutronics): the coverage factor f_cov = 0.87
  used here is replaced there by a computed three-dimensional net TBR with explicit ports, gaps and divertor cut-outs.
- **Takes its ceiling material from** KFE-038 (beryllium and Be12Ti neutron multipliers): the solid-beryllium (or
  Be12Ti) multiplier layer that lifts the one-dimensional net TBR to the advanced ceiling is designed and qualified
  there, and the blanket down-select that places it against liquid-metal options is in KFE-039.
- **Bounds its cross-section error with** KFE-034 (nuclear-data uncertainty): the residual uncertainty that survives
  the ENDF/B-VIII.0 versus FENDL-3.2 cross-library agreement, dominated by the lithium-7 (n,n't) and beryllium
  (n,2n) evaluations, is budgeted there.
- **Takes its coverage cap from** KFE-023 (the consumable centrepost): the centrepost and inboard shield that
  displace inboard breeding, writing the 0.796 outboard versus 0.230 inboard split, are the coverage-limiting
  physics of that companion.
- **Hands its co-product to** KFE-042 (the D-3He fuel cycle and the lunar gate): the decayed helium-3 stream and the
  45 to 192 breeders per burner that keep burner-scale helium-3 lunar-gated are developed there.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A5, BR-L2-A7, BR-L2-A7u,
  BR-L2-A7c, BR-L1-A6, BR-L1-A8, BR-OUT-1, BR-OUT-2, H-C1, BR-L1-A12) are frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion is a fuel consumer or the seed of a supply chain is
  decided at the blanket, not at the plasma, which is the question this record answers.

## Breeder, not burner
The breeding fleet treated here is the deuterium-tritium breeder (Hyperion). The helium-3 demand of a D-3He
tandem-mirror burner is a distinct machine in a distinct fuel cycle; burner-scale helium-3 remains gated on lunar
supply rather than on the breeding ratio, as developed in KFE-042. The two product lines are named by function
throughout and are kept separate.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (OpenMC continuous-energy Monte-Carlo neutron transport on ENDF/B-VIII.0, cross-checked against
FENDL-3.2; MAGIC weight-window variance reduction for the deep-penetration inboard tallies; a DAGMC direct-CAD
Monte-Carlo pipeline for the three-dimensional migration; and a fuel-cycle ordinary-differential-equation
integrator for the inventory rate equation, the surplus law and the fleet aggregation).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546825
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
