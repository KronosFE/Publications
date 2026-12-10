# Related records, KFE-101

This record poses the two hard real-time problems of the Kronos burner, reading the plug field and solving the burn
kinetics, as a quantum estimation problem and a quantum simulation problem; demonstrates a single-NV magnetometer that
reads the field with orders of margin; measures the entanglement-sensing knee at a normalised noise of 0.1386, below
which every plug diagnostic sits; writes and discretises the bounce-averaged Fokker-Planck burn operator; and gives an
honest logical-qubit and T-count estimate for its quantum kinetic solver that places a useful instance beyond the
fault-tolerant boundary. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control, and a Resource-Honest Quantum Frontier | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-097 | Resource-Honest Quantum Computing for Fusion: Variational Chemistry and Kinetics | cross-cutting | 10.5281/zenodo.24546939 |
| KFE-099 | Quantum Machine-Learning Surrogates, Entanglement-Enhanced Magnetometry and Fault-Tolerant Resource Estimates | cross-cutting | 10.5281/zenodo.24546941 |
| KFE-100 | Quantum Algorithms for the Real-Time Control Loop: HHL Reconstruction, Disruption State-Estimation, Edge Turbulence | cross-cutting | 10.5281/zenodo.24546942 |
| KFE-103 | A Tensor-Network Kinetic Solver for Fusion Transport | cross-cutting | 10.5281/zenodo.24546945 |
| KFE-059 | Tandem-Mirror Design-Space Mapping for a D-3He Burner | burner | 10.5281/zenodo.24546870 |
| KFE-064 | Sloshing-Ion Ambipolar-Potential Formation in a D-3He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546875 |
| KFE-028 | Engineering the 26.49 T Plug Coil of a D-3He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546820 |
| KFE-006 | Direct Energy Conversion for a D-3He Tandem-Mirror Burner | burner | 10.5281/zenodo.24546749 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (KX-L1-A18-BU, KX-L1-A22,
  BR-SX-08, BU-L1-A1, KX-L1-A5-BU, BR-SX-06, KX-L3-A1, KX-L3-A2, BU-QX-01, BU-QX-02) are frozen register anchors.
- **Shares its resource-honest frame with** KFE-007 (AI and quantum computing for fusion): the umbrella study whose
  discipline, gating any quantum component behind a classical baseline it must beat on a pre-registered test, this record
  applies to the burner.
- **Extends** KFE-097 (resource-honest quantum computing for fusion): the breeder-side variational-chemistry and
  kinetics discipline, carried here from the breeder to the burner.
- **Is the companion of** KFE-099 (quantum ML surrogates and entanglement-enhanced magnetometry): the breeder-side
  entanglement magnetometry and fault-tolerant magnetometry resource estimates that share the same accounting.
- **Shares its accounting with** KFE-100 (quantum algorithms for the real-time control loop): the companion that treats
  the linear-algebra primitives (HHL reconstruction, disruption state-estimation, edge-turbulence simulation).
- **Hands the nearer-term route to** KFE-103 (a tensor-network kinetic solver): the matrix-product-state compression that
  captures much of the same state compression without the fault-tolerant overhead.
- **Benchmarks against** KFE-059 (tandem-mirror design-space mapping): the 0-D power balance against WHAM that fixes the
  Q_E = 1.318 operating point the kinetic solver must hold.
- **Uses the plug physics of** KFE-064 (sloshing-ion ambipolar-potential formation): the R = 16 density-ratio / potential
  Pareto that sets phi_i = 248.75 keV.
- **Reads the magnet of** KFE-028 (engineering the 26.49 T plug coil): the structural qualification of the plug magnet
  whose field the diagnostic resolves.
- **Recovers the power of** KFE-006 (direct energy conversion): the direct-conversion efficiency eta = 0.49 in the
  engineering gain.

## Breeder and burner
Function-first naming throughout. The burner is a D-3He tandem magnetic mirror; the engineering gain Q_E = 1.318 is its
recirculation-resolved figure of merit, and the burn is predominantly charged-particle, with a neutron fraction of
5.44 percent. The breeder (Hyperion) has a fuel mission and makes no net-electricity claim; its centrepost (16.84 T) and
the burner plug coil (26.49 T) are two wholly separate magnets, cited together only to keep them distinct.

## Code family
KODEX for this quantum work is published at **https://github.com/KronosFE/kronos-quantum** and re-runs each anchor
alongside the standard community codes: the Kronos Toolkit solve_mirror 0-D power balance and Pastukhov plug closure, the
bounce-averaged Fokker-Planck and RF ray-tracing kinetic solver, the NumPy/SciPy NV ensemble model, the GPU statevector
entanglement-classification and QML gate, and the deterministic Carleman/block-encoding resource harness.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546943
- Edition front door: https://www.kronosfusionenergy.com/publications
