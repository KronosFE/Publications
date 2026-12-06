# Related records, KFE-120

This original record characterizes the Hyperion breeder as a 14.1 MeV DT neutron source for isotope production. It argues, on
established public physics, that the source term (of order 3e19 neutrons per second) follows directly from the public canon
fusion power, that the single 14.1 MeV birth line develops into a full in-vessel spectrum (a sharp 14 MeV peak on a moderated
tail), and that the shape of that spectrum, and its tunability with irradiation position, is what lets the source drive the
high-threshold (n,2n) and (n,3n) reactions a reactor cannot reach. The breeder performance values are public-canon anchors
that resolve in the register; the spectral and reaction physics are cited to the public libraries and literature.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | The Hyperion Breeder: a Compact Spherical-Tokamak Fusion Neutron Source | breeder | 10.5281/zenodo.24546741 |
| KFE-010 | The Medical-Isotope Mission of a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546756 |
| KFE-043 | Neutronics and Activation Twin | breeder | 10.5281/zenodo.24546851 |
| KFE-116 | A Fusion-Neutron-Driven Mo-99 / Tc-99m Production Route from the Hyperion Breeder | breeder | 10.5281/zenodo.24613586 |
| KFE-034 | Nuclear-Data Uncertainty Quantification for the TBR | breeder | 10.5281/zenodo.24546834 |

## How this record relates
- **Is referenced by** the Physics De-Risking Register (KFE-001), which resolves the breeder anchor serials (BR-L1-A1,
  BR-OUT-3) cited here for the fusion power, gain, plasma current and neutron power.
- **Draws on** the Hyperion breeder record (KFE-002) for the compact spherical-tokamak neutron source itself.
- **Serves** the broader medical-isotope mission (KFE-010): this record characterizes the source and spectrum that the
  mission's isotope routes draw on.
- **Is detailed by** the neutronics and activation twin (KFE-043), which characterizes the fast-neutron field a target station
  would occupy; and its nuclear-data uncertainty is quantified in KFE-034.
- **Is referenced by** the molybdenum-99 and technetium-99m route (KFE-116), a worked single-reaction example driven by exactly
  this spectrum: the 100Mo(n,2n)99Mo channel reachable only because the source is a fusion source.

## Public physics sources (cited in the record, not Kronos records)
- DT reaction kinematics: the 17.59 MeV energy release and the 14.1 MeV neutron / 3.5 MeV alpha split.
- H. Brysk, *Fusion neutron energies and spectra*, Plasma Phys. 15, 611 (1973): the birth-line broadening relation.
- ENDF/B-VIII.0, the IRDFF-II dosimetry library, and the FENDL fusion library: the reaction thresholds and cross sections.
- OpenMC with DAGMC: the standard transport stack for an in-vessel spectrum at a conceptual target station.
