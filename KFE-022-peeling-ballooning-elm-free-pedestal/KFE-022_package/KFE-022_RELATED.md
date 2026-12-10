# Related records, KFE-022

This record is the edge-stability layer of the breeder confinement case. The quiescent, pedestal-free negative-
triangularity edge is what lets the compact breeder hold good confinement without the Type-I ELM cycle of
conventional high-confinement operation; the result here is the transient complement of the global ideal-MHD
stability shown in the companion equilibrium paper, and the steady load it leaves behind is the boundary condition
of the companion edge heat-flux and detachment papers. Every anchor carries a gate serial that resolves in the
register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-014 | Free-Boundary Equilibrium and Ideal-MHD Stability of the Breeder | breeder | 10.5281/zenodo.24546764 |
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-013 | The Negative-Triangularity Edge Heat-Flux Width and the Scrape-Off Layer | breeder | 10.5281/zenodo.24546761 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Sits inside** KFE-014 (free-boundary equilibrium and ideal-MHD stability): the global pressure and kink margins
  of that paper are the volume-averaged complement to the edge-localized stability shown here, and both use the
  same delta = -0.30 free-boundary equilibrium.
- **Is the edge complement of** KFE-011 (negative-triangularity confinement): the same shaping that suppresses core
  turbulence and sets H_98 ~ 1 also closes the access to the second ballooning-stability region at the edge, so the
  quiescent core and the ELM-free edge are two faces of one choice.
- **Hands its steady load to** KFE-013 (the negative-triangularity edge heat-flux width and the scrape-off layer):
  the retained 8.0 MW/m2 single-null load and its detachment window are the boundary condition that paper develops
  in full, and the first-wall thermomechanics of that steady load are treated in the companion plasma-facing-
  component papers.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-CX-08, BR-L2-A19, BV-06,
  BR-CX-33, BR-L1-A12, and the scheduled verifier KFE-CF-BR-076) are frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): a first wall that must also breed fuel and survive 14 MeV neutrons
  is protected by designing out the worst transient it would otherwise face, which is exactly what the ELM-free
  edge does.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (FreeGS for the free-boundary equilibrium, the Connor-Hastie-Taylor ballooning shooting solver and
a DCON/GPEC-class energy-principle layer for the ideal metrics, TGYRO/GACODE for the edge transport, CGYRO with a
TGLF cross-check for the core confinement, and a SOLPS-ITER-class edge/SOL model for the steady divertor load).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546810
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
