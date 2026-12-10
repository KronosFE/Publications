# Provenance & validation, KFE-084

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
gate serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that
produced it and the conditions that make it hold. Full precision is not claimed beyond the public canon rounding (for
example the gain budget P5/mean/P95 of 1.34/3.85/8.51 about the frozen 3.076, the confinement Sobol indices 0.885 and
0.905, the maximum conformal coverage deviation of 1.0% inside the pre-registered 3% band, and the control-barrier floor
catching 3,000 of 3,000 unsafe actions with 0 escapes over 150,000 control steps).

## How the evidence was produced
Each gate names the code that produced it. The public code stack for the calibration-and-abstention layer:

| Stage / domain | Code | Role |
|----------------|------|------|
| Uncertainty budget | KRONOS_TOOLKIT uq module | drives the validated reduced-order plant evaluator under a quasi-Monte-Carlo sampler over the five-parameter operating prior; produces the 40,000-sample budget at the fixed seed 20260726 (KX-L1-A5) |
| Plant evaluator | evaluate_breeder | the 0-D/1-D power and particle balance solver whose deterministic anchor reproduces Q = 3.0763, P_fus = 85.04 MW, I_p = 9.656 MA, beta_N = 1.532 |
| Variance-based sensitivity | SALib-style Saltelli design | first-order and total Sobol index estimators; the confinement multiplier owns S1 = 0.885, ST = 0.905 of the gain variance (HX-03) |
| Neutronics cross-anchor | OpenMC (ENDF/B-VIII.0) | 3-D neutron-transport tally (1.2e8 histories) fixing the breeding ratio behind the tritium-production band |
| Confinement ground truth | CGYRO | nonlinear gyrokinetics grounding the confinement multiplier whose sensitivity dominates the budget (companion negative-triangularity study) |
| Certified floor | control-barrier clamp | the deterministic fallback on the normalised beta that holds {beta_N <= 3.5} forward-invariant (KX-L1-A13) |
| Calibration / abstention stack | conformal, selective-risk, quorum-vote computations | reuse the numerical stack of the disruption/quench precursor cross-validation (HX-12), evaluated at the fixed seed so the demonstration is a frozen, regenerable object |
| Toolkit | KRONOS_TOOLKIT (KODEX) | the reduced-order design-point and anchor set |

The Monte-Carlo campaign and the heavier reference solvers (gyrokinetic transport and Monte-Carlo neutronics) ran on a
GPU high-performance-computing campaign; the reduced-order propagation, the conformal calibration and the abstention
sweep ran on an in-house node, so the fast, protective logic never contends with the training and reference fleet. No
hardware model or vendor is named, and no compute-cost information is part of this record.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Closed-on-model**: the criterion holds on the frozen, independently reproduced budget and solves, with any method
  condition stated plainly (for example the pre-registered status of the conformal coverage test, the reduced-order
  substrate of the budget, and the exchangeability condition on the coverage guarantee).
- **Closed-demonstrated**: the named retirement test has measured the criterion on hardware.

The budget and its single dominant driver are established by the Monte-Carlo campaign and the Sobol upgrade (KX-L1-A5,
HX-03); the conformal coverage guarantee by the pre-registered acceptance test against held-out Monte-Carlo truth
(KFE-CF-SH-073, KFE-CF-SH-095); budget closure by the uncertainty-budget tracker (KFE-CF-SH-143); the ensemble-doubt
quorum by the fooled-detector robustness demonstration (KFE-CF-SH-027); and the certified floor by the control-barrier
forward-invariance verification (KX-L1-A13). The conservative choice of operating anchor is confirmed by the
freeze-confidence run (ensemble mean gain 3.43, P(Q >= 3.0) about 52%), and the transfer of the pattern to the burner
plane by the companion campaign (Q_E = 1.317 +/- 0.14, P(Q_E > 1) = 1.0). The validation of the abstention threshold
against an on-device shifted distribution is carried as the one open item (see the honest gate).

## The honest gate
1. **Exchangeability is the one stated assumption.** The finite-sample coverage guarantee holds under exchangeability
   between the calibration and deployment data, which a genuine distribution shift on the plant can violate. The
   abstention layer is the designed response to exactly that failure; the open item is validating its threshold against
   a shifted hardware distribution, or replacing exchangeability with a shift-robust conformal variant. This is a
   re-sampling and re-calibration exercise rather than a change of method, and is the same work item as the
   cross-machine transfer-uncertainty study in the series.
2. **Staged autonomy is the runtime mitigation.** Under the revised architecture the graded authority ladder holds the
   learned policy to a tighter actuation margin exactly while the twin-to-plant gap is still large: the stack advises
   before it acts and acts only inside a human-supervised envelope that widens as the twin is validated against the real
   machine. The exchangeability gate is therefore not merely acknowledged but actively narrowed.

## Firewall (public-safe by construction)
This package is the **public physics evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing,
   and financials are dropped; only serial, layer, domain, title, and verdict are published. Compute descriptions are
   kept qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no
   compute-cost information.
2. **Scope-level.** No net-electricity claim is made for the breeder; no supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics is reported separately and is not part of this deposit. The
   machine whose operating uncertainties are propagated is the Hyperion breeder, named by function.

`scripts/KFE-084_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the frozen budget, the sensitivity ranking, the conformal coverage table, the quorum risk-coverage
  curves, the acceptance criteria and the gate roster are shipped as CSV/JSON and rendered as inline figures regenerated
  from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the breeder platform, the sensitivity-and-UQ budget
  substrate, the certified control-barrier floor, the out-of-distribution-gating ledger, the runtime-assurance last
  line, the abstention-monitored flux surrogate, the maturity-gated authority argument, the coupled-twin set, the
  negative-triangularity confinement result, the diagnostic-suite reconstructor, the causal-intervention companion, and
  the AI-and-quantum programme; a human-readable `KFE-084_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a
  canon verifier.
- **Byline:** resolved to the authoritative author list of the deposit record (P. I. Ford and G. L. Kulcinski).
