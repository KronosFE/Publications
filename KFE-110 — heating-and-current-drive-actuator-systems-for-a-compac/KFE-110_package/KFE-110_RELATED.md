# Related records, KFE-110

This record specifies the heating and current-drive (H&CD) actuator system for the Hyperion breeder: the four-source
complement (NBI, ECH/ECCD, ICRF, LHCD), the non-inductive current balance it closes, the constrained optimisation that
makes drive efficiency the binding quantity, and the six real-time controllers that operate it. Every anchor carries a
serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-011 | Negative-Triangularity Turbulence Suppression in a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546759 |
| KFE-018 | Bootstrap-Aligned Steady-State Current Sustainment Without a Central Solenoid: NBCD, ECCD and LHCD | breeder | 10.5281/zenodo.24546774 |
| KFE-019 | Solenoid-Free Startup and Disruption-Free Ramp Access | breeder | 10.5281/zenodo.24546783 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546907 |
| KFE-082 | A Real-Time Control Suite for a Compact Negative-Triangularity Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546910 |
| KFE-104 | Verification-First Fusion Modeling: Frozen Anchors and Computational-Provenance Catalog | cross-cutting | 10.5281/zenodo.24546948 |
| KFE-106 | The Code-by-Code Verification Backbone | cross-cutting | 10.5281/zenodo.24546950 |
| KFE-107 | Lifetime-Constrained Operating-Window Synthesis | breeder | 10.5281/zenodo.24546951 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (BR-L1-A1, BR-L1-A7, BR-L2-A6,
  BR-L2-A16, BR-L2-A29, BOM-06, BOM-07, BOM-08, BOM-09, KX-L1-A2, KX-L1-A21, BR-CX-07, BR-CX-08) are frozen register
  anchors.
- **Is the actuator counterpart of** KFE-018 (current drive and bootstrap): the NBCD, ECCD and LHCD sustainment study
  that fixes the non-inductive current balance; this record turns that balance into a specified actuator complement.
- **Serves** KFE-011 (negative-triangularity confinement): the quiet, ELM-free edge whose profile control sets the
  off-axis deposition requirement on the actuators.
- **Sustains** KFE-019 (solenoid-free startup and ramp): the solenoid-free flat-top whose current-drive-limited ramp
  this H&CD system holds.
- **Composes with** KFE-082 (the real-time control suite): the profile, shape, vertical-stability and ramp controllers
  the six H&CD controllers run beside.
- **Inherits the plant-shadowing pattern of** KFE-080 (four coupled digital twins): the shadowing twin the optimisers
  and monitors read.
- **Is governed by** KFE-077 (maturity-gated actuation authority): the principle that binds verification credibility to
  runtime control authority, applied to every controller here.
- **Is bounded by** KFE-107 (lifetime-constrained operating-window synthesis): the admissible current window within
  which the H&CD duty is defined.
- **Is reproduced under** KFE-104 (verification-first modeling) and KFE-106 (the code-by-code verification backbone):
  the verification methodology and the code-by-code provenance of the stack that produced every number.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the machine this H&CD system serves: a fuel mission, with a
gain Q 3.076 and fusion power P_fus 85.04 MW that the control stack holds, and no net-electricity claim. The burner
(Aegis and MetroVolt) is a separate machine with a separate magnet and a separate RF duty. The breeder centrepost
(16.84 T) and the burner plug coil (26.49 T) are wholly separate magnets; the breeder's NBI/ECH/ICRF/LHCD complement
and the burner's ICRF alpha-channelling plus ECH thermal barrier are never conflated, and this record specifies only
the breeder's.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes: a FreeGS/FreeGSNKE free-boundary equilibrium solver; the TGYRO transport solver with TGLF/CGYRO fluxes; the NEO
drift-kinetic bootstrap solver; the GENRAY ray-tracing plus CQL3D bounce-averaged Fokker-Planck current-drive solver;
and the NUBEAM Monte-Carlo fast-ion module for the beams.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546957
- Edition front door: https://www.kronosfusionenergy.com/publications
