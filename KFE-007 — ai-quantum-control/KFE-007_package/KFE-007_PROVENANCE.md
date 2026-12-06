# Provenance & validation, KFE-007

## Source of the numbers
Every value in this record is a **frozen public-canon anchor** or a **frozen re-run result**, carried
verbatim from the Kronos public freeze with its gate serial attached. The record does not re-derive physics;
it holds each anchor exactly and records the code that produced it and the conditions that make it hold. Full
precision is not claimed beyond the public canon rounding (for example Q = 3.076, R^2 = 0.998).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the computation and control program:

| Domain | Code | Role |
|--------|------|------|
| Control + safety projection + twins | KRONOS_TOOLKIT (KODEX) | MPC, CBF safety clamp, four coupled digital twins |
| Equilibrium ground truth | FreeGS · FreeGSNKE | free-boundary Grad-Shafranov reference for the PINN |
| Integrated transport | TGYRO · CGYRO | flux-driven gain reference for the surrogate |
| Neoclassical | NEO | bootstrap / transport cross-check |
| Fast-ion confinement | ASCOT5 | orbit-following reference |
| Neutronics | OpenMC | activation / neutron-economy reference |
| Disruption basis | NIMROD-verified | current-quench & precursor physics |
| Quantum resource estimates | QAOA · VQE · ADAPT-VQE | fault-tolerant resource estimation and the measured negatives |

The computationally dominant workloads ran on a **GPU-accelerated high-performance-computing campaign**; the
reduced-order, control, and enforcement solves run on **commodity CPU**, where the certified clamp is
deliberately cheap enough to run every cycle. A subset of the gates was independently re-run on separate
hardware, reproducing the frozen values within stated tolerance.

## The three tiers, held apart
The record is organised by technology-readiness tier, and the tiers are never conflated:
- **Tier 1 (deployable now, clamped).** Physics-informed surrogates and an MPC controller run in the loop
  because a certified control-barrier safety projection bounds the consequence of any surrogate error. The
  forward-invariance guarantee is analytic; the demonstration is numerical (0 safe-set escapes over 100
  trajectories; a companion 0 of 5000) and stress-tested (3000 of 3000 injected faults caught).
- **Tier 2 (near-term diagnostic).** Quantum sensing sharpens the state estimate the loop consumes; it is
  reported as an enhancement with a bounded role, including a measured near-null for entanglement-enhanced
  sensing below the noise knee.
- **Tier 3 (offline).** Quantum computation is reported with dated fault-tolerant resource estimates and with
  its measured negatives kept in the record rather than reframed. Nothing in this tier is on the critical path.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced result, with any
  requirement-class input stated plainly.
- **Closed-demonstrated**: the named integration has exercised the capability on the machine.

Fourteen validator gates underwrite this paper: **10 reproduced, 2 revised, 2 estimated**. A revised gate and
an estimated gate are kept visible on the honest verdict ladder, not averaged away.

## Firewall (public-safe by construction)
This package is the **public computation-and-control evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment detail (specific accelerator hardware),
   intellectual-property framing, and financials are dropped; only serial, machine, domain, title, and verdict
   are published. The compute campaign is described generically as a GPU-accelerated high-performance-computing
   campaign, with no vendor or part names.
2. **Scope-level.** No supply-chain, blueprint, or roadmap content beyond the public canon timeline appears;
   no legal or review meta appears; economics is reported separately and is not part of this deposit.

`scripts/KFE-007_verify_canon.py` asserts the public canon is present and the competing-interests line is
exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill
  results scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the CBF clamp result, the Tier-1 surrogate results, the quantum resource
  ladder, and the 14-gate validator roster are shipped as CSV/JSON and rendered as inline figures regenerated
  from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register and sibling papers and to the KODEX code
  family; a human-readable `KFE-007_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal,
  and a canon verifier.
