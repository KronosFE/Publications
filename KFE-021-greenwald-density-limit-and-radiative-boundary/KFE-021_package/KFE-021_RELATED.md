# Related records, KFE-021

This record is the density-axis layer of the breeder operating-window case. A design point is credible only if it
sits inside the feasible set bounded by the density limit, the ideal-MHD beta limit, the detachment boundary and
the radiative-collapse floor; this paper solves that set along the density axis and certifies the frozen point in
its interior with margin. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-013 | The Negative-Triangularity Edge and the Scrape-Off Layer | breeder | 10.5281/zenodo.24546761 |
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-016 | Disruptions and Runaway Electrons | breeder | 10.5281/zenodo.24546766 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-048 | Collisional-Radiative Impurity-Radiation Modeling | breeder | 10.5281/zenodo.24546857 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Serves** KFE-002 (the breeder platform): the solved operating window is the envelope the platform mission
  (steady 14 MeV neutron source and fuel co-production) runs inside; density is the lever that sets the source
  strength, at a proportional cost in centrepost life.
- **Is the density-axis complement of** KFE-013 (the negative-triangularity edge and scrape-off layer): the
  heat-flux width and the exhaust channel of that paper set the parallel flux that this paper's detachment
  boundary caps.
- **Takes its design point from** KFE-011 (negative-triangularity confinement): the confinement quality that
  places the operating point on the fusion-gain surface, and the dominant driver of the gain, is established
  there and taken as given here.
- **Bounds the failure mode of** KFE-016 (disruptions and runaway electrons): the disruption and runaway loads a
  density-limit excursion would drive are quantified and mitigated there, so even the event the density limit
  guards against is bounded.
- **Depends on** KFE-048 (collisional-radiative impurity radiation): the cooling curves that set the
  sub-one-percent seed requirement and the ~94% radiated fraction are closed there.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A2, KX-L1-A1, BR-L2-A21,
  HX-14b, HX-14, BR-L2-A11) are frozen register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (the KRONOS reduced-order engine for the operating window and gain surface, UEDGE for the
one-dimensional scrape-off-layer detachment onset, SD1D and Hermes-3 on BOUT++ for the seeded detachment, and
SOLPS-ITER for the two-dimensional edge arbiter; FreeGS supplies the equilibrium geometry and OpenMC the neutron
source).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546809
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
