# Related records, KFE-030

This record is the cold-mass cryogenics layer of the breeder magnet case. It decides, before any plasma physics,
whether the centrepost current can be carried at all: a fully-resistive post would dissipate about 282 MW, which is why the post is superconducting, and a fully
superconducting REBCO post reduces the burden to a cryogenic load that a staged refrigeration plant can service. The
conductor and winding it holds at temperature are set by the REBCO basis paper, the nuclear-heating flux field and
quench detection by the consumable-centrepost companion, and the 316LN jacket it protects by the vessel-mechanics
paper. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-005 | The REBCO High-Field Superconductor Basis: Conductor, Winding, and the Field Envelope | magnet basis | 10.5281/zenodo.24546746 |
| KFE-023 | The Consumable Centrepost: Coverage-versus-Protection Neutronics, Coil Integrity, and Fused Quench Detection | breeder | 10.5281/zenodo.24546813 |
| KFE-029 | Vacuum-Vessel and Support Structural Mechanics Under Electromagnetic, Halo-Current, and Seismic Loads | breeder | 10.5281/zenodo.24546821 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |

(DOIs are the Dec 2026 Edition records. Further companions referenced in the paper, the centrepost life-limiter
KFE-033, the CAD-faithful neutronics KFE-032, the balance-of-plant KFE-109, and the digital twins KFE-080, carry
their own Dec 2026 Edition records.)

## How this record connects
- **Cools the conductor of** KFE-005 (the REBCO high-field superconductor basis): the engineering current density,
  winding and field envelope of that paper are what this cold mass must hold at 4.5 K, and the move from a resistive
  to a superconducting centrepost is what makes the whole budget tractable.
- **Takes its nuclear-heating flux field from** KFE-023 (the consumable centrepost): the fast-neutron and gamma
  fluxes that set the dominant cold-mass load, and the fused quench-detection chain, are developed there; the
  three-dimensional heating map is the one open item (BR-CX-23) of this budget.
- **Protects the jacket of** KFE-029 (vacuum-vessel and support structural mechanics): the 316LN jacket whose
  leak-before-break integrity closes here (QS-16) carries the structural loads treated in full in that companion.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-CX-22, BR-CX-23, QS-01, QS-02,
  QS-03, QS-04, QS-07, QS-09, QS-11, QS-13, QS-16, BR-L1-A12) are frozen register anchors.
- **Underpins** KFE-002 (the breeder platform): whether the machine can be built at all is decided by whether the
  centrepost current can be carried through the tightest radius, which is the question this record answers.

## Two distinct magnets
The cold-mass case here is for the breeder (Hyperion) centrepost at 16.84 T. It should not be conflated with the
D-3He tandem-mirror burner's plug coil at 26.49 T, which is a distinct magnet in a distinct device with its own
quench-margin and structural analysis; the two are correctly separated throughout the register and named by function.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (OpenMC for the three-dimensional neutron and photon transport, a finite-element thermal,
electromagnetic and structural solver for the conduction integral and the stresses, a coupled quench and
dump-circuit integration, a homogeneous-equilibrium helium blowdown against a tabulated equation of state, and a
reduced-order refrigeration model).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546824
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
