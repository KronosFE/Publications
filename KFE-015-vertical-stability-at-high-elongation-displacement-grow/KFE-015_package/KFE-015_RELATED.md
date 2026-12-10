# Related records, KFE-015

This record is the vertical-stability-and-control layer of the breeder confinement case. Elongation is the lever
that lets a compact machine hold a multi-mega-ampere current, and the same shape that elongates the plasma leaves
it vertically unstable; this paper shows the mode is a single resistive-wall timescale, arrested by feedback with
quantified elongation headroom and a bounded disruption endpoint. It builds on the free-boundary equilibrium that
is its substrate, is actuated by the poloidal-field coil set, is embedded in the full plant by the control suite,
and bounds the disruption endpoint with the disruption study.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability | breeder | 10.5281/zenodo.24546764 |
| KFE-027 | Poloidal-Field Coil Set & Equilibrium-Current Optimization | breeder | 10.5281/zenodo.24546819 |
| KFE-082 | A Real-Time Control Suite for the Breeder | breeder | 10.5281/zenodo.24546910 |
| KFE-016 | Disruptions, Runaway Avalanche & Electromagnetic Loads | breeder | 10.5281/zenodo.24546766 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Builds on** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the canonical equilibrium is the
  substrate on which the mutual-inductance gradients, the field decay index and hence the anti-spring stiffness and
  the coupling k-hat are evaluated, and its vertical-stability flag is what this paper quantifies in full.
- **Is actuated by** KFE-027 (poloidal-field coil set and equilibrium-current optimization): the coil geometry
  provides the vertical-control authority sized here.
- **Is embedded by** KFE-082 (real-time control suite): the controller derived here is one of the loops the full
  multi-actuator plant runs in real time, using the kilohertz equilibrium surrogate.
- **Bounds into** KFE-016 (disruptions, runaway avalanche and electromagnetic loads): the VDE endpoint and the
  shattered-pellet mitigation that carry the bounded disruption loads estimated here.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BV-03, BR-CX-06, BR-L1-A12,
  QS-14, KX-L1-A11) are frozen register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (FreeGS for the free-boundary equilibrium substrate, a two-state reduced-order RZIp eigen-solve for
the vertical dynamics and control, NIMROD for the extended-MHD current-quench estimate, and a physics-informed
neural surrogate for the kilohertz equilibrium).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546765
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
