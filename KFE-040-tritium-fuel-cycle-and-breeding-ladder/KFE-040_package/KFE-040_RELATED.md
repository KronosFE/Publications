# Related records, KFE-040

This record is the fuel-cycle anchor of the breeder tritium case. It writes the tritium fuel cycle of the compact
spherical-tokamak breeder as a coupled inventory problem, reduces it to the burn rate, the surplus law and the
required breeding ratio, places the breeding on a confirmed three-rung neutronics ladder, and carries the per-unit
surplus through to the start-up inventory, the doubling time and the fleet aggregation. The net blanket TBR that the
surplus law multiplies is established in the net-TBR lever companion; the three-dimensional neutronics behind each
rung is in the CAD-faithful STEP-to-DAGMC paper; the cross-section margin in the required TBR is in the nuclear-data
uncertainty paper; the standing in-vessel inventory that sets the safety basis is in the real-time accountancy twin;
the decayed helium-3 stream and the lunar gate on burner-scale fuel are in the D-3He fuel-cycle paper; and the blanket
down-select that walks the ladder is in the ceramic-versus-liquid-metal paper. Every anchor carries a gate serial that
resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-031 | From Tritium Consumer to Breeding Fleet: Net Blanket TBR | breeder | 10.5281/zenodo.24546825 |
| KFE-032 | CAD-Faithful Neutronics for a Compact Spherical-Tokamak Breeder (STEP-to-DAGMC) | breeder | 10.5281/zenodo.24546830 |
| KFE-034 | Nuclear-Data Uncertainty Quantification for Tritium Breeding | breeder | 10.5281/zenodo.24546834 |
| KFE-039 | Breeding-Blanket and Neutron-Multiplier Concept Down-Select: Ceramic versus Liquid-Metal | breeder | 10.5281/zenodo.24546843 |
| KFE-041 | A Real-Time Tritium-Accountancy Twin for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546847 |
| KFE-042 | The D-3He Fuel Cycle Does Not Close Indigenously: Helium-3 Supply and the Lunar Gate | burner | 10.5281/zenodo.24546848 |
| KFE-114 | Environmental Profile, Accident Analysis and the Tritium Safety Case | breeder | 10.5281/zenodo.24546966 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Takes its net-TBR ladder from** KFE-031 (net blanket TBR): the per-unit surplus law S = (TBR - 1) times the burn
  rate that this record propagates to the fleet is built on the net blanket TBR established there.
- **Takes its three-dimensional rungs from** KFE-032 (CAD-faithful STEP-to-DAGMC neutronics): the CAD-faithful
  Monte-Carlo transport that computes each ladder rung with explicit ports, gaps and penetrations is developed there.
- **Bounds its required-TBR margin with** KFE-034 (nuclear-data uncertainty): the nuclear-data margin in the required
  breeding ratio, dominated by the lithium-7 (n,n't) and beryllium (n,2n) evaluations, is budgeted there.
- **Hands its standing inventory to** KFE-041 (the real-time tritium-accountancy twin): the standing in-vessel
  inventory that enters the required-TBR decay term and sets the tritium safety basis is computed there, and is
  flagged here rather than asserted.
- **Hands its co-product to** KFE-042 (the D-3He fuel cycle and the lunar gate): the decayed helium-3 stream, and the
  reason burner-scale helium-3 stays lunar-gated rather than breeding-ratio-gated, are developed there.
- **Walks the ladder with** KFE-039 (the blanket down-select): the ceramic-versus-liquid-metal concept down-select
  that moves between the ladder rungs is there.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A5, BR-L1-A6, BR-L1-A8,
  BR-L1-A12, BR-L2-A7, BR-L2-A11h, BR-OUT-1, BR-OUT-2, H-G1) are frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion is a fuel consumer, a self-sustaining unit or the
  seed of a growing fleet is decided by the breeding ladder and the fuel-cycle bookkeeping this record develops.

## Breeder, not burner
The breeding fleet treated here is the deuterium-tritium breeder (Hyperion). The helium-3 demand of a D-3He
tandem-mirror burner is a distinct machine in a distinct fuel cycle; burner-scale helium-3 remains gated on lunar
supply rather than on the breeding ratio, as developed in KFE-042. The two product lines are named by function
throughout and are kept separate.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (OpenMC continuous-energy Monte-Carlo neutron transport on ENDF/B-VIII.0, on CAD-faithful DAGMC
geometry; the CRAM48 depletion solver for the activation inventory; and a fuel-cycle ordinary-differential-equation
integrator for the compartment inventory rate equations, the surplus and required-TBR laws, the start-up charge, the
doubling law and the fleet aggregation).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546844
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
