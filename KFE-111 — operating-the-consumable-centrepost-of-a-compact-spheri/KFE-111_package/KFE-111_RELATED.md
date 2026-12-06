# Related records, KFE-111

This record is the **operations** layer of the consumable-centrepost case. Companion work establishes the physics of the
demountable architecture and the fluence law that sets its replacement cadence; this paper answers whether the swap is fast
enough, infrequent enough, and geometrically feasible. Every anchor carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-023 | The Consumable Centrepost: Coverage-versus-Protection Neutronics, Coil Integrity, and Fused Quench Detection | breeder | 10.5281/zenodo.24546813 |
| KFE-033 | The Centrepost Life-Limiter: Fast-Fluence, dpa and Shielding Setting the Cartridge-Replacement Cadence | breeder | 10.5281/zenodo.24546831 |
| KFE-092 | Prognostics and Remaining-Useful-Life Estimation for the Consumable Centrepost | breeder | 10.5281/zenodo.24546927 |
| KFE-025 | First-Principles Radiation Tolerance of Centrepost REBCO | breeder | 10.5281/zenodo.24546815 |
| KFE-050 | First-Wall Thermomechanics and Fatigue Life of Plasma-Facing Components | breeder | 10.5281/zenodo.24546859 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1 deposits.)

## How this record connects
- **Builds on** KFE-023 (the consumable centrepost): that companion establishes the physics case for the demountable architecture,
  the coverage-versus-protection neutronics, coil integrity and fused quench detection; this record takes that architecture as
  given and quantifies operating it. The in-winding quench-precursor neutron-tolerance qualification carried here as an open item
  is tracked there.
- **Is driven by** KFE-033 (the centrepost life-limiter): the fast-fluence and shielding law that sets the cartridge-replacement
  cadence, including the effective attenuation length, is quantified there; this record consumes that cadence as the cartridge
  neutron life L in the availability law.
- **Feeds from** KFE-092 (centrepost prognostics and remaining-useful-life): the dual-channel fluence-driven prognostic that
  schedules each cartridge replacement supplies the per-unit swap timing that this fleet model staggers.
- **References** KFE-025 (centrepost REBCO radiation tolerance): the first-principles fast-fluence limit on the REBCO critical
  current is the physical threshold that fixes cartridge life and therefore the swap cadence.
- **Is the magnet twin of** KFE-050 (first-wall thermomechanics and fatigue): the same scheduled-replacement, demount-remate logic
  governs both the first wall and the centrepost; the demountable-joint fatigue and the 200-mate duty are developed there, and the
  centrepost joint remake to the contact-pressure requirement is on this operations critical path.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (BR-SX-18, BR-SX-16, BR-SX-12, BR-SXD-06) are
  frozen register anchors.

The full time-domain fleet-availability Monte-Carlo (capacity factor and RAMI across the four-unit fleet) and the admissible
operating-window synthesis (the origin of the mid-current window as a source-strength versus centrepost-life trade) are reported
separately in the Kronos 2026 series and are referenced in prose here without live links until they are rebuilt to this edition;
the steady-state fleet results the analytic model here reproduces are theirs.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard community codes
(OpenMC on ENDF/B-VIII.0 for the inboard fast-fluence and dpa fields that set the cartridge life; a three-dimensional
finite-element model for the centrepost structural, self-field-pressure and quench budgets; a lumped-capacitance stiff-ODE
cooldown model with a Debye specific heat and a Carnot-bounded refrigerator lift for the thermal leg; and an event-driven fleet
Monte-Carlo that cross-checks the closed-form availability and supplies the capacity-factor spread).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546959
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
