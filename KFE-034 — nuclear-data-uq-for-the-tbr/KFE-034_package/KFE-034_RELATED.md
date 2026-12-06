# Related records, KFE-034

This record is the nuclear-data uncertainty layer of the breeding case. It does not compute the breeding ratio; it
supplies the tolerance around the central value, and identifies which cross-section channels set that tolerance. The
central TBR it qualifies comes from the net-TBR analysis, on the transport geometry of the CAD-faithful neutronics;
one of its two load-bearing channels, Be-9(n,2n), is treated in the beryllium-multiplier study; and it sits
orthogonally to the design-parameter ranking of the global sensitivity analysis. Every anchor carries a gate serial
that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-031 | From Tritium Consumer to Breeding Fleet: Net Blanket TBR for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546825 |
| KFE-032 | CAD-Faithful Neutronics for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546830 |
| KFE-038 | Beryllium and Be2Ti Neutron Multipliers for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546841 |
| KFE-095 | Global Sensitivity and Uncertainty Quantification across the Breeder and Burner Design Planes | cross-cutting | 10.5281/zenodo.24546932 |
| KFE-104 | Verification-First Fusion Modeling: Frozen Anchors and Independent-Library Gate Reproduction | cross-cutting | 10.5281/zenodo.24546948 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Puts a tolerance on the central value of** KFE-031 (net blanket TBR): that analysis quotes the canon-anchor
  TBR 1.189 and the literal-recipe 1.026; this record supplies the nuclear-data error bar around it, about +/- 3%
  from evaluated covariances against about +/- 50% from model defaults.
- **Uses the transport geometry of** KFE-032 (CAD-faithful neutronics): the three-dimensional DAGMC geometry and the
  OpenMC transport that produce the flux field entering the breeding-rate integral are developed there; the
  cross-library reproduction (ENDF/B-VIII.0 versus FENDL-3.2 to 0.3%) runs on the same path.
- **Identifies a load-bearing channel treated in** KFE-038 (beryllium multipliers): the Be-9(n,2n) multiplier, one of
  the two channels that set the error bar, is the subject of that companion's pebble-performance and activation study.
- **Sits orthogonally to** KFE-095 (global sensitivity and uncertainty): that study holds the data fixed and ranks
  the design parameters (blanket thickness, coverage, Li-6 enrichment, beryllium packing); this record holds the
  design fixed and ranks the nuclear-data parameters. Together they close the uncertainty account from both sides.
- **Shares its verification method with** KFE-104 (verification-first): the independent-library gate-reproduction
  discipline that bounds the code-path contribution is established there.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L2-A28 and the design-point
  BR-L1-A12) are frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): the breeding ratio whose tolerance this record establishes is the
  primary figure of merit for the machine.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (NJOY21 for the data processing, OpenMC for the three-dimensional transport on DAGMC geometry, TALYS
for the default-model comparison, an adjoint and generalised-perturbation sensitivity propagation through the
sandwich rule, and the FENDL-3.2 cross-library reproduction).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546834
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
