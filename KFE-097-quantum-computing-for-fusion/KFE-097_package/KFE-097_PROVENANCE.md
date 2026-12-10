# Provenance & validation, KFE-097

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point
(I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0,
triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T), the frozen configuration of the companion
confinement case. The quantum anchors are the kinetic demonstration (5-qubit circuit; Landau rate -0.164 omega_p against
the analytic -0.153 omega_p, ratio 1.07, exact-evolution fit -0.160 omega_p; root-finder dispersion benchmark 1.4157 - 0.1534 i against
the textbook 1.4156 - 0.1533 i; reproduction 1 to 7 percent across three wavenumbers; maximally-mixed floor 1/32;
KX-L3-A6), the variational chemistry (ADAPT-VQE residuals below 1.6 mHa per fragment, nearly four orders of magnitude below the
roughly 300 mHa functional spread, ansatz 4 to 14x shallower than UCCSD, 4-qubit anchor -2.0550466 Ha vs -2.0550505 Ha;
restricted-pool stall 24 mHa on the multireference vacancy limit; BR-SX-07, KX-L1-A17), the measured in-winding NV channel
(0.189 pT Hz^-1/2, 125 kHz, 28.03 GHz/T, per-shot noise 67 pT, quench step 100 mT, per-shot SNR about 1.5e9; in-vessel
sensitivity forfeited; KX-L1-A22, KX-L3-A5), the classical frontier (matrix-product-state L2 error 4.7e-3, 2.9e-6 and
2.2e-10 at bond dimension 4, 8 and 16, 21.2x speedup at bond dimension 7, storage fraction 0.19 at bond dimension 8;
QAOA plateau 0.90 to 0.95, classical dominance to n=120; KX-L1-A16, BR-SX-06), and the resource frontier (linear Vlasov
kinetics 11 to 19 logical qubits and 1e5 to 1e6 non-Clifford gates; exact alloy QPE about 238 logical qubits and about
1e9 Toffoli gates; HHL/QLSA equilibrium solve about 1.8e17 T-gates; nonlinear five-dimensional gyrokinetics about 1e2
logical qubits and 1e9 to 1e13 non-Clifford gates, post-2035; KX-L3-A6, KX-L3-A1, KX-L3-A2, KX-L3-A7).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack:

| Domain | Code | Role |
|--------|------|------|
| Kinetic circuit | GPU-resident statevector simulation (Qiskit-family) | exact 2^5 amplitude evolution of the Hermitian Fourier-Hermite generator; Landau rate, complex dispersion and the noise-model collapse |
| Variational chemistry | ADAPT-VQE statevector simulation; classical integrals and exact diagonalization | gradient-selected ansatz; residual correlation energy per 3d alloy fragment against exact diagonalization |
| Quantum sensing | analytic NV shot-noise model (NumPy/SciPy) | sensitivity, bandwidth, per-shot noise, quench-step SNR; the in-vessel forfeit |
| Classical kinetic frontier | nonlinear gyrokinetics and a matrix-product-state solver | the named classical baseline the quantum methods are measured against |
| Resource frontier | analytic fault-tolerant estimator | qubitization query model closed with the surface-code overhead; logical qubits, non-Clifford gates, dated horizon |

The one- and two-electron integrals and the exact-diagonalization ground truth were computed classically; the
density-functional formation-energy screen the chemistry is compared against is reported separately (KFE-053). The heavy
statevector, chemistry and baseline solves ran on a GPU high-performance-computing campaign. No hardware model or vendor
is named, and no economic quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / reproduced**: the result holds on the frozen, independently reproduced solves (the Landau-damping
  reproduction and its noise-model collapse, the ADAPT-VQE residuals and the small-scale variational anchor, the measured
  NV channel, and the classical-frontier matrix-product-state and optimization baselines).
- **Acceptance-gated / horizon target**: a dated resource estimate rather than a run on hardware (the HHL/QLSA boundary
  at about 1.8e17 T-gates and the nonlinear five-dimensional gyrokinetic target beyond 2035), and the kept multireference
  pool stall.

The fault-tolerant resource estimator (KX-L3-A6) recomputes the Grover iteration count N_iter = 1.6 sqrt(2^n) and the
surface-code footprint N_phys = N_logical x 2 d^2 across all 50 register rows with zero mismatch. The alloy
phase-estimation estimate (about 238 logical qubits, about 1e9 Toffoli) is consistent with the independent chemistry
resource estimates in the literature.

## The honest gate (kept, not tuned away)
1. **Noisy hardware shows no advantage.** Under a representative noise model (single-qubit error 1e-3, two-qubit 1e-2,
   readout 1e-2) the field-energy observable decoheres to the maximally-mixed floor 1/32 within a few hundred two-qubit
   gates, and the damping signature is lost. The encoding is exact and the ideal circuit is correct; present-day hardware
   cannot yet run it.
2. **In-vessel NV forfeit (KX-L3-A5).** The femto/pico-tesla sensitivity that makes NV magnetometry attractive as a
   plasma-edge diagnostic is lost in the reactor vessel. The sensor is kept where it is measured to work, in-winding on
   the coil as a quench precursor, and is not claimed as an in-vessel plasma diagnostic.
3. **Multireference stall (BR-SX-07).** A restricted single-plus-double ADAPT pool stalls at 24 mHa on the multireference
   vacancy-defect limit, an order of magnitude above chemical accuracy. The method is ready to scale when hardware allows;
   it is not a claim that all alloy electronic structure is solved.

No quantum advantage is claimed at any scale demonstrated in this record.

## Firewall (public-safe by construction)
This package is the **public quantum-computing evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, strand, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is a neutron source with a fuel mission and no net-electricity claim; the
   burner (Aegis and MetroVolt) is a separate machine. The breeder centrepost (16.84 T) and the burner plug coil
   (26.49 T) are held distinct throughout. No supply-chain, blueprint, or deployment content appears; the dated axis in
   this record is the quantum-technology horizon, not a company build plan; economics and siting are reported separately
   and are not part of this deposit. The product lines are named by function throughout.

`scripts/KFE-097_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the Landau and dispersion benchmarks, the noise collapse, the ADAPT-VQE residuals and beyond-DFT
  comparison, the NV sensor deck, the matrix-product-state and optimization frontier, and the resource and roadmap tables
  are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the AI-and-quantum overview, the negative-triangularity
  confinement baseline, the low-activation-alloy screen, the neural-operator flux surrogate, the quantum-ML and
  magnetometry roadmap, the control-loop quantum-algorithms paper, the beyond-DFT chemistry paper, the tensor-network
  kinetic solver, and the verification backbone; a human-readable `KFE-097_RELATED.md`.
- **KODEX married in:** the quantum code family linked at github.com/KronosFE/kronos-quantum with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).
