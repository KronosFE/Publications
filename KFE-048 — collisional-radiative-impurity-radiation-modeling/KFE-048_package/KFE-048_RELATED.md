# Related records, KFE-048

This record is the radiated-power and impurity-tolerance layer of the breeder. It solves the radiated-power
budget as a collisional-radiative problem, computes the tungsten and argon cooling curves from public atomic
data, confirms the hydrogenic budget by an independent route, and profile-integrates the result into a tungsten
core-purity target. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-012 | Neoclassical Transport, Poloidal Flows and Impurity Screening | breeder | 10.5281/zenodo.24546760 |
| KFE-013 | The Negative-Triangularity Edge | breeder | 10.5281/zenodo.24546761 |
| KFE-021 | The Greenwald-Fraction Density Limit and the Radiative Boundary | breeder | 10.5281/zenodo.24546809 |
| KFE-037 | First-Wall Neutron-Damage Lifetime | breeder | 10.5281/zenodo.24546840 |
| KFE-044 | A Stacked Detachment Portfolio | breeder | 10.5281/zenodo.24546853 |
| KFE-047 | Real-Time Detachment Control for a Super-X Divertor | breeder | 10.5281/zenodo.24546856 |

## How this record connects
- **Sets the target for** KFE-012 (neoclassical transport and impurity screening): this paper fixes the
  few-ppm core tungsten target, and the neoclassical and turbulent screening analysed in that companion is what
  determines whether the target can be met.
- **Serves** KFE-002 (the breeder platform): a tungsten first wall can coexist with the power balance only if the
  core-purity budget is met, which is exactly what this record quantifies.
- **Supplies the radiated-power budget to** KFE-044 (the stacked detachment portfolio): the divertor case draws
  its radiated-power cooling functions and the tolerable argon seed from the curves computed here.
- **Feeds** KFE-021 (the Greenwald density limit and the radiative boundary): the radiative boundary this budget
  helps define is mapped there together with the density limit.
- **Takes its scrape-off-layer boundary from** KFE-013 (the negative-triangularity edge): the edge radiation this
  budget accounts for lands on the scrape-off-layer boundary condition set there.
- **Protects** KFE-037 (the first-wall and plasma-facing-component lifetime): the core-purity budget is what keeps
  tungsten out of the core, protecting the first wall whose lifetime is quantified there.
- **Hands the tolerable seed to** KFE-047 (real-time detachment control): the +39 percent argon headroom this
  paper sets is the budget the real-time seeding controller holds the plasma within.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-L1-A1, BR-L1-A7, BR-L1-A12,
  BR-L2-A29, KX-L1-A3) are frozen register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (radas driving the OpenADAS ADF11 radiated-power coefficients, ColRadPy for the density-resolved
collisional-radiative verification, and the KRONOS Toolkit CYTRAN-class radiation-transport solver for the
hydrogenic continuum budget).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546857
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
