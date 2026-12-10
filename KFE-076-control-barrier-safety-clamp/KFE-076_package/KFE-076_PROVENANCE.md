# Provenance & validation, KFE-076

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. The headline anchors: the design point (Q 3.076, P_fus 85.04 MW,
I_p 9.66 MA, beta_N,0 1.532, tau_E 0.358 s); the certified clamp (filtered beta_N 3.500, min h +0.000, 0/100
violations, against the unfiltered 4.200, min h -0.20, 50/100; applied control in [1.061, 1.250] above the floor 0.5);
the machine-precision closed-form cross-check (2.2 x 10^-16); the adversarial campaign (3000/3000 caught, 0 escapes
over 150,000 steps); the latency split (0.055 microsecond look-up-table floor beneath a 42 microsecond software tier);
the provenance-conditioning result (10/10 with the integrity gate, 1/10 without); the precursor ensemble (AUC 0.992,
lead 47.2 ms); and the honest negative (native PINN 1.4% against a 1.0% target).

## How the evidence was produced
Each gate names the code that produced it. We separate two layers: the physics runs that **fix the barriers** and the
control analysis that **verifies the filter**.

| Domain | Code | Role |
|--------|------|------|
| Filter verification / clamp run | KRONOS_TOOLKIT CBF safety filter (closed-form separable projection) | three scalar comparisons and a clip; the discrete-time invariance bound enforced each step; filtered beta_N 3.500, min h +0.000, 0/100 violations (KX-L1-A13) |
| Closed-form cross-check | operator-splitting QP solver (OSQP-class) | the general-solver cross-check certifying the closed form exact to machine precision, 2.2 x 10^-16 |
| Free-boundary equilibrium | FreeGS Grad-Shafranov solver (129 x 129) | reproduces the anchor (I_p 9.66 MA, q_95 2.90) and the Troyon reference fixing the q-kink geometry (BR-L1-A12) |
| Ideal-MHD margins | reduced-metric free-boundary + DCON/GPEC-class | Mercier, ballooning and external-kink margins (1.15 to 1.31x) fixing the no-wall pressure cap carried into h_beta (BR-L2-A19) |
| Nonlinear gyrokinetics | CGYRO | the negative-triangularity quiet basin that makes beta_N,0 1.532 an operable point (companion) |
| Neutronics | OpenMC Monte-Carlo transport (2 x 10^4-history batches) | the first-wall-load density cap that binds h_G below the 0.45 gas limit (BR-CX-09) |
| Prognostics / precursor | twin-synthetic ensemble + Monte-Carlo | fused quench-precursor AUC 0.992, lead 47.2 ms (KX-L1-A20); centrepost RUL p10/p50/p90 0.084/0.166/0.333 fpy (KX-L1-A15) |

The verification, the sampling and the kinetic solves ran on a GPU high-performance-computing campaign; no result in
this record depends on the speed of that campaign, because the filter is constant-time by construction. No hardware
model or vendor is named, and no compute-cost information is part of this record.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Machine-verified**: the criterion holds on the frozen, independently reproduced solves (the zero-escape clamp, the
  adversarial campaign, the closed-form cross-check).
- **Demonstrated / conditioned / honest-negative**: the surrounding de-risking layer, reported at its true maturity,
  including the integrity-conditioned certificate and the pre-registered PINN miss.

The per-step forward-invariance guarantee is accompanied by an analytic theorem (the barrier value is bounded below by
h_0 e^{-gamma t} >= 0), so it is a theorem rather than a statistic; the adversarial campaign is the empirical evidence
a safety case pairs with that proof. The higher rungs of the assurance ladder (formal reachability, whole-loop
input-to-state-stability, conformal coverage, out-of-distribution gating) are named as required-next, not claimed.

## The honest findings
1. **The certificate is provenance-conditioned.** The forward-invariance theorem assumes the barrier values are
   computed from a faithful state estimate. Tested directly against the adversarial load with and without a
   data-integrity gate on the calibration feed, forward invariance was preserved on 10 of 10 barrier-preservation
   trials with the signed-lineage gate and on only 1 of 10 without it. This is stated as an explicit precondition of
   the theorem, not a buried caveat: calibration lineage is load-bearing for safety.
2. **A pre-registered PINN negative.** A physics-informed neural network intended as a fast native equilibrium solver
   reaches only 1.4% relative-L2 error against the free-boundary reference, missing its 1.0% acceptance target. It is
   reported as a miss. It does not affect the safety guarantee, which does not depend on the PINN.
3. **Scope.** The guarantee is for the reduced-order three-state operating-envelope model and the declared disturbance
   bound; elevating it to a plant-level guarantee requires validating the model against higher-fidelity core-transport,
   neoclassical and disruption simulation, named here as required-next and open.

## Firewall (public-safe by construction)
This package is the **public physics-and-control evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information. All reported latencies are enforcement times, not throughput or cost figures.
2. **Scope-level.** The breeder (Hyperion) is the machine whose control envelope is certified here and carries a fuel
   mission, making no net-electricity claim; the burner (Aegis and MetroVolt) is the separate power machine. No
   supply-chain, blueprint, or roadmap content beyond the public canon timeline appears; economics is reported
   separately and is not part of this deposit. The product lines are named by function throughout.

`scripts/KFE-076_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the clamp trajectory, the barrier value and certificate, the adversarial campaign, the assurance
  ladder, the provenance-conditioning result and the de-risking maturity ladder are shipped as CSV/JSON and rendered as
  inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the ideal-MHD and
  negative-triangularity companions, the model-predictive burn controller and safe-RL policy that build on this floor,
  the calibrated-uncertainty, runtime-assurance and out-of-distribution companions, the real-time optimisation
  backbone, and the centrepost prognostics; a human-readable `KFE-076_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative single author of the deposit record (P. I. Ford).
