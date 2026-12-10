# Provenance & validation, KFE-100

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point
the control loop serves (I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio
2.5, elongation 2.0, triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T, normalised gradient
a/L_T 1.30 inside the Dimits quiet basin). The quantum anchors are the measured quantum-ML characterization (AUC 0.817
at four qubits falling to 0.691 at eight, per-qubit kernel-variance decay alpha about 0.14, a fault-tolerant kernel
evaluation 9 to 11 orders of magnitude slower than classical; BR-SX-08), the fault-tolerant resource estimates (linear
kinetics 11 to 19 logical qubits, KX-L3-A6; six-dimensional kinetic about 44 logical qubits and about 19 days, KX-L3-A1;
alloy-chemistry QPE about 238 logical qubits and about 12 days, KX-L3-A2; full-field Grad-Shafranov solve on the order
of 1e17 Toffoli-equivalent T-gates, KX-L3), the classical frontier (quantum-inspired matrix-product-state kinetic solver
21.2x at bond dimension 7, singular-value-rank error 4.7e-3 at rank 4 and 2.9e-6 at rank 8; KX-L1-A16), the demonstrated
in-winding NV-diamond sensor (0.189 pT Hz^-1/2 over 125 kHz; KX-L1-A22), and the staged roadmap (early fault-tolerant
linear kinetics about 2029, first plasma about 2030 to 2031, nonlinear five-dimensional gyrokinetics beyond 2035;
KX-L3-A7).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack:

| Domain | Code | Role |
|--------|------|------|
| Quantum-ML characterization | GPU state-vector emulation of the feature-map circuits; classical support-vector machine over the fidelity Gram matrix | the measured AUC 0.817 to 0.691 series and the matched classical-kernel baseline (BR-SX-08) |
| Fault-tolerant resource estimation | analytic resource estimator (surface-code formulas; amplitude-amplification iteration count N_iter = 1.6 * sqrt(2^n)) | logical-qubit and gate budgets; all 50 register rows recomputed with 0 failures (KX-L3-A6) |
| Classical / quantum-inspired baselines | free-boundary Grad-Shafranov solver; CGYRO gyrokinetic operator; matrix-product-state kinetic solver | the classical frontier the quantum routes are judged against; the tensor-network accelerator (21.2x, KX-L1-A16) |
| In-winding quantum sensor | analytic NV-diamond shot-noise model (NumPy/SciPy) | the demonstrated sensitivity, bandwidth and quench-step signal-to-noise (KX-L1-A22) |

Every number was produced on a GPU high-performance-computing campaign that carries the de-risking analyses across the
breeder and both burner housings. No hardware model or vendor is named, and no economic quantity is computed anywhere in
the pipeline. The fault-tolerant estimates are analytic and inexpensive; their value is in being bounded and
reproducible, not compute-heavy.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Characterized / reproduced**: the quantum-ML surrogate is characterized directly on classical and emulated hardware
  (BR-SX-08); the fault-tolerant resource budgets are bounded estimates recomputed from the register formulas (50 of 50
  rows, 0 failures, KX-L3-A6); the NV-diamond sensor and the quantum-inspired tensor-network accelerator are reproduced
  from archived inputs (KX-L1-A22, KX-L1-A16).
- **Fault-tolerant-gated design**: the HHL equilibrium reconstruction (BR-QX-01), the disruption state-estimation
  (BR-QX-03) and the edge-turbulence Hamiltonian simulation (BR-QX-05) are resource-scoped designs admitted to the loop
  only when they clear the explicit advantage inequality; they are not running components.

No result is permitted to over-claim advantage; negatives are kept verbatim. The measured 0.817 to 0.691 degradation,
the 9 to 11-order slowdown, and the resource budgets are register entries reproduced from archived inputs.

## The honest gate
1. **No measured quantum advantage today.** The one component characterizable on current hardware, the quantum-ML
   surrogate, does not help: its AUC degrades with scale (0.817 to 0.691), the calibrated signature of exponential
   kernel concentration (alpha about 0.14 per qubit). For this task the quantum kernel is architecturally the wrong tool.
2. **The solver-class designs are fault-tolerant-gated.** The HHL equilibrium reconstruction, the disruption
   state-estimation, and the edge-turbulence Hamiltonian simulation require fault-tolerant hardware at a logical-qubit
   scale (tens for the kinetic instances) that does not yet exist. Their resource estimates are bounded, but they are
   estimates, not measurements.
3. **The nonlinearity is load-bearing.** The near-optimal Hamiltonian-simulation query complexity applies to the
   linearised Vlasov operator, but the detachment-relevant Dimits threshold is a strictly nonlinear feature; a quantum
   simulation of the linear part cannot, by construction, locate it. The full nonlinear five-dimensional gyrokinetic
   instance is placed beyond 2035.

## Firewall (public-safe by construction)
This package is the **public quantum-algorithm evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is the machine this control loop serves, with a fuel mission and no
   net-electricity claim; the gain Q 3.076 and fusion power P_fus 85.04 MW are fusion-performance figures, never net
   power. The burner (Aegis and MetroVolt) is a separate machine; the breeder centrepost and the burner plug coil are
   held distinct throughout. No supply-chain, blueprint, or roadmap-economics content appears; economics is reported
   separately and is not part of this deposit. The product lines are named by function throughout.

`scripts/KFE-100_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the quantum-ML scaling series, the fault-tolerant resource estimates, the advantage map, the
  Grad-Shafranov conditioning, the T-gate budget and the staged roadmap are shipped as CSV/JSON and rendered as inline
  figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the AI-and-quantum foundation, the classical neural
  equilibrium surrogate, the disruption and quench studies, the digital-twin shadow architecture, and the three quantum
  companions (quantum computing, quantum optimization, quantum-ML surrogates); a human-readable `KFE-100_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-quantum with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).
