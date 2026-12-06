# Related records, KFE-017

This record is the fast-ion and alpha-confinement layer of the breeder confinement case. That the fusion-born
alphas stay confined is the premise beneath the self-heating budget, so this result is what the integrated power
balance assumes; it is computed on the same free-boundary equilibrium certified by the equilibrium paper, and every
anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability | breeder | 10.5281/zenodo.24546764 |
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-008 | The Integrated Spherical-Tokamak-Breeder Platform | breeder | 10.5281/zenodo.24546751 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-037 | First-Wall and PFC Lifetime under 14 MeV Loading | breeder | 10.5281/zenodo.24546840 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Is followed on** KFE-014 (the free-boundary equilibrium): the guiding-centre orbits in this paper are
  integrated on the identical FreeGS free-boundary Grad-Shafranov solution that the equilibrium-and-stability paper
  certifies mesh-independent, so the orbit calculation and the stability calculation share one plasma.
- **Is the fast-ion complement of** KFE-011 (negative-triangularity confinement): the thermal-confinement basis of
  the same operating point, which sets the background plasma in which the fast alphas slow down.
- **Underpins** KFE-008 (the integrated platform): alpha-heating retention (99.977% of the 17.01 MW alpha birth
  power deposited in-core) is the confinement premise beneath the gain Q 3.076 and the integrated power balance.
- **Hands off to** KFE-037 (first-wall and PFC lifetime under 14 MeV loading): because the first-wall alpha loads
  are two-to-four orders of magnitude below the engineering scale, the plasma-facing-component lifetime is set by
  the 14 MeV neutron budget and the surface thermomechanics, not by alpha loading.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A14 for the orbit-width
  hierarchy and analytic estimate, BR-L2-A20 for the orbit-following arbitration, the collisional ensemble and the
  first-wall load map) are frozen register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (ASCOT5 for the reference orbit-following, an in-house GPU guiding-centre follower for the
independent cross-check with ripple, FreeGS for the shared free-boundary equilibrium, and the Bosch-Hale
deuterium-tritium reactivity for the birth source).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546769
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
