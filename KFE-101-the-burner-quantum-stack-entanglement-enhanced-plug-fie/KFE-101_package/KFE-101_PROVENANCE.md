# Provenance & validation, KFE-101

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The burn operating point is the frozen Pastukhov-plug Mode-M solution (Q_E
1.318, P_fus 4298.5 MW, f_n 5.44 percent, phi_i 248.75 keV, T_e 89.72 keV, eta 0.70 (design basis; 0.49 floor), R 16; BU-L1-A1, KX-L1-A3-BU). The
magnetic architecture the plug diagnostic must read is the canonical plug run KX-L1-A18-BU (central cell 5.50 T, mirror
throat 17.0 T, plug coil peak 26.49 T, vacuum mirror ratio 3.09, mid-plane mirror ratio 4.61). The breeder centrepost
(16.84 T) is a physically distinct magnet, cited only to keep the two separate. The sensing anchors are the NV
gyromagnetic ratio (28.03 GHz/T), the demonstrated single-NV sensitivity (0.189 pT per root hertz at 125 kHz; KX-L1-A22),
the standard-quantum-limit and Heisenberg floors (5.7e-7 and 5.7e-8 T at N=100 and tau=1 us; KX-L1-A18), the entanglement
noise knee (0.1386) and the measured sub-knee gain (+0.00077 AUC; BR-SX-08). The quantum-solver anchors are the
state-compression scaling (log2 N logical qubits), the bounded fault-tolerant gate envelope (1e19 to 1e23 T-gates;
BR-SX-06), and the offline point resource anchors (HHL about 1e17 T-gates; six-dimensional kinetic Hamiltonian
simulation about 44 logical qubits and about 19 days, KX-L3-A1; materials electronic-structure QPE about 238 logical
qubits and about 12 days, KX-L3-A2).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the burner quantum stack:

| Domain | Code | Role |
|--------|------|------|
| Burn kinetics and operating point | Kronos Toolkit solve_mirror; bounce-averaged Fokker-Planck + RF ray-tracing | 0-D tandem-mirror power balance and Pastukhov plug closure reproducing Q_E 1.318; the velocity-space closure benchmarked against WHAM |
| NV magnetometry | NumPy/SciPy ensemble Ramsey model | the demonstrated sensitivity 0.189 pT per root hertz and the SQL/Heisenberg metrology scaling |
| Entanglement sensing and QML gate | Qiskit on a GPU statevector backend | the classification knee at 0.1386, the sub-knee gain +0.00077 AUC, and the QML no-advantage trend; a GPU tensor-network backend cross-checks shallow-circuit expectation values |
| Quantum-solver resource estimate | deterministic resource-recomputation harness | logical-qubit and T-count scaling for the Carleman/block-encoding pipeline against the bounded fault-tolerant envelope; no stochastic component |

The heavy Monte-Carlo (the 4e4-sample global UQ) and the statevector QML sweeps ran on a GPU high-performance-computing
campaign; the reduced-order solve_mirror and NV models run at interactive latency. No hardware model or vendor is named,
and no economic quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / reproduced**: the result holds on the frozen inputs. The single-NV sensitivity (KX-L1-A22), the
  entanglement knee and sub-knee gain (BR-SX-08), the classical Fokker-Planck reproduction of Q_E 1.318 (BU-L1-A1), the
  fuel-branch budget (ENV-A4-BU), the global UQ (KX-L1-A5-BU), and the fused-precursor backup (KFE-CF-SH-037) are all
  demonstrated on frozen inputs.
- **Derived / acceptance-gated target**: the metrology scaling (KX-L1-A18) and the quantum-solver resource estimate
  (BR-SX-06, KX-L3-A1, KX-L3-A2) are derived on demonstrated envelopes; the entanglement-enhanced sensor (BU-QX-01) and
  the quantum kinetic solver (BU-QX-02) have encodings and acceptance tests but not yet a head-to-head result against the
  classical baseline. The readiness taxonomy (KX-L3-A7) is the gating policy against which those confirming comparisons
  are scheduled.

Reproducibility is enforced by the deterministic resource harness and the deposited figure-generation script; each
anchor is cross-checked against the register's independent-library reproduction.

## The honest posture (the measured gate)
1. **No measured quantum-computing advantage today.** The quantum kinetic solver (BU-QX-02) is fault-tolerant-scoped,
   with the classical finite-volume solver authoritative until error-corrected hardware beats it on an explicit
   acceptance test; the entanglement-enhanced sensor (BU-QX-01) has no measurable benefit (+0.00077 AUC) below the
   0.1386 knee at which every present plug diagnostic operates.
2. **The quantum kinetic solver is a boundary, not a route.** A control-relevant instance needs 1e19 to 1e23 T-gates
   behind a surface-code overhead; the offline point anchors require days of continuous error-corrected operation (about
   19 and 12 days). The qubit counts are modest; circuit depth is the binding constraint.
3. **One open engineering item.** The in-winding NV chip's dephasing time and contrast degrade under neutron
   irradiation; the demonstrated diamond tolerance is roughly 39x below the required in-service fluence (KFE-CF-SH-037).
   The registered mitigation is a replaceable sensor cartridge plus a model-fusion backup (fused precursor AUC 0.992)
   that does not depend on the NV neutron tolerance.

## Firewall (public-safe by construction)
This package is the **public burner-quantum-stack evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The burner is a D-3He tandem magnetic mirror; Q_E 1.318 is its recirculation-resolved engineering
   gain, and the burn is predominantly charged-particle (neutron fraction 5.44 percent). The burner plug coil (26.49 T)
   and the breeder centrepost (16.84 T) are held distinct throughout; no result conflates the two magnets, and the
   breeder makes no net-electricity claim. The readiness taxonomy is a maturity map of external quantum-hardware
   readiness and the Kronos gating policy, not a build or deployment schedule. No supply-chain, blueprint, or
   roadmap content beyond the public technology-maturity framing appears. No economic, cost, or budget quantity is
   computed anywhere.

`scripts/KFE-101_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived, and the
  resource-honest posture of the source, the measured sub-knee null result and the fault-tolerant boundary, is kept in
  full.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the metrology scaling, the entanglement knee, the D-3He fuel-branch and global-UQ results, the
  quantum-solver resource estimate and the offline fault-tolerant anchors are shipped as CSV/JSON and rendered as inline
  figures regenerated from data.
- **Interlinking:** DataCite relatedIdentifiers to the register, the AI-and-quantum umbrella, the resource-honest
  quantum-computing study, the companion magnetometry and quantum-algorithms papers, the tensor-network kinetic solver,
  and the burner physics and magnet papers; a human-readable KFE-101_RELATED.md.
- **KODEX married in:** this is a quantum paper, so its code family is linked at the quantum repository
  github.com/KronosFE/kronos-quantum, with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative author of the deposit record (P. I. Ford).
