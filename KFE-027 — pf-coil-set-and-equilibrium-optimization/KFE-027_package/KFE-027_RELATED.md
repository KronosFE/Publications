# Related records, KFE-027

This record is the equilibrium-current layer of the breeder magnetic design. The eight-coil poloidal-field set and
the inverse-isoflux optimization produce the negative-triangularity, high-elongation free-boundary equilibrium that
the rest of the magnetic program assumes: the global ideal-MHD margins screen it, the vertical-stability study
stabilizes it, the solenoid-free startup is designed against it, and the breeder platform is built on it. Every
anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability of the Breeder | breeder | 10.5281/zenodo.24546764 |
| KFE-015 | Vertical Stability at High Elongation | breeder | 10.5281/zenodo.24546765 |
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-019 | Solenoid-Free Startup and Disruption-Free Ramp | breeder | 10.5281/zenodo.24546783 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Is screened by** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the global pressure and kink
  margins of that paper are evaluated on the same delta = -0.30 free-boundary equilibrium this record produces; the
  normalized-beta margin and the binding external kink are the shared stability picture.
- **Is stabilized by** KFE-015 (vertical stability at high elongation): the Shafranov vertical field B_v ~ 2.1 T and
  the vertical-position authority quantified here set the stage for the displacement growth rates, control-coil
  authority, and disruption-avoidance budget that paper develops in full at the same internal inductance and
  elongation.
- **Is the design basis of** KFE-019 (solenoid-free startup and disruption-free ramp): the ramp and current
  sustainment are designed against this converged equilibrium.
- **Holds the shape of** KFE-011 (negative-triangularity turbulence suppression): the negative-triangularity boundary
  whose turbulence quiescence sets the core confinement is the boundary this coil set is optimized to hold.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A12, BR-L2-A19, KX-L1-A11,
  and the owed direct delta-W solve) are frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): the design point Q 3.076, P_fus 85.04 MW, I_p 9.66 MA at B_0 8.0 T is
  only meaningful because the negative-triangularity, high-elongation boundary that carries it is a realizable
  free-boundary equilibrium at the frozen current, field, and pressure.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (FreeGS and FreeGSNKE for the free-boundary equilibrium, a Tikhonov least-squares over the vacuum
Green's functions for the inverse-isoflux currents, the Mercier and Connor-Hastie-Taylor ballooning reduced metrics
and a DCON/GPEC-class energy-principle layer for the ideal-MHD screens, and a physics-informed learned operator for
the free-boundary surrogate).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546819
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
