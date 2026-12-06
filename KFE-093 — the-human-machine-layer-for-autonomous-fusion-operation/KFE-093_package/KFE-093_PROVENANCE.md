# Provenance & validation, KFE-093

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced it
and the conditions that make it hold. The design point is the frozen Hyperion breeder operating point (Q 3.076, P_fus
85.04 MW, I_p 9.66 MA, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0, triangularity -0.30,
on-axis field 8 T), with the clamp anchored so that the equilibrium reproduces the design-point normalised beta 1.532,
stored energy 16.06 MJ and confinement time 0.358 s. The load-bearing anchor is the certified clamp (KX-L1-A13): over a
100-trajectory, 100-step explicit-Euler Monte-Carlo ensemble the greedy loop peaks at normalised beta 4.200 and violates
the beta_N <= 3.5 bound on 50 of 100 trajectories, while the control-barrier-function quadratic program peaks at exactly
3.500, holds a minimum barrier value +0.000, violates on 0 of 100, and keeps the applied control multiplier within
[1.061, 1.250] without reaching the u = 0.5 authority floor. The normalised-beta headroom the clamp defends runs from the
design point 1.532 through the clamp bound 3.5, below the ideal no-wall limit 4.2 and the resistive-wall-mode limit 5.5.

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the layer:

| Domain | Code | Role |
|--------|------|------|
| Certified clamp | control-analysis CBF-QP solver | builds the reduced state-space plant, synthesises the barrier h = beta_max - beta_N, and solves the control-barrier quadratic program over the 100-trajectory, 100-step Monte-Carlo ensemble; the scalar projection has a closed form and the per-step cost is O(1) |
| Grounded copilots | retrieval-augmented generation pipeline | embed the intent and retrieve top-k evidence over the vector index of telemetry and register; generate a cited candidate; verify and apply a conformal abstention gate; a do-calculus root-cause ranker with Shapley attribution serves the engineering copilot |
| Operator logbook | append-only hash chain with a Merkle commitment | commits every intent, answer, citation and clamp action by the recurrence h_k = H(h_{k-1} || m_k); a Merkle tree over the same entries yields O(log n) inclusion proofs |

The copilots are grounded to a physics database assembled by the Kronos reference-code stack, which the predictive digital
twin mirrors: nonlinear gyrokinetic transport from CGYRO, free-boundary equilibria from a FreeGS-family solver, and
neutronics / activation from OpenMC with DAGMC geometry, among the extended-MHD, edge and fast-ion codes of the wider
campaign. The copilots do not re-run these solvers online; they retrieve and cite their frozen outputs, which is what keeps
every answer both fast and grounded. The clamp demonstration and the copilot training ran on a GPU
high-performance-computing campaign; the fast protective loop and the orchestrator run on the in-house digital-twin node,
so the fast protective loop never contends with the training fleet. No hardware model or vendor is named, and no economic
quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / constructed**: the criterion holds on the frozen, reproduced solve (the certified clamp: 0 of 100
  violations, peak 3.500, h_min +0.000, bounded control effort), or is a construction with a theorem or an explicit
  recurrence behind it (the policy-agnostic no-bypass theorem, the conformal grounding/abstention contract, the
  hash-chain / Merkle logbook, and the Goal-Structuring-Notation assurance case over the signed ledger).
- **Specified acceptance target**: the named retirement test has not yet measured the criterion (the plasma, engineering
  and operations copilots' scripted-scenario task-success and the cross-copilot handoff metrics, SH-082 / SH-083 / SH-086
  / SH-197/198/199).

Reproducibility is enforced by a fixed seed (20260726) and a deterministic, convergent integrator (the step is halved
until the peak-beta and h_min statistics are stable to their reported precision), so the clamp statistics regenerate from
the archived control-analysis script.

## The honest gate
1. **One demonstrated component.** The clamp is demonstrated (0 of 100 violations, h_min +0.000, bounded control effort),
   and the no-bypass property follows from it by theorem: because every applied command is the CBF projection of the
   proposal, the reachable set is contained in the certified safe set for any advisory policy, including an adversarial one.
2. **Specified copilot acceptance tests.** The copilots' scripted-scenario task-success and the cross-copilot handoff
   metrics are specified acceptance tests whose measured results are still being logged; admitting a copilot to
   operational use is gated behind those measurements and the verification-maturity ladder, which keeps each copilot
   advisory until its bar is met.
3. **Reduced-model fidelity.** The clamp certificate is stated at the fidelity of a design-point-anchored normalised-beta
   surrogate; the confirming step to full-plant authority is a hardware-in-the-loop bench, as for the rest of the control
   stack. None of this bears on the demonstrated clamp or the no-bypass theorem.

## Firewall (public-safe by construction)
This package is the **public operator-interface evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, domain, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign", "the in-house digital-twin node"), with no hardware model or
   vendor named and no compute-cost information. The affiliation is given as "a family-owned American company" with no
   address.
2. **Scope-level.** The layer is demonstrated on the breeder (Hyperion), a machine with a fuel mission and no
   net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine. No supply-chain, blueprint, or roadmap
   content beyond the public canon timeline appears; economics, siting and service-level content are reported separately
   and are not part of this deposit. The product lines are named by function throughout.

`scripts/KFE-093_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the clamp summary, the normalised-beta ladder, the CBF-QP authority band, the copilot read/write
  contracts, the runtime authority modes and the acceptance-criteria roster are shipped as CSV/JSON and rendered as inline
  figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the certified clamp this rests on, the AI and
  quantum-control foundation, the maturity-gated authority principle, the model-predictive controller, the
  calibrated-uncertainty / conformal layer, the runtime-assurance and out-of-distribution layers, the safe-reinforcement
  and causal-intervention results, and the prognostics companion; a human-readable `KFE-093_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative author of the deposit record (P. I. Ford).
