# Related records, KFE-042

This record is the helium-3 supply balance of the Kronos two-product architecture. It puts the breeder's
decay-sourced helium-3 rate next to the burner's consumption rate and reports the ratio honestly: the indigenous
D-3He loop, D-T breeder to tritium to (decay) to helium-3 to D-3He burner, does not close at any realistic
tritium-breeding ratio. The surplus-tritium rate that sets the equilibrium decay supply is developed in the
breeding-ladder companion; the net blanket TBR lever this balance sweeps is developed in the breeding-lever paper;
the confinement penalty that makes a D-3He burner intrinsically larger and hotter is developed in the advanced-fuel
scorecard; the co-product mission for the breeder's in-vessel helium-3 is developed in the isotope and
platform papers; and the direct energy conversion that the low-neutron channel makes possible is developed in the
DEC paper. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-040 | The Tritium Breeding Ladder: Per-Unit Inventory, Doubling Time and the Fleet Path to Self-Sufficiency | breeder | 10.5281/zenodo.24546844 |
| KFE-031 | From Tritium Consumer to Breeding Fleet: Net Blanket TBR for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546825 |
| KFE-009 | An Advanced-Fuel Scorecard for D-T, D-D, D-3He and p-11B | cross-cutting | 10.5281/zenodo.24546753 |
| KFE-010 | The Medical-Isotope Mission of a Compact Spherical-Tokamak Breeder and Helium-3 Co-Production | breeder | 10.5281/zenodo.24546756 |
| KFE-008 | The Kronos Strategic-Materials Platform: an Integrated Breeder and D-3He Burner Architecture with a Helium-3 Flywheel | integrated | 10.5281/zenodo.24546751 |
| KFE-006 | Direct Energy Conversion for a D-3He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Draws its surplus-tritium rate from** KFE-040 (the tritium breeding ladder): the per-unit surplus-tritium rate
  0.89 / 1.62 / 3.82 kg/yr across the TBR lever, which sets the equilibrium decay helium-3 supply of this balance, is
  developed there.
- **Sweeps the lever of** KFE-031 (net blanket TBR and the breeding lever): the net-TBR values 1.186 / 1.34 / 1.80
  that fix the surplus rate, and the multiplier physics that reaches them, are developed there.
- **Carries the fuel-choice context of** KFE-009 (the advanced-fuel scorecard): the D-3He confinement requirement is
  far more demanding than D-T, roughly two orders of magnitude larger in triple product, which is why the burner
  exists at all and why its fuel question is load-bearing.
- **Is the supply side of** KFE-010 (the medical-isotope mission and helium-3 co-production): the in-vessel
  helium-3 co-product this record bounds (~0.154 kg/yr per unit) is the strategic co-product that mission harvests.
- **Bounds the platform flow of** KFE-008 (the integrated platform and helium-3 flywheel): the platform-level
  helium-3 accounting is given here its honest supply-and-demand frame.
- **Enables** KFE-006 (direct energy conversion): the low-neutron D-3He primary channel, whose fuel this record
  prices, is what makes direct recovery of the charged-particle power possible.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-OUT-4, BR-OUT-2, BR-OUT-1,
  BR-CX-16, ENV-A4-BU, KX-L1-A5-BU, AG-CX-14, BR-L1-A12) are frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion's helium-3 is fairly read as a strategic co-product
  rather than a bulk fuel supply is the distinction this record makes sharp.

## Breeder and burner, kept distinct by function
The two product lines are named by function throughout and kept separate. The breeder (Hyperion) is a compact
negative-triangularity spherical tokamak that breeds tritium and co-produces helium-3; the burner is a D-3He
tandem-mirror machine that consumes helium-3. The breeder centrepost peak field (16.84 T) and the burner tandem-mirror
plug field (26.49 T) are two distinct magnets and are never conflated. Neither machine is presented as net-power: the
breeder makes no net-electricity claim, and the burner is treated here only as a helium-3 consumer whose fuel must be
sourced.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (the KRONOS_TOOLKIT fuel-cycle module for the reaction-rate and decay-reservoir balance; the
Bosch-Hale R-matrix parameterisation for the D-3He and D-D reactivities; OpenMC with a DAGMC pipeline on
ENDF/B-VIII.0 to cross-check the source and parasitic D-D budget).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546848
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
