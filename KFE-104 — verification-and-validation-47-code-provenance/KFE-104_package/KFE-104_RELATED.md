# Related records, KFE-104

This record is the verification-and-validation spine of the Kronos breeder-and-burner register: it freezes every headline number as
an evidence-tagged anchor, regenerates it from deposited content-hashed code, and re-runs the load-bearing physics on independent
hardware and an independent nuclear-data library. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-106 | The Code-by-Code Verification Backbone | cross-cutting | 10.5281/zenodo.24546950 |
| KFE-095 | Global Sensitivity and Uncertainty Quantification | cross-cutting | 10.5281/zenodo.24546932 |
| KFE-096 | Bayesian Optimal Experimental Design and Multi-Fidelity Data Fusion | cross-cutting | 10.5281/zenodo.24546936 |
| KFE-105 | Two-Code Cross-Validation of Negative-Triangularity Turbulence Suppression | cross-cutting | 10.5281/zenodo.24546949 |
| KFE-011 | Negative-Triangularity Confinement | breeder | 10.5281/zenodo.24546759 |
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability | breeder | 10.5281/zenodo.24546764 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt resolve to their reserved v2 records.)

## How this record connects
- **Audits and resolves into** KFE-001 (the Physics De-Risking Register): the gate serials cited here (KX-L1-A6, KX-L1-A10,
  BR-L2-A7, BR-L2-A17, KX-L1-A20, KX-L1-A12, KX-L1-A7, BU-L1-A1, BR-L1-A13) are frozen register anchors. This record is the
  methodology layer that states how each of those anchors is reproduced and re-run.
- **Is detailed by** KFE-106 (the code-by-code verification backbone): the computational-provenance catalog here names which
  community-benchmarked code produced each number, and the backbone companion gives the full role, version and reference-benchmark
  provenance for every solver in the campaign.
- **Consumes the parametric band from** KFE-095 (global sensitivity and uncertainty quantification): the Sobol-decomposed input
  uncertainty is the parametric term of the validation-uncertainty budget that this record contrasts against the dominant model-form
  band.
- **Shares its spine with** KFE-096 (Bayesian optimal experimental design and multi-fidelity data fusion): the same frozen-anchor
  calculus underpins the prioritisation of the next, uncertainty-reducing experiment.
- **Rests on cross-checked inputs from** KFE-105 (two-code cross-validation of negative-triangularity turbulence suppression) and
  KFE-011 (negative-triangularity confinement): the nonlinear CGYRO transport result confirmed by quasilinear TGLF fixes the
  neutronics source geometry whose net TBR is cross-library-reproduced here.
- **Verifies the operator of** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the Grad-Shafranov elliptic operator
  underlying every equilibrium reconstruction in the register is the one verified here by the method of manufactured solutions at
  observed order 2.02.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community codes:
OpenMC on ENDF/B-VIII.0 against the original FENDL-3.2 evaluation for the cross-library net TBR, CGYRO and the TGLF/TGYRO pipeline
for the byte-tight gyrokinetic and profile reproductions against their bundled GA references, the free-boundary Grad-Shafranov stack
with DCON and GPEC for the equilibrium operator, and KRONOS_TOOLKIT for the frozen-anchor regression suite and the
manufactured-solution and grid-convergence verification harness. The learned-surrogate gates carry a version-pinned model registry
and are admitted only behind a conformal coverage band, an out-of-distribution abstention gate, and a run-time Simplex safety clamp.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546948
- Harvard Dataverse mirror: by DOI on deposit
- Edition front door: https://www.kronosfusionenergy.com/publications
