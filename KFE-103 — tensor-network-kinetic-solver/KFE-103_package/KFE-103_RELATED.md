# Related records, KFE-103

This record is the classical, deployable-today member of the Kronos computation-and-control family: a numerical-methods
result that the kinetic distribution function is strongly compressible in a tensor-network representation, and that the
compression yields a solver rather than a storage trick. Every headline quantity is the single frozen gate KX-L1-A16,
which resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Product line | DOI |
|-----|-------|--------------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-011 | Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546759 |
| KFE-079 | Neural-Operator Flux Surrogates for Control-Latency Transport | cross-cutting | 10.5281/zenodo.24546906 |
| KFE-081 | Model-Predictive Burn Control Inside a Certified Safe Envelope | breeder | 10.5281/zenodo.24546908 |
| KFE-084 | Calibrated Uncertainty, Conformal Prediction and Abstention | cross-cutting | 10.5281/zenodo.24546914 |
| KFE-097 | Resource-Honest Quantum Computing for Fusion | cross-cutting | 10.5281/zenodo.24546939 |
| KFE-101 | The Burner Quantum Stack | burner | 10.5281/zenodo.24546943 |
| KFE-104 | Verification-First Fusion Modeling | cross-cutting | 10.5281/zenodo.24546948 |
| KFE-105 | Two-Code Cross-Validation of Negative-Triangularity Turbulence Suppression | breeder | 10.5281/zenodo.24546949 |

(DOIs are the Dec 2026 Edition v2 records.)

## How this record connects
- **Resolves into** the de-risking register KFE-001: the single gate serial cited throughout, KX-L1-A16, is a frozen
  register anchor, reproduced and stamped there.
- **Sits inside** KFE-007 (AI and quantum computing for fusion): the computation-and-control foundation that frames the
  three routes to kinetic fidelity, machine-learned surrogates, quantum kinetic solvers, and the classical
  tensor-network route developed here.
- **Is staged to accelerate** KFE-011 (negative-triangularity turbulence suppression): the nonlinear gyrokinetic
  transport at the frozen operating point is the physics a reactor-scale kinetic solver computes, and the BGK anchor is
  the collision-dominated proxy staged toward it, with KFE-105 (two-code cross-validation) as the CGYRO-and-TGLF ground
  truth it is checked against.
- **Is complementary to** KFE-079 (neural-operator flux surrogates): a neural surrogate is unbeatable at inference
  latency but carries no convergence guarantee, while the tensor-network solver converges to the true solution as the
  bond dimension grows and reports its own error; a mature stack uses both.
- **Is the classical shadow of** KFE-097 (resource-honest quantum computing) and KFE-101 (the burner quantum stack): the
  quantum kinetic solver promises an exponential state space at fault tolerance, and the tensor-network method delivers
  the compression benefit today for the compressible part of the problem.
- **Defers off-envelope to** KFE-084 (calibrated uncertainty, conformal prediction and abstention) and advises
  KFE-081 (model-predictive burn control inside a certified safe envelope): as an advisory, clamp-gated module it hands
  authority back to the deterministic floor when the rising discarded weight signals that it is out of distribution.
- **Is held to frozen anchors by** KFE-104 (verification-first fusion modeling): the frozen-anchor, independent-library
  reproduction and byte-for-byte computational-provenance backbone that governs this gate on the same footing as the
  rest.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-quantum** (this is a quantum / tensor-network record) and
re-runs the anchor alongside the standard community codes: a dense BGK reference solver for the machine-precision ground
truth, a truncated-singular-value-decomposition low-rank solver that advances the state inside the compressed manifold,
matrix-product-operator forms of the streaming and affine-collision maps, and the rank-adaptive, conservative
dynamical-low-rank integrators that are the production path; with CGYRO (and GENE) as the nonlinear-gyrokinetic ground
truth the method is staged to accelerate.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546945
- Code: https://github.com/KronosFE/kronos-quantum
- Edition front door: https://www.kronosfusionenergy.com/publications
