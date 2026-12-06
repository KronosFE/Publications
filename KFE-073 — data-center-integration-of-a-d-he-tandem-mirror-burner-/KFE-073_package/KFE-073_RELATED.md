# Related records, KFE-073

This record establishes the facility integration of the Kronos D-3He tandem-mirror burner in its MetroVolt data-center
housing: whether a compact burner sited next to a co-located data center holds a Tier-IV service-level agreement, runs at
a competitive power usage effectiveness, and turns its reject heat into a delivered product. It is the systems study that
sits on top of the burner power balance, consumes the direct-DC delivery interface, and lifts the islanded case to four
nines with a grid tie. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-004 | The MetroVolt Data-Center Burner: Direct-DC Campus Power, Q_E Closure, and the Plug Requirement | burner | 10.5281/zenodo.24546743 |
| KFE-074 | The HVDC-Native Power Interface for a D-3He Tandem-Mirror Data-Center Burner | burner | 10.5281/zenodo.24546894 |
| KFE-075 | Power-Delivery Topologies for a D-3He Tandem-Mirror Data-Center Burner | burner | 10.5281/zenodo.24546897 |
| KFE-072 | Islanded Forward-Base Operation of the Aegis D-3He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546888 |
| KFE-069 | The Neutron-Lean Siting Case for a D-3He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546885 |
| KFE-006 | Direct Energy Conversion for a D-3He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Integrates** KFE-004 (the MetroVolt data-center burner): the burner power machine, whose operating point (Q_E 1.318,
  recirculating fraction 0.76, about 850 MW net electric) is the net-power and reject-heat boundary data this facility
  study consumes.
- **Delivers through** KFE-074 (the HVDC-native power interface) and KFE-075 (power-delivery topologies): the direct-DC
  bus, millisecond load-following, campus distribution, and DC-bus fault-ride-through that make behind-the-meter delivery
  to the compute halls concrete.
- **Lifts** KFE-072 (islanded forward-base operation): the islanded case whose three-nines ceiling this hybrid
  behind-the-meter-plus-grid topology lifts to four nines; the islanded figure of 99.9 percent is the number this paper
  stands behind for a genuinely islanded deployment.
- **Is admitted by** KFE-069 (the neutron-lean siting case): the parasitic-neutron budgets, shielded housing dose, and
  tritium-suppressed operation that make demand-adjacent, populated-area siting credible in the first place.
- **Consumes** KFE-006 (direct energy conversion): the charged-particle power recovered at efficiency 0.49 into the
  high-voltage DC bus that the facility delivers behind the meter.
- **Resolves into** the de-risking register KFE-001: the anchor serials cited here (MV-CX-12, MV-CX-13, MV-CX-14,
  MV-CX-15, MV-CX-18, MV-CX-19, MV-CX-22, MV-CX-23, MV-CX-24, MV-L1-A4, BU-L1-A1) are frozen register anchors.

## Breeder and burner
Function-first naming throughout. The burner (MetroVolt and Aegis) is the demand-adjacent power machine and carries the
net-electric story: Q_E 1.318 at the reference operating point, about 850 MW net electric at a recirculating fraction of
0.76. The breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim; its high-field
centrepost is a wholly separate magnet from the burner plug, and the two devices share a design register and a helium-3
economy but not a coil. Economics is reported separately and is not part of this record.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the Monte-Carlo availability simulator and its closed-form k-out-of-M cross-check; the KRONOS Research Toolkit
solve_mirror 0-D power balance for the inherited burner operating point; and the deterministic delivery, PUE, absorption
and heat-pump balances; with CGYRO and OpenMC fixing the upstream neutron-lean physics as boundary data).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546891
- Edition front door: https://www.kronosfusionenergy.com/publications
