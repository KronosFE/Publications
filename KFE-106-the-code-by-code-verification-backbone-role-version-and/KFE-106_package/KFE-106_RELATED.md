# Related records, KFE-106

This record is the solver-centric verification backbone of the Kronos physics de-risking campaign. Where the register reports the evidence gate by
gate, this paper reports the solvers code by code: what role each plays, exactly which version produced a number, and which reference benchmark it
was shown to reproduce. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-104 | Verification-First Fusion Modeling and the Byte-for-Byte Provenance Catalog | cross-cutting | 10.5281/zenodo.24546948 |
| KFE-105 | Two-Code Cross-Validation of Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546949 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-032 | CAD-Faithful Neutronics and the Net Tritium-Breeding Ratio | breeder | 10.5281/zenodo.24546830 |
| KFE-034 | Nuclear-Data Uncertainty Quantification for the Breeding Ratio | breeder | 10.5281/zenodo.24546834 |
| KFE-095 | Global Sensitivity and Uncertainty Quantification across the Design Planes | cross-cutting | 10.5281/zenodo.24546932 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | cross-cutting | 10.5281/zenodo.24546907 |
| KFE-011 | Negative-Triangularity Confinement | breeder | 10.5281/zenodo.24546759 |

(DOIs are the Dec 2026 Edition records where a sibling has been rebuilt to this edition; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Is the solver-centric complement of** KFE-104 (verification-first fusion modeling): that companion presents the byte-for-byte provenance
  catalog from the frozen-anchor side; this paper organizes the same backbone by the role, version, and reference benchmark of each code. The two
  are the two faces of one discipline.
- **Cites as a cross-check** KFE-105 (two-code cross-validation): the quasilinear TGLF model confirms the nonlinear CGYRO negative-triangularity
  heat-flux suppression (ion-scale 64.2 to 37.2, electron-scale 110.7 to 23.4) reported here.
- **Resolves into** the de-risking register KFE-001: the gate serials cited throughout (KX-L1-A6, KX-L1-A10, BR-L2-A18b, BR-L1-A5, BR-L2-A22,
  BR-L1-A12, BR-L2-A9, BR-L1-A4, BU-L1-A1) are frozen register anchors.
- **Draws its neutronics reference from** KFE-032 (CAD-faithful neutronics): the STEP-to-DAGMC chain that independently reproduces the net
  tritium-breeding ratio to 1.014 +/- 0.004 against the 1.026 frozen recipe, with the nuclear-data error bar apportioned in KFE-034.
- **Closes its sensitivity term with** KFE-095 (global sensitivity and uncertainty quantification): the 40,000-sample Sobol study that ranks the
  confinement multiplier as the dominant driver of breeder gain.
- **Feeds the control program through** KFE-077 (maturity-gated actuation authority): the same PCMM maturity gate that admits a number to the
  register binds runtime control authority, and KFE-080 (four coupled digital twins) runs the same reduced-order engine in the shadow-control
  architecture.
- **Confirms the physics case of** KFE-011 (negative-triangularity confinement): the nonlinear gyrokinetic suppression that the CGYRO reference
  reproduces.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community codes (CGYRO for the
gyrokinetic growth rate, OpenMC coupled to CAD geometry through DAGMC for the net breeding ratio, FreeGS for the equilibrium anchors, Quantum
ESPRESSO with an independent second DFT solver for the divertor-alloy formation energy, and the KRONOS reduced-order toolkit with its
verification-and-validation harness driving the MMS, GCI, Sobol and maturity-model protocols and the hash-chained provenance ledger).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546950
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
