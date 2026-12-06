# Related records, KFE-043

This record is the neutronics-and-activation layer of the breeder's licensing and maintenance case. It keeps tritium
breeding, displacement damage, activation inventory and shutdown dose a single verified state on the as-built machine,
rather than four static reports, by running a CAD-faithful transport chain and a transport-driven activation solution
against the live operating point and joining them with the rigorous-two-step loop. The machine whose neutron field it
tracks is the breeder platform; the transport chain it is built on is the CAD-faithful neutronics study; the component
waste routing it agrees with is the activation and decommissioning paper; the operating dose on the same resolved
penetrations is the streaming study; and the control architecture it is a module of is the four-twin paper. Every
anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-032 | CAD-Faithful Neutronics for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546830 |
| KFE-033 | The Centrepost Life-Limiter: Fast-Fluence, dpa, and Shielding | breeder | 10.5281/zenodo.24546831 |
| KFE-034 | Nuclear-Data Uncertainty Quantification for Tritium Breeding | breeder | 10.5281/zenodo.24546834 |
| KFE-035 | Neutron Streaming, Duct and Port Penetrations, and Occupational Dose | breeder | 10.5281/zenodo.24546835 |
| KFE-036 | Component Activation, Waste-Class Routing, and Decommissioning | breeder | 10.5281/zenodo.24546836 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | cross-cutting | 10.5281/zenodo.24546907 |
| KFE-104 | Verification-First Fusion Modeling | cross-cutting | 10.5281/zenodo.24546948 |

(DOIs are the Dec 2026 Edition records. The tritium-accountancy twin KFE-041 is the tritium instance of the same
four-twin control architecture.)

## How this record connects
- **Tracks the neutron field of** KFE-002 (the breeder platform): the fusion power, source strength and operating
  point of the machine normalise every activation and dose result here.
- **Is built on** KFE-032 (CAD-faithful neutronics): the volume-exact STEP to DAGMC to OpenMC transport chain (serial
  BR-L2-A22) that this twin runs is developed and verified there; the same resolved-penetration geometry carries both.
- **Agrees with** KFE-036 (component activation, waste-class routing and decommissioning): the component-level waste
  routing is consistent with the zone-level Class-C verdict here, and both conclude that tritium management rather than
  structural activation sets the handling class.
- **Shares the geometry with** KFE-035 (neutron streaming and occupational dose): the penetrations that carry the
  operating streaming dose there are the same geometry the shutdown-dose map is computed on here.
- **Feeds** KFE-033 (the centrepost life-limiter): the displacement-damage projection of the same neutron field is the
  fast-fluence budget that sets the consumable-centrepost replacement cadence there.
- **Ranks its nuclear-data error bar in** KFE-034 (nuclear-data uncertainty quantification): the 14 MeV cross-section
  channels that dominate the uncertainty are identified there, and guard the FENDL cross-check used here.
- **Is a module of** KFE-080 (four coupled digital twins): the 5% maturity gate that admits this twin to control
  authority is the same self-consistency monitor the four-twin architecture applies across its domains.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A12, BR-L2-A22, BR-L2-A23,
  BR-L1-A5) are frozen register anchors, reproduced under the verification-first discipline of KFE-104.

## Two distinct magnets
The breeder (Hyperion) centrepost at 16.84 T is a dedicated radiation shield, not a breeding region. It should not be
conflated with the D-3He tandem-mirror burner's plug coil at 26.49 T, which is a distinct magnet in a distinct device;
the two are correctly separated throughout the register and named by function.

## Code family
KODEX is published at **https://github.com/KronosFE/hyperion-activation** and re-runs each anchor alongside the standard
community codes (OpenMC for the continuous-energy Monte-Carlo neutron and photon transport, rebuilt against the DAGMC
direct-accelerated-geometry backend and its MOAB mesh database; ALARA for the Bateman activation solution on the
175-group VITAMIN-J spectrum; and the ENDF/B-VIII.0 evaluated nuclear-data library with a FENDL-benchmarked
cross-check).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546851
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
