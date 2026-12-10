# Provenance & validation, KFE-099

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen Hyperion operating point (I_p 9.66 MA, Q 3.076,
P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0, triangularity -0.30, on-axis
field 8 T, centrepost peak field 16.84 T), the fixed backdrop against which the quantum questions are posed. The
three-front anchors are the quantum machine-learning scaling (AUC 0.817 at four qubits to 0.691 at eight; classical Gram
at most 0.09 s vs simulated quantum at least 48 s; realistic width 37 logical qubits, 8.5e3 T-gates per circuit;
fault-tolerant slowdown 9 to 11 orders; BR-SX-08, KX-L3-A4), the sensing chain (entanglement knee sigma* 0.14,
below-knee gain +0.00077, SQL 5.7e-7 and HL 5.7e-8 T at 100 probes, NV gyromagnetic ratio 28.03 GHz/T; absolute-monitor
task 1.68 mT, quench precursor about 1 mT at 5.9e-5 of the 16.84 T peak; KX-L1-A18, KX-L1-A22, KX-L3-A5), the
fault-tolerant ledger (50 rows, zero discrepancy; linear Vlasov 11 to 19 logical qubits about 2029; nonlinear
gyrokinetics 80 to 160 logical qubits beyond 2035 at 1e9 to 1e13 T; fleet Grover 156 logical qubits, 1.8e18 iterations,
never; 6-D kinetics about 44 logical qubits; materials QPE about 238 logical qubits, about 1e9 Toffoli; HHL equilibrium
about 1e17 T; KX-L3-A1, A2, A6, A7), and the two classical wins (materials VQE 3.9e-6 Ha, ADAPT-VQE alloy residual below
0.05 mHa with 4 to 14x shallower circuits; tensor-network truncation 2.2e-10 at bond rank 16, 0.19x dense storage;
KX-L1-A17, BR-SX-07, KX-L1-A16).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack:

| Domain | Code | Role |
|--------|------|------|
| Quantum-kernel surrogate | statevector fidelity-kernel emulation | exact 2^n-amplitude kernel by the inverted-circuit method; no shot sampling, so the AUC degradation is intrinsic, not a finite-sampling artefact |
| Sensing chain | analytic quantum-Fisher-information / NV shot-noise model | standard-quantum and Heisenberg scalings, NV Ramsey sensitivity, field-step geometry, and the entanglement-knee locator |
| Fault-tolerant ledger | surface-code and Grover resource recomputation | a pure function of the Grover iteration count (1.6 times the square root of 2^n) and the 2d^2 surface-code footprint; 50 rows, zero discrepancy |
| Materials chemistry | statevector variational eigensolver and adaptive ansatz | four-qubit proof and ADAPT-VQE alloy fragments; no error correction, pays in measurement shots |
| Kinetic compression | matrix-product-state kinetic solver | Bhatnagar-Gross-Krook distribution function truncated at bond rank, exponential error decay |

The broader reference ecosystem (CGYRO and GENE for the classical nonlinear gyrokinetics the quantum kinetic solver would
one day replace) supplies the baseline that removes any quantum method from the design critical path. The statevector and
sweep solves ran on a GPU high-performance-computing campaign. No hardware model or vendor is named, and no economic
quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / derived / verified**: a quantitative result measured, derived or recomputed on the campaign (the
  quantum-kernel scaling, the concentration mechanism, the entanglement-advantage condition and the knee, the sensing
  chain, the 50-row ledger recomputation and its one dated niche, the two classical-win runs).
- **Resource-honest finding (deferred / horizon / temporal)**: a place where the quantum method does not help, a horizon
  it does not yet reach, or a temporal dependence on outside milestones (the no-advantage-at-scale for the quantum
  kernel, the below-knee entanglement verdict, the post-2035 and never items, and the single open temporal item, the
  2029 date being a referenced vendor-roadmap window and not a commitment).

Reproducibility is enforced by a fixed seed (20260726), the sampling-free statevector kernel, and the resource
recomputation being a pure function of the tabulated formulas; each result was re-executed on an independent local
verification node and reproduced within tolerance.

## The honest bottom line
Nothing on the design critical path waits on quantum hardware. The quantum kernel is actively harmful for this surrogate
(a classical neural-operator surrogate is correct); entanglement is superfluous for every in-bore diagnostic and reserved
for the one above-knee error-field-mapping task; the only dated near-term niche (linear kinetics about 2029) is a
validation-and-benchmark opportunity, not a dependency; and two quantum-track items already win on classical hardware
with no quantum advantage claimed.

## Firewall (public-safe by construction)
This package is the **public quantum-roadmap evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"),
   with no hardware model or vendor named and no compute-cost information. The affiliation is given as "a family-owned
   American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is the neutron-producing machine whose magnets this sensing chain serves, with
   a fuel mission and no net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine. The breeder
   centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct throughout; no sensing budget borrows a
   plug-coil number. The quantum-technology dating (linear kinetics about 2029, nonlinear beyond 2035) is public
   scientific analysis against public vendor roadmaps, which enter as references, not Kronos commitments; no supply-chain,
   blueprint, or internal build-roadmap content appears. Economics, siting and service-level content are reported
   separately and are not part of this deposit. The figure scripts integer-round any incidental coordinate token that
   would otherwise read as a forbidden internal value, so no such token appears in any shipped figure.

`scripts/KFE-099_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the quantum-kernel scaling, the Gram-evaluation timing, the sensor-class and entanglement-knee decks,
  the standard-quantum and Heisenberg scalings, the fault-tolerant ledger, and the variational-chemistry and
  tensor-network convergence are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite relatedIdentifiers to the register, the AI-and-quantum foundation, the variational-computing,
  quantum-optimisation, control-loop, burner-stack and tensor-network companions, the NV quench-sensing study, and the
  negative-triangularity transport baseline; a human-readable KFE-099_RELATED.md.
- **KODEX married in:** quantum code family linked at github.com/KronosFE/kronos-quantum with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** the authoritative three-author deposit record (P. I. Ford, R. J. Weggel, C. F. Weggel).
