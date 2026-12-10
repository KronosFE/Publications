# Related records, KFE-097

This record gives a disciplined, machine-specific, resource-honest account of quantum computing for the Kronos program:
a validated 5-qubit Landau-damping encoding, an ADAPT-VQE chemistry result at chemical accuracy on the low-activation
alloy fragments, one measured quantum-sensing capability with its in-vessel forfeit, and a dated resource frontier with
the classical baseline named. Every anchor carries a serial that resolves in the register.

## Kronos sibling publications (Dec 2026 Edition)
| KFE | Title | Strand | DOI |
|-----|-------|--------|-----|
| KFE-001 | The Physics De-Risking Register | evidence register | 10.5281/zenodo.24546453 |
| KFE-007 | AI and Quantum Computing for Fusion: ML Surrogates, Real-Time Control | cross-cutting | 10.5281/zenodo.24546750 |
| KFE-011 | Negative-Triangularity Turbulence Suppression in a Compact Spherical-Tokamak Breeder | breeder | 10.5281/zenodo.24546759 |
| KFE-053 | Low-Activation Refractory Alloys for Fusion Plasma-Facing Components | breeder / materials | 10.5281/zenodo.24546862 |
| KFE-079 | Neural-Operator Flux Surrogates for Control-Latency Transport | cross-cutting | 10.5281/zenodo.24546906 |
| KFE-099 | Quantum Machine-Learning Surrogates and Entanglement-Enhanced Magnetometry | cross-cutting | 10.5281/zenodo.24546941 |
| KFE-100 | Quantum Algorithms for the Real-Time Control Loop (HHL, State Estimation, Edge Turbulence) | cross-cutting | 10.5281/zenodo.24546942 |
| KFE-102 | Quantum Chemistry Beyond DFT for Low-Activation Fusion Alloys | cross-cutting | 10.5281/zenodo.24546944 |
| KFE-103 | A Tensor-Network Kinetic Solver for Fusion Transport | cross-cutting | 10.5281/zenodo.24546945 |
| KFE-104 | Verification-First Fusion Modeling: Frozen Anchors and Computational Provenance | cross-cutting | 10.5281/zenodo.24546948 |

(DOIs are the Dec 2026 Edition records.)

## How this record connects
- **Resolves into** KFE-001 (the de-risking register): the anchor serials cited here (KX-L3-A1, KX-L3-A2, KX-L3-A5,
  KX-L3-A6, KX-L3-A7, KX-L1-A16, KX-L1-A17, KX-L1-A22, BR-SX-06, BR-SX-07) are frozen register anchors.
- **Deepens** KFE-007 (AI and Quantum Computing for Fusion): this is the deep quantum-computing member of the series,
  carrying in full the kinetic encoding, the chemistry result and the resource frontier that the overview summarises.
- **Takes as a classical baseline** KFE-011 (negative-triangularity confinement): the nonlinear CGYRO gyrokinetics that
  sets the Hyperion confinement and defines the turbulence problem a quantum kinetic solver would eventually target.
- **Improves on the screen in** KFE-053 (low-activation alloys): the density-functional formation-energy screen whose
  exchange-correlation ambiguity the ADAPT-VQE correlation energies sit nearly four orders of magnitude below.
- **Is paralleled by** KFE-079 (neural-operator flux surrogates): the classical machine-learning surrogate side of the
  same control-latency transport programme.
- **Is extended by** KFE-099 (quantum ML surrogates and entanglement-enhanced magnetometry): the full entanglement-enhanced
  and burner-plug magnetometry analysis beyond the in-winding NV channel measured here.
- **Develops the kernel in** KFE-100 (quantum algorithms for the real-time control loop): the HHL/QLSA equilibrium solve
  whose read-in-and-read-out-counted T-gate cost is carried in full there.
- **Is companioned by** KFE-102 (quantum chemistry beyond DFT): the full alloy-family ADAPT-VQE chemistry analysis.
- **Takes as its kinetic classical frontier** KFE-103 (tensor-network kinetic solver): the matrix-product-state solver
  that runs 21.2x faster at bond dimension 7 and is the only feasible method past bond dimension 10.
- **Is checked against** KFE-104 (verification-first fusion modeling): the frozen-anchor, independent-reproduction
  provenance backbone of the whole series.

## Breeder and burner
Function-first naming throughout. The breeder (Hyperion) is a neutron source with a fuel mission, a gain Q 3.076 and
fusion power P_fus 85.04 MW that are the fusion performance the design holds, and no net-electricity claim; its turbulent
confinement is the kinetic problem the quantum kinetic encoding addresses, and its plasma-facing alloys are the chemistry
problem the ADAPT-VQE result addresses. The burner (Aegis and MetroVolt) is a separate D-3He tandem-mirror machine. The
breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are wholly separate magnets.

## Code family
KODEX is published at **https://github.com/KronosFE/kronos-quantum** and re-runs each anchor alongside the standard
community tooling: GPU-resident statevector simulation for the 5-qubit kinetic circuit and the ADAPT-VQE circuits;
classical one- and two-electron integrals and exact-diagonalization ground truth for the variational chemistry; the
analytic NV shot-noise sensing model; the matrix-product-state kinetic solver and the classical optimization baselines
for the frontier comparison; and the analytic fault-tolerant resource estimator.

## Archives
- Zenodo (this record): https://doi.org/10.5281/zenodo.24546939
- Edition front door: https://www.kronosfusionenergy.com/publications
