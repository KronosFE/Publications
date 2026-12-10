# Provenance & validation, KFE-079

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the held-out R2 of 0.998 and RMSE of 0.088 in Q over the range 1.19 to 12.44, the anchor recovery 3.076 to
2.998, the byte-reproduced linear growth rate +0.318 c_s/a, the flux-driven tau_E of 0.410 s at H98 about 0.94, and the
equilibrium-operator 0.87 ms at a 2877-fold speedup and 0.139% RMS flux error).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the transport-emulation chain:

| Stage / domain | Code | Role |
|----------------|------|------|
| Linear-gyrokinetic spectrum | CGYRO | Eulerian delta-f gyrokinetic solver; the linearised eigenvalue advance returns the dominant mode; growth rate +0.318 c_s/a, byte-reproduced against the bundled reference (reg01) |
| Flux-driven integrated solve | TGYRO | multi-radius Newton flux-matching on the gradient profiles; returns tau_E 0.410 s at effective H98 about 0.94 |
| Quasilinear cross-check | TGLF | quasilinear reduction of the spectrum; the two-code agreement with nonlinear CGYRO is carried in the companion cross-validation |
| Equilibrium reference | FreeGS/FreeGSNKE | free-boundary Grad-Shafranov solver; the reference the physics-informed equilibrium operator is trained and scored against (0.139% RMS flux error, 0.87 ms, 2877x) |
| Demonstrated surrogate | degree-three polynomial ridge operator | closed-form, infinitely differentiable reduced flux surrogate over the design box; R2 0.998, RMSE 0.088 in Q |
| Target neural operator | DeepONet / Fourier neural operator (NeuralCGYRO) | the full-profile flux operator trained on the CGYRO run archive; pre-registered acceptance flux NRMSE below 5% (feature KFE-CF-SH-026) |
| Twin orchestration | KRONOS_TOOLKIT (KODEX) | the reduced-order design-point and anchor set |

The gyrokinetic and surrogate training ran on a GPU high-performance-computing campaign; the reduced-order and analytic
layers ran on an in-house node, so the fastest protective loops never contend with the training fleet and no reduced
result enters the design record without a reference-code check. No hardware model or vendor is named.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced solves, with any method condition
  stated plainly (for example the reduced operating-variable form of the demonstrated surrogate, the supported-not-
  converged status of the marginal-point tau_E anchor, the pre-registered status of the neural-operator bound).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The demonstrated surrogate accuracy is established by the held-out fit (BR-L2-A12); the turbulence anchor by the
byte-reproduced linear-gyrokinetic spectrum (BR-L2-A18/A18b) and the nonlinear reference (BR-L2-A1/A13); the integrated
confinement by the flux-driven solve (BR-L1-A11); and control latency by the companion equilibrium operator (KX-L1-A11).
The full-profile neural operator, the kilohertz neural equilibrium, and the convergence of the marginal-point solve past
its limit-cycle residual are carried as open items (see the honest gate).

## The honest gate
1. **A reduced surrogate, so the full neural operator is the open item.** The demonstrated operator is a reduced
   operating-variable surrogate over the design box. The full-profile neural flux operator against held-out
   gyrokinetics (DeepONet/FNO, feature KFE-CF-SH-026) is the one open modelling item, and its acceptance bound (flux
   normalised RMSE below 5% at a shadow lead-time of at least 50 ms, differentiable end-to-end) is pre-registered rather
   than yet measured. The demonstrated surrogate is the base case those bounds are measured against.
2. **A supported, not converged, confinement anchor.** The flux-driven TGYRO solve at the negative-triangularity
   marginal point shows limit-cycle behaviour with a residual of 0.61, so the tau_E = 0.410 s anchor is reported as
   supported rather than converged to machine tolerance, and the surrogate inherits that as an operating window rather
   than a point guarantee. The manifold-abstention monitor is the designed mitigation: it is precisely the marginal,
   off-anchor regime where the manifold distance grows and authority is handed to the deterministic floor.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   emulated machine is the Hyperion breeder, named by function.

`scripts/KFE-079_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen anchors, the surrogate metrics, the operator-order selection, the linear-gyrokinetic
  spectrum, and the latency map are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the companion neural
  equilibrium operator, the coupled-twin architecture, the model-predictive controller, the conformal-abstention and
  out-of-distribution-gating records, the two-code cross-validation, and the AI-and-quantum programme; a human-readable
  `KFE-079_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative author list of the deposit record (P. I. Ford and G. L. Kulcinski).
