# Related records, KFE-008

The integrated platform overview is where the breeder's outputs meet the burner's demand. It assembles the
foundational Kronos papers into one architecture: the breeder makes the strategic materials, the burner makes
the power, the two share a REBCO magnet basis and a control architecture, and the helium-3 flywheel couples
them without closing between them. Its gate serials resolve in the Physics De-Risking Register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-002 | Hyperion as a Strategic-Materials Platform | breeder | 10.5281/zenodo.24546741 |
| KFE-003 | The Aegis Forward-Base Burner | burner | 10.5281/zenodo.24546742 |
| KFE-004 | The MetroVolt Data-Center Burner | burner | 10.5281/zenodo.24546743 |
| KFE-005 | The REBCO High-Field Superconductor Basis | cross-cutting | 10.5281/zenodo.24546746 |
| KFE-006 | Direct Energy Conversion | burner | 10.5281/zenodo.24546749 |
| KFE-007 | AI and Quantum Computing for Fusion | cross-cutting | 10.5281/zenodo.24546750 |

## How this record connects
- **Builds on** the breeder KFE-002 (the compact spherical tokamak and its 16.84 T centrepost), the burners
  KFE-003 (Aegis) and KFE-004 (MetroVolt), the REBCO magnet basis KFE-005 (the two distinct coils), the direct
  converter KFE-006 (the burner power train, eta_DEC = 0.49), and the shared AI and quantum control
  architecture KFE-007. Every anchor here carries a register gate serial from KFE-001.
- **Central contribution** is the helium-3 flywheel: surplus tritium is banked and decays to He-3 with a
  12.32-year half-life, so the strategic co-product is released only over an e-folding time of 17.8 years, and
  the deuterium-helium-3 loop does not close indigenously at burner scale (45 to 192 breeders per burner).
  Burner-scale He-3 is lunar-gated by canon.
- **Supports the closure gates** BR-OUT-1 (tritium self-sufficiency and export), BR-OUT-2 (helium-3 domestic
  flow), BR-OUT-4 (indigenous fuel-loop coupling, assessed at fleet scale), BU-L1-A1 (burner 0-D power
  balance), KX-L1-A21-BU (plug operating window), KX-L1-A5-BU (burner 40,000-sample Monte-Carlo), and
  MV-L1-A1 (MetroVolt load-following).

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-ml** and re-runs each anchor alongside the
standard community codes (CGYRO, TGYRO, TGLF, OpenMC with ENDF/B-VIII.0, DAGMC, a REBCO critical-surface
magnet model, and a WHAM-benchmarked mirror balance).

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546751
- Harvard Dataverse mirror: https://doi.org/10.7910/DVN/QCVFEQ
- Edition front door: https://www.kronosfusionenergy.com/publications
