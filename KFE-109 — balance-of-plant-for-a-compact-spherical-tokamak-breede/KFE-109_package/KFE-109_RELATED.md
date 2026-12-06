# Related records, KFE-109

This record establishes the balance of plant of the Hyperion breeder as three coupled envelopes: the thermal envelope
that removes the blanket heat, the safety envelope that rejects post-shutdown decay heat passively, and the cryo-vacuum
envelope that holds the superconducting cold mass and the vessel base pressure, with a cryo-vacuum control backbone built
to the demonstrated envelope. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-030 | Cryogenics and the Cold-Mass Thermal Budget of a High-Field Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546824 |
| KFE-051 | Blanket and Divertor Thermal-Hydraulics and the Walk-Away Safety Case | breeder | 10.5281/zenodo.24546860 |
| KFE-023 | The Consumable Centrepost and Magnet Integrity | breeder | 10.5281/zenodo.24546813 |
| KFE-029 | Vacuum-Vessel and Support Structural Mechanics | breeder | 10.5281/zenodo.24546821 |
| KFE-028 | Engineering the 26.49 T Plug Coil of a Tandem-Mirror Burner | burner | 10.5281/zenodo.24546820 |
| KFE-006 | Direct Energy Conversion for a Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | cross-cutting | 10.5281/zenodo.24546907 |
| KFE-031 | The Blanket Tritium-Breeding Lever | breeder | 10.5281/zenodo.24546825 |
| KFE-032 | CAD-Faithful Neutronics for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546830 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (BR-L1-A9, KX-L1-A15,
  KFE-CF-SH-120, KFE-CF-SH-122, KFE-CF-SH-123, KFE-CF-SH-125, KFE-CF-BR-026) are frozen register anchors.
- **Deepens into** KFE-030 (cryogenics and the cold-mass thermal budget): the centrepost heat loads, the current leads,
  and the 4.5 K refrigeration plant whose penalty this record frames.
- **Is paralleled by** KFE-051 (blanket and divertor thermal-hydraulics and the walk-away case): the coolant heat
  removal and peak-temperature margins that sit beside the balance-of-plant thermal envelope.
- **Draws on** KFE-023 (the consumable centrepost and magnet integrity): the coil-integrity and coverage-versus-
  protection neutronics behind the breeder centrepost.
- **Sits in** KFE-029 (vacuum-vessel and support structural mechanics): the vessel the pump-down and cryostat sit in.
- **Contrasts with** KFE-028 (the 26.49 T plug coil) and KFE-006 (direct energy conversion): the distinct burner magnet
  and the direct converter behind the 0.49 plant efficiency.
- **Is hosted by** KFE-080 (four coupled digital twins): the control architecture that hosts the cryo-vacuum backbone.
- **Is derived from** KFE-031 (the blanket tritium-breeding lever) and KFE-032 (CAD-faithful neutronics): the breeding
  blanket that supplies the thermal power and the 14 MeV source term that sets the power split.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the machine this balance of plant serves: a fuel mission,
with a gain Q 3.076 and fusion power P_fus 85.04 MW that are the source term the plant carries, and no net-electricity
claim. The burner (Aegis and MetroVolt) is a separate machine that carries the net-electric story. The breeder
centrepost (16.84 T) and the burner plug coil (26.49 T) are wholly separate magnets; the two devices share a design
register but not a coil, and the cold-mass load is computed per magnet on each device's own critical surface.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes: OpenMC Monte-Carlo neutron transport for the nuclear-heating source; a FISPACT-II-class activation inventory for
the decay-heat anchors; a thermal-fluid twin with an A-stable implicit-Euler integrator for the conjugate heat-transfer
closure and the loss-of-forced-cooling transient; a Carnot refrigeration model and a constrained load-balancing
optimiser for the cold mass; and a zero-dimensional vacuum pump-down with an effectiveness-NTU fouling monitor.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546956
- Edition front door: https://www.kronosfusionenergy.com/publications
