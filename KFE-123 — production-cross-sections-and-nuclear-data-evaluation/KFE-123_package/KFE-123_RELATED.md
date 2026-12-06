# Related records, KFE-123

This original record is the nuclear-data foundation under the fusion-neutron isotope routes. It sets out, on established public
data, how the production cross sections for the key (n,2n), (n,p) and (n,gamma) channels are selected from the public evaluated
libraries, benchmarked against EXFOR and the IAEA standards, and spectrum-averaged for a 14.1 MeV field. This edition reports the
ENDF/B-VIII.0 values for the eight fast channels; the intercomparison with the other libraries is the next step. The breeder
performance values are public-canon anchors that resolve in the register; the cross sections are cited to ENDF/B-VIII.0.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | The Hyperion Breeder: a Compact Spherical-Tokamak Fusion Neutron Source | breeder | 10.5281/zenodo.24546741 |
| KFE-010 | The Medical-Isotope Mission of a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546756 |
| KFE-116 | A Fusion-Neutron-Driven Mo-99 / Tc-99m Production Route from the Hyperion Breeder | breeder | 10.5281/zenodo.24613586 |
| KFE-034 | Nuclear-Data Uncertainty Quantification for the TBR | breeder | 10.5281/zenodo.24546834 |
| KFE-043 | Neutronics and Activation Twin | breeder | 10.5281/zenodo.24546851 |

## How this record relates
- **Is referenced by** the Physics De-Risking Register (KFE-001), which resolves the breeder anchor serials (BR-L1-A1, BR-OUT-3)
  cited here for the fusion power, gain, plasma current and neutron power.
- **Draws on** the Hyperion breeder record (KFE-002) for the compact spherical-tokamak neutron source whose 14.1 MeV spectrum
  opens these channels.
- **Underpins** the broader medical-isotope mission (KFE-010): this record is the data layer under the mission's production
  estimates.
- **Is referenced by** the molybdenum-99 production route (KFE-116), which consumes the 100Mo(n,2n)99Mo cross section reported here
  (1.49 b at 14.1 MeV in ENDF/B-VIII.0).
- **Shares methods with** the nuclear-data uncertainty quantification companion (KFE-034), which treats covariances and propagated
  uncertainty in the tritium-breeding context.
- **Sits alongside** the neutronics and activation twin (KFE-043), which characterises the fast-neutron field a target station
  would see.

## Public nuclear-data sources (cited in the record, not Kronos records)
- ENDF/B-VIII.0: the evaluated (n,2n), (n,p) and (n,alpha) excitation functions read for this edition (NNDC, https://www.nndc.bnl.gov/endf-b8.0/).
- TENDL-2021, JEFF-3.3, JENDL-5: the further general-purpose libraries for the planned intercomparison (next step).
- IRDFF-II: the IAEA dosimetry and fusion file for neutron metrology, with validated covariances, for the best-measured reactions (next step).
- EXFOR: the experimental measurement database the evaluations are to be benchmarked against (next step).
- IAEA neutron cross-section standards: the 27Al(n,alpha)24Na 14 MeV reference and the other primary standards.
- IAEA Technical Reports Series No. 473 and the charged-particle / medical-isotope evaluations: the production-route context.
