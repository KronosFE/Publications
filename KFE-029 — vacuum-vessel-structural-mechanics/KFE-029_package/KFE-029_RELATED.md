# Related records, KFE-029

This record is the vessel-and-support structural-mechanics layer of the breeder engineering case. The vacuum vessel
and its bucked-and-wedged support carry every electromagnetic, thermal, disruption and seismic load the machine
generates into the ground, and this paper closes each load case against a single 800 MPa allowable. The
electromagnetic load follows from the magnets and the equilibrium field map; the governing disruption load follows
from the halo-current basis; and the structure holds the breeder platform. Every anchor carries a gate serial that
resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-005 | High-Field Demountable Magnets for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546746 |
| KFE-016 | Disruptions, Runaway Electrons and Electromagnetic Loads | breeder | 10.5281/zenodo.24546766 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability of the Breeder | breeder | 10.5281/zenodo.24546764 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Is driven by** KFE-005 (high-field demountable magnets): the 16.84 T centrepost field and the 26.49 T plug-coil
  field are the sources of the electromagnetic self-load; the 113 MPa magnetic pressure and the near-hydrostatic
  compression this paper carries are the mechanical consequence of those magnets.
- **Takes its governing load from** KFE-016 (disruptions and runaway electrons): the disruption and halo-current
  basis, including the mitigation that bounds the halo envelope, sets the ~23 MN disruption load that governs the
  support design here.
- **Assembles its field map from** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the delta = -0.30
  equilibrium and its poloidal-field map are the input from which the electromagnetic body force and the eddy-current
  forces are assembled.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (QS-09, QS-11, QS-13, QS-14, QS-15,
  QS-16, P3-FEA-01, SC-BR-4, HX-11, BU-L1-A2, BR-SX-16, and the scheduled BV-02) are frozen register anchors.
- **Holds** KFE-002 (the breeder platform): a machine whose first wall must also breed fuel and survive 14 MeV
  neutrons is carried into the ground by the vessel and support qualified here, and the binding constraint on that
  structure is neutron lifetime, not stress.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (CalculiX for the real-CAD structural solve, SfePy for the conductor-scale precompression-winding
mechanics, a NumPy analytic thick-wall envelope as the cross-check, a quench-and-stress finite-element layer for the
combined transient and the halo/eddy envelope, and a modal response-spectrum evaluation for the seismic base shear).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546821
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
