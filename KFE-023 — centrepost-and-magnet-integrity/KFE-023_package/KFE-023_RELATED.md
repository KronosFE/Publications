# Related records, KFE-023

This record is the centrepost-integrity layer of the breeder design case. It sits at the hub of a cluster of
companion results that share the frozen design point and neutronics basis: the platform the centrepost lives in,
the register that resolves its gate serials, the deeper fluence and displacement-damage life-limiter that sets the
replacement cadence, the dedicated fused NV-diamond quench-detection and sensor-tolerance study, and the
demountable-cartridge swap-logistics and fleet-RAMI model. Every anchor carries a gate serial that resolves in the
register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| 2.1x | The Centrepost Life-Limiter: Fast-Fluence, dpa, and Shielding | breeder | 10.5281/zenodo.24546831 |
| 2.1x | Fused Strain-Rate and Magnetization Quench Detection with NV-Diamond Sensing | breeder | 10.5281/zenodo.24546816 |
| 2.104 | Operating the Consumable Centrepost: Swap Logistics and Fleet RAMI | breeder | 10.5281/zenodo.24546959 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Shares the platform of** KFE-002 (Hyperion as a strategic-materials platform): the 72 cm inboard column, the
  neutronics basis, and the frozen design point are the platform's; this record is the integrity analysis of its
  most lifetime-critical component.
- **Resolves into** the de-risking register KFE-001: the neutronics serials cited here (BR-L1-A13b, BR-L1-A5,
  BR-L1-A13, BR-L1-A12) are frozen register anchors; the coil, quench, and availability sub-analyses are gates 02
  to 04 of the same centrepost-integrity line.
- **Is summarized by, and deepened in,** the centrepost life-limiter (fast-fluence, dpa, and shielding): the
  cartridge-replacement cadence that this record carries as the Fischer-threshold life is developed in full there.
- **Hands its quench channel to** the dedicated fused NV-diamond quench-detection study: the in-winding NV sensor
  specification and its neutron functional-life margin (39x over one cartridge life) are developed there, and the
  open NV neutron-tolerance study is the follow-on that closes the one open engineering item.
- **Hands its swap cadence to** the operating / swap-logistics and fleet-RAMI study: the demountable-cartridge swap
  logistics and the fleet-level time-domain availability across a multi-unit breeder fleet are developed there; the
  plant-level availability here (0.5825 to 0.6477) is its single-unit counterpart.

A careful distinction is kept throughout: the breeder centrepost governs at 16.84 T and is a distinct device from
the separate 26.49 T burner plug coil, which is treated in its own companion and must never be conflated with the
breeder centrepost.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (OpenMC on the FENDL-3.2 library with ENDF/B-VIII.0 cross-checks and MAGIC weight windows for the
neutronics, a wedged-sector finite-element model verified against the closed-form Lame bound for the coil, the
adiabatic hot-spot integral for the MIITs budget, the quadrature fusion of the strain-rate and magnetization
channels for the detector, and a time-domain RAMI renewal model for the plant availability).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546813
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
