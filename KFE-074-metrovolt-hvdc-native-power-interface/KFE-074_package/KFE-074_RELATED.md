# Related records, KFE-074

This record establishes the electrical interface of the Kronos D–³He tandem-mirror data-center burner: the HVDC-native
source, the conversion cascade to the 800 V rack bus, the recirculating-power amplifier that makes the plasma the wrong
actuator for load-following, and the millisecond bus regulation that follows the load on the electronics. It is the
interface that the direct-energy converter feeds, the power balance that sets its boundary, and the topology study that
extends it. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-004 | The MetroVolt Data-Center Burner: Q_E Closure and the Plug Requirement | burner | 10.5281/zenodo.24546743 |
| KFE-006 | Direct Energy Conversion for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |
| KFE-068 | Recirculation-Resolved Q_E Closure in a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546884 |
| KFE-070 | DEC Collector Physics: Multi-Stage Deceleration and the Space-Charge-Limited Grid Optimum | burner | 10.5281/zenodo.24546886 |
| KFE-071 | DEC Architectures Compared: Venetian-Blind, Traveling-Wave and Periodic-Electrostatic Collectors | burner | 10.5281/zenodo.24546887 |
| KFE-073 | Data-Center Integration of a D–³He Tandem-Mirror Burner: Four-Nines Uptime and Waste-Heat Reuse | burner | 10.5281/zenodo.24546891 |
| KFE-075 | Power-Delivery Topologies for a D–³He Data-Center Burner: SST versus Direct-DC and DC-Bus Fault-Ride-Through | burner | 10.5281/zenodo.24546897 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (MV-L1-A1, MV-L1-A3, BU-L1-A10,
  BU-L1-A1, KX-L1-A15, KX-L1-A6) are frozen register anchors.
- **Sits on the boundary of** KFE-004 (the MetroVolt burner Q_E closure): the plant boundary used here, the charged
  end-loss, the ion-confining potential, the engineering gain and the neutron fraction, is an output of the burner power
  balance.
- **Starts from** KFE-006 (direct energy conversion): the collector deceleration and the realised converter efficiency
  this interface takes as a frozen scalar are developed there.
- **Is amplified by** KFE-068 (recirculation-resolved Q_E closure): the engineering gain Q_E 1.318 that sets the
  gross-to-net amplifier A = Q_E/(Q_E - 1) is closed there.
- **Draws its collector physics from** KFE-070 (DEC collector physics): the multi-stage deceleration and the
  space-charge-limited grid optimum that fix the realised efficiency.
- **Is informed by** KFE-071 (DEC architectures compared): the venetian-blind, traveling-wave and
  periodic-electrostatic collector trades behind the converter.
- **Shares a housing with** KFE-073 (data-center integration): the four-nines-uptime and waste-heat side of the same
  data-center burner.
- **Is extended by** KFE-075 (power-delivery topologies): the solid-state-transformer versus direct-direct-current
  topology choice and the fast direct-current fault-breaking that is the honest cost of the direct-current choice.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) is the power machine and carries the net-electric
story: Q_E 1.318 at the reference operating point. The burner's plug and central-cell magnets are wholly separate from
the high-field centrepost of the companion compact spherical-tokamak breeder; the two devices share a design register
and a helium-3 economy but not a coil. The breeder (Hyperion) is a separate machine with a fuel mission and makes no
net-electricity claim.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (the Kronos reduced-order tandem-mirror solver setting the plant boundary; an electromagnetic-transient-class
interface and control solver for the electrical split, the conversion cascade, the recirculation amplifier and the
direct-current-bus loop; and WarpX/SMILEI and OpenMC/DAGMC for the collector-spectrum and end-duct context).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546894
- Edition front door: https://www.kronosfusionenergy.com/publications
