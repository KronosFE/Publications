# Provenance & validation, KFE-098

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point
(Q 3.076, P_fus 85.04 MW, I_p 9.66 MA, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0,
triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T); the burner is a physically distinct product
(plug field 26.49 T, engineering gain 1.318 at the 0.70 direct-energy-conversion design efficiency with 0.49 the
conservative floor, neutron fraction 5.44 percent)
cited only to keep the two magnets separate. The quantum-optimization anchors are the QUBO fault-tolerant footprints
(23 to 61 logical qubits and 5e3 to 5.5e7 T-gates at design scale, 125 logical qubits at fleet/long-horizon scale;
physical count 2 d^2 per logical qubit; KX-L3-A3, KX-L3-A6), the resource boundary at fleet
scale (1.8e18 oracle calls and 1.2e23 T-gates at n=120; KX-L3-A6), the classical-versus-quantum verdict (simulated
annealing matches or beats QAOA to n=120; exact-to-heuristic crossover n=12 to 16 at 0.03 to 292 s; QAOA approximation
ratio 0.90 to 0.95; statevector verification wall n=24 at about 0.27 GB and 17 GB at n=30; BR-SX-06), the control-QUBO
band (plasma current 8.78 to 10.73 MA across q95 3.3 to 2.7, bracketing 9.66 MA; KX-L1-A21), and the dated roadmap
(early fault-tolerant window about 2029 plus or minus 2 years at 11 to 19 logical qubits and 2e5 to 1.5e6 T-gates; large
fault-tolerant computation past 2035; fleet Grover never; KX-L3-A7).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the quantum-optimization study:

| Domain | Code | Role |
|--------|------|------|
| QAOA simulation | Qiskit on a GPU statevector backend | depth-three QAOA circuit simulation (amplitude-parallel kernels); a GPU tensor-network backend cross-checks shallow-circuit expectation values where the treewidth permits |
| Classical baseline | GPU multi-restart simulated annealing; exact enumeration | Metropolis simulated annealing on a geometric cooling schedule; exact enumeration ground truth for n <= 24 |
| Shape-response Jacobian | free-boundary Grad-Shafranov solver | the response matrix M for the control QUBO from the axisymmetric free-boundary equilibrium; negative-triangularity transport from nonlinear gyrokinetics fixes the design point |
| Resource estimation | deterministic resource-recomputation harness | regenerates the Durr-Hoyer iterations (1.6*sqrt(2^n)) and the Fowler surface-code footprint (2 d^2 per logical qubit); no stochastic component |

The heavy quantum-circuit simulations, the classical baselines, and the resource recomputation ran on a GPU
high-performance-computing campaign. No hardware model or vendor is named, and no economic quantity is computed
anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / reproduced**: the result holds on the frozen inputs. The QUBO encodings and their fault-tolerant
  footprints (KX-L3-A3), the 50-row resource recomputation (KX-L3-A6), the fleet-scale resource
  boundary (KX-L3-A6), the classical-dominance and exact-solve measurements (BR-SX-06), and the control-QUBO band
  (KX-L1-A21) are all demonstrated on frozen inputs.
- **Acceptance-gated target**: the named retirement test has not yet run. The variational quantum-RL benchmark gate
  (BR-QX-04) has an encoding and an acceptance test but not yet a head-to-head result against the classical controller;
  the dated roadmap (KX-L3-A7) is a calendar against which that confirming comparison is scheduled.

Reproducibility is enforced by a deterministic resource-recomputation harness: a 50-row resource table (36 optimization
rows plus companion kinetics and sensing rows) is regenerated from the stated Durr-Hoyer and Fowler formulas (KX-L3-A6). The QAOA-optimization footprint is registered
separately (KX-L3-A3) and the dated crossover schedule as the roadmap gate (KX-L3-A7), so the encoding footprint, its
recomputation, and its calendar are independently auditable.

## The honest posture (the pre-registered negative)
1. **No measured quantum advantage today.** Classical simulated annealing matches or beats QAOA on all three breeder
   QUBOs out to n=120 variables; below the exact-to-heuristic crossover at n=12 to 16 the certified global optimum is
   available in 0.03 to 292 s, so there is nothing for any heuristic to improve upon. The depth-three QAOA
   approximation ratio plateaus at 0.90 to 0.95, and optimality is unverifiable past the statevector wall at n=24.
2. **The fleet-scale provable-speedup route is a boundary, not a route.** A fleet-scale (n=120) Grover minimum-finder
   needs 1.8e18 sequential oracle calls and 1.2e23 T-gates; the quadratic Grover factor is overwhelmed by the
   exponential base 2^n at fleet scale.
3. **Quantum reinforcement learning is a gated candidate, not a claim.** A variational quantum policy is admitted to
   command authority only if it meets or beats the classical controller at equal wall-clock with the control-barrier
   safety filter inviolate; that confirming comparison is gated on early fault-tolerant hardware availability
   (about 2029 plus or minus 2 years) and on the policy circuit surviving the barren-plateau regime at the relevant
   qubit count. Until then the classical controller remains the sole authority on the control critical path.

## Firewall (public-safe by construction)
This package is the **public quantum-optimization evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is the machine this control work serves, with a fuel mission and no
   net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine. The breeder centrepost and the burner
   plug coil are held distinct throughout; no quantum-optimization result borrows a plug-coil number. No supply-chain,
   blueprint, or roadmap content beyond the public technology-maturity timeline appears; the dated roadmap here is a
   roadmap of external quantum-computing hardware availability, not of the Kronos build programme. Economics, siting and
   service-level content are reported separately and are not part of this deposit. No economic, cost, or budget quantity
   is computed anywhere.

`scripts/KFE-098_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived, and the "without
  claimed advantage" honesty of the source is kept in full.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the QUBO fault-tolerant footprints, the T-gate boundary, the exact-enumeration crossover, the verdict
  roster and the dated roadmap are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the AI-and-quantum umbrella, the sister
  variational-chemistry and companion quantum-algorithms papers, the real-time optimization backbone that solves the
  control QUBO, the PF-coil optimizer, the certified safety filter, the classical control suite, the safe-RL layer, and
  the maturity-gated authority principle; a human-readable `KFE-098_RELATED.md`.
- **KODEX married in:** this is a quantum paper, so its code family is linked at the quantum repository
  github.com/KronosFE/kronos-quantum, with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).
