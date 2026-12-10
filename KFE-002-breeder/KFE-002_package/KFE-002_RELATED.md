# Related records, KFE-002

Hyperion the breeder is the fuel source the whole Kronos line depends on. Its gate serials resolve in the
Physics De-Risking Register; it feeds the two burners with helium-3 at fleet scale and shares the high-field
magnet and direct-energy-conversion basis.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-003 | The Aegis Forward-Base Burner | burner | 10.5281/zenodo.24546742 |
| KFE-004 | The MetroVolt Data-Center Burner | burner | 10.5281/zenodo.24546743 |
| KFE-005 | The REBCO High-Field Superconductor Basis | cross-cutting | 10.5281/zenodo.24546746 |
| KFE-006 | Direct Energy Conversion | cross-cutting | 10.5281/zenodo.24546749 |

## How this record connects
- **Builds on** KFE-005 (the REBCO high-field conductor basis behind the 16.84 T centrepost) and the
  de-risking register KFE-001 (every anchor here carries a register gate serial).
- **Feeds into** the burners KFE-003 (Aegis) and KFE-004 (MetroVolt): the breeder is the indigenous source
  of helium-3, though the deuterium-helium-3 loop does not close indigenously at burner scale and is
  lunar-gated by canon.
- **Supports the closure gates** BR-OUT-1 (tritium self-sufficiency and export), BR-OUT-2 (helium-3 domestic
  flow), BR-OUT-3 (14 MeV neutron source), and BR-OUT-4 (closed fuel loop).

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the
standard community codes (CGYRO, TGYRO, TGLF, NEO, FreeGS/FreeGSNKE, ASCOT5, OpenMC with ENDF/B-VIII.0,
DAGMC, and a NIMROD-verified disruption basis).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546741
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
