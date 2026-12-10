# Related Kronos work, KFE-005

The REBCO superconductor basis is the shared magnet foundation of the Dec 2026 Edition: the breeder and the
burner are built around the same coated conductor, treated as the two distinct devices they are. This index
is mirrored in the paper's interlink web and in `KFE-005_metadata.json` (`relatedIdentifiers`).

## Related publications
| KFE-ID | Title | Product line | DOI |
|--------|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | Register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | Breeder (Hyperion) | 10.5281/zenodo.24546741 |
| KFE-003 | The Aegis Forward-Base Burner | Burner (Aegis) | 10.5281/zenodo.24546742 |
| KFE-004 | The MetroVolt Data-Center Burner | Burner (MetroVolt) | 10.5281/zenodo.24546743 |
| KFE-023 | Centrepost and Magnet Integrity | Breeder (deep dive) | 10.5281/zenodo.24546813 |
| KFE-024 | REBCO Conductor Materials Under Irradiation | Breeder (deep dive) | 10.5281/zenodo.24546814 |

## Where this sits (the 115-graph)
KFE-005 is the magnet-basis node. The register (KFE-001) is the hub every gate serial resolves to; the host
machines (KFE-002 breeder, KFE-003/004 burners) depend on this magnet; and the centrepost-integrity (KFE-023)
and conductor-irradiation (KFE-024) papers are the deep dives this basis opens onto. The corpus reads as one
connected evidence graph rather than isolated files.

## De-risking closure gates this record underpins
- **Plug-coil structural qualification** (BU-L1-A2): retired by qualification, finite-element stress ratio 0.66.
- **Graded pre-compression winding** (SC-BR-4): the per-turn pre-load that flattens the Lorentz strain.
- **Centrepost neutron damage and life** (BR-L1-A13): the 0.58 full-power-year cartridge.
- **Radiation-tolerant conductor** (BR-L2-A36): the un-doped-tape rule in a fusion neutron field.
- **Magnet digital-twin and quench-precursor detection** (KX-L1-A15, KX-L1-A20, KX-L1-A22).

## Persistent-ID spine
- **DOI:** 10.5281/zenodo.24546746 (Zenodo, v2) · supersedes 10.5281/zenodo.22645697 · 10.7910/DVN/QCVFEQ (Harvard Dataverse)
- **ORCID:** 0000-0003-0395-1752 (P. I. Ford)
- **Code:** https://github.com/KronosFE/kronos-ml (KODEX)
- **Canonical page:** https://www.kronosfusionenergy.com/publications/magnets.html
