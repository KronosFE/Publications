# Related records, KFE-007

The computation and control program is the shared autonomy layer the whole Kronos line depends on. Its gate
serials resolve in the Physics De-Risking Register; it certifies the control of both machines and sharpens the
magnet diagnostics the magnets paper develops.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-003 | The Aegis Forward-Base Burner | burner | 10.5281/zenodo.24546742 |
| KFE-004 | The MetroVolt Data-Center Burner | burner | 10.5281/zenodo.24546743 |
| KFE-005 | The REBCO High-Field Superconductor Basis | cross-cutting | 10.5281/zenodo.24546746 |

## How this record connects
- **Verifies against** KFE-002 (the breeder's frozen canonical anchors, Q = 3.076 at 85.04 MW, which the flux
  surrogate recovers as 2.998) and the de-risking register KFE-001 (every gate here carries a register serial).
- **Certifies the control of** the burners KFE-003 (Aegis) and KFE-004 (MetroVolt): one control architecture
  spans both machines by treating the plant model as a parameter, not a rewrite.
- **Sharpens** the magnet diagnostics of KFE-005 (REBCO high-field conductor): the fused strain-rate plus
  magnetization quench precursor and the in-winding NV-diamond quantum-sensing state estimator act on the
  magnet whose conductor basis that paper sets.
- **Supports the closure gates** KX-L1-A13 (certified closed-loop control), KX-L1-A11 (physics-informed
  equilibrium surrogate), KX-L1-A20 (fused quench-precursor detector), and KX-L3-A6 (fault-tolerant resource
  estimates).

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the standard
community codes (FreeGS / FreeGSNKE, CGYRO, TGYRO, NEO, ASCOT5, OpenMC, a NIMROD-verified disruption basis,
and the QAOA, VQE, and ADAPT-VQE quantum methods).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546750
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
