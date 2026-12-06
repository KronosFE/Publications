# Related records, KFE-025

This record is the first-principles conductor-materials layer of the breeder centrepost-lifetime case. The
consumable REBCO centrepost carries the machine's peak field in its harshest neutron environment, so the conductor's
irradiation lifetime is the governing lifetime term; this paper supplies its physical content, from electronic
structure up to a break-even fluence. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-005 | The REBCO High-Field Superconductor Basis | breeder | 10.5281/zenodo.24546746 |
| KFE-023 | The Consumable Centrepost: Coil Integrity and Quench | breeder | 10.5281/zenodo.24546813 |
| KFE-033 | The Centrepost Life-Limiter: Fluence, dpa and Shielding | breeder | 10.5281/zenodo.24546831 |
| KFE-024 | REBCO Conductor and Stabilizer Materials Under Irradiation | breeder | 10.5281/zenodo.24546814 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |

(DOIs are the Dec 2026 Edition v2 records; all are allocated in the edition's version map.)

## How this record connects
- **Sits inside** KFE-005 (the REBCO high-field superconductor basis): that paper develops the conductor, winding
  and field envelope for the centrepost and the burner plug, and it is where the end-of-life in-field-margin trade
  and the full load-line and qualification lots live. This paper resolves the radiation-tolerance metric and its
  mechanism and hands the in-field-margin reconciliation back to that basis.
- **Is required by** KFE-023 (the consumable-centrepost coil-integrity case): that paper establishes that the column
  is structurally sound with a large margin and thermally stable, so the neutron budget of the conductor, not stress
  or quench, is the binding lifetime term. This paper supplies the first-principles content of that budget.
- **Consumes the flux set by** KFE-033 (the centrepost life-limiter): the fast-fluence, dpa and shielding neutronics
  of that paper set the mean centrepost flux, and the break-even fluence here divided by that flux is the centrepost
  life and swap cadence.
- **Shares its rule with** KFE-024 (REBCO conductor and stabilizer materials under irradiation): the un-doped-tape
  rule stated here for the break-even-fluence metric is developed in the broader stabilizer context there.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-SX-04, BOM-03, BR-SX-12,
  BR-SX-02, BR-L1-A12, and the staged BR-SXD-03) are frozen register anchors.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (OpenMC with the DAGMC bridge on FENDL-3.2 for neutron transport and the recoil spectrum, LAMMPS
with a machine-learned interatomic potential and an NRT/arc-dpa model for the displacement cascades and the
sublattice partition, Quantum ESPRESSO DFT+U for the pristine anchor and the chain-oxygen-vacancy energetics, and a
Monte-Carlo composition screen for the break-even fluences).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546815
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
