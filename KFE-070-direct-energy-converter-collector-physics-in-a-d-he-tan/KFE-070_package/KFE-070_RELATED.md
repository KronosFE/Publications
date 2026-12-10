# Related records, KFE-070

This record establishes the direct-energy-converter collector physics of the Kronos D–³He tandem-mirror burner: the
one-sided-quantiser collector efficiency, the electrode-placement optimum, the space-charge-limited grid optimum, the
secondary-emission suppression, and the HVDC-native grid interface. It is the detailed collector treatment behind the
direct-energy-conversion overview, the converter that takes the charged-particle power off the machine and delivers it
to the data-centre and forward-base housings. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-004 | The MetroVolt Data-Centre Burner | burner | 10.5281/zenodo.24546743 |
| KFE-006 | Direct Energy Conversion for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |
| KFE-071 | Direct-Energy-Converter Architectures Compared | burner | 10.5281/zenodo.24546887 |
| KFE-074 | The HVDC-Native Converter-to-Load Interface | burner | 10.5281/zenodo.24546894 |
| KFE-068 | Recirculation-Resolved Q_E Closure | burner | 10.5281/zenodo.24546884 |
| KFE-055 | A Tantalum- and Rhenium-Free Low-Activation Alloy Family | burner | 10.5281/zenodo.24546866 |
| KFE-083 | A Real-Time Control Suite for a D–³He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546911 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Serves** KFE-004 (the MetroVolt data-centre burner): the converter delivers high-voltage direct current to the
  data-centre housing, the DC-native load for which the HVDC-native path is a structural advantage.
- **Develops in detail** KFE-006 (direct energy conversion): the overview introduces the direct-conversion idea and the
  scope ladder; this record is the detailed collector physics, the one-sided quantiser, the space-charge-limited grid
  optimum and the secondary-emission treatment behind it.
- **Is compared against** KFE-071 (direct-energy-converter architectures): the Venetian-blind, traveling-wave and
  periodic-electrostatic-plug collectors are compared there; the traveling-wave converter degrades to about 51 percent
  on the raw 34 percent spread and needs a buncher, which is why the electrostatic multi-stage collector is the primary
  path here.
- **Feeds** KFE-074 (the HVDC-native converter-to-load interface): the three-stage direct-DC path and the single SiC
  dual-active-bridge developed here are carried to the millisecond load-following interface downstream of the bus.
- **Protects** KFE-068 (recirculation-resolved Q_E closure): the conservative eta 0.49 anchoring is what keeps the
  burner's Q_E 1.318 closure from leaning on the converter's best case.
- **Draws its electrode from** KFE-055 (the tantalum- and rhenium-free low-activation alloy family): the collector
  electrode W48Ti33Cr10Ta4V4 at -92 meV/atom (tantalum-free family -15) is from the same qualified refractory palette as
  the first wall and divertor.
- **Is regulated by** KFE-083 (the real-time control suite): the collector potentials, the suppression bias and the
  dispatch are commanded there, holding the electrode placement near the optimum as the spectrum drifts.
- **Resolves into** the de-risking register KFE-001: the anchor serials cited here (BV-10, MV-SX-01, MV-L1-A3,
  MV-L1-A6, MV-CX-27, MV-CX-04, MV-CX-03, AG-CX-12, HX-19, BR-SXD-01, BR-L2-A37, BU-SX-01, BU-L1-A1) are frozen register
  anchors.

## Breeder and burner
Function-first naming throughout. The burner (Aegis and MetroVolt) is the power machine that recovers its output by
direct conversion; the reference operating point it serves has a net engineering gain Q_E 1.318. The end-plug field is a
wholly separate magnet from the high-field centrepost of the companion compact spherical-tokamak breeder; the two
devices share a design register and a helium-3 economy but not a coil, and this record concerns only the burner's
converter. The breeder (Hyperion) is a separate machine with a fuel mission and makes no net-electricity claim. The
economics of either is reported separately.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community
codes (WarpX on the AMReX framework for the collector gaps and the space-charge limit; the Kronos collector-efficiency
quantiser for the electrode placement and the scope ladder; Quantum ESPRESSO plane-wave density-functional theory for
the electrode formation energy; and a switched transient circuit model of the silicon-carbide dual-active-bridge and the
DC bus for the HVDC-native interface).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546886
- Edition front door: https://www.kronosfusionenergy.com/publications
