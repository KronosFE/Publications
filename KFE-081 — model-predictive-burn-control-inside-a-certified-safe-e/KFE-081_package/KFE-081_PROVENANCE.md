# Provenance & validation, KFE-081

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. The headline anchors: the design point (Q 3.076, P_fus 85.04 MW,
I_p 9.66 MA, beta_N,0 1.532, tau_E 0.358 s, W 16.06 MJ); the certified clamp (clamped beta_N 3.500, min h +0.000,
0/100 violations, against the unclamped 4.200, min h -0.700, 50/100; applied control in [1.061, 1.250] above the floor
0.5); the Monte-Carlo verification (3000/3000 intercepted, 0 escapes over 150,000 steps, minimum margin +0.301); the
transport predictor (held-out R2 0.9983, RMSE 0.088, recovering the anchor Q 3.0763); and the deposited latency budget
(CBF projection <= 10 microseconds inside an L1 worst-case 50 microseconds, MPC step 5 to 50 ms, shadow lead
50 to 100 ms).

## How the evidence was produced
Each gate names the code that produced it. Two layers feed the controller: the physics runs that **fix the model** and
the control analysis that **demonstrates the certificate**.

| Domain | Code | Role |
|--------|------|------|
| Reduced-order balance | KRONOS_TOOLKIT power and particle balance | reproduces the design point Q 3.0763, P_fus 85.04 MW, I_p 9.66 MA (BR-L1-A1) |
| Turbulent transport | nonlinear CGYRO gyrokinetics | maps the confinement response over the operating box; the negative-triangularity quiet basin anchoring confinement (companion) |
| Transport surrogate | ridge degree-three predictor (closed-form Tikhonov solution) | held-out R2 0.9983, RMSE 0.088 in Q; analytic Jacobian for the MPC quadratic program (BR-L2-A12) |
| Certified clamp | KRONOS_TOOLKIT CBF safety clamp (closed-form separable projection) | the discrete-time invariance bound enforced each step; clamped beta_N 3.500, min h +0.000, 0/100 (KX-L1-A13) |
| Receding-horizon solve | warm-started operator-splitting / parametric active-set QP (OSQP-class) | the convex QP in the actuator increments, solved within the control period (KFE-CF-BR-112) |

The transport sweep, the surrogate training and the Monte-Carlo verification ran on a GPU high-performance-computing
campaign, with the reduced-order control model integrated on an in-house high-performance node; no result in this
record depends on the speed of that campaign, because the clamp is a single closed-form division per step. No hardware
model or vendor is named, and no compute-cost information is part of this record.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated**: the criterion holds on the frozen, independently reproduced solves (the certified clamp, the
  Monte-Carlo interception, the transport predictor, the actuator authority). Config 22021; fixed seed 20260726.
- **Specified**: an explicit acceptance criterion validated on the reduced-order twin (the model-predictive burn
  controller, the formally-verified reference governor, the adaptive and gain-scheduled layers, the real-time QP
  solver).

The per-step forward-invariance guarantee is accompanied by an analytic theorem (the barrier value is bounded below by
h_0 e^{-alpha t} >= 0), so it is a theorem rather than a statistic; the Monte-Carlo campaign is the algebraic
counterpart a safety case pairs with the proof. The safety guarantee is structural: it depends only on the barrier
condition the clamp enforces, not on the quality of any learned component, so no prediction error the MPC can make
produces an unsafe action.

## The honest finding and scope
The demonstrated result is the safety half of the guarantee. The model-predictive burn layer, the reference governor
and the actuator-management ring are specified and validated on the reduced-order twin, not yet on hardware. The one
open engineering item is the hardware-in-the-loop extension of the identical barrier condition to the coupled
multi-actuator plant, where the Lie derivatives become vector quantities and the scalar projection becomes a small
vector quadratic program. It reuses the clamp condition unchanged: what must be built and validated is the vector
projection and its real-time solve on the bench, not a new certificate, and the structural guarantee transfers with
the construction.

## Firewall (public-safe by construction)
This package is the **public physics-and-control evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information. All reported latencies are enforcement and deliberation times, not throughput or cost.
2. **Scope-level.** The breeder (Hyperion) is the machine whose burn is controlled here and carries a fuel mission,
   making no net-electricity claim; the burner (Aegis and MetroVolt) is the separate power machine. No supply-chain,
   blueprint, or roadmap content beyond the public canon timeline appears; economics is reported separately and is not
   part of this deposit. The product lines are named by function throughout.

`scripts/KFE-081_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the clamp trajectory, the transport-surrogate parity, the deposited latency budget, the Monte-Carlo
  summary, the event taxonomy, the acceptance criteria and the controller stack are shipped as CSV/JSON and rendered as
  inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the certified safety filter
  this MPC is bounded by, the ideal-MHD and negative-triangularity companions, the flux surrogate and four-twin papers,
  the real-time control suite, the calibrated-uncertainty companion, and the AI-and-quantum programme; a human-readable
  `KFE-081_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative single author of the deposit record (P. I. Ford).
