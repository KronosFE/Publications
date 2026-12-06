# Related records, KFE-060

This record quantifies **RF alpha-channeling** as a bounded lever on the recirculating power of the Kronos D–³He
tandem-mirror burner. It takes the frozen burner operating point and the subsystem physics resolved in the companion
studies, the plug that sets the gate, the recirculation accounting, the warm-fill microstability, and the direct
converter, and places the channeling mechanism correctly inside them: a reduced bounce-averaged Fokker-Planck solve that
raises the recoverable charged fraction from about 8 percent to 80 percent and recovers up to 195 MW into the fuel ions,
without changing the plug-gated engineering gain. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-059 | Tandem-Mirror Design-Space Mapping for a D–³He Burner | burner | 10.5281/zenodo.24546870 |
| KFE-003 | The Aegis Forward-Base Burner: Q_E Closure, Plug Requirement, and Mirror Confinement | burner | 10.5281/zenodo.24546742 |
| KFE-028 | Engineering the 26.49 T Plug Coil of a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546820 |
| KFE-068 | Recirculation-Resolved Q_E Closure in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546884 |
| KFE-061 | Velocity-Space Microstability at the DCLC Knee | burner | 10.5281/zenodo.24546872 |
| KFE-006 | Direct Energy Conversion for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Evaluates at the operating point of** KFE-059 (the tandem-mirror design-space map): the frozen M-45 0-D power
  balance (Q_E 1.318, P_fus 4298.5 MW) is the input point at which the channeling kinetics are solved, never re-fitted.
- **Eases the recirculating budget of** KFE-003 (the Aegis forward-base burner): the recirculating power that the Aegis
  housing paper books is the quantity channeling reduces from the inside.
- **Does not touch the gate set by** KFE-028 (the 26.49 T plug-coil engineering study): the plant gain is fixed at the
  plug, and channeling is explicitly a bounded upside that leaves Q_E 1.318 unchanged.
- **Works inside the closure of** KFE-068 (recirculation-resolved Q_E closure): the carried-open plug gate and the
  recirculation accounting are developed there; channeling eases the recirculating burden within that closure.
- **Respects the warm fill of** KFE-061 (velocity-space microstability at the DCLC knee): the 6.25 percent warm fill and
  the residual AIC branch that the channeling wave must coexist with are developed there.
- **Feeds the converter of** KFE-006 (direct energy conversion): the directed ash energy credited in the recoverable
  fraction, and the surviving charged power, are harvested by the direct converter at eta_DEC 0.49 developed there.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BU-L2-A8, BU-L1-A1, SC-BU-2, SC-BU-1,
  KX-L1-A2, KX-L1-A3-BU, BU-L2-A5, BU-L2-A7, KX-L1-A6, ENV-A4-BU) are frozen register anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) is the power machine and carries the net-electric
story; the two burner housings share one physics and diverge only at balance of plant. The engineering gain Q_E 1.318 is
set by the plug gate and is not changed by channeling, which is a bounded upside on the recirculating power. The breeder
(Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The de-risking programme covers
the whole line, the breeder and both burners; this paper is a burner slice.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the in-house GPU Fokker-Planck module for the channeling kinetics; the Kronos reduced-order mirror engine for the
input operating point; GENRAY ray tracing and CQL3D-M mirror kinetics for resonant deposition and accessibility; WarpX
particle-in-cell with LEOPARD and Smilei for the DCLC and AIC microstability; and a method-of-manufactured-solutions
suite verifying the discretisation).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546871
- Edition front door: https://www.kronosfusionenergy.com/publications
