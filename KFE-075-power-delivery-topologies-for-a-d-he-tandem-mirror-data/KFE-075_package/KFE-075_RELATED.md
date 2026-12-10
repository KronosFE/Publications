# Related records, KFE-075

This record settles the power-delivery architecture of the Kronos D–³He tandem-mirror data-center burner: the
solid-state-transformer-versus-direct-DC conversion choice and the dual-active-bridge optimum, the grid-forming
interface, the DC-bus fault bound and the source-fault advantage, and the load-shed ride-through. It is the architecture
down-select that sits above the companion DEC-to-load interface, built on the converter physics that makes the source DC
and the burner power balance that fixes its operating point. Every anchor carries a serial that resolves in the
register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-004 | The MetroVolt Data-Center Burner: Q_E Closure and the Plug Requirement | burner | 10.5281/zenodo.24546743 |
| KFE-006 | Direct Energy Conversion for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |
| KFE-070 | DEC Collector Physics: Multi-Stage Deceleration and the Space-Charge-Limited Grid Optimum | burner | 10.5281/zenodo.24546886 |
| KFE-072 | Islanded Forward-Base Operation of the Aegis D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546888 |
| KFE-073 | Data-Center Integration of a D–³He Tandem-Mirror Burner: Four-Nines Uptime and Waste-Heat Reuse | burner | 10.5281/zenodo.24546891 |
| KFE-074 | The DEC-to-Load Interface: An HVDC-Native Power-Electronics Path with Millisecond Load-Following | burner | 10.5281/zenodo.24546894 |
| KFE-083 | A Real-Time Control Suite for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546911 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (MV-CX-04, MV-CX-10, MV-CX-05,
  MV-CX-25, BU-CX-01, KX-L1-A15) are frozen register anchors.
- **Continues** KFE-074 (the DEC-to-load interface): the interface paper established the HVDC-native power-electronics
  path and its millisecond load-following; this paper is the architecture down-select that sits above it, deciding which
  topology that path should take.
- **Carries the operating point of** KFE-004 (the MetroVolt burner Q_E closure): the frozen engineering gain and
  direct-conversion fraction held fixed here are outputs of the burner power balance.
- **Starts from** KFE-006 (direct energy conversion): the fact that the converter is a high-voltage DC source by
  construction, which is the premise of all four decisions, is established there.
- **Draws its source-fault limit from** KFE-070 (DEC collector physics): the space-charge-limited collector that caps the
  prospective source fault at a small multiple of rated.
- **Delivers the capability exercised in** KFE-072 (islanded forward-base operation): the black-start and islanding the
  grid-forming architecture provides.
- **Shares a housing with** KFE-073 (data-center integration): the four-nines-uptime and workload-dispatch side of the
  same data-center burner, with which the load-shed ride-through dovetails.
- **Mirrors the methodology of** KFE-083 (the real-time control suite): the four-coupled-twins architecture, reduced-order
  fast loops on an in-house node and heavy exploration on the GPU fleet with machine-checkable acceptance criteria.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) is the power machine and carries the net-electric
story: Q_E 1.318 at the reference operating point. The burner's mirror plug (26.49 T) confines its central cell and is
wholly separate from the high-field centrepost (16.84 T) of the companion compact spherical-tokamak breeder; the two
devices share a design register and a helium-3 economy but not a coil. The breeder (Hyperion) is a separate machine with
a fuel mission and makes no net-electricity claim.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the Kronos toolkit's closed-form cascade and dual-active-bridge optimum; an electromagnetic-transient-class
circuit-and-control solver for the grid-forming swing equation and the LC-fault transient; and GPU array and
automatic-differentiation sweeps for the design-space exploration around each anchor).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546897
- Edition front door: https://www.kronosfusionenergy.com/publications
