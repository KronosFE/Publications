# Related records, KFE-095

This record is a single global uncertainty-quantification and sensitivity study of both Kronos design anchors: where each
anchor sits in the distribution of achievable outcomes once every physical input is varied jointly, and which input drives
that distribution. It reduces each machine to one dominant lever, confinement for the breeder and core pressure for the
burner, and bounds the one honest caveat on the burner result. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-011 | Negative-Triangularity Turbulence Suppression in a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546759 |
| KFE-034 | Nuclear-Data Uncertainty Quantification for Tritium Breeding | breeder | 10.5281/zenodo.24546834 |
| KFE-068 | Recirculation-Resolved Q_E Closure in a D-3He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546884 |
| KFE-096 | Bayesian Optimal Experimental Design and Multi-Fidelity Data Fusion | cross-cutting | 10.5281/zenodo.24546936 |
| KFE-104 | Verification-First Fusion Modeling and Code Provenance | cross-cutting | 10.5281/zenodo.24546948 |
| KFE-105 | Two-Code Cross-Validation of Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546949 |
| KFE-107 | Lifetime-Constrained Operating-Window Synthesis | breeder | 10.5281/zenodo.24546951 |
| KFE-108 | Red-Teaming the Frozen Design Point | cross-cutting | 10.5281/zenodo.24546954 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (KX-L1-A5, KX-L1-A5-BU, HX-03,
  HX-05, AG-DR-02, FREEZE-CONF, BU-L2-A6) are frozen register anchors.
- **Draws its confinement prior from** KFE-011 (negative-triangularity confinement): the nonlinear-gyrokinetic basis for
  the H98 confinement multiplier whose spread dominates the breeder gain, cross-validated in KFE-105.
- **Draws its breeding-factor prior from** KFE-034 (nuclear-data UQ for the tritium-breeding ratio): the CAD-faithful
  neutronics and nuclear-data uncertainty budget that sets the breeding-factor prior.
- **Bounds the burner caveat through** KFE-068 (recirculation-resolved Q_E closure): the net-power closure that unfreezes
  the plug density and resolves the full recirculating power.
- **Feeds** KFE-096 (Bayesian optimal experimental design): the variance ranking here is the input that prioritises the
  next experiment across reduced-order, GPU-HPC and hardware data.
- **Feeds** KFE-107 (operating-window synthesis): the same ensembles bound the breeder's admissible current window.
- **Rests on** KFE-104 (verification-first modeling and code provenance): the frozen-anchor provenance backbone.
- **Is the global counterpart of** KFE-108 (red-teaming the frozen design point): the local, gate-by-gate stress test of
  the same anchors; here the whole input space is varied jointly and the anchors survive.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is a compact spherical-tokamak neutron source with a fuel
mission; its gain Q 3.076 and fusion power P_fus 85.04 MW are the fusion performance the design holds, and it makes no
net-electricity claim. The burner is the separate D-3He tandem-mirror machine that carries the engineering-gain story,
with its engineering gain Q_E 1.318 reported as the ratio of fusion power to recirculated electrical power, and its
recirculation-resolved net gain bounded explicitly. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T)
are wholly separate magnets; the two devices share a design register but not a coil.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes: the vectorised reduced-order breeder and tandem-mirror evaluators, a Latin-hypercube sampler with the Iman-Conover
rank-correlation transform, and a Saltelli/Jansen radial-design Sobol estimator with bootstrap confidence intervals.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546932
- Edition front door: https://www.kronosfusionenergy.com/publications
