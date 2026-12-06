# Related records, KFE-033

This record is the fast-fluence and displacement-damage life-limiter of the breeder centrepost. It sits at the hub of
a cluster of companion results that share the frozen design point and neutronics basis: the centrepost-integrity
overview it deepens, the first-principles REBCO radiation-tolerance study that fixes its fluence ceiling, the register
that resolves its gate serials, the platform whose design point it governs, and the operating-window and
swap-logistics studies that consume the current window and the replacement cadence it derives. Every anchor carries a
gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-023 | The Consumable Centrepost: Coverage-versus-Protection Neutronics, Coil Integrity, and Fused Quench Detection | breeder | 10.5281/zenodo.24546813 |
| KFE-025 | First-Principles Radiation Tolerance of Centrepost REBCO | breeder | 10.5281/zenodo.24546815 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-107 | Lifetime-Constrained Operating-Window Synthesis | breeder | 10.5281/zenodo.24546951 |
| KFE-111 | Operating the Consumable Centrepost: Swap Logistics and Fleet RAMI | breeder | 10.5281/zenodo.24546959 |

## How this record connects
- **Deepens** KFE-023 (the consumable centrepost: coverage-versus-protection neutronics, coil integrity, and fused
  quench detection): the cartridge-replacement cadence that the overview carries as a Fischer-threshold life is
  developed here in full, from the fast-fluence transport and the NRT / arc-dpa damage model.
- **Takes its fluence ceiling from** KFE-025 (first-principles radiation tolerance of centrepost REBCO): the retirement
  fluence 3.9e22 n/m2 (un-doped break-even 5.64e22) is set there by DFT+U and YBCO displacement-cascade molecular
  dynamics, and is the single dominant physics uncertainty on the cadence.
- **Resolves into** the de-risking register KFE-001: the serials cited here (BR-L1-A13b, BR-L1-A13, BR-SX-02, BR-SX-04,
  BR-L2-A24, SC-BR-2, BOM-01, KX-L1-A21, BR-SX-16, BR-SX-12, BR-SX-18, BR-SX-13, BR-SXD-06, BR-L1-A12) are frozen
  register anchors.
- **Governs the centrepost life of** KFE-002 (Hyperion as a strategic-materials platform): the 45 cm inboard standoff,
  the neutronics basis, and the frozen design point are the platform's; this record sets how long its most
  lifetime-critical component survives.
- **Feeds** KFE-107 (operating-window synthesis): the admissible current window [8.78, 9.66] MA and the
  source-strength-versus-life trade developed here are consumed in the lifetime-constrained operating-window synthesis.
- **Feeds** KFE-111 (operating the consumable centrepost: swap logistics and fleet RAMI): the replacement cadence
  (~4.5 to 4.9 swaps/fpy) and the swap-limited availability derived here are consumed by the demountable-cartridge
  swap logistics and the fleet-level time-domain availability model.

A careful distinction is kept throughout: the breeder centrepost governs at 16.84 T and is a distinct device from the
separate 26.49 T burner plug coil, which is treated in its own companion and must never be conflated with the breeder
centrepost.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (OpenMC 0.15.3 on ENDF/B-VIII.0 for the fixed-source transport and the net-TBR shield trade; NJOY
HEATR, reaction MT=444, for the damage-energy cross-section with the Norgett-Robinson-Torrens number; SPECTRA-PKA into
LAMMPS for the displacement cascades that fix the arc-dpa efficiency; first-principles DFT+U and YBCO cascade molecular
dynamics for the REBCO fast-fluence ceiling).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546831
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
