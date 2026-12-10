# Related records, KFE-100

This record is the control-loop-scoped quantum-algorithm treatment for the Hyperion breeder: a designed stack of four
real-time quantum algorithms, each written as a formal problem and placed against the classical frontier through an
explicit advantage inequality, together with the one measured characterization (the quantum-ML surrogate, which shows no
advantage) and the fault-tolerant resource estimates for the three solver-class designs. Every anchor carries a serial
that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-016 | Disruptions, Runaway-Electron Avalanche and the Case for Shattered-Pellet Mitigation | breeder | 10.5281/zenodo.24546766 |
| KFE-026 | Quench Detection and NV-Diamond Sensing | breeder | 10.5281/zenodo.24546816 |
| KFE-078 | Sub-Millisecond Neural Equilibrium Reconstruction Robust to Sensor Dropout | breeder | 10.5281/zenodo.24546903 |
| KFE-080 | Four Coupled Digital Twins for a Compact Spherical-Tokamak Breeder | cross-cutting | 10.5281/zenodo.24546907 |
| KFE-097 | Resource-Honest Quantum Computing for Fusion: Landau-Damping Emulation and ADAPT-VQE | cross-cutting | 10.5281/zenodo.24546939 |
| KFE-098 | Quantum Optimization and Reinforcement Learning for Real-Time Plasma Control | cross-cutting | 10.5281/zenodo.24546940 |
| KFE-099 | Quantum Machine-Learning Surrogates, Entanglement-Enhanced Magnetometry and Fault-Tolerant Resource Estimates | cross-cutting | 10.5281/zenodo.24546941 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (BR-QX-01, BR-QX-03, BR-QX-05,
  BR-QX-06, BR-SX-08, KX-L3-A1, KX-L3-A2, KX-L3-A6, KX-L3-A7, KX-L1-A22, KX-L1-A16) are frozen register anchors.
- **Extends** KFE-007 (AI and quantum-control foundation): the AI-and-quantum programme whose revised architecture
  records the equilibrium T-gate budget and the quantum-inspired tensor-network accelerator.
- **Is judged against** KFE-078 (sub-millisecond neural equilibrium reconstruction): the classical surrogate that
  reconstructs the flux in control latency, which the HHL route must beat and does not.
- **Feeds** KFE-016 (disruptions and runaway electrons): the always-armed shattered-pellet mitigation floor that the
  disruption state-estimator would feed, not replace.
- **Depends on** KFE-026 (quench detection and NV-diamond sensing): the demonstrated in-winding NV-diamond sensor, the
  productive near-term quantum contribution to the loop (a sensor, not a solver).
- **Sits inside** KFE-080 (four coupled digital twins): the shadow architecture and the twin-admission criteria the
  advantage inequality mirrors.
- **Is paralleled by** KFE-097 (resource-honest quantum computing for fusion): the ADAPT-VQE and Landau-damping
  companion, which likewise shows no measured advantage.
- **Is paralleled by** KFE-098 (quantum optimization and reinforcement learning): the QUBO / QAOA actuator-scheduling
  companion, without claimed advantage.
- **Is paralleled by** KFE-099 (quantum-ML surrogates and entanglement-enhanced magnetometry): the companion that sets
  the entanglement-enhanced sensing threshold (noise threshold about 0.14) all Kronos diagnostics sit below.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the machine this control loop serves: a fuel mission, with a
gain Q 3.076 and fusion power P_fus 85.04 MW that are the fusion performance the control stack holds, and no
net-electricity claim. The burner (Aegis and MetroVolt) is a separate machine that carries the net-electric story. The
breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are wholly separate magnets; the two devices share a
design register but not a coil.

## Code family
KODEX (quantum) is published at **https://github.com/KronosFE/kronos-quantum** and re-runs each anchor alongside the
standard community tooling: a GPU state-vector emulation of the feature-map circuits for the quantum-ML characterization;
a fault-tolerant resource estimator for the logical-qubit and gate budgets; and the classical and quantum-inspired
baselines (a free-boundary Grad-Shafranov solver, the CGYRO gyrokinetic operator, and a matrix-product-state kinetic
solver) that define the frontier the quantum routes are judged against.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546942
- Edition front door: https://www.kronosfusionenergy.com/publications
