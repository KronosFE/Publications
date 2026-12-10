# Related records, KFE-041

This record is the in-vessel tritium accountancy anchor of the breeder fuel-cycle case. It computes the two terms of
the plant tritium balance that no gauge can read, the inventory held in the vessel wall and the flux permeating
through it, from a finite-element transport solve of the real first-wall stack, and specifies the real-time
accountancy twin that tracks them to safeguards tolerance. The net blanket TBR and the loss fraction that feed the
self-sufficiency condition are developed in the breeding-lever companion; the per-unit inventory and doubling
dynamics the balance integrates are in the breeding-ladder companion; the wall chemistry that holds the holdup
ledger is in the permeation-barrier coatings paper; the multi-twin control architecture this accountancy twin is the
tritium instance of is the four-coupled-twins paper; the activation state behind the corrosion and
waste-classification monitors is in the activation and decommissioning paper; and the surrounding tritium safety and
source-term case is the environmental study. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-031 | From Tritium Consumer to Breeding Fleet: Net Blanket TBR for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546825 |
| KFE-040 | The Tritium Breeding Ladder: Per-Unit Inventory, Doubling Time and the Fleet Path to Self-Sufficiency | breeder | 10.5281/zenodo.24546844 |
| KFE-057 | Tritium Permeation-Barrier Coatings for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546868 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546907 |
| KFE-036 | Component Activation, Waste-Class Routing, and Decommissioning of a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546836 |
| KFE-114 | Environmental Profile, Accident Analysis and the Tritium Safety Case | breeder | 10.5281/zenodo.24546966 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Feeds the self-sufficiency condition of** KFE-031 (the net blanket TBR and breeding lever): the fractional loss
  epsilon this paper computes from the first-wall permeation enters the closure margin Lambda = TBR (1 - epsilon) - 1,
  and at 8 to 10 g T/fpy it moves the break-even ratio only to TBR_c approx 1.002.
- **Reconciles against** KFE-040 (the tritium breeding ladder): the per-unit inventory, doubling-time and start-up
  dynamics the balance integrates are developed there; this record supplies the in-vessel holdup terms that ladder
  must carry.
- **Is held in place by** KFE-057 (tritium permeation-barrier coatings): the wall-chemistry choice that bounds the
  permeation loss, and can lower it further, is designed there; this record places the holdup ledger it governs.
- **Is the tritium instance of** KFE-080 (four coupled digital twins): the maturity-gated authority pattern of the
  Kronos control architecture is applied here to accountancy, and the accountancy modules are the tritium cluster of
  that architecture.
- **Shares its activation state with** KFE-036 (component activation and waste-class routing): the corrosion and
  waste-classification monitors admitted on the same gate read the BR-L2-A23 activation state developed there, so one
  consistent activation state sits behind both the safeguards and the waste ledgers.
- **Sits inside** KFE-114 (the environmental and tritium safety case): the bounded in-vessel inventory computed here
  is the source-term input to the accident and safety analysis.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L2-A25, BR-L1-A6, BR-L1-A8,
  BR-OUT-1, BR-SX-17, BR-CX-17, BR-L2-A23, BR-034, BR-081, BR-084, BR-085, BR-L1-A12) are frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): whether Hyperion's mobile in-vessel inventory is bounded below
  licensing limits, and whether its books close live, is the accountancy question this record answers.

## Breeder, not burner
The tritium accountancy treated here is for the deuterium-tritium breeder (Hyperion). The D-3He tandem-mirror burner
is a distinct machine in a distinct fuel cycle; the two product lines are named by function throughout and are kept
separate.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (FESTIM on the FEniCS platform for the finite-element hydrogen transport, with the analytic
two-layer series-resistance solution as the verification reference and a TMAP8 cross-check scoped as an open item;
OpenMC with a DAGMC pipeline on ENDF/B-VIII.0 for the upstream source and net TBR; the ALARA, PyNE and pypact chain
for the activation inventory; and a Kalman or observer recursion for the accountancy state).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546847
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
