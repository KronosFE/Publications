# Related records, KFE-099

This record is the sensing-and-scaling companion to the Kronos 2026 quantum series. It tests three proposals, quantum
machine-learning surrogates, entanglement-enhanced magnetometry, and fault-tolerant quantum solution of the kinetic
equations, against the Hyperion breeder design point and its tandem-mirror burner, and reports where each helps and where
it does not. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control, and a Resource-Honest Quantum Frontier | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-097 | Resource-Honest Quantum Computing for Fusion: Variational Landau-Damping and ADAPT-VQE Alloy Chemistry | cross-cutting | 10.5281/zenodo.24546939 |
| KFE-098 | Quantum Optimization and Reinforcement Learning for Real-Time Plasma Control (QUBO / QAOA) | cross-cutting | 10.5281/zenodo.24546940 |
| KFE-100 | Quantum Algorithms for the Real-Time Control Loop: HHL Equilibrium Reconstruction and State Estimation | cross-cutting | 10.5281/zenodo.24546942 |
| KFE-101 | The Burner Quantum Stack: Entanglement-Enhanced Plug-Field Magnetometry and a Quantum Kinetic Solver | burner | 10.5281/zenodo.24546943 |
| KFE-103 | A Tensor-Network Kinetic Solver for Fusion Transport | cross-cutting | 10.5281/zenodo.24546945 |
| KFE-026 | Quench Detection and NV-Diamond Sensing | breeder | 10.5281/zenodo.24546816 |
| KFE-011 | Negative-Triangularity Turbulence Suppression in a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546759 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (BR-SX-07, BR-SX-08, KX-L1-A16,
  KX-L1-A17, KX-L1-A18, KX-L1-A22, KX-L3-A1 through KX-L3-A7) are frozen register anchors.
- **Deepens** KFE-007 (the AI and quantum-computing survey): this paper is the quantitative sensing-and-scaling study of
  the resource-honest quantum frontier that survey frames.
- **Companions** KFE-097 (resource-honest variational computing): the variational-chemistry side of Front A and the
  materials variational eigensolver of Section 8 are developed in full there.
- **Shares** the QAOA / QUBO design row with KFE-098 (quantum optimisation and reinforcement learning), which analyses it
  at length; the fleet-Grover QUBO verdict here is the resource-honest counterpart.
- **Is paralleled by** KFE-100 (quantum algorithms for the real-time control loop): the Harrow-Hassidim-Lloyd equilibrium
  linear solve of Front C is the control-loop subject there.
- **Has its burner counterpart in** KFE-101 (the burner quantum stack): the entanglement-enhanced magnetometry analysis
  for the distinct 26.49 T plug field, carried there and never conflated with the 16.84 T centrepost.
- **Hands the kinetic compression to** KFE-103 (the tensor-network kinetic solver): the classical matrix-product-state
  route of Section 8, developed in depth.
- **Draws its NV lineage from** KFE-026 (quench detection and NV-diamond sensing): the in-winding NV-diamond
  quench-precursor channel and its radiation tolerance.
- **Targets the classical baseline of** KFE-011 (negative-triangularity confinement): the nonlinear gyrokinetics result
  the quantum kinetic solver would one day replace, and which runs today on the classical campaign.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the neutron-producing machine whose magnets this sensing
chain serves: a fuel mission, with a gain Q 3.076 and fusion power P_fus 85.04 MW that are the fusion performance, and no
net-electricity claim. The burner (Aegis and MetroVolt) is a separate machine that carries the net-electric story. The
breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are wholly separate magnets; the two devices share a
design register but not a coil, and the sensing budgets here are the centrepost's.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-quantum** and re-runs each anchor alongside the standard
community tools: a full statevector emulation of the fidelity kernel; an analytic quantum-Fisher-information and NV
shot-noise sensing model with the entanglement-knee locator; a pure recomputation of the surface-code and Grover resource
ledger; a statevector variational eigensolver and its adaptive ansatz; and a matrix-product-state kinetic solver.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546941
- Edition front door: https://www.kronosfusionenergy.com/publications
