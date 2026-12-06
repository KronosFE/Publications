# Related records, KFE-098

This record gives a from-first-principles derivation of the three governing breeder optimization problems as QUBOs,
culminating in the control-relevant coil-current / actuator-scheduling QUBO built on the linearized free-boundary
equilibrium shape-response Jacobian, maps each to a depth-three QAOA ansatz and a Durr-Hoyer Grover minimum-finder,
reports a pre-registered negative on quantum advantage against strong classical baselines, and places variational
quantum reinforcement learning for shape and vertical-position control on a benchmark-gated schedule inside a
control-barrier-certified safe set. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control, and a Resource-Honest Quantum Frontier | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-027 | Poloidal-Field Coil Set and Equilibrium-Current Optimization for a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546819 |
| KFE-076 | A Certified Control-Barrier Safety Filter for Fusion Control | cross-cutting | 10.5281/zenodo.24546899 |
| KFE-077 | Maturity-Gated Actuation Authority | cross-cutting | 10.5281/zenodo.24546902 |
| KFE-082 | A Real-Time Control Suite for a Compact Negative-Triangularity Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546910 |
| KFE-088 | Safe Reinforcement Learning from Operator Feedback for Fusion Control | cross-cutting | 10.5281/zenodo.24546920 |
| KFE-094 | A Real-Time Optimization Backbone for Fusion Plasma Control | cross-cutting | 10.5281/zenodo.24546929 |
| KFE-097 | Resource-Honest Quantum Computing for Fusion: Variational Landau-Damping Emulation and ADAPT-VQE Chemistry | cross-cutting | 10.5281/zenodo.24546939 |
| KFE-100 | Quantum Algorithms for the Real-Time Control Loop: HHL Reconstruction, Disruption State-Estimation, Edge Turbulence | cross-cutting | 10.5281/zenodo.24546942 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (BR-SX-06, BR-QX-02, BR-QX-04,
  KX-L3-A3, KX-L3-A6, KX-L3-A7, KX-L1-A21) are frozen register anchors.
- **Shares its resource-honest frame with** KFE-007 (AI and quantum computing for fusion): the umbrella study whose
  discipline, holding quantum optimization to the same evidentiary bar as any other subsystem, this paper applies to
  the control-critical combinatorial problems.
- **Is a sister to** KFE-097 (resource-honest quantum computing: variational chemistry and kinetics): the same
  resource-honest posture applied to the variational-chemistry and kinetics side of the frontier.
- **Is complemented by** KFE-100 (quantum algorithms for the real-time control loop): the companion that treats the
  linear-algebra primitives (HHL equilibrium reconstruction, disruption state-estimation, edge-turbulence simulation)
  this paper does not.
- **Is solved classically by** KFE-094 (a real-time optimization backbone for fusion plasma control): the
  control-relevant QUBO is, in the meantime, solved at control latency by the quadratic-programming backbone acting on
  the same shape-response Jacobian.
- **Shares the Jacobian with** KFE-027 (poloidal-field coil set and equilibrium-current optimization): the PF-coil
  optimizer that computes the equilibrium currents from the same free-boundary shape response.
- **Is shielded by** KFE-076 (a certified control-barrier safety filter): the forward-invariant clamp that projects
  every proposed action, quantum or classical, onto the admissible set before it reaches an actuator.
- **Benchmarks against** KFE-082 (a real-time control suite for a compact negative-triangularity breeder): the
  classical control suite that is the operating baseline the quantum-RL gate must clear.
- **Extends** KFE-088 (safe reinforcement learning from operator feedback): the safe-RL discipline that confines
  exploration to a control-barrier-certified safe set, under which the variational quantum policy is posed as a
  constrained Markov decision process.
- **Is governed by** KFE-077 (maturity-gated actuation authority): the principle that binds verification credibility
  to runtime control authority, so a learned policy earns command authority only by clearing the benchmark gate.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is the machine this control work serves: a fuel mission, with
a gain Q 3.076 and fusion power P_fus 85.04 MW that are the fusion performance the control stack holds, and no
net-electricity claim. The burner (Aegis and MetroVolt) is a separate machine, cited only to keep the two magnets
distinct. The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are wholly separate magnets; the two
devices share a design register but not a coil.

## Code family
KODEX for this quantum work is published at **https://github.com/KronosFE/kronos-quantum** and re-runs each anchor
alongside the standard community codes: the QUBO encoders, the QAOA circuits (simulated on a GPU statevector backend)
and the simulated-annealing and exact-enumeration classical baselines, the free-boundary Grad-Shafranov solve for the
shape-response Jacobian, and the deterministic resource-recomputation harness that reproduces every Durr-Hoyer and
Fowler surface-code footprint.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546940
- Edition front door: https://www.kronosfusionenergy.com/publications
