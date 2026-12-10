# Provenance & validation, KFE-086

## Source of the numbers
Every value in this record is a **frozen public-canon anchor**, carried verbatim from the Kronos public freeze with its
serial attached. The record does not re-derive physics; it holds each anchor exactly and records the code that produced
it and the conditions that make it hold. The design point is the frozen negative-triangularity Hyperion operating point
(I_p 9.66 MA, Q 3.076, P_fus 85.04 MW, major radius 1.20 m, minor radius 0.48 m, aspect ratio 2.5, elongation 2.0,
triangularity -0.30, on-axis field 8 T, centrepost peak field 16.84 T). The gating anchors are the validated envelope
(nine-point design-closure corner map; Q 2.735 to 3.460, P_fus 58.6 to 118.9 MW; design point interior; fixed-point
residual 1e-6; KX-L1-A1), the nine-device extrapolation ledger spanning the breeder and burner (KX-L1-A7, monitor
KFE-CF-SH-040 for the out-of-distribution detector and KFE-CF-SH-075 for the ledger monitor), the calibrated confinement
posterior (H98 = 1.007 plus or minus 0.030, 95% credible interval 0.948 to 1.066, from a 200-evaluation
surrogate-accelerated Bayesian-optimization campaign; the refused bound-limited excursion Q about 8.3 at P_fus about 61
MW; KX-L1-A14), and the formal verification-and-validation suite (19 of 19 anchors PASS across the MMS, GCI, Sobol and
PCMM classes; KX-L1-A6).

## How the evidence was produced
Each anchor names the code that produced it. The public code stack for the gating layer:

| Domain | Code | Role |
|--------|------|------|
| Validated-envelope map | coupled 0-D power-balance / 1-D transport design-closure model | nine-corner grid; fixed-point iteration to a relative residual of 1e-6; defines the whitening mean, covariance and half-ranges (KX-L1-A1) |
| Out-of-distribution detector | convolutional autoencoder + feature-space Mahalanobis score | reconstruction residual with an empirical-quantile threshold family; box-referenced geometric score tied to the envelope (KFE-CF-SH-040) |
| Extrapolation ledger | kernel-weighted nine-device case density | per-query dense / edge / none support, auditable case by case, spanning the breeder and burner (KX-L1-A7, KFE-CF-SH-075) |
| Calibrated uncertainty | deep-ensemble total-variance split + Gaussian-process Bayesian optimization | the epistemic variance-of-means the gate reads; the 200-evaluation confinement posterior H98 = 1.007 plus or minus 0.030 with a distribution-free conformal wrapper (KX-L1-A14) |
| Verification suite | formal V&V battery (MMS, GCI, Sobol, PCMM) | 19 of 19 discharged proofs the ledger monitor requires before certifying a lineage (KX-L1-A6) |

The heavy training and sweep solves ran on a GPU high-performance-computing campaign; the fast protective loops, the
geometric out-of-distribution score, the ledger lookup, the self-consistency monitor and the orchestrator, run on an
in-house verification node so that they never contend with the training fleet. No hardware model or vendor is named, and
no economic quantity is computed anywhere in the pipeline.

## Validation standard
Two explicit verdict tiers, never conflated:
- **Demonstrated / constructed**: the criterion holds on the frozen, independently reproduced closure, uncertainty and
  verification runs (the validated envelope, the two detectors, the extrapolation ledger, the calibrated confinement
  posterior, the refused excursion, the formal verification suite), or is constructed as an exact rule on that
  demonstrated evidence (the distribution-free conformal coverage guarantee and the composite authority min-rule).
- **Deferred confirming step**: the named step has not yet been taken against hardware (the reconstruction-threshold
  tightening against machine diagnostics, KFE-CF-SH-040; and the sharpening of the nine-device ledger base,
  KFE-CF-SH-075).

## The honest gate
1. **Twin-calibrated, not yet machine-calibrated.** The reconstruction detector's threshold family is calibrated against
   the twin's validated state distribution; tightening it against machine diagnostics is the one confirming step, the
   natural first use of live data as the machine accrues operating hours. Until then the gate is conservative by
   construction: an unfamiliar state defaults to the deterministic floor, so the calibration gap can only make the
   controller more cautious, never less safe.
2. **The ledger base sharpens with cases.** The ledger support kernel is resolved from the nine-device post-diction base
   and will sharpen as operating cases accumulate; a query with no support is denied authority today, so widening the base
   only extends, never overstates, where the learned controller is trusted.

Neither item bears on the demonstrated core, and each is a defined, testable extension of it.

## Firewall (public-safe by construction)
This package is the **public epistemic-gating evidence set**. Redaction applied:
1. **Column-level.** Internal working annotations, compute-environment hardware detail, intellectual-property framing, and
   financials are dropped; only serial, layer, title, and verdict are published. Compute descriptions are kept
   qualitative ("a GPU high-performance-computing campaign"), with no hardware model or vendor named and no compute-cost
   information. The affiliation is given as "a family-owned American company" with no address.
2. **Scope-level.** The breeder (Hyperion) is the machine whose autonomous control stack this layer guards, with a fuel
   mission and a neutron-source role and no net-electricity claim; the burner (Aegis and MetroVolt) is a separate machine.
   The breeder centrepost (16.84 T) and the burner plug coil (26.49 T) are held distinct throughout, and the nine-device
   extrapolation ledger keeps each machine's evidence on its own account. No supply-chain, blueprint, or roadmap content
   beyond the public canon timeline appears; economics, siting and service-level content are reported separately and are
   not part of this deposit. The product lines are named by function throughout.

`scripts/KFE-086_verify_canon.py` asserts the public canon is present and the competing-interests line is exact.

## Changelog v1 -> v2
- **Unchanged:** every public number. v2 holds the frozen baseline exactly; nothing is re-derived.
- **Presentation:** rebuilt to the Dec 2026 Edition template, branded hero, visual abstract, banded-pill results
  scorecard, dark/light, print-clean, table of contents, page-per-section PDF.
- **Live data:** the validated-envelope grid, the authority-throttle law, the confinement posterior, the nine-device
  ledger schema and the verification roster are shipped as CSV/JSON and rendered as inline figures regenerated from data.
- **Interlinking:** DataCite `relatedIdentifiers` to the register, the AI and quantum-control foundation, the certified
  control-barrier safety floor, the maturity-gated authority principle, the neural equilibrium reconstruction it
  throttles, the calibrated-uncertainty and abstention layer, the runtime-assurance signed-ledger result, the global
  sensitivity and uncertainty survey, and the verification-first provenance backbone; a human-readable `KFE-086_RELATED.md`.
- **KODEX married in:** code family linked at github.com/KronosFE/kronos-ml with a reproduce notebook.
- **Heavier package:** provenance, data dictionary, reproduce guide, manifest + checksums, public-safe legal, and a canon
  verifier.
- **Byline:** resolved to the authoritative authors of the deposit record (P. I. Ford, G. L. Kulcinski).
