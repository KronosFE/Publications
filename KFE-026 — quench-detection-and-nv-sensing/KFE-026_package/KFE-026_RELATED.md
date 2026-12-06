# Related records, KFE-026

This record is the magnet-protection layer of the breeder magnet case. The no-insulation REBCO magnets whose
conductor, winding, and field envelope are set in the companion magnet-basis paper are protected here by a fused
detector that reads the quench early and locally, before the terminal voltage rises. The result underpins the
magnet-integrity case for the breeder platform, resolves its gate serials in the register, and draws its
model-fusion backup channel from the graph-neural-network reconstructor of the AI and quantum paper. Every anchor
carries a gate serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-005 | The REBCO High-Field Superconductor Basis | cross-cutting (magnet basis) | 10.5281/zenodo.24546746 |
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-008 | The Kronos Strategic-Materials Platform | integrated platform | 10.5281/zenodo.24546751 |
| KFE-007 | AI and Quantum Computing for Fusion | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |

(DOIs for v2-built siblings are the Dec 2026 Edition records; companions not yet rebuilt point to their live v1
deposits.)

## How this record connects
- **Protects the magnets of** KFE-005 (the REBCO high-field superconductor basis): the conductor, winding, and
  field envelope of the breeder centrepost (16.84 T) and the burner plug (26.49 T) are the magnets this detector
  reads, and this paper models each on its own critical surface, never conflating the two fields.
- **Resolves into** the de-risking register KFE-001: the gate serials cited here (KX-L1-A20 fused detector,
  KX-L1-A22 NV sensor, KX-L1-A15 two-magnet margin, KX-L1-A12 GNN reconstructor, KFE-CF-SH-037 NV retention, and
  register item 36 for the MIITs lead) are frozen register anchors.
- **Draws its backup channel from** KFE-007 (AI and quantum computing for fusion): the graph-neural-network state
  reconstructor that supplies the model-fusion backup, and the entanglement-enhanced magnetometry roadmap the
  dual-mode NV readout points toward.
- **Sits inside** KFE-008 (the Kronos strategic-materials platform): the detector is the reduced-to-practice
  magnet-protection subsystem of the four-twin control stack described there.
- **Underpins** KFE-002 (the Hyperion breeder platform): a machine whose first wall must breed fuel and survive
  14 MeV neutrons is served by reading its magnet quench early and locally, before the terminal voltage would
  otherwise rise.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community methods (the vectorised detection Monte-Carlo and matched-filter/ROC engine for the detector, the
double-precision NV sensor model, the coil critical-surface load line for the two-magnet margin, the
graph-neural-network state reconstructor for the model-fusion backup, and OpenMC/DAGMC for the in-winding
neutronics).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546816
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
