# Provenance & validation, KFE-103

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. Every headline numerical-methods quantity is the single frozen anchor **KX-L1-A16**. The record
does not re-derive physics; it holds each anchor exactly and records the code that produced it and the conditions that
make it hold. Full precision is not claimed beyond the public canon rounding (for example the relative-L2 error
2.9e-6 at bond dimension 8 at 0.19x the dense storage, the decay fit e^(-1.34 chi), the density and temperature moment
errors 1.1e-6 and 2.8e-6, the double-precision floor about 6e-14 reached by chi=24, and the Schmidt entanglement entropy
below 0.1 nats with first-mode weight above 0.98).

## How the evidence was produced
The frozen anchor is a dense reference solve of the 1D1V BGK problem followed by the rank-truncated re-solve. It is
intentionally small: a verification anchor must be checkable to machine precision, and at N_x x N_v = 128 x 64 the dense
reference and every truncated variant run to the double-precision floor on a workstation core. The value of the anchor is
not its size but its exactness, which pins the truncation error against an unimpeachable dense reference.

| Domain | Code | Role |
|--------|------|------|
| Dense reference | dense BGK solver (NumPy / LAPACK) | machine-precision ground truth on the 128x64 phase-space grid; the dense object the low-rank solver reproduces (KX-L1-A16) |
| Low-rank solver | truncated-SVD tensor-network solver | advances the state inside the compressed manifold by operator-split upwind streaming and implicit BGK relaxation, re-truncated by one singular-value decomposition per step in 1D1V (KX-L1-A16) |
| Operators (general d) | matrix-product-operator forms | streaming operator of bond w <= d+1 by the finite-state-machine construction; affine BGK-collision operator plus a rank-structured Maxwellian source |
| Production path | rank-adaptive conservative dynamical-low-rank integrators | the stiffness-robust path for the stiffer, higher-dimensional problem: projector-splitting and basis-update-and-Galerkin integrators, rank adaptivity by discarded-weight tolerance, and moment-conserving augmentation |
| Reference transport | CGYRO, with GENE as a cross-family check | the nonlinear gyrokinetic ground truth the method is staged to accelerate at the negative-triangularity operating point; GPU HPC fleet |
| Scale-up linear algebra | batched / randomized SVD and batched tensor contraction | the per-bond truncation and operator-state products at five- and six-dimensional scale; GPU HPC fleet |
| Design point | KRONOS_TOOLKIT (KODEX) | the frozen public design-point anchor set (register) |

The only approximation beyond the fixed grid is the rank truncation, so refining the bond dimension toward full rank
recovers the dense solution exactly. This is the clean verification test: the low-rank error decreases monotonically in
chi and reaches the double-precision floor at full rank.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the quantity is reproduced on the frozen, independently re-run solver with any method condition
  stated plainly (for example the error is cross-checked to machine precision against the dense reference, a condition
  and not a caveat).
- **Closed-demonstrated**: the named confirming calculation has resolved the reduced model or measured the quantity.

Verification here is threefold and all three are met by the frozen anchor: convergence to machine precision at full
rank; the measured error respecting the Eckart-Young bound at every rank; and the density and temperature moment errors
tracking the field error, confirming the truncation does not violate the conserved quantities. The single honest gate is
carried openly: the demonstration is a collision-dominated 1D1V BGK problem, the friendliest case for a low-rank
representation, and the rank growth of the fully nonlinear, collisionless six-dimensional gyrokinetic distribution at
reactor parameters remains the open question. The cost of the collision operator and of the truncation sweeps in the
genuine five- or six-dimensional tensor-train setting is a carried, defined risk, not a measured quantity. Neither bears
on the demonstrated core.

## Firewall (public-safe by construction)
This package is the **public numerical-methods evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped. Compute descriptions are kept qualitative ("a GPU high-performance-computing campaign"),
   with no hardware model or vendor named, and no economic quantity appears anywhere in the pipeline.
2. **Scope-level.** This is a numerical-methods result about representability, not a transport-physics claim about either
   machine; no net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content beyond the
   public canon timeline appears; economics is reported separately and is not part of this deposit. The breeder
   centrepost field (16.84 T) and the companion mirror burner plug coil (26.49 T) are kept as the two distinct magnet
   systems they are and are never conflated.

`scripts/KFE-103_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the rank-versus-error table, the singular spectrum, the entropy curve and the
  dimensional-scaling counts are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the AI-and-quantum-computing foundation, the
  negative-triangularity transport operating point, the neural-operator flux surrogate, the resource-honest
  quantum-computing route and the burner quantum stack; a human-readable `KFE-103_RELATED.md`.
- **KODEX married in:** this is a quantum / tensor-network record, so the code family is linked at
  github.com/KronosFE/kronos-quantum with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
